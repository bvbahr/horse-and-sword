# Packs the zip, unpacks it where a player might and plays from it as unpacked: alone, against its server by the line
# that prints, and by a double click (check-double-click.ps1). The runner has the compiler, its runtime and SDL, which a
# player's machine has not: what the programs import is for `mise run pack` to judge, and here nothing but Windows' own
# folders is on PATH.
param(
    # the folder of Mesa's opengl32.dll and its driver, which only this GPU-less runner needs
    [Parameter(Mandatory)] [string] $Mesa
)
$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"

# The longest any one thing is waited for.
$deadlineS = 300

mise run pack
if ($LASTEXITCODE -ne 0) { throw "pack exited with $LASTEXITCODE" }
$zip = Get-ChildItem $env:HAS_BUILD -Recurse -Filter horse-and-sword-windows-x86_64.zip | Select-Object -First 1
# the release attaches this very file, the one played from below
if ($env:GITHUB_OUTPUT) { "zip=$($zip.FullName)" >> $env:GITHUB_OUTPUT }

# a space and a letter outside ASCII, as in many a player's own folders
$unpacked = Join-Path $env:RUNNER_TEMP "spel för två"
$elsewhere = Join-Path $env:RUNNER_TEMP "elsewhere"
$logs = Join-Path $env:RUNNER_TEMP "played"
[void] (New-Item $elsewhere, $logs -ItemType Directory -Force)
Expand-Archive $zip.FullName -DestinationPath $unpacked
$folder = Join-Path $unpacked "horse-and-sword"
Write-Host "$($zip.Name): $($zip.Length) bytes, and in it"
Get-ChildItem $folder -Recurse -File | ForEach-Object { "{0,9}  {1}" -f $_.Length, $_.FullName.Substring($folder.Length + 1) }
# the runner's checkout is as committed, so the player text has to name that commit and nothing more
$source = Select-String -Path (Join-Path $folder "README.txt") -Pattern "source of these programs is commit (.*) of" -CaseSensitive
if (-not $source -or $source.Matches[0].Groups[1].Value -match "local changes") {
    throw "the player text names no clean commit: $($source.Line)`n$(git diff | Out-String)"
}
Copy-Item (Join-Path $Mesa "*.dll") $folder

# What panics on purpose (toolchain/panic_probe.pmr), which the game has no way to: built while the compiler and mt.exe
# are still on PATH, and given the game's manifest as packing gives it to the game.
$probes = Join-Path $env:RUNNER_TEMP "panic-probe"
[void] (New-Item $probes -ItemType Directory -Force)
$plainProbe = Join-Path $probes "panic-probe-without-manifest.exe"
pomar build toolchain/panic_probe.pmr --release -o $plainProbe
if ($LASTEXITCODE -ne 0) { throw "the panic probe's build exited with $LASTEXITCODE" }
$probe = Join-Path $probes "panic-probe.exe"
Copy-Item $plainProbe $probe
mt.exe -nologo -manifest toolchain\game.manifest "-outputresource:$probe;#1"
if ($LASTEXITCODE -ne 0) { throw "mt.exe put no manifest in the panic probe" }

$env:PATH = "$env:SystemRoot\System32;$env:SystemRoot;$env:SystemRoot\System32\WindowsPowerShell\v1.0"
foreach ($ours in "SDL3.dll", "cl.exe") {
    if (Get-Command $ours -ErrorAction SilentlyContinue) { throw "$ours is still on PATH" }
}

function Get-Log([string] $log) { if (Test-Path $log) { [string] (Get-Content $log -Raw) } else { "" } }

# Starts a program with what it says going to logs named after the run.
function Start-Logged([string] $run, [string] $program, [string[]] $arguments, [string] $from) {
    $said = @{ RedirectStandardOutput = "$logs\$run.out"; RedirectStandardError = "$logs\$run.err" }
    $with = if ($arguments) { @{ ArgumentList = $arguments } } else { @{} }
    $process = Start-Process $program -WorkingDirectory $from -PassThru @said @with
    # without the handle taken now, the exit code is lost once the process is gone
    [void] $process.Handle
    return $process
}

