# Has a server's console hold whoever writes to it, as a player's does while text is selected in it, and fails unless the
# battle goes on meanwhile, the server's lines come once the text is let go, and the server, asked to end with text
# selected, saves its battle and ends in the time Windows gives it. Only Windows has such a console.
#
# By hand, on a Windows machine, from the repository's root, and with hands off it, as it drags the mouse and presses keys:
#
#     pwsh -ExecutionPolicy Bypass -File .github/scripts/check-held-console.ps1 -Server <server.exe> -Client <client.exe>
param(
    [Parameter(Mandatory)] [string] $Server,
    [Parameter(Mandatory)] [string] $Client
)
$ErrorActionPreference = "Stop"

# What Windows gives a console program whose window is closed (CTRL_CLOSE_EVENT's time-out).
$allowedMs = 5000
# A server whose lines are held as it ends waits a second for them (core/lines) before it is gone. One gone sooner had
# none held, and the case has shown nothing.
$heldMs = 900
# The longest any one thing is waited for.
$deadlineS = 60
# How long the client is suspended: longer than a host lets a player say nothing (content's seat_silence_ms), by enough
# for the client to find that news has stopped, so that the host has to say both that it is gone and that it is back.
$silentS = 5

$silentLine = 'seat 0 (silent|out of reach) for'
$backLine = 'seat 0 is back'
$escape = 0x01
# named to each program, whose folder conhost may not pass on
$content = (Resolve-Path (Join-Path $PSScriptRoot "../../content")).Path

$run = Join-Path ([IO.Path]::GetTempPath()) "held-console"
if (Test-Path $run) { Remove-Item $run -Recurse }
[void] (New-Item $run -ItemType Directory)
$desk = Join-Path $run "console-desk.dll"
Add-Type -Path (Join-Path $PSScriptRoot "console-desk.cs") -OutputAssembly $desk -OutputType Library
Add-Type -Path $desk

$script:started = @()

# What the log holds, which is no text at all, and not an empty one, while its program has said nothing.
function Get-Log([string] $log) {
    if (Test-Path $log) { [string] (Get-Content $log -Raw) } else { "" }
}

# Waits until $is gives something true, and fails saying $else if it does not in time.
function Wait-Until([scriptblock] $is, [string] $else) {
    $waited = [Diagnostics.Stopwatch]::StartNew()
    while ($waited.Elapsed.TotalSeconds -lt $deadlineS) {
        if (& $is) { return }
        Start-Sleep -Milliseconds 100
    }
    throw $else
}

# A UDP port nothing listens on, for a server that cannot be asked which it got.
function Get-FreePort {
    $probe = [Net.Sockets.UdpClient]::new(0)
    $probe.Client.LocalEndPoint.Port
    $probe.Dispose()
}

function Keep-Process($process) {
    # without the handle taken now, the exit code is lost once the process is gone
    [void] $process.Handle
    $script:started += $process
    $process
}

# Starts a program with what it says going to the log.
function Start-Logged([string] $program, [string[]] $arguments, [string] $log) {
    Keep-Process (Start-Process $program -ArgumentList $arguments -PassThru -RedirectStandardError $log -RedirectStandardOutput "$log.out")
}

# Starts a program in the classic console, whose selected text holds whoever writes to it, as Windows Terminal's does not.
function Start-InConsole([string] $program, [string[]] $arguments) {
    $holder = Keep-Process (Start-Process conhost.exe -ArgumentList (@($program) + $arguments) -PassThru)
    $name = Split-Path $program -Leaf
    $of = "ParentProcessId = $($holder.Id) AND Name = '$name'"
    Wait-Until { Get-CimInstance Win32_Process -Filter $of } "conhost started no $name"
    Keep-Process (Get-Process -Id (Get-CimInstance Win32_Process -Filter $of).ProcessId)
}

