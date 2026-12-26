# Temporary: which way this runner lets a console be closed as a user closes it, and what it says of an unknown name.
param([string] $Server, [string] $Client)
$ErrorActionPreference = "Stop"
$run = Join-Path ([IO.Path]::GetTempPath()) "find-out"
[void] (New-Item $run -ItemType Directory -Force)

Add-Type -TypeDefinition @'
using System;
using System.ComponentModel;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;
using Microsoft.Win32.SafeHandles;
public static class Look {
    [DllImport("kernel32.dll", SetLastError = true)] public static extern bool FreeConsole();
    [DllImport("kernel32.dll", SetLastError = true)] public static extern bool AttachConsole(uint id);
    [DllImport("kernel32.dll")] public static extern IntPtr GetConsoleWindow();
    [DllImport("user32.dll", SetLastError = true)] public static extern bool PostMessage(IntPtr window, uint message, IntPtr w, IntPtr l);
    [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr window);
    [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern int GetClassNameW(IntPtr window, StringBuilder name, int most);
    [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr window, out uint id);
    [DllImport("user32.dll")] public static extern IntPtr GetAncestor(IntPtr window, uint what);
    delegate bool Each(IntPtr window, IntPtr argument);
    [DllImport("user32.dll")] static extern bool EnumWindows(Each each, IntPtr argument);
    public static string Kind(IntPtr window) { var name = new StringBuilder(256); GetClassNameW(window, name, 256); return name.ToString(); }
    public static string Windows() {
        var all = new StringBuilder();
        EnumWindows((window, _) => {
            uint id; GetWindowThreadProcessId(window, out id);
            string kind = Kind(window);
            if (kind.Contains("Console") || kind.Contains("CASCADIA")) all.AppendLine("  window " + window + " " + kind + " process " + id + " visible " + IsWindowVisible(window));
            return true;
        }, IntPtr.Zero);
        return all.ToString();
    }
}
public static class Pty {
    [StructLayout(LayoutKind.Sequential)] struct COORD { public short X, Y; }
    [StructLayout(LayoutKind.Sequential, CharSet = CharSet.Unicode)] struct STARTUPINFO {
        public int cb; public string reserved, desktop, title; public int x, y, xSize, ySize, xChars, yChars, fill, flags; public short show, cbReserved2; public IntPtr reserved2, hin, hout, herr;
    }
    [StructLayout(LayoutKind.Sequential)] struct STARTUPINFOEX { public STARTUPINFO info; public IntPtr list; }
    [StructLayout(LayoutKind.Sequential)] struct PROCESS_INFORMATION { public IntPtr process, thread; public int id, tid; }
    [DllImport("kernel32.dll", SetLastError = true)] static extern bool CreatePipe(out SafeFileHandle read, out SafeFileHandle write, IntPtr security, int size);
    [DllImport("kernel32.dll")] static extern int CreatePseudoConsole(COORD size, SafeFileHandle input, SafeFileHandle output, uint flags, out IntPtr console);
    [DllImport("kernel32.dll")] static extern void ClosePseudoConsole(IntPtr console);
    [DllImport("kernel32.dll", SetLastError = true)] static extern bool InitializeProcThreadAttributeList(IntPtr list, int count, int flags, ref IntPtr size);
    [DllImport("kernel32.dll", SetLastError = true)] static extern bool UpdateProcThreadAttribute(IntPtr list, uint flags, IntPtr what, IntPtr value, IntPtr size, IntPtr before, IntPtr returned);
    [DllImport("kernel32.dll", SetLastError = true, CharSet = CharSet.Unicode)] static extern bool CreateProcessW(string program, StringBuilder command, IntPtr security, IntPtr threadSecurity, bool inherits, uint flags, IntPtr environment, string folder, ref STARTUPINFOEX start, out PROCESS_INFORMATION made);
    static IntPtr console;
    static SafeFileHandle keepsInput;
    static FileStream errors;
    public static int Start(string command, string log) {
        SafeFileHandle inRead, inWrite, outRead, outWrite;
        if (!CreatePipe(out inRead, out inWrite, IntPtr.Zero, 0) || !CreatePipe(out outRead, out outWrite, IntPtr.Zero, 0)) throw new Win32Exception();
        int made = CreatePseudoConsole(new COORD { X = 200, Y = 50 }, inRead, outWrite, 0, out console);
        if (made != 0) throw new Exception("CreatePseudoConsole: " + made);
        inRead.Dispose(); outWrite.Dispose(); keepsInput = inWrite;
        var drain = new Thread(() => { using (var from = new FileStream(outRead, FileAccess.Read)) { var room = new byte[4096]; try { while (from.Read(room, 0, room.Length) > 0) { } } catch (IOException) { } } });
        drain.IsBackground = true; drain.Start();
        var size = IntPtr.Zero;
        InitializeProcThreadAttributeList(IntPtr.Zero, 1, 0, ref size);
        var start = new STARTUPINFOEX();
        start.list = Marshal.AllocHGlobal(size);
        if (!InitializeProcThreadAttributeList(start.list, 1, 0, ref size)) throw new Win32Exception();
        if (!UpdateProcThreadAttribute(start.list, 0, (IntPtr) 0x20016, console, (IntPtr) IntPtr.Size, IntPtr.Zero, IntPtr.Zero)) throw new Win32Exception();
        errors = new FileStream(log, FileMode.Create, FileAccess.Write, FileShare.ReadWrite | FileShare.Inheritable);
        start.info.cb = Marshal.SizeOf<STARTUPINFOEX>();
        start.info.flags = 0x100;
        start.info.herr = errors.SafeFileHandle.DangerousGetHandle();
        PROCESS_INFORMATION process;
        if (!CreateProcessW(null, new StringBuilder(command), IntPtr.Zero, IntPtr.Zero, true, 0x80000, IntPtr.Zero, null, ref start, out process)) throw new Win32Exception();
        return process.id;
    }
    public static void Close() { ClosePseudoConsole(console); }
}
'@

function Wait-Up([string] $log) {
    for ($i = 0; $i -lt 200; $i++) {
        if ((Test-Path $log) -and ([string] (Get-Content $log -Raw)) -match 'server up') { return }
        Start-Sleep -Milliseconds 100
    }
    throw "no server up in $log"
}

function Show-End($process, [string] $log, [Diagnostics.Stopwatch] $since, [string] $what) {
    $ended = $process.WaitForExit(10000)
    Write-Host "${what}: ended $ended after $($since.ElapsedMilliseconds) ms, code $(if ($ended) { $process.ExitCode })"
    Get-Content $log | Select-Object -Last 2 | Write-Host
    if (-not $ended) { $process.Kill() }
}

function Test-Window([string] $name) {
    $log = Join-Path $run "$name.log"
    $process = Start-Process $Server -ArgumentList @("--port", "0", "--save", (Join-Path $run "$name.save")) -RedirectStandardError $log -PassThru
    [void] $process.Handle
    Wait-Up $log
    Start-Sleep 1
    Get-CimInstance Win32_Process -Filter "Name='conhost.exe' OR Name='OpenConsole.exe' OR Name='WindowsTerminal.exe' OR Name='server.exe'" | ForEach-Object { Write-Host "  $($_.Name) $($_.ProcessId) of $($_.ParentProcessId): $($_.CommandLine)" }
    Write-Host ([Look]::Windows())
    [void] [Look]::FreeConsole()
    $attached = [Look]::AttachConsole($process.Id)
    $window = [Look]::GetConsoleWindow()
    [void] [Look]::FreeConsole()
    $owner = [uint32] 0
    [void] [Look]::GetWindowThreadProcessId($window, [ref] $owner)
    Write-Host "${name}: attached $attached, window $window of kind $([Look]::Kind($window)), process $owner, visible $([Look]::IsWindowVisible($window)), root $([Look]::Kind([Look]::GetAncestor($window, 3)))"
    $since = [Diagnostics.Stopwatch]::StartNew()
    Write-Host "  posted $([Look]::PostMessage($window, 0x10, [IntPtr]::Zero, [IntPtr]::Zero))"
    Show-End $process $log $since "$name, WM_CLOSE"
}

Write-Host "session $([Diagnostics.Process]::GetCurrentProcess().SessionId), interactive $([Environment]::UserInteractive)"
Test-Window "as-it-is"

$startup = 'HKCU:\Console\%%Startup'
if (-not (Test-Path -LiteralPath $startup)) { [void] (New-Item 'HKCU:\Console\%%Startup' -Force) }
Write-Host "delegation before: $(Get-ItemProperty -LiteralPath $startup | Out-String)"
$classic = "{B23D10C0-E52E-411E-9D5B-C09FDF709C7D}"
Set-ItemProperty -LiteralPath $startup -Name DelegationConsole -Value $classic
Set-ItemProperty -LiteralPath $startup -Name DelegationTerminal -Value $classic
Test-Window "classic"

$log = Join-Path $run "pty.log"
$id = [Pty]::Start("`"$Server`" --port 0 --save `"$(Join-Path $run 'pty.save')`"", $log)
$process = [Diagnostics.Process]::GetProcessById($id)
[void] $process.Handle
Wait-Up $log
Start-Sleep 1
$since = [Diagnostics.Stopwatch]::StartNew()
[Pty]::Close()
Write-Host "closing the pseudo console returned after $($since.ElapsedMilliseconds) ms"
Show-End $process $log $since "pseudo console"

foreach ($name in "nosuch.invalid", "nosuch", "localhost") {
    $log = Join-Path $run "name.log"
    $since = [Diagnostics.Stopwatch]::StartNew()
    $process = Start-Process $Client -ArgumentList @("--scenario", "render_gate", "--join", "${name}:9", "--key-file", (Join-Path $run "k.key"), "--frames", "5", "--width", "320", "--height", "180") -RedirectStandardError $log -PassThru -Wait
    Write-Host "${name}: ended with $($process.ExitCode) after $($since.ElapsedMilliseconds) ms"
    Get-Content $log | Select-String "client: no|client: the|error" | Write-Host
}
