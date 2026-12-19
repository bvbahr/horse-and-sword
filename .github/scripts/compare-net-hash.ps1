# Prints the battle's hash after N ticks played by the netcode bench's bots (`mise run net:hash`) and compares it
# with the lines a Linux run of the same commit recorded, because lockstep of orders holds only if every machine
# computes the same floats and only a run says whether two builds do. Exits 1 on any difference.
#
# By hand, on a Windows machine with the MSVC environment, pomar and mise (see compare-sim-digests.ps1), from the
# commit the Linux lines came from:
#
#     pwsh -ExecutionPolicy Bypass -File compare-net-hash.ps1 -Linux <net-hash.txt>
param(
    [Parameter(Mandatory)] [string] $Linux
)
$ErrorActionPreference = "Stop"

$output = mise run net:hash 2>&1 | Out-String
if ($LASTEXITCODE -ne 0) { throw "net:hash exited with $LASTEXITCODE" }
$here = @([regex]::Matches($output, 'tick \d+: alive \d+, hash 0x[0-9a-f]+') | ForEach-Object { $_.Value })
if ($here.Count -eq 0) { throw "net:hash printed no hash: $output" }
$there = @(Get-Content $Linux | Where-Object { $_ -ne "" })

$lines = @("battle hash, this machine then Linux's", "")
$mismatch = $false
for ($index = 0; $index -lt [Math]::Max($here.Count, $there.Count); $index++) {
    $mine = if ($index -lt $here.Count) { $here[$index] } else { "(none)" }
    $theirs = if ($index -lt $there.Count) { $there[$index] } else { "(none)" }
    $verdict = if ($mine -eq $theirs) { "match" } else { "MISMATCH"; $mismatch = $true }
    $lines += "here  $mine"
    $lines += "linux $theirs  $verdict"
}
$lines | ForEach-Object { Write-Host $_ }
if ($env:GITHUB_STEP_SUMMARY) {
    $headline = "### Battle hash: " + $(if ($mismatch) { "MISMATCH" } else { "match" })
    $headline + "`n``````n" + ($lines -join "`n") + "`n``````" >> $env:GITHUB_STEP_SUMMARY
}
if ($mismatch) { exit 1 }
