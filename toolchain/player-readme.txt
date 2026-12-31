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

Some Windows 11 computers have Smart App Control on. It blocks the game, offers no "Run anyway" and makes no exception
for one program. Such a computer can neither play nor host unless Smart App Control is turned off (Windows Security,
App & browser control). That takes its protection away from every program you run, not only this one, and on some
computers it cannot be turned on again without installing Windows anew. If you do not want that, play on another
computer.

Hosting and joining a battle are done in PowerShell, not in Command Prompt. To open it in the game's folder: on
Windows 11, right-click an empty spot in the folder and choose "Open in Terminal"; on Windows 10, hold Shift,
right-click an empty spot and choose "Open PowerShell window here".
@@both

Join a friend's battle
----------------------
    ./horse-and-sword --join LINE

where LINE is the end of the line your friend sends you: an address and a port, and for a battle opened to the
internet a slash and the battle's code after them. You both need the same release.

Host a battle
-------------
    ./horse-and-sword-server --hosting coop --address YOUR-ADDRESS --join-command "./horse-and-sword --join" --save battle.save

@@linux
YOUR-ADDRESS is this machine's own address on your network, such as 192.168.1.5: run `hostname -I` and take the first
one it prints.
@@windows
YOUR-ADDRESS is this machine's own address on your network, such as 192.168.1.5: run `ipconfig` and take the "IPv4
Address" under your Wi-Fi or Ethernet adapter.

The first time, Windows Firewall may ask whether the server may be reached: allow it on private networks, or your
friends cannot get in. It does not ask again. If you said no, open Windows Security, Firewall & network protection,
"Allow an app through firewall", press "Change settings" and tick horse-and-sword-server under Private. Allowing it
takes an administrator of the computer. If Windows calls your network public, set it to private first (Settings,
Network & internet). The game itself may be asked about the same way.
@@both

The server prints what friends on that network type to join, and runs until you press Ctrl+C. To play in your own
battle, join it as above from a second terminal.

Friends elsewhere
-----------------
Have your router forward UDP port 7777 to this machine, and add --internet with your router's public address, which its
settings show, or a name that leads to it:

    ./horse-and-sword-server --hosting coop --address YOUR-ADDRESS --internet PUBLIC-ADDRESS --join-command "./horse-and-sword --join" --save battle.save

The server then prints two lines that end in the battle's code, the first for friends outside and the second for this
network. Send them to your friends and to nobody else: whoever has one can join. Forward the port only for a battle with
--internet. Without it the server asks nobody for a code: it turns away whoever comes from an address outside your
network, but some routers and forwarding services pass strangers on under an address inside it.

The server saves the battle in battle.save, in this folder, now and then and when it ends. To go on from there, run the
same line with --resume battle.save added. Without that a new battle begins, and its save replaces the old one.

A battle opened to the internet keeps its code in battle.save.code, so that the lines you sent stay good when it goes
on. Do not hand that file on with the save. To shut out whoever has the old lines, stop the server, delete that file,
and start the server again as above with --resume battle.save: it makes a new code and prints new lines.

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
