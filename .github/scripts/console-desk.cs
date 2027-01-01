// What check-held-console.ps1 and check-double-click.ps1 ask of Windows itself: the mouse, the keyboard and windows,
// and, for a process that has given up its own console to reach another's, that console (ask-console.ps1).
using System;
using System.Collections.Generic;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;

public static class Desk
{
    [StructLayout(LayoutKind.Sequential)] public struct Rect { public int Left, Top, Right, Bottom; }
    [StructLayout(LayoutKind.Sequential)] public struct Point { public int X, Y; }
    [StructLayout(LayoutKind.Sequential)] public struct Coord { public short X, Y; }
    [StructLayout(LayoutKind.Sequential)] public struct SmallRect { public short Left, Top, Right, Bottom; }
    [StructLayout(LayoutKind.Sequential)] public struct SelectionInfo { public uint Flags; public Coord Anchor; public SmallRect At; }
    [StructLayout(LayoutKind.Sequential)] public struct BufferInfo { public Coord Size, Cursor; public ushort Attributes; public SmallRect Window; public Coord Largest; }
    // STARTUPINFOW and PROCESS_INFORMATION
    [StructLayout(LayoutKind.Sequential)] public struct Startup
    {
        public int Size;
        public IntPtr Reserved, Desktop, Title;
        public int X, Y, Wide, High, CharsWide, CharsHigh, Fill, Flags;
        public short Show, MoreSize;
        public IntPtr More, Input, Output, Error;
    }
    [StructLayout(LayoutKind.Sequential)] public struct Started { public IntPtr Process, Thread; public int Id, ThreadId; }
    // INPUT, whose mouse and keyboard halves lie over each other
    [StructLayout(LayoutKind.Explicit, Size = 40)] struct Input
    {
        [FieldOffset(0)] public uint Type;
        [FieldOffset(8)] public int Dx;
        [FieldOffset(12)] public int Dy;
        [FieldOffset(20)] public uint Flags;
        [FieldOffset(10)] public ushort Scan;
        [FieldOffset(12)] public uint KeyFlags;
    }

    [DllImport("kernel32.dll", SetLastError = true)] static extern bool FreeConsole();
    [DllImport("kernel32.dll", SetLastError = true)] static extern bool AttachConsole(uint id);
    [DllImport("kernel32.dll")] static extern IntPtr GetConsoleWindow();
    [DllImport("kernel32.dll", SetLastError = true)] static extern bool GetConsoleSelectionInfo(out SelectionInfo info);
    [DllImport("kernel32.dll", SetLastError = true, CharSet = CharSet.Unicode)] static extern IntPtr CreateFileW(string name, uint access, uint share, IntPtr security, uint disposition, uint flags, IntPtr template);
    [DllImport("kernel32.dll", SetLastError = true)] static extern bool CloseHandle(IntPtr handle);
    [DllImport("kernel32.dll", SetLastError = true)] static extern bool GetConsoleMode(IntPtr handle, out uint mode);
    [DllImport("kernel32.dll", SetLastError = true)] static extern bool SetConsoleMode(IntPtr handle, uint mode);
    [DllImport("kernel32.dll", SetLastError = true)] static extern bool GetConsoleScreenBufferInfo(IntPtr handle, out BufferInfo info);
    [DllImport("kernel32.dll", SetLastError = true, CharSet = CharSet.Unicode)] static extern bool ReadConsoleOutputCharacterW(IntPtr handle, [Out] char[] text, uint length, Coord at, out uint read);
    [DllImport("ntdll.dll")] static extern int NtSuspendProcess(IntPtr process);
    [DllImport("ntdll.dll")] static extern int NtResumeProcess(IntPtr process);
    [DllImport("user32.dll")] static extern IntPtr SetThreadDpiAwarenessContext(IntPtr context);
    [DllImport("user32.dll")] static extern IntPtr GetAncestor(IntPtr window, uint which);
    [DllImport("user32.dll")] static extern bool GetClientRect(IntPtr window, out Rect at);
    [DllImport("user32.dll")] static extern bool ClientToScreen(IntPtr window, ref Point at);
    [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr window);
    [DllImport("user32.dll")] static extern IntPtr GetForegroundWindow();
    [DllImport("user32.dll")] static extern bool ShowWindow(IntPtr window, int how);
    [DllImport("user32.dll")] static extern bool SetWindowPos(IntPtr window, IntPtr after, int x, int y, int w, int h, uint flags);
    [DllImport("user32.dll", SetLastError = true)] static extern uint SendInput(uint count, Input[] inputs, int size);
    [DllImport("user32.dll", SetLastError = true)] static extern IntPtr FindWindowExW(IntPtr parent, IntPtr after, IntPtr kind, IntPtr title);
    [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr window, out uint process);
    [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr window);
    [DllImport("user32.dll", SetLastError = true, CharSet = CharSet.Unicode)] static extern int GetClassNameW(IntPtr window, [Out] char[] name, int length);
    [DllImport("user32.dll", SetLastError = true)] static extern bool PostMessageW(IntPtr window, uint message, IntPtr wide, IntPtr narrow);
    [DllImport("user32.dll")] static extern int GetSystemMetrics(int what);
    [DllImport("kernel32.dll", SetLastError = true, CharSet = CharSet.Unicode)] static extern bool CreateProcessW(IntPtr application, StringBuilder line, IntPtr process, IntPtr thread, bool inherit, uint flags, IntPtr environment, string folder, ref Startup startup, out Started started);

