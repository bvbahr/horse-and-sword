# Runs the battle sim bench on this host for every run in the recorded digests, at one thread and at every thread
# the host has, and compares each digest with the one recorded on Linux. The sim is bit-equal at any thread count
# (D-K3DMTQMUGWL5MFSR), so all of them must equal the one recorded. Exits 1 on any mismatch.
param(
    [Parameter(Mandatory)] [string] $Exe,
    [Parameter(Mandatory)] [string] $Recorded
)
$ErrorActionPreference = "Stop"

$cpu = (Get-CimInstance Win32_Processor | Select-Object -First 1).Name
$threadCounts = @(1, [int]$env:NUMBER_OF_PROCESSORS) | Sort-Object -Unique
$lines = @("sim digests on $cpu", "")
$mismatches = @()

foreach ($run in (Get-Content $Recorded -Raw | ConvertFrom-Json).runs) {
    foreach ($threads in $threadCounts) {
        $output = & $Exe --threads $threads --scenario $run.scenario --ticks $run.ticks
        if ($LASTEXITCODE -ne 0) { throw "bench-battle exited with $LASTEXITCODE" }
        if (-not ("$output" -match 'digest (0x[0-9a-f]+)')) { throw "bench-battle printed no digest: $output" }
        $got = $Matches[1]
        $verdict = if ($got -eq $run.digest) { "match" } else { "MISMATCH" }
        $line = "{0,-6} {1,5} ticks {2,2} thread(s): windows {3} linux {4} {5}" -f $run.scenario, $run.ticks, $threads, $got, $run.digest, $verdict
        $lines += $line
        if ($verdict -ne "match") { $mismatches += $line }
    }
}

$lines | ForEach-Object { Write-Host $_ }
$summary = "### Sim digests: " + $(if ($mismatches) { "MISMATCH" } else { "match" })
if ($env:GITHUB_STEP_SUMMARY) {
    $summary + "`n``````n" + ($lines -join "`n") + "`n``````" >> $env:GITHUB_STEP_SUMMARY
}

if ($mismatches) {
    # Where the first divergence is tells compiler from CPU: +, -, *, / and sqrt are exactly rounded on every
    # x86-64 CPU, so only the compiler (fused multiply-adds) and the C library's sin, cos and atan2 can differ.
    Write-Host ""
    Write-Host "The sim's digests differ from Linux's. The same Linux digests came from two CPUs (i7-11700KF, i5-7500),"
    Write-Host "so this CPU alone is not the cause. A mismatch at 1 tick comes from the scenario's setup (cos and sin of the"
    Write-Host "headings) or the first march step (atan2), so from MSVC's C runtime against glibc; one that appears only at"
    Write-Host "later ticks comes from the accumulated arithmetic, so from the compiler's float contraction."
    exit 1
}
