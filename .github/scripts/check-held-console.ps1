# Has a console hold whoever writes to it, as a player's does while text is selected in it, and fails unless a server's
# battle goes on meanwhile, as does the picture of a client that hosts for itself; their lines come once the text is let
# go; and, asked to end with text selected, each ends in the time Windows gives a console's program, the server with its
# battle saved. Only Windows has such a console.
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
# A program whose lines are held as it ends waits a second for them (core/lines) before it is gone. One gone sooner had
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

# Gives the process that $parent started to run $program, once it is there.
function Get-Child($parent, [string] $program) {
    $name = Split-Path $program -Leaf
    $of = "ParentProcessId = $($parent.Id) AND Name = '$name'"
    Wait-Until { Get-CimInstance Win32_Process -Filter $of } "$($parent.Name) started no $name"
    Keep-Process (Get-Process -Id (Get-CimInstance Win32_Process -Filter $of).ProcessId)
}

# Starts a program in the classic console, whose selected text holds whoever writes to it, as Windows Terminal's does not.
function Start-InConsole([string] $program, [string[]] $arguments) {
    Get-Child (Keep-Process (Start-Process conhost.exe -ArgumentList (@($program) + $arguments) -PassThru)) $program
}

# The same for the client, started there by a shell, as at a player's prompt: one that is alone on its console lets go of
# it (core/console).
function Start-ClientInConsole([string[]] $arguments) {
    Get-Child (Start-InConsole "cmd.exe" (@("/d", "/c", $Client) + $arguments)) $Client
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

# The window of a program's console, with QuickEdit on in it from then on.
function Get-ConsoleWindow([int] $id) { [IntPtr] [long] (Read-Console $id "Window" | Select-Object -Last 1) }

# Selects text in a program's console, as a user does by dragging the mouse over it, and leaves it selected.
function Select-Text([int] $id, [IntPtr] $window) {
    [Desk]::Front($window)
    $at = [Desk]::Inside($window)
    [Desk]::Drag($at.Left + 12, $at.Top + 12, $at.Left + 312, $at.Top + 42)
    Wait-Until { Test-Selected $id } "no text of the console is selected"
}

# Lets the selected text go, as a user does.
function Clear-Selection([IntPtr] $window) {
    [Desk]::Front($window)
    [Desk]::Key($escape)
}

# Waits for a program asked at $asked to end, with text of its console selected, and gives how long it took.
function Wait-Ended($process, [DateTime] $asked, [string] $who) {
    if (-not $process.WaitForExit($deadlineS * 1000)) { throw "the $who went on, with text of its console selected" }
    $tookMs = [int] ($process.ExitTime.ToUniversalTime() - $asked).TotalMilliseconds
    if ($process.ExitCode -ne 0) { throw "the $who ended with $($process.ExitCode), $tookMs ms after it was asked" }
    if ($tookMs -ge $allowedMs) { throw "the $who took $tookMs ms to end, of $allowedMs" }
    if ($tookMs -lt $heldMs) { throw "the $who ended $tookMs ms after it was asked, so none of its lines was held as it ended" }
    $tookMs
}

function Stop-Started {
    foreach ($process in $script:started) {
        if (-not $process.HasExited) { $process.Kill() }
    }
    $script:started = @()
}

# Selects text in the server's console and then has the host take the client for gone and back again, both of which it
# has to say. $told is how often it has said so before. The text is left selected.
function Invoke-HeldReturn($serving, [IntPtr] $window, $playing, [string] $log, [int] $told) {
    Select-Text $serving.Id $window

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
        $window = Get-ConsoleWindow $serving.Id

        Invoke-HeldReturn $serving $window $playing $log 0
        Clear-Selection $window
        Wait-Until { (Get-Screen $serving.Id) -match "(?s)seat 0 taken by.*$silentLine.*$backLine" } "the host's lines did not come, in the order they were said, once the text was let go"
        # a host that stood still can answer its client once it goes on, so what it says of that is read too
        $released = Get-Screen $serving.Id
        if ($released -match "stood still") { throw "the host stood still while text of its console was selected:`n$released" }

        Invoke-HeldReturn $serving $window $playing $log 1
        $said = Invoke-Apart "ask-to-end.ps1" @("-Id", "$($serving.Id)", "-Way", $way)
        $when = [regex]::Match(($said -join "`n"), '\d{4}-\d\d-\d\dT[0-9:.]+Z')
        if (-not $when.Success) { throw "the server was not asked to end: $said" }
        $asked = [DateTime]::Parse($when.Value, $null, "RoundtripKind")
        $tookMs = Wait-Ended $serving $asked "server"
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
        Stop-Started
    }
}

