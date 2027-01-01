# One question to the console of another process. It gives up its own console to reach that one, so it is run as a
# process of its own with what it says redirected, and it writes nothing to the console it reaches.
#
# Window gives the window the user sees of it, with QuickEdit on in it from then on; Selected whether text of it is
# selected; Screen its last lines.
param(
    [Parameter(Mandatory)] [int] $Id,
    [Parameter(Mandatory)] [ValidateSet("Window", "Selected", "Screen")] [string] $What,
    [Parameter(Mandatory)] [string] $Desk
)
$ErrorActionPreference = "Stop"
Add-Type -Path $Desk
[Desk]::Attach($Id)
switch ($What) {
    "Window" { [Desk]::QuickEdit(); [Desk]::Window() }
    "Selected" { [Desk]::Selected() }
    "Screen" { [Desk]::Screen(60) }
}
[Desk]::Detach()
