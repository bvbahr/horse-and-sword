#!/usr/bin/env bash
# Runs the full graphics benchmark matrix for turd1 (1,000 agents) or gpc21 (1,000 + 5,000 agents),
# comparing the adopted 75/200 m default (lod=1.00) against the legacy 60/160 m baseline (lod=0.80).
#
#     mise x -- bash dev/bench-gfx.sh turd1
#     mise x -- bash dev/bench-gfx.sh gpc21
#
# On a non-POSIX shell such as Fish (e.g. turd1):
#     env HAS_BUILD="$HOME/has-build" mise x -- bash dev/bench-gfx.sh turd1
set -euo pipefail
shopt -s inherit_errexit

# shellcheck source=toolchain/env.sh
. "$(dirname "${BASH_SOURCE[0]}")/../toolchain/env.sh"
cd "$here"

profile="${1:-turd1}"
case "$profile" in
    turd1|gpc21) ;;
    *)
        echo "usage: bash dev/bench-gfx.sh [turd1|gpc21]" >&2
        exit 2
        ;;
esac

mkdir -p "$HAS_OUT"
exe="$HAS_OUT/client-release${EXE:-}"
log_file="$HAS_OUT/bench-gfx-${profile}.log"
summary_rows=()

echo "Building release client -> $exe"
pomar build client --release -o "$exe"

if [[ "$profile" == "gpc21" && -z "${SDL_VIDEO_DRIVER:-}" ]]; then
    export SDL_VIDEO_DRIVER=offscreen
fi

host_header() {
    echo "================================================================"
    echo "horse-and-sword full graphics benchmark (${profile})"
    echo "date:   $(date -u +%Y-%m-%dT%H:%M:%SZ)"
    echo "host:   $(hostname)"
    echo "commit: $(git rev-parse --short HEAD 2>/dev/null || echo unknown) ($(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo unknown))"
    echo "kernel: $(uname -sr)"
    if [[ -r /proc/cpuinfo ]]; then
        cpu_model=$(awk -F': ' '/model name/ { print $2; exit }' /proc/cpuinfo || true)
        echo "cpu:    ${cpu_model:-unknown}"
    fi
    if command -v nvidia-smi >/dev/null 2>&1; then
        gpu_info=$(nvidia-smi --query-gpu=name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>/dev/null | head -n 1 || true)
        echo "gpu:    ${gpu_info:-unknown}"
    elif command -v lspci >/dev/null 2>&1; then
        gpu_info=$(lspci 2>/dev/null | grep -iE 'vga|3d|display' | head -n 1 || true)
        echo "gpu:    ${gpu_info:-unknown}"
    fi
    echo "driver: SDL_VIDEO_DRIVER=${SDL_VIDEO_DRIVER:-<native>}"
    echo "================================================================"
}

run_case() {
    local scenario="$1"
    local style="$2"
    local detail="$3"
    local lod="$4"
    local load_before load_after gpu_before out frame_line gpu_line full_line worst_line
    load_before=$(cut -d' ' -f1-3 /proc/loadavg 2>/dev/null || echo "n/a")
    echo ""
    echo "--- ${scenario} | style=${style} | detail=${detail} | lod=${lod} ---"
    echo "load before: ${load_before}"
    if command -v nvidia-smi >/dev/null 2>&1; then
        gpu_before=$(nvidia-smi --query-gpu=utilization.gpu,clocks.gr,pstate --format=csv,noheader 2>/dev/null | head -n 1 || true)
        echo "gpu before:  ${gpu_before:-n/a}"
    fi
    out=$("$exe" --bench --scenario "$scenario" --style "$style" --detail "$detail" --lod-scale "$lod" 2>&1)
    echo "$out"
    load_after=$(cut -d' ' -f1-3 /proc/loadavg 2>/dev/null || echo "n/a")
    echo "load after:  ${load_after}"

    frame_line=$(printf '%s\n' "$out" | awk '/^every frame:/ { in_every=1; next } in_every && /^  frame / { sub(/^  frame +/, ""); print; exit }')
    gpu_line=$(printf '%s\n' "$out" | awk '/^every frame:/ { in_every=1; next } in_every && /^  gpu / { sub(/^  gpu +/, ""); print; exit }')
    full_line=$(printf '%s\n' "$out" | awk '/^  full / { sub(/^  full [^:]*: /, ""); print; exit }')
    worst_line=$(printf '%s\n' "$out" | awk '/^most blocks: / { print $3; exit }')

    summary_rows+=("| ${scenario} | ${style} | ${detail} | ${lod} | ${frame_line:-n/a} | ${gpu_line:-n/a} | ${worst_line:-n/a} | ${full_line:-n/a} |")
}

run_suite() {
    host_header

    # Brief uncapped GPU clock warmup so the first timed case does not start in idle P8 clocks.
    "$exe" --bench --scenario gfx_bench_1k --style gritty_lowfi --frames 180 >/dev/null 2>&1 || true

    # 1,000-agent full-graphics benchmark (all 16 surfaces, 5 common-folk archetypes, multi-part banners, cavalry, props)
    run_case gfx_bench_1k gritty_lowfi    tiered 0.80
    run_case gfx_bench_1k gritty_lowfi    tiered 1.00
    run_case gfx_bench_1k gritty_lowfi    full   1.00
    run_case gfx_bench_1k gritty_sunbreak tiered 1.00
    run_case gfx_bench_1k baseline        tiered 1.00

    # Real single-player battle sim + UDP loopback + gritty_lowfi render (1,000 agents, 64 s wall-clock)
    run_case crush_1k     gritty_lowfi    tiered 0.80
    run_case crush_1k     gritty_lowfi    tiered 1.00

    if [[ "$profile" == "gpc21" ]]; then
        # 5,000-agent full-graphics benchmark (all 16 surfaces, 111,536 full-tier blocks)
        run_case gfx_bench_5k gritty_lowfi     tiered 0.80
        run_case gfx_bench_5k gritty_lowfi     tiered 1.00
        run_case gfx_bench_5k gritty_lowfi     full   1.00
        run_case gfx_bench_5k gritty_sunbreak  tiered 1.00
        run_case gfx_bench_5k gritty_dark_iron tiered 1.00
        run_case gfx_bench_5k baseline         tiered 1.00

        # Legacy 5,000-agent render_bench continuity
        run_case render_bench gritty_lowfi     tiered 0.80
        run_case render_bench gritty_lowfi     tiered 1.00
        run_case render_bench gritty_lowfi     full   1.00
    fi

    echo ""
    echo "================================================================"
    echo "SUMMARY (${profile} on $(hostname))"
    echo "| Scenario | Style | Detail | LOD | Frame p50 / p99 (fps) | GPU p50 / p99 ms | Peak blocks | Full-tier mean / max |"
    echo "|---|---|---|---|---|---|---|---|"
    local row
    for row in "${summary_rows[@]}"; do
        echo "$row"
    done
    echo "================================================================"
    echo "Full log saved to: ${log_file}"
}

run_suite | tee "$log_file"