# The moments of the battle there are pictures of in $folder, in order.
function Get-Pictured([string] $folder) {
    Get-ChildItem $folder -Filter "shot-*.png" | ForEach-Object { [int] ($_.BaseName -replace '^shot-|\.0s$') } | Sort-Object
}

# The moments of the pictures the console says were saved, from the top down.
function Get-Told([int] $id) {
    [regex]::Matches((Get-Screen $id), 'shot-(\d+)\.0s\.png') | ForEach-Object { [int] $_.Groups[1].Value }
}

# Selects text in the client's console and has it save three pictures more, each of which it has to say. The text is left
# selected. Gives the moment of the newest picture.
function Invoke-HeldDrawing($playing, [IntPtr] $window, [string] $shots) {
    Select-Text $playing.Id $window
    $screen = Get-Screen $playing.Id
    $had = @(Get-Pictured $shots).Count
    Wait-Until { @(Get-Pictured $shots).Count -ge $had + 3 } "the client drew no more while text of its console was selected"
    if ((Get-Screen $playing.Id) -ne $screen) { throw "the console shows a line said while its text is selected, or has lost one:`n$screen" }
    if (-not (Test-Selected $playing.Id)) { throw "the text did not stay selected" }
    @(Get-Pictured $shots)[-1]
}

# A client that hosts for itself, in the classic console, which says a line from the thread that draws for each picture
# it saves of its battle, one a second. Twice its text is selected: once it is then let go, and the lines are to come,
# and once its window is closed.
function Test-HeldClient {
    $case = [Diagnostics.Stopwatch]::StartNew()
    $shots = Join-Path $run "shots"
    [void] (New-Item $shots -ItemType Directory)
    $playing = $null
    try {
        # frames are paced as a display would, so that the run outlasts the case on a quick card too
        $playing = Start-ClientInConsole @("--content", $content, "--scenario", "spar_bare", "--shots", $shots, "--shot-every", "1", "--least-frame-ms", "20", "--width", "320", "--height", "180")
        # one that only watched would draw pictures and tell of them too
        Wait-Until { (Get-Screen $playing.Id) -match "first snapshot" } "the client got no snapshot of a host of its own"
        Wait-Until { @(Get-Pictured $shots).Count -ge 2 } "the client drew no picture"
        Wait-Until { @(Get-Told $playing.Id).Count -ge 1 } "the client said of no picture it saved"
        $window = Get-ConsoleWindow $playing.Id
        $drawing = [IntPtr] [Desk]::Drawing($playing.Id)
        if ($drawing -eq [IntPtr]::Zero) { throw "the client has no window to draw in" }

        $newest = Invoke-HeldDrawing $playing $window $shots
        Clear-Selection $window
        Wait-Until { @(Get-Told $playing.Id) -contains $newest } "the client's lines did not come once the text was let go"
        $told = @(Get-Told $playing.Id)
        for ($n = 1; $n -lt $told.Count; $n++) {
            if ($told[$n] -ne $told[$n - 1] + 1) { throw "the client's lines came out of order, or with one lost:`n$(Get-Screen $playing.Id)" }
        }

        $newest = Invoke-HeldDrawing $playing $window $shots
        $asked = [DateTime]::UtcNow
        [Desk]::Close($drawing)
        $tookMs = Wait-Ended $playing $asked "client"
        Write-Host "Client: with its console's text selected it drew on, to $newest s of its battle, and ended $tookMs ms after its window was closed (the case took $([int] $case.Elapsed.TotalSeconds) s)"
    } catch {
        if ($playing -and -not $playing.HasExited) {
            Write-Host "----- what the client's console shows"
            Write-Host (Get-Screen $playing.Id)
        }
        throw
    } finally {
        Stop-Started
    }
}

Test-Held "Break"
Test-Held "Close"
Test-HeldClient
