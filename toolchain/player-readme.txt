horse-and-sword
===============

Play
----
@@linux
Double-click horse-and-sword and press Play: a battle opens with you in it. F1 shows the controls, Escape the options.
To leave, close the window.

If your file manager does not start it, open a terminal in this folder and run

    ./horse-and-sword

To open a terminal in this folder, right-click an empty spot in it in your file manager and choose "Open in Terminal"
or "Open Terminal Here" (in Dolphin, press F4).
@@windows
First unpack the whole zip: right-click it and choose "Extract All...". Started from inside the zip, the game does not
find its content.

Then double-click horse-and-sword (horse-and-sword.exe) in the unpacked folder and press Play: a battle opens with you
in it. F1 shows the controls, Escape the options. To leave, close the window.

Windows does not know who made this program, and may say "Windows protected your PC". Press "More info", then "Run
anyway".

Some Windows 11 computers have Smart App Control on. It blocks the game, offers no "Run anyway" and makes no exception
for one program. Such a computer can neither play nor host unless Smart App Control is turned off (Windows Security,
App & browser control). That takes its protection away from every program you run, not only this one, and on some
computers it cannot be turned on again without installing Windows anew. If you do not want that, play on another
computer.

If the game closes by itself, send whoever helps you the file log.txt and, if it is there, log-before.txt. They hold
what the game said the last times it ran. To find them, click in the address bar at the top of any folder window, type
%LOCALAPPDATA%\horse-and-sword and press Enter; Windows may show the names without the .txt. The files can hold your
Windows user name and the network addresses of those you played with, so send them to nobody else.
@@both

Join a friend's battle
----------------------
Your friend sends you a line. Copy the line itself, start the game and press Join. If the line ends in a code, a short
message with only that one line in it will do too. You both need the same release.

Press Join as early as you like: the game goes on trying until your friend begins. If your friend ends the battle, you
are in their next one when it begins. To leave, press Escape, then "Leave the battle" if the options open.

Host a battle
-------------
Start the game and press Host. Send each friend the line for where they are, then press Begin. Whoever has a line can
join until you close the game, so send it to your friends and to nobody else.

For friends on your own network, copy the line under "Friends at home". A computer on two networks, or with a VPN, may
have the wrong address in that line: copy the right one from your network settings and press Paste beside "Your
address".

For friends elsewhere, have your router forward UDP port 7777 to this computer, whose address the page names. Then
search the web for "my IP address", copy the four numbers with dots between them and press Paste: that gives the line
for friends outside. Some providers give a home no address that can be reached from outside. Ask yours for a public IPv4
address then.

Escape, then "Hosting", shows the lines again, and "End the battle", which ends it for everybody. A battle hosted so is
not saved.
@@windows

When you begin, Windows Firewall may ask whether the game may be reached: allow it on private networks, or your friends
cannot get in. It does not ask again. If you said no, open Windows Security, Firewall & network protection, "Allow an
app through firewall", press "Change settings" and tick horse-and-sword under Private. Allowing it takes an
administrator of the computer. If Windows calls your network public, and it is a home network you trust, set it to
private first (Settings, Network & internet).
@@both

A battle that is saved
----------------------
The server program hosts a battle that is saved, and can go on another day.

While your router forwards the port, run the server with --internet, as shown further down. Without it the server asks
nobody for a code: it turns away whoever comes from an address outside your network, but some routers and forwarding
services pass strangers on under an address inside it.

Run it in a terminal in the game's folder:

    ./horse-and-sword-server --hosting coop --address YOUR-ADDRESS --join-command "./horse-and-sword --join" --save battle.save

@@linux
YOUR-ADDRESS is this machine's own address on your network, such as 192.168.1.5: take the IPv4 address of your Wi-Fi or
cable, as your network settings show it. `hostname -I` prints your addresses too, but may put another network's first.
@@windows
Use PowerShell, not Command Prompt. To open it in the game's folder: on Windows 11, right-click an empty spot in the
folder and choose "Open in Terminal"; on Windows 10, hold Shift, right-click an empty spot and choose "Open PowerShell
window here".

YOUR-ADDRESS is this machine's own address on your network, such as 192.168.1.5: run `ipconfig` and take the "IPv4
Address" under your Wi-Fi or Ethernet adapter.

Windows Firewall may ask about the server as it does about the game; it is horse-and-sword-server there.
@@both

The server prints a line that friends on that network copy before they press Join, and runs until you press Ctrl+C. To
play in your own battle, copy it yourself and press Join.

For friends elsewhere, have your router forward the port as above, and add --internet with your router's public address,
which its settings show, or a name that leads to it:

    ./horse-and-sword-server --hosting coop --address YOUR-ADDRESS --internet PUBLIC-ADDRESS --join-command "./horse-and-sword --join" --save battle.save

The server then prints two lines that end in the battle's code, the first for friends outside and the second for this
network, or a single line if both addresses are the same. Send what it prints to your friends and to nobody else:
whoever has such a line can join.

The server saves the battle in battle.save, in this folder, now and then and when it ends. To go on from there, run the
same line with --resume battle.save added. Without that a new battle begins, and its save replaces the old one.

A battle opened to the internet keeps its code in battle.save.code, so that the lines you sent stay good when it goes
on. Do not hand that file on with the save. To shut out whoever has the old lines, stop the server and start it again
as above with --resume battle.save and --new-code added: it makes a new code and prints new lines, which you send to
those you still want. Add --new-code for that one start only, as every start with it makes another code.

What it runs on
---------------
@@linux
Linux on a 64-bit x86 processor, a desktop with X11 or Wayland, and OpenGL 3.3: glibc @GLIBC@ or newer, such as Ubuntu
24.04, Debian 13 or Fedora 40, or newer. libSDL3.so.0 is in this folder; it uses the display, OpenGL and sound
libraries your desktop already has.
@@windows
Windows 10 or 11 on a 64-bit x86 processor, and a graphics driver with OpenGL 3.3, as the maker of your graphics card
or computer provides it. Nothing needs installing: SDL3.dll is in this folder.
@@both

Licences
--------
The game's code is under the EUPL-1.2 and its content, in content/, under CC-BY-SA-4.0, both (c) Björn Roberg. The
source of these programs is commit @COMMIT@ of https://github.com/bvbahr/horse-and-sword.
@@linux
The PT Sans fonts are (c) 2010 ParaType Ltd., under the OFL-1.1. libSDL3.so.0 is SDL, built from its source, under the
zlib licence, and holds parts by others under licences of their own. The programs hold parts of the pomar runtime and
standard library, of the stb libraries and of code generated from the Khronos OpenGL registry. Every text is in
licences/.
@@windows
The PT Sans fonts are (c) 2010 ParaType Ltd., under the OFL-1.1. SDL3.dll is SDL, as its project builds it, under the
zlib licence, and holds parts by others under licences of their own. The programs hold parts of the pomar runtime and
standard library, of the stb libraries and of code generated from the Khronos OpenGL registry. Microsoft's C runtime is
in the programs and in SDL3.dll; it stays Microsoft's and is not under the EUPL. Every other text is in licences/.
