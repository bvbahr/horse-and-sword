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
# Where a client given no --key-file keeps its key: not among the files of whoever runs this by hand.
$env:XDG_STATE_HOME = Join-Path $run "state"

# How a client plays here, however it joins.
$plays = @("--frames", "100000", "--width", "320", "--height", "180")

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

# The line the server printed by which this computer joins its battle. It holds the battle's code, so nothing that fails
# here shows what the server printed.
function Wait-ForLine([string] $printed, [int] $port) {
    $waited = [Diagnostics.Stopwatch]::StartNew()
    while ($waited.Elapsed.TotalSeconds -lt $deadlineS) {
        $line = [regex]::Match((Get-Log $printed), "(?m)^127\.0\.0\.1:$port/[^\s/]+(?=\r?\n)")
        if ($line.Success) { return $line.Value }
        Start-Sleep -Milliseconds 100
    }
    throw "the server printed no line that joins at 127.0.0.1:$port"
}

# A UDP port nothing listens on, for a server that cannot be asked which it got.
function Get-FreePort {
    $probe = [Net.Sockets.UdpClient]::new(0)
    $probe.Client.LocalEndPoint.Port
    $probe.Dispose()
}

# Starts a program in a console of its own, as a player's double click does, with what it says going to the log, and what
# it prints to the other file if one is named.
function Start-Logged([string] $program, [string[]] $arguments, [string] $log, [string] $printed) {
    $to = @{ RedirectStandardError = $log }
    if ($printed) { $to.RedirectStandardOutput = $printed }
    $process = Start-Process $program -ArgumentList $arguments -PassThru @to
    # without the handle taken now, the exit code is lost once the process is gone
    [void] $process.Handle
    return $process
}

# The battle opened to the internet, gone on with: the server reads the code kept beside the save, and the client that had
# the line, given the new port, reads the key it kept and has its seat back.
function Test-Return([string] $way, [string] $save, [string] $line, [int] $port) {
    $log = Join-Path $run "$way-back-server.log"
    $printed = Join-Path $run "$way-back-server.out"
    $again = Get-FreePort
    $serving = Start-Logged $Server @("--port", $again, "--internet", "127.0.0.1", "--resume", $save) $log $printed
    $playing = $null
    try {
        [void] (Wait-ForLine $printed $again)
        $join = $line.Replace(":$port/", ":$again/")
        $playing = Start-Logged $Client (@("--scenario", "render_gate", "--join", $join) + $plays) (Join-Path $run "$way-back-client.log")
        [void] (Wait-ForLog $log '(taken again by its key)')
    } finally {
        if ($playing -and -not $playing.HasExited) { $playing.Kill() }
        if (-not $serving.HasExited) { $serving.Kill() }
    }
}

# With $onConsole what the server says goes to its console, as a player's does, and only its end and its save can tell.
# With $opened the server is opened to the internet: it draws a code, and the client joins by the line the server prints and
# keeps its key where a player's does.
function Test-End([string] $way, [switch] $onConsole, [switch] $opened) {
    $save = Join-Path $run "$way.save"
    $log = Join-Path $run "$way-server.log"
    $clientLog = Join-Path $run "$way-client.log"
    $port = Get-FreePort
    $arguments = @("--port", $port, "--save", $save)
    $printed = ""
    if ($opened) {
        $arguments += "--internet", "127.0.0.1"
        $printed = Join-Path $run "$way-server.out"
    }
    if ($onConsole) {
        $serving = Start-Process $Server -ArgumentList $arguments -PassThru
        [void] $serving.Handle
    } else {
        $serving = Start-Logged $Server $arguments $log $printed
    }
    $playing = $null
    try {
        if ($opened) {
            $line = Wait-ForLine $printed $port
            $joins = @("--join", $line)
        } else {
            $joins = @("--join", "localhost:$port", "--key-file", (Join-Path $run "$way.key"))
        }
        $playing = Start-Logged $Client (@("--scenario", "render_gate") + $joins + $plays) $clientLog
        [void] (Wait-ForLog $clientLog '(first snapshot)')
        Start-Sleep -Seconds $playedS

        $said = pwsh -NoProfile -File (Join-Path $PSScriptRoot "ask-to-end.ps1") -Id $serving.Id -Way $way 2>&1 | Out-String
        $asked = [regex]::Match($said, '\d{4}-\d\d-\d\dT[0-9:.]+Z')
        if ($LASTEXITCODE -ne 0 -or -not $asked.Success) { throw "the server was not asked to end: $said" }
        if (-not $serving.WaitForExit($deadlineS * 1000)) { throw "the server went on:`n$(Get-Log $log)" }
    } finally {
        if ($playing -and -not $playing.HasExited) { $playing.Kill() }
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
    if ($opened) {
        Test-Return $way $save $line $port
        Write-Host "${way}: opened to the internet, gone on from under its code, and its player seated again by line and key"
    }
}

Test-End "Break"
Test-End "Session" -opened
Test-End "Taskkill"
Test-End "Close" -onConsole
