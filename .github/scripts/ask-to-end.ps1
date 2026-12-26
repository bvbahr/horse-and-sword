# Asks a program that has a console window of its own to end, in one of the ways Windows or its user does, and prints when
# it did (UTC, round-trip format). It gives up its own console to reach the other's, so it is run as a process of its own.
#
# Break is Ctrl+Break, Close the close button of the window its console is in, Windows Terminal's or the classic one, and
# Taskkill the command of that name without its force.
# Session is what a window of the program is told as the user logs off: the messages are Windows' own, but no session ends.
param(
    [Parameter(Mandatory)] [int] $Id,
    [Parameter(Mandatory)] [ValidateSet("Break", "Close", "Session", "Taskkill")] [string] $Way
)
$ErrorActionPreference = "Stop"

Add-Type -Namespace Ask -Name Win -MemberDefinition @'
[DllImport("kernel32.dll", SetLastError = true)] public static extern bool FreeConsole();
[DllImport("kernel32.dll", SetLastError = true)] public static extern bool AttachConsole(uint id);
[DllImport("kernel32.dll", SetLastError = true)] public static extern bool GenerateConsoleCtrlEvent(uint what, uint group);
public delegate bool Heard(uint what);
[DllImport("kernel32.dll", SetLastError = true)] static extern bool SetConsoleCtrlHandler(Heard heard, bool add);
static readonly Heard ignore = what => true;
public static bool IgnoreCtrlEvents() { return SetConsoleCtrlHandler(ignore, true); }
[DllImport("kernel32.dll")] public static extern IntPtr GetConsoleWindow();
[DllImport("user32.dll")] public static extern IntPtr GetAncestor(IntPtr window, uint which);
[DllImport("user32.dll", SetLastError = true)] public static extern bool PostMessage(IntPtr window, uint message, IntPtr w, IntPtr l);
[DllImport("user32.dll", SetLastError = true, CharSet = CharSet.Unicode)] public static extern IntPtr FindWindow(string kind, string title);
[DllImport("user32.dll", SetLastError = true)] public static extern uint GetWindowThreadProcessId(IntPtr window, out uint id);
[DllImport("user32.dll", SetLastError = true)] public static extern IntPtr SendMessageTimeout(IntPtr window, uint message, IntPtr w, IntPtr l, uint how, uint ms, out IntPtr answer);
'@

function Stop-OnFailure([bool] $worked, [string] $what) {
    if (-not $worked) { throw "$what failed with Windows error $([Runtime.InteropServices.Marshal]::GetLastWin32Error())" }
}
function Get-Now { [DateTime]::UtcNow.ToString("o") }

$ctrlBreak = 1
$rootOwner = 3
$wmClose = 0x10
$wmQueryEndSession = 0x11
$wmEndSession = 0x16
$logOff = [IntPtr]::new(0x80000000L)

if ($Way -eq "Taskkill") {
    Get-Now
    taskkill /PID $Id
    if ($LASTEXITCODE -ne 0) { throw "taskkill failed with $LASTEXITCODE" }
    exit 0
}

if ($Way -eq "Session") {
    $window = [Ask.Win]::FindWindow("session watch", [NullString]::Value)
    Stop-OnFailure ($window -ne [IntPtr]::Zero) "finding the program's window"
    $owner = [uint32] 0
    [void] [Ask.Win]::GetWindowThreadProcessId($window, [ref] $owner)
    if ($owner -ne $Id) { throw "the window found is process $owner's" }
    $answer = [IntPtr]::Zero
    [void] [Ask.Win]::SendMessageTimeout($window, $wmQueryEndSession, [IntPtr]::Zero, $logOff, 0, 5000, [ref] $answer)
    if ($answer -ne [IntPtr] 1) { throw "the program does not let the session end" }
    Get-Now
    [void] [Ask.Win]::SendMessageTimeout($window, $wmEndSession, [IntPtr] 1, $logOff, 0, 5000, [ref] $answer)
    exit 0
}

[void] [Ask.Win]::FreeConsole()
Stop-OnFailure ([Ask.Win]::AttachConsole($Id)) "reaching the program's console"
if ($Way -eq "Break") {
    # everyone on that console is told, this script too
    Stop-OnFailure ([Ask.Win]::IgnoreCtrlEvents()) "going on after Ctrl+Break"
    Get-Now
    Stop-OnFailure ([Ask.Win]::GenerateConsoleCtrlEvent($ctrlBreak, 0)) "Ctrl+Break"
    exit 0
}
$window = [Ask.Win]::GetConsoleWindow()
[void] [Ask.Win]::FreeConsole()
if ($window -eq [IntPtr]::Zero) { throw "the program's console has no window" }
# what the user sees and closes is the terminal's window, which owns the console's own hidden one, unless they are the same
$window = [Ask.Win]::GetAncestor($window, $rootOwner)
Get-Now
Stop-OnFailure ([Ask.Win]::PostMessage($window, $wmClose, [IntPtr]::Zero, [IntPtr]::Zero)) "closing the console's window"
