# Starts the packed game and server as a player's double click does, and as a script does, and fails unless a double
# click on the game leaves no console window, a start that fails is told in a box that has the keyboard, and a server
# that fails keeps its window for a double click alone, until Enter or until the window is closed. Nor may a game that
# nobody reads lose what it says, a panic's words with it: it is to be in the player's state folder, the run before's
# beside it, while a game in a shell or with a stream of its own redirected makes no such file. Only Windows has such
# windows.
#
# By hand, on a Windows machine, from the repository's root, and with hands off it, as it presses keys. It does not start
# where a game's files are in the state folder already, which it would write over, and removes those of its own games:
#
#     pwsh -ExecutionPolicy Bypass -File .github/scripts/check-double-click.ps1 -Folder <unpacked zip> -Plain <client.exe>
#         -Probe <panic_probe.exe, with the manifest> -PlainProbe <panic_probe.exe>
param(
    # where a player has unpacked the zip to
    [Parameter(Mandatory)] [string] $Folder,
    # the client without the manifest that packing puts in: the packed one as an older Windows takes it, which passes the
    # manifest over and gives the game a console
    [Parameter(Mandatory)] [string] $Plain,
    # toolchain/panic_probe.pmr, built with the game's manifest and without it, as the game has no way to panic
    [Parameter(Mandatory)] [string] $Probe,
    [Parameter(Mandatory)] [string] $PlainProbe,
    # where a picture of the desktop after each double click goes
    [string] $Pictures = (Join-Path ([IO.Path]::GetTempPath()) "double-click-pictures")
)
$ErrorActionPreference = "Stop"

# What a server that waits may take to be gone once its window is closed: half of what Windows gives it before it ends it
# (CTRL_CLOSE_EVENT's time-out, 5 s), which a server that waited on would take.
$allowedMs = 2500
# The longest any one thing is waited for.
$deadlineS = 120
# How long a window is given to be gone, or to come, after what should bring that about.
$settleS = 3
$enter = 0x1C
$enterAsked = "Press Enter to close this window\.\s*$"

# where a game keeps what it says when nobody reads it, and where that of the run before goes (client/log_file.pmr)
$state = Join-Path $env:LOCALAPPDATA "horse-and-sword"
$log = Join-Path $state "log.txt"
$logBefore = Join-Path $state "log-before.txt"
$ordinaryEnd = "client: the game ended in the ordinary way"

# before anything is done, and outside what removes the files at the end
if ($env:XDG_STATE_HOME) { throw "XDG_STATE_HOME is set, and a game would keep its files there, where this check does not look. Unset it and run it again." }
$there = @($log, $logBefore | Where-Object { Test-Path $_ })
if ($there) { throw "a game's files are there already, which this check would write over: $($there -join ', '). Move them away and run it again." }

$run = Join-Path ([IO.Path]::GetTempPath()) "double-click"
if (Test-Path $run) { Remove-Item $run -Recurse }
# a folder with the programs and no content, which is why a start from it fails
$bare = Join-Path $run "no content"
[void] (New-Item $run, $bare, $Pictures -ItemType Directory -Force)
$desk = Join-Path $run "console-desk.dll"
Add-Type -Path (Join-Path $PSScriptRoot "console-desk.cs") -OutputAssembly $desk -OutputType Library
Add-Type -Path $desk
Add-Type -AssemblyName System.Drawing, System.Windows.Forms

$game = Join-Path $Folder "horse-and-sword.exe"
$older = Join-Path $Folder "horse-and-sword-without-manifest.exe"
Copy-Item $Plain $older
foreach ($ours in "horse-and-sword.exe", "horse-and-sword-server.exe", "SDL3.dll") { Copy-Item (Join-Path $Folder $ours) $bare }

$script:started = @()

function Get-Kept([string] $file) { if (Test-Path $file) { [string] (Get-Content $file -Raw) } else { "" } }

# what both files hold, by which a start that was to leave them alone is caught
function Get-Both { "$(Get-Kept $log)`n--- the run before`n$(Get-Kept $logBefore)" }