# Runs a script of ours in a pwsh of its own, which may give up its console for another's, and gives what it said.
function Invoke-Apart([string] $script, [string[]] $arguments) {
    $said = Join-Path $run "said.txt"
    $path = Join-Path $PSScriptRoot $script
    $process = Start-Process pwsh -ArgumentList (@("-NoProfile", "-File", "`"$path`"") + $arguments) -PassThru -NoNewWindow -RedirectStandardOutput $said -RedirectStandardError "$said.err"
    [void] $process.Handle
    if (-not $process.WaitForExit($deadlineS * 1000)) { $process.Kill(); throw "$script did not end" }
    $told = @(Get-Content $said, "$said.err")
    if ($process.ExitCode -ne 0) { throw "$script failed with $($process.ExitCode):`n$($told -join "`n")" }
    $told
}

function Read-Console([int] $id, [string] $what) {
    Invoke-Apart "ask-console.ps1" @("-Id", "$id", "-What", $what, "-Desk", "`"$desk`"")
}

function Get-Screen([int] $id) { (Read-Console $id "Screen") -join "`n" }

function Test-Selected([int] $id) { (Read-Console $id "Selected") -contains "True" }

# Selects text in the server's console, as a user does by dragging the mouse over it, and then has the host take the
# client for gone and back again, both of which it has to say. $told is how often it has said so before. The text is left
# selected.
function Invoke-HeldReturn($serving, [IntPtr] $window, $playing, [string] $log, [int] $told) {
    [Desk]::Front($window)
    $at = [Desk]::Inside($window)
    [Desk]::Drag($at.Left + 12, $at.Top + 12, $at.Left + 312, $at.Top + 42)
    Wait-Until { Test-Selected $serving.Id } "no text of the console is selected"

    $back = [regex]::Matches((Get-Log $log), "the battle goes on").Count
    [Desk]::Suspend($playing.Handle)
    Start-Sleep -Seconds $silentS
    [Desk]::Resume($playing.Handle)
    # the client says this once the host has answered it, from the thread that has the host's lines to say
    Wait-Until { [regex]::Matches((Get-Log $log), "the battle goes on").Count -gt $back } "the host did not take the client back while text of its console was selected"

    $screen = Get-Screen $serving.Id
    if ($screen -notmatch "seat 0 taken by") { throw "the console does not show what was said before its text was selected:`n$screen" }
    if ([regex]::Matches($screen, $silentLine).Count -ne $told) { throw "the console shows a line said while its text is selected, or has lost one:`n$screen" }
    if (-not (Test-Selected $serving.Id)) { throw "the text did not stay selected" }
}

# A battle with one client, on a server in the classic console. Twice its text is selected while the host has something
# to say: once it is then let go, and the lines are to come, and once the server is asked, $way, to end.
function Test-Held([string] $way) {
    $case = [Diagnostics.Stopwatch]::StartNew()
    $save = Join-Path $run "$way.save"
    $log = Join-Path $run "$way-client.log"
    $port = Get-FreePort
    try {
        $serving = Start-InConsole $Server @("--content", $content, "--hosting", "strike_apart", "--port", $port, "--save", $save)
        $playing = Start-Logged $Client @("--content", $content, "--scenario", "render_gate_strike", "--join", "localhost:$port", "--key-file", (Join-Path $run "$way.key"), "--frames", "100000", "--width", "320", "--height", "180") $log
        Wait-Until { (Get-Log $log) -match "first snapshot" } "the client got no snapshot"
        $window = [IntPtr] [long] (Read-Console $serving.Id "Window" | Select-Object -Last 1)

        Invoke-HeldReturn $serving $window $playing $log 0
        [Desk]::Front($window)
        [Desk]::Key($escape)
        Wait-Until { (Get-Screen $serving.Id) -match "(?s)seat 0 taken by.*$silentLine.*$backLine" } "the host's lines did not come, in the order they were said, once the text was let go"
        # a host that stood still can answer its client once it goes on, so what it says of that is read too
        $released = Get-Screen $serving.Id
        if ($released -match "stood still") { throw "the host stood still while text of its console was selected:`n$released" }

        Invoke-HeldReturn $serving $window $playing $log 1
        $said = Invoke-Apart "ask-to-end.ps1" @("-Id", "$($serving.Id)", "-Way", $way)
        $when = [regex]::Match(($said -join "`n"), '\d{4}-\d\d-\d\dT[0-9:.]+Z')
        if (-not $when.Success) { throw "the server was not asked to end: $said" }
        $asked = [DateTime]::Parse($when.Value, $null, "RoundtripKind")
        if (-not $serving.WaitForExit($deadlineS * 1000)) { throw "the server went on, with text of its console selected" }
        $tookMs = [int] ($serving.ExitTime.ToUniversalTime() - $asked).TotalMilliseconds
        if ($serving.ExitCode -ne 0) { throw "the server ended with $($serving.ExitCode), $tookMs ms after it was asked" }
        if ($tookMs -ge $allowedMs) { throw "the server took $tookMs ms to end, of $allowedMs" }
        if ($tookMs -lt $heldMs) { throw "the server ended $tookMs ms after it was asked, so none of its lines was held as it ended" }
        if (-not (Test-Path $save)) { throw "the server left no save" }
        $savedMs = [int] ((Get-Item $save).LastWriteTimeUtc - $asked).TotalMilliseconds
        if ($savedMs -lt 0) { throw "the server made no save after it was asked to end" }

        $nextLog = Join-Path $run "$way-next.log"
        $next = Start-Logged $Server @("--content", $content, "--hosting", "strike_apart", "--port", "0", "--resume", $save, "--seconds", "1") $nextLog
        if (-not $next.WaitForExit($deadlineS * 1000)) { throw "the second server went on:`n$(Get-Log $nextLog)" }
        $resumed = [int] [regex]::Match((Get-Log $nextLog), 'resumed from .* at tick (\d+),').Groups[1].Value
        if ($next.ExitCode -ne 0 -or $resumed -eq 0) { throw "the second server did not go on from the save:`n$(Get-Log $nextLog)" }
        Write-Host "${way}: with its console's text selected the server went on and was asked to end; it saved $savedMs ms and ended $tookMs ms after, and was gone on from at tick $resumed (the case took $([int] $case.Elapsed.TotalSeconds) s)"
    } catch {
        Write-Host "----- ${way}: what the client said"
        Write-Host (Get-Log $log)
        throw
    } finally {
        foreach ($process in $script:started) {
            if (-not $process.HasExited) { $process.Kill() }
        }
        $script:started = @()
    }
}

Test-Held "Break"
Test-Held "Close"