# What a player types into a PowerShell opened in the game's folder. Encoded, so that its quotes arrive as typed.
function Start-Typed([string] $run, [string] $line) {
    Write-Host "typed in PowerShell: $line"
    $typed = "`$ProgressPreference = 'SilentlyContinue'; $line; exit `$LASTEXITCODE"
    $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($typed))
    return Start-Logged $run "powershell.exe" @("-NoProfile", "-EncodedCommand", $encoded) $folder
}

# Waits for a client that is to have played, and fails unless it got a battle to draw and ended well.
function Wait-Played([string] $run, $process) {
    if (-not $process.WaitForExit($deadlineS * 1000)) { $process.Kill($true); throw "$run went on:`n$(Get-Log "$logs\$run.err")" }
    Write-Host "--- $run exited with $($process.ExitCode)"
    Write-Host (Get-Log "$logs\$run.out")
    Write-Host (Get-Log "$logs\$run.err")
    if ($process.ExitCode -ne 0 -or (Get-Log "$logs\$run.err") -notmatch "first snapshot") { throw "$run did not play" }
}

# alone, past the start screen by its frames, from a folder that has no content
Wait-Played "alone" (Start-Logged "alone" "$folder\horse-and-sword.exe" @("--frames", "120") $elsewhere)

$address = (Get-NetIPConfiguration | Where-Object IPv4DefaultGateway | Select-Object -First 1).IPv4Address.IPAddress
# Waits until the server has said what matches, and gives the match's first group.
function Wait-Told([string] $pattern) {
    $waited = [Diagnostics.Stopwatch]::StartNew()
    do {
        if ($serving.HasExited -or $waited.Elapsed.TotalSeconds -gt $deadlineS) { throw "no '$pattern':`n$(Get-Log "$logs\server.err")" }
        Start-Sleep -Milliseconds 200
        $told = [regex]::Match((Get-Log "$logs\server.err"), $pattern)
    } until ($told.Success)
    return $told.Groups[1].Value
}

$hosting = "./horse-and-sword-server --hosting coop --address $address --join-command `"./horse-and-sword --join`" --save battle.save"
$serving = Start-Typed "server" "$hosting --seconds $deadlineS"
try {
    $line = Wait-Told "to join from another machine, type: ([^\r\n]+)"

    # as few frames as alone: the runner draws each on its processor, in about half a second
    Wait-Played "joined" (Start-Typed "joined" "$line --frames 120")
    # a line that went wrong could have started a battle of the client's own
    [void] (Wait-Told "host: (seat [0-9]+ taken by) ")
    [void] (Wait-Told "host: (saved tick)")

    # what the player text turns a player away from, shown to be so
    $cmd = Start-Logged "cmd" "$env:SystemRoot\System32\cmd.exe" @("/d", "/c", "$line --frames 5") $folder
    if (-not $cmd.WaitForExit($deadlineS * 1000)) { $cmd.Kill($true); throw "the line in Command Prompt went on" }
    Write-Host "typed in Command Prompt, exit $($cmd.ExitCode): $((Get-Log "$logs\cmd.err").Trim())"
} finally {
    Write-Host "--- server"
    Write-Host (Get-Log "$logs\server.err")
    if (-not $serving.HasExited) { $serving.Kill($true) }
    # the next server listens on the same port
    [void] $serving.WaitForExit($deadlineS * 1000)
}

# the battle goes on from what the server saved
$resumed = Start-Typed "resumed" "$hosting --seconds 1 --resume battle.save"
if (-not $resumed.WaitForExit($deadlineS * 1000)) { $resumed.Kill($true); throw "the resumed server went on" }
Write-Host (Get-Log "$logs\resumed.err")
if ($resumed.ExitCode -ne 0 -or (Get-Log "$logs\resumed.err") -notmatch "host: resumed from") { throw "the battle did not go on from its save" }

# the client as the pack built it, before the manifest went into the one in the zip
$plain = Join-Path (Split-Path $zip.FullName) "build/client.exe"
& (Join-Path $PSScriptRoot "check-double-click.ps1") -Folder $folder -Plain $plain -Probe $probe -PlainProbe $plainProbe -Pictures (Join-Path $env:RUNNER_TEMP "double-click-pictures")