# Waits until $is gives something true, which it gives, and fails saying $else if it does not in time.
function Wait-Until([scriptblock] $is, [string] $else) {
    $waited = [Diagnostics.Stopwatch]::StartNew()
    while ($waited.Elapsed.TotalSeconds -lt $deadlineS) {
        $got = & $is
        if ($got) { return $got }
        Start-Sleep -Milliseconds 100
    }
    throw $else
}

function Keep-Process($process) {
    # without the handle taken now, the exit code is lost once the process is gone
    [void] $process.Handle
    $script:started += $process
    $process
}

# What a double click is: Enter on the program, selected in the window of Explorer that shows its folder.
function Start-FromExplorer([string] $program) {
    $shell = New-Object -ComObject Shell.Application
    $shell.MinimizeAll()
    $from = Split-Path $program
    Start-Process explorer.exe -ArgumentList "`"$from`""
    $view = Wait-Until { @($shell.Windows()) | Where-Object { try { $_.Document.Folder.Self.Path -eq $from } catch { $false } } | Select-Object -First 1 } "Explorer showed no window of $from"
    Start-Sleep -Seconds 1
    # selected, alone, in view and with the focus
    $view.Document.SelectItem($view.Document.Folder.ParseName((Split-Path $program -Leaf)), 29)
    [Desk]::Front([IntPtr] [long] $view.HWND)
    Start-Sleep -Seconds 1
    [Desk]::Key($enter)
    $name = [IO.Path]::GetFileNameWithoutExtension($program)
    # by its path too, or a game somebody plays on the same computer would be taken for it, and ended with the check
    $process = Wait-Until { Get-Process $name -ErrorAction SilentlyContinue | Where-Object Path -eq $program | Select-Object -First 1 } "Enter on $name in Explorer started nothing"
    $process = Keep-Process $process
    # it stays above the other windows otherwise, over the game's own
    $view.Quit()
    $process
}

function Save-Picture([string] $name) {
    $screen = [Windows.Forms.SystemInformation]::VirtualScreen
    $picture = [Drawing.Bitmap]::new($screen.Width, $screen.Height)
    $on = [Drawing.Graphics]::FromImage($picture)
    $on.CopyFromScreen($screen.X, $screen.Y, 0, 0, $picture.Size)
    $on.Dispose()
    $picture.Save((Join-Path $Pictures "$name.png"), [Drawing.Imaging.ImageFormat]::Png)
    $picture.Dispose()
}

# A double click on a program that is to show a window of its own, with the keyboard, and to leave no console's. Gives the
# process once it has.
function Start-Shown([string] $program, [string] $picture) {
    $before = [Desk]::Consoles()
    $process = Start-FromExplorer $program
    # a console it lets go of takes a moment to close, and may have had the keyboard as the program's own window
    Start-Sleep -Seconds $settleS
    [void] (Wait-Until { $process.HasExited -or [Desk]::Keyboard() -eq $process.Id } "no window of $program came to have the keyboard")
    Start-Sleep -Seconds $settleS
    Save-Picture $picture
    if ($process.HasExited) { throw "$program ended with $($process.ExitCode)" }
    if ([Desk]::Keyboard() -ne $process.Id) { throw "the window of $program did not keep the keyboard" }
    if (@([Desk]::Consoles() | Where-Object { $_ -notin $before }).Count) { throw "$program left a console window on the screen" }
    $process
}

function Wait-Exit($process, [int] $expected, [string] $who, [int] $withinMs = $deadlineS * 1000) {
    if (-not $process.WaitForExit($withinMs)) { throw "$who went on" }
    if ($process.ExitCode -ne $expected) { throw "$who ended with $($process.ExitCode), not $expected" }
}

# Runs a script of ours in a pwsh of its own, which may give up its console for another's, and gives what it said.
function Invoke-Apart([string] $script, [string[]] $arguments) {
    $said = Join-Path $run "said.txt"
    $path = Join-Path $PSScriptRoot $script
    $process = Start-Process (Get-Process -Id $PID).Path -ArgumentList (@("-NoProfile", "-File", "`"$path`"") + $arguments) -PassThru -NoNewWindow -RedirectStandardOutput $said -RedirectStandardError "$said.err"
    [void] $process.Handle
    if (-not $process.WaitForExit($deadlineS * 1000)) { $process.Kill(); throw "$script did not end" }
    $told = @(Get-Content $said, "$said.err")
    if ($process.ExitCode -ne 0) { throw "$script failed with $($process.ExitCode):`n$($told -join "`n")" }
    $told
}

function Read-Console([int] $id, [string] $what) {
    Invoke-Apart "ask-console.ps1" @("-Id", "$id", "-What", $what, "-Desk", "`"$desk`"")
}

# A double click on the server that has no content, which is to fail and to keep its window, asking for Enter last.
function Start-Held([string] $picture) {
    $server = Start-FromExplorer (Join-Path $bare "horse-and-sword-server.exe")
    Start-Sleep -Seconds $settleS
    Save-Picture $picture
    if ($server.HasExited) { throw "the server that failed after a double click did not keep its window" }
    $screen = (Read-Console $server.Id "Screen") -join "`n"
    if ($screen -notmatch $enterAsked) { throw "the server's window does not ask for Enter last:`n$screen" }
    $server
}

# Windows runs a scheduled task, and with it all that the task starts, below the normal priority that a double click
# gives. A game this script started from there would get next to no processor beside one that Explorer started.
$self = [Diagnostics.Process]::GetCurrentProcess()
Write-Host "this script ran at priority $($self.PriorityClass), and goes on at Normal"
$self.PriorityClass = "Normal"

# The programs Explorer starts have its environment, and this runner's graphics driver is chosen by a variable.
$driver = [Environment]::GetEnvironmentVariable("GALLIUM_DRIVER", "User")
if ($env:GALLIUM_DRIVER) { [Environment]::SetEnvironmentVariable("GALLIUM_DRIVER", $env:GALLIUM_DRIVER, "User") }
try {
    if (-not (Get-Process explorer -ErrorAction SilentlyContinue)) {
        Start-Process explorer.exe
        Start-Sleep -Seconds 10
    }

    # the packed game, and then the game as a Windows that passes its manifest over starts it
    $marker = "check: the first double click's"
    foreach ($program in $game, $older) {
        $name = [IO.Path]::GetFileNameWithoutExtension($program)
        $playing = Start-Shown $program "game-$name"
        [Desk]::Close([IntPtr] [Desk]::Drawing($playing.Id))
        Wait-Exit $playing 0 "$name, its window closed,"
        Write-Host "${name}: a double click left no console window, and its own had the keyboard"
        $kept = Get-Kept $log
        Write-Host "--- log.txt`n$kept"
        if ($kept -notmatch "horse-and-sword client: .*\(style: " -or ($kept.TrimEnd() -split "\r?\n")[-1] -ne $ordinaryEnd) {
            throw "log.txt does not hold what $name said, to its end"
        }
        if ($program -eq $game) {
            Add-Content $log $marker
        } elseif ((Get-Kept $logBefore) -notmatch $marker -or $kept -match $marker) {
            throw "the first double click's file is not beside the second's"
        }
    }

    # a second game while one runs finds its file held, and plays all the same
    $playing = Start-Shown $game "game-beside-another"
    # the last line a game on its start screen says, so that no line of its own comes after the files are taken
    [void] (Wait-Until { (Get-Kept $log) -match "client: drew a warm-up frame" } "the game on its start screen did not say that it drew a warm-up frame")
    $held = Get-Both
    $second = Keep-Process (Start-Process $older -ArgumentList "--frames", "30" -WorkingDirectory $Folder -PassThru)
    Wait-Exit $second 0 "a second game, while one ran,"
    if ((Get-Both) -cne $held) { throw "a second game changed the files of the one that runs:`n$(Get-Both)" }
    [Desk]::Close([IntPtr] [Desk]::Drawing($playing.Id))
    Wait-Exit $playing 0 "the first of two games, its window closed,"
    Write-Host "a second game while one ran: it played for $([int] ($second.ExitTime - $second.StartTime).TotalSeconds) s, and left the files alone"

    # A script that redirects nothing starts a game that nobody reads, so what it says is kept. In a folder that cannot
    # be written to, it plays all the same.
    $own = Join-Path $run "state"
    $sealed = Join-Path $run "sealed state"
    [void] (New-Item $own, "$sealed\horse-and-sword" -ItemType Directory -Force)
    # S-1-1-0 is everybody, whatever Windows' language; no file made or written to
    & "$env:SystemRoot\System32\icacls.exe" "$sealed\horse-and-sword" /deny "*S-1-1-0:(OI)(CI)(WD,AD)" | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "icacls could not seal a folder" }
    try {
        foreach ($where in $own, $sealed) {
            $env:XDG_STATE_HOME = $where
            $unread = Keep-Process (Start-Process $older -ArgumentList "--frames", "30" -WorkingDirectory $Folder -PassThru)
            Wait-Exit $unread 0 "a game nobody read, its state folder in $where,"
        }
    } finally {
        Remove-Item Env:XDG_STATE_HOME -ErrorAction SilentlyContinue
        & "$env:SystemRoot\System32\icacls.exe" "$sealed\horse-and-sword" /remove:d "*S-1-1-0" | Out-Null
    }
    if ((Get-Kept "$own\horse-and-sword\log.txt") -notmatch "first snapshot") { throw "a game nobody read kept nothing" }
    if (Get-ChildItem "$sealed\horse-and-sword") { throw "a folder that cannot be written to was written to" }
    Write-Host "a state folder that cannot be written to: the game played, and wrote nothing there"

    # in a shell, which has what the game says on its screen
    $held = Get-Both
    $terminal = Keep-Process (Start-Process "$env:SystemRoot\System32\cmd.exe" -ArgumentList "/d", "/k", "horse-and-sword.exe --frames 30" -WorkingDirectory $Folder -PassThru)
    Start-Sleep -Seconds $settleS
    [void] (Wait-Until { ((Read-Console $terminal.Id "Screen") -join "`n") -match "client decode per snapshot" } "what the game said did not reach the shell's window")
    $terminal.Kill()
    if ((Get-Both) -cne $held) { throw "a game started in a shell touched the files:`n$(Get-Both)" }
    Write-Host "a game started in a shell: the shell's window read what it said, and no file was touched"

    # A panic, as a Windows that honours the manifest starts the program and as one that passes it over does: its words,
    # and what it said before them.
    $ways = @()
    foreach ($program in $Probe, $PlainProbe) {
        $name = [IO.Path]::GetFileNameWithoutExtension($program)
        $last = Get-Kept $log
        $panicking = Start-FromExplorer $program
        Wait-Exit $panicking 101 "$name, which panics on purpose,"
        $kept = Get-Kept $log
        Write-Host "--- log.txt`n$kept"
        if ($kept -notmatch "said before the panic" -or $kept -notmatch "panic: panic probe: on purpose") {
            throw "log.txt does not hold the panic of $name and what came before it"
        }
        if ((Get-Kept $logBefore) -cne $last) { throw "the file of the run before $name is not beside its own" }
        $way = [regex]::Match($kept, "panic probe: given (a console: \w+, streams: \w+)").Groups[1].Value
        if (-not $way) { throw "log.txt does not say how $name was started" }
        $ways += $way
        Write-Host "${name}: its words and its panic's are in log.txt, and the run before's beside it"
    }
    if ($ways[0] -ceq $ways[1]) {
        throw "this Windows passes the game's manifest over: both panic probes were given $($ways[0]), so the way a double click takes where the manifest is honoured went unseen"
    }

    $failing = Start-Shown (Join-Path $bare "horse-and-sword.exe") "failed-start"
    # closes the box only if the box has the keyboard
    [Desk]::Key($enter)
    Wait-Exit $failing 1 "the game that could not start, Enter pressed,"
    Write-Host "a start that fails: a box with the keyboard, and no console window"

    # a console of its own, which is let go of, and the streams in files, which stay
    $said = Join-Path $run "redirected.err"
    $held = Get-Both
    $redirected = Keep-Process (Start-Process $older -ArgumentList "--frames", "30" -WorkingDirectory $Folder -PassThru -RedirectStandardError $said -RedirectStandardOutput "$said.out")
    Wait-Exit $redirected 0 "the game a script started"
    if ((Get-Content $said -Raw) -notmatch "first snapshot") { throw "what the game said did not reach the script's file:`n$(Get-Content $said -Raw)" }
    if ((Get-Both) -cne $held) { throw "a game with its streams redirected touched the files:`n$(Get-Both)" }
    Write-Host "the game a script started with its streams redirected: the script read what it said, and no file was touched"

    # each stream redirected by itself, and no other stream: a script still reads it
    foreach ($stream in "error", "output") {
        $into = Join-Path $run "one-$stream.txt"
        $held = Get-Both
        $id = [Desk]::StartWithOne("`"$older`" --frames 30", $Folder, $into, ($stream -eq "error"))
        $one = Keep-Process (Get-Process -Id $id)
        Wait-Exit $one 0 "a game with its standard $stream alone redirected"
        # a short run says nothing on its standard output
        if ($stream -eq "error" -and (Get-Content $into -Raw) -notmatch "first snapshot") { throw "what the game said on its standard error did not reach the script's file" }
        if ((Get-Both) -cne $held) { throw "a game with its standard $stream alone redirected touched the files:`n$(Get-Both)" }
        Write-Host "a game with its standard $stream alone redirected: no file was touched"
    }

    $server = Start-Held "server-failed"
    [Desk]::Front([IntPtr] [long] (Read-Console $server.Id "Window" | Select-Object -Last 1))
    [Desk]::Key($enter)
    Wait-Exit $server 1 "the server that failed, Enter pressed,"
    Write-Host "a server started by a double click that failed: its window stayed until Enter"

    $server = Start-Held "server-failed-then-closed"
    $said = Invoke-Apart "ask-to-end.ps1" @("-Id", "$($server.Id)", "-Way", "Close")
    $asked = [DateTime]::Parse([regex]::Match(($said -join "`n"), '\d{4}-\d\d-\d\dT[0-9:.]+Z').Value, $null, "RoundtripKind")
    if (-not $server.WaitForExit($deadlineS * 1000)) { throw "the server went on waiting when its window was closed" }
    $tookMs = [int] ($server.ExitTime.ToUniversalTime() - $asked).TotalMilliseconds
    if ($tookMs -ge $allowedMs) { throw "the server went on waiting for $tookMs ms when its window was closed" }
    Write-Host "the same server, its window closed: gone after $tookMs ms"

    # a console of its own and nothing redirected, and still no wait, as the desktop did not start it
    $scripted = Keep-Process (Start-Process (Join-Path $bare "horse-and-sword-server.exe") -WorkingDirectory $bare -PassThru)
    Wait-Exit $scripted 1 "the server a script started, which failed,"
    Write-Host "a server a script started that failed: it waited for nobody"
} finally {
    foreach ($process in $script:started) {
        # gone before the files it may hold are removed
        if (-not $process.HasExited) { $process.Kill(); [void] $process.WaitForExit($settleS * 1000) }
    }
    if ($env:GALLIUM_DRIVER) { [Environment]::SetEnvironmentVariable("GALLIUM_DRIVER", $driver, "User") }
    Remove-Item $older -ErrorAction SilentlyContinue
    # none was there at the start, so they are of this check's own games
    Write-Host "--- the files at the end`n$(Get-Both)"
    Remove-Item $log, $logBefore -ErrorAction SilentlyContinue
}