    static void Must(bool worked, string what)
    {
        if (!worked) throw new Exception(what + " failed with Windows error " + Marshal.GetLastWin32Error());
    }

    // --- a program with one stream

    // Starts `line` in `folder` with a console of its own, its standard error, or else its output, in `file` and no
    // stream for the rest, and gives its id. Start-Process hands on its own streams in place of those it is not given,
    // and a script's own may well lead somewhere.
    public static int StartWithOne(string line, string folder, string file, bool error)
    {
        using (var into = new FileStream(file, FileMode.Create, FileAccess.Write, FileShare.ReadWrite | FileShare.Inheritable))
        {
            var startup = new Startup();
            startup.Size = Marshal.SizeOf(typeof(Startup));
            startup.Flags = 0x100; // STARTF_USESTDHANDLES
            IntPtr handle = into.SafeFileHandle.DangerousGetHandle();
            if (error) startup.Error = handle; else startup.Output = handle;
            Started started;
            // 0x10 is CREATE_NEW_CONSOLE
            Must(CreateProcessW(IntPtr.Zero, new StringBuilder(line), IntPtr.Zero, IntPtr.Zero, true, 0x10, IntPtr.Zero, folder, ref startup, out started), "starting " + line);
            CloseHandle(started.Thread);
            CloseHandle(started.Process);
            return started.Id;
        }
    }

    // --- another process's console

    public static void Attach(int process)
    {
        FreeConsole();
        Must(AttachConsole((uint)process), "reaching the console of " + process);
    }

    // Nothing the process does as it ends then waits on a console that has text selected.
    public static void Detach() { FreeConsole(); }

    static IntPtr Open(string name)
    {
        IntPtr handle = CreateFileW(name, 0xC0000000u, 3, IntPtr.Zero, 3, 0, IntPtr.Zero);
        Must(handle != new IntPtr(-1), "opening " + name);
        return handle;
    }

    // The window the user sees: a terminal's window owns the console's own hidden one.
    public static long Window() { return GetAncestor(GetConsoleWindow(), 3).ToInt64(); }

    // Without QuickEdit the mouse selects nothing.
    public static void QuickEdit()
    {
        IntPtr input = Open("CONIN$");
        uint mode;
        Must(GetConsoleMode(input, out mode), "reading the console's mode");
        Must(SetConsoleMode(input, mode | 0xC0), "switching QuickEdit on");
        CloseHandle(input);
    }

    // Of the classic console only: a terminal keeps its selection to itself.
    public static bool Selected()
    {
        SelectionInfo info;
        Must(GetConsoleSelectionInfo(out info), "asking for the selection");
        return info.Flags != 0;
    }

    // The lines that end where the next one is to be written, `most` of them and that one.
    public static string[] Screen(int most)
    {
        IntPtr output = Open("CONOUT$");
        BufferInfo info;
        Must(GetConsoleScreenBufferInfo(output, out info), "asking for the screen");
        var lines = new List<string>();
        for (int y = Math.Max(0, info.Cursor.Y - most); y <= info.Cursor.Y; y++)
        {
            var text = new char[info.Size.X];
            var at = new Coord(); at.Y = (short)y;
            uint read;
            Must(ReadConsoleOutputCharacterW(output, text, (uint)info.Size.X, at, out read), "reading the screen");
            lines.Add(new string(text, 0, (int)read).TrimEnd());
        }
        CloseHandle(output);
        return lines.ToArray();
    }

    // --- processes and windows

