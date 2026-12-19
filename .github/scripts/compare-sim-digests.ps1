# Compares the battle sim on this machine with the digests a Linux run of the same commit recorded
# (record-sim-digests.sh), because the sim's replays must agree across platforms and only a run says whether they do.
# It runs the bench at one thread, at three (an uneven split of the work) and at every thread this machine has; the sim
# is bit-equal at any thread count (D-K3DMTQMUGWL5MFSR), so each must equal the one recorded. Exits 1 on any mismatch.
#
# By hand, on a Windows machine: the MSVC environment has to be on PATH, LIB and INCLUDE (a "x64 Native Tools" prompt),
# with pomar and mise installed, since pomar compiles with MSVC. Build the bench from the commit the digests came from
# with `mise run build:bench-battle`, take the digests file from that commit's Linux run (the windows workflow uploads it as
# the artifact linux-sim-digests), then
#
#     pwsh -ExecutionPolicy Bypass -File compare-sim-digests.ps1 -Exe <bench-battle.exe> -Linux <sim-digests.json>
param(
    [Parameter(Mandatory)] [string] $Exe,
    [Parameter(Mandatory)] [string] $Linux
)
$ErrorActionPreference = "Stop"

$recorded = Get-Content $Linux -Raw | ConvertFrom-Json
$commit = if (Get-Command git -ErrorAction SilentlyContinue) { (git rev-parse HEAD) } else { "unknown" }
$threadCounts = @(1, 3, [int]$env:NUMBER_OF_PROCESSORS) | Sort-Object -Unique
$cpu = (Get-CimInstance Win32_Processor | Select-Object -First 1).Name
$lines = @("sim digests on $cpu", "this commit $commit, Linux's $($recorded.commit)", "")
$mismatches = @()

foreach ($run in $recorded.runs) {
    foreach ($threads in $threadCounts) {
        $output = & $Exe --threads $threads --scenario $run.scenario --ticks $run.ticks
        if ($LASTEXITCODE -ne 0) { throw "bench-battle exited with $LASTEXITCODE" }
        if (-not ("$output" -match 'digest (0x[0-9a-f]+)')) { throw "bench-battle printed no digest: $output" }
        $got = $Matches[1]
        $verdict = if ($got -eq $run.digest) { "match" } else { "MISMATCH" }
        $line = "{0,-6} {1,5} ticks {2,2} thread(s): here {3} linux {4} {5}" -f $run.scenario, $run.ticks, $threads, $got, $run.digest, $verdict
        $lines += $line
        if ($verdict -ne "match") { $mismatches += $line }
    }
}

$lines | ForEach-Object { Write-Host $_ }
if ($env:GITHUB_STEP_SUMMARY) {
    $headline = "### Sim digests: " + $(if ($mismatches) { "MISMATCH" } else { "match" })
    $headline + "`n``````n" + ($lines -join "`n") + "`n``````" >> $env:GITHUB_STEP_SUMMARY
}

if ($mismatches) {
    # +, -, *, / and sqrt are exactly rounded on every x86-64 CPU, so the digests can differ only through what
    # the platforms do differently: the C library's sin, cos and atan2 (which may pick code paths by CPU), the
    # compiler's float contraction (fused multiply-adds, by default on arm64), or a build of another commit.
    Write-Host ""
    Write-Host "The sim's digests differ from Linux's. Possible causes: the build is not the commit Linux's digests came from;"
    Write-Host "the C runtime's sin, cos or atan2 differ, as they may by library or by the CPU's code paths; the compiler fuses"
    Write-Host "multiply-adds. Which tick first differs does not separate the last two, since all of them act from the first"
    Write-Host "tick: later ticks only show arithmetic accumulating. To tell contraction, rebuild Linux's sim with it off and"
    Write-Host "see whether its digests change; to tell the CPU, run the same build on another CPU."
    exit 1
}
