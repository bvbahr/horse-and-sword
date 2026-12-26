# Has a server that a client plays on be ended in each way a player's Windows ends one, and fails unless it saved its battle
# in the time Windows gives it and a second server goes on from that save. Only Windows can say whether it does: it ends a
# process that has not saved in time without another word.
#
# By hand, on a Windows machine, from the repository's root:
#
#     pwsh -ExecutionPolicy Bypass -File .github/scripts/check-server-ends.ps1 -Server <server.exe> -Client <client.exe>
param(
    [Parameter(Mandatory)] [string] $Server,
    [Parameter(Mandatory)] [string] $Client
)
$ErrorActionPreference = "Stop"

# What Windows gives a console program whose window is closed (CTRL_CLOSE_EVENT's time-out).
$allowedMs = 5000
# The longest any one thing is waited for.
$deadlineS = 60
# How long the battle is played, for a save to hold more than its beginning.
$playedS = 5

$run = Join-Path ([IO.Path]::GetTempPath()) "server-ends"
if (Test-Path $run) { Remove-Item $run -Recurse }
[void] (New-Item $run -ItemType Directory)

# What the log holds, which is no text at all, and not an empty one, while its program has said nothing.
function Get-Log([string] $log) {
    if (Test-Path $log) { [string] (Get-Content $log -Raw) } else { "" }
}

# Waits until the log matches, and gives the match's first group.
function Wait-ForLog([string] $log, [string] $pattern) {
    $waited = [Diagnostics.Stopwatch]::StartNew()
    while ($waited.Elapsed.TotalSeconds -lt $deadlineS) {
        $match = [regex]::Match((Get-Log $log), $pattern)
        if ($match.Success) { return $match.Groups[1].Value }
        Start-Sleep -Milliseconds 100
    }
    throw "'$pattern' never came to ${log}:`n$(Get-Log $log)"
}

# A UDP port nothing listens on, for a server that cannot be asked which it got.
function Get-FreePort {
    $probe = [Net.Sockets.UdpClient]::new(0)
    $probe.Client.LocalEndPoint.Port
    $probe.Dispose()
}

# Starts a program in a console of its own, as a player's double click does, with what it says going to the log.
function Start-Logged([string] $program, [string[]] $arguments, [string] $log) {
    $process = Start-Process $program -ArgumentList $arguments -RedirectStandardError $log -PassThru
    # without the handle taken now, the exit code is lost once the process is gone
    [void] $process.Handle
    return $process
}

# With $onConsole what the server says goes to its console, as a player's does, and only its end and its save can tell.
function Test-End([string] $way, [switch] $onConsole) {
    $save = Join-Path $run "$way.save"
    $log = Join-Path $run "$way-server.log"
    $clientLog = Join-Path $run "$way-client.log"
    $port = Get-FreePort
    $arguments = @("--port", $port, "--save", $save)
    if ($onConsole) {
        $serving = Start-Process $Server -ArgumentList $arguments -PassThru
        [void] $serving.Handle
    } else {
        $serving = Start-Logged $Server $arguments $log
    }
    $playing = Start-Logged $Client @("--scenario", "render_gate", "--join", "localhost:$port", "--key-file", (Join-Path $run "$way.key"), "--frames", "100000", "--width", "320", "--height", "180") $clientLog
    try {
        [void] (Wait-ForLog $clientLog '(first snapshot)')
        Start-Sleep -Seconds $playedS

        $said = pwsh -NoProfile -File (Join-Path $PSScriptRoot "ask-to-end.ps1") -Id $serving.Id -Way $way 2>&1 | Out-String
        $asked = [regex]::Match($said, '\d{4}-\d\d-\d\dT[0-9:.]+Z')
        if ($LASTEXITCODE -ne 0 -or -not $asked.Success) { throw "the server was not asked to end: $said" }
        if (-not $serving.WaitForExit($deadlineS * 1000)) { throw "the server went on:`n$(Get-Log $log)" }
    } finally {
        if (-not $playing.HasExited) { $playing.Kill() }
        if (-not $serving.HasExited) { $serving.Kill() }
    }
    $tookMs = ($serving.ExitTime.ToUniversalTime() - [DateTime]::Parse($asked.Value, $null, "RoundtripKind")).TotalMilliseconds
    $told = Get-Log $log
    if ($serving.ExitCode -ne 0) { throw "the server ended with $($serving.ExitCode), $tookMs ms after it was asked:`n$told" }
    if ($tookMs -ge $allowedMs) { throw "the server took $tookMs ms to end, of $allowedMs`n$told" }

    $nextLog = Join-Path $run "$way-next.log"
    $next = Start-Logged $Server @("--port", "0", "--resume", $save, "--seconds", "1") $nextLog
    if (-not $next.WaitForExit($deadlineS * 1000)) { $next.Kill(); throw "the second server went on:`n$(Get-Log $nextLog)" }
    $resumed = [int] [regex]::Match((Get-Log $nextLog), 'resumed from .* at tick (\d+),').Groups[1].Value
    if ($next.ExitCode -ne 0 -or $resumed -eq 0) { throw "the second server did not go on from the battle played:`n$(Get-Log $nextLog)" }
    if (-not $onConsole) {
        # the last, as the host also saves every so often
        $saved = [regex]::Match($told, 'saved tick (\d+) to .*, (\d+ bytes on the disk after [0-9.]+ ms)', "RightToLeft")
        if ($saved.Groups[1].Value -ne "$resumed") { throw "the second server went on from tick $resumed, which is not the first one's last save:`n$told" }
    }
    Write-Host "${way}: ended by itself $([int] $tookMs) ms after it was asked, and gone on from at tick ${resumed}$(if ($saved) { ", $($saved.Groups[2].Value)" })"
}

foreach ($way in "Break", "Session", "Taskkill") { Test-End $way }
Test-End "Close" -onConsole