    public static void Suspend(IntPtr process) { Must(NtSuspendProcess(process) == 0, "suspending the process"); }
    public static void Resume(IntPtr process) { Must(NtResumeProcess(process) == 0, "resuming the process"); }

    static void Aware() { SetThreadDpiAwarenessContext(new IntPtr(-4)); }

    public static Rect Inside(IntPtr window)
    {
        Aware();
        Rect size; GetClientRect(window, out size);
        var at = new Point(); ClientToScreen(window, ref at);
        size.Left = at.X; size.Top = at.Y; size.Right += at.X; size.Bottom += at.Y;
        return size;
    }

    // Moves the window near the desktop's corner, above the others, and gives it the keyboard.
    public static void Front(IntPtr window)
    {
        Aware();
        ShowWindow(window, 9);
        SetWindowPos(window, new IntPtr(-1), 40, 40, 0, 0, 0x1);
        // a key pressed in the window that is already in front would end the selection held in it
        if (GetForegroundWindow() == window) return;
        // a program that has just pressed a key is let put a window in front
        Key(0x38);
        SetForegroundWindow(window);
        Thread.Sleep(300);
    }

    // The window a program draws in: one of its own that is seen and is not its console's, which Windows counts as the
    // program's too. 0 of a program with none.
    public static long Drawing(int process)
    {
        IntPtr window = IntPtr.Zero;
        var kind = new char[64];
        while ((window = FindWindowExW(IntPtr.Zero, window, IntPtr.Zero, IntPtr.Zero)) != IntPtr.Zero)
        {
            uint of;
            GetWindowThreadProcessId(window, out of);
            if (of != (uint)process || !IsWindowVisible(window)) continue;
            if (new string(kind, 0, GetClassNameW(window, kind, kind.Length)) != "ConsoleWindowClass") return window.ToInt64();
        }
        return 0;
    }

    // The windows that consoles are seen in: the classic console's own and Windows Terminal's.
    public static long[] Consoles()
    {
        var seen = new List<long>();
        IntPtr window = IntPtr.Zero;
        var kind = new char[64];
        while ((window = FindWindowExW(IntPtr.Zero, window, IntPtr.Zero, IntPtr.Zero)) != IntPtr.Zero)
        {
            if (!IsWindowVisible(window)) continue;
            string of = new string(kind, 0, GetClassNameW(window, kind, kind.Length));
            if (of == "ConsoleWindowClass" || of == "CASCADIA_HOSTING_WINDOW_CLASS") seen.Add(window.ToInt64());
        }
        return seen.ToArray();
    }

    // The process whose window has the keyboard, which Windows counts a classic console's as the program's; 0 of none.
    public static int Keyboard()
    {
        uint of = 0;
        IntPtr window = GetForegroundWindow();
        if (window != IntPtr.Zero) GetWindowThreadProcessId(window, out of);
        return (int)of;
    }

    // What a click on the window's close button sends it.
    public static void Close(IntPtr window) { Must(PostMessageW(window, 0x10, IntPtr.Zero, IntPtr.Zero), "closing the window"); }

    // --- the mouse and the keyboard

    static void Send(Input input) { Must(SendInput(1, new[] { input }, 40) == 1, "input"); }

    static void Move(int x, int y)
    {
        long left = GetSystemMetrics(76), top = GetSystemMetrics(77), wide = GetSystemMetrics(78), high = GetSystemMetrics(79);
        var input = new Input(); input.Flags = 0x1 | 0x8000 | 0x4000;
        input.Dx = (int)(((x - left) * 65536 + wide - 1) / wide);
        input.Dy = (int)(((y - top) * 65536 + high - 1) / high);
        Send(input);
        Thread.Sleep(60);
    }

    // Takes hold at one point, goes to the other in steps and lets go.
    public static void Drag(int x, int y, int toX, int toY)
    {
        Aware();
        Move(x, y); Thread.Sleep(200);
        var down = new Input(); down.Flags = 0x2; Send(down); Thread.Sleep(200);
        for (int n = 1; n <= 10; n++) Move(x + (toX - x) * n / 10, y + (toY - y) * n / 10);
        Thread.Sleep(200);
        var up = new Input(); up.Flags = 0x4; Send(up);
    }

    static void Half(ushort scan, bool up)
    {
        var input = new Input(); input.Type = 1; input.Scan = scan; input.KeyFlags = up ? 0x8u | 0x2u : 0x8u; Send(input);
        Thread.Sleep(40);
    }

    // A key by its scan code.
    public static void Key(ushort scan)
    {
        Half(scan, false);
        Half(scan, true);
    }
}
