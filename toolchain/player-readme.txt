horse-and-sword
===============

Play
----
@@linux
Double-click horse-and-sword: a battle opens with you in it. F1 shows the controls, Escape the options. To leave,
close the window.

If your file manager does not start it, open a terminal in this folder and run

    ./horse-and-sword

To open a terminal in this folder, right-click an empty spot in it in your file manager and choose "Open in Terminal"
or "Open Terminal Here" (in Dolphin, press F4). Hosting and joining a battle are done there.
@@windows
First unpack the whole zip: right-click it and choose "Extract All...". Started from inside the zip, the game does not
find its content.

Then double-click horse-and-sword (horse-and-sword.exe) in the unpacked folder: a battle opens with you in it. F1
shows the controls, Escape the options. To leave, close the window. A second, black window opens beside the game and
holds what it has to say; closing that one ends the game too.

Windows does not know who made this program, and may say "Windows protected your PC". Press "More info", then "Run
anyway".

Hosting and joining a battle are done in PowerShell, not in Command Prompt. To open it in the game's folder: on
Windows 11, right-click an empty spot in the folder and choose "Open in Terminal"; on Windows 10, hold Shift,
right-click an empty spot and choose "Open PowerShell window here".
@@both

Join a friend's battle
----------------------
    ./horse-and-sword --join ADDRESS:PORT

with the address and port your friend gives you. You both need the same release.

Host a battle
-------------
    ./horse-and-sword-server --hosting coop --address YOUR-ADDRESS --join-command "./horse-and-sword --join"

@@linux
YOUR-ADDRESS is this machine's own address on your network, such as 192.168.1.5: run `hostname -I` and take the first
one it prints.
@@windows
YOUR-ADDRESS is this machine's own address on your network, such as 192.168.1.5: run `ipconfig` and take the "IPv4
Address" under your Wi-Fi or Ethernet adapter.

The first time, Windows Firewall asks whether the server may be reached. Tick "Private networks" and press "Allow
access", or your friends cannot get in. If Windows calls your network public, set it to private first (Settings,
Network & internet). The game itself may be asked about the same way.
@@both

The server prints what friends on that network type to join, and runs until you press Ctrl+C. Friends elsewhere join
at your router's public address, once the router forwards UDP port 7777 to this machine. For now, anyone who finds the
address of a host that is open to the internet can join it. To play in your own battle, join it as above from a second
terminal.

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
standard library, of the stb libraries and of code generated from the Khronos OpenGL registry, and Microsoft's C
runtime. Every other text is in licences/.
