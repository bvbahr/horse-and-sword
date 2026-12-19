---
phase: execute
parent: U-X2R623NFC4KSJKA2
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - 'Under the fixed test conditions (8 players: the host and 7 headless bot clients; 100 ms round trip, 20 ms jitter, 1 % packet loss), the host''s upload per player is measured for snapshots and for lockstep of orders, and stays at or below 3 Mbit/s per player (D-SI2UIL3H3IARI4KM)'
  - Under the same conditions orders take effect within 250 ms
  - Under the same conditions the own avatar responds in the same frame, and a visible correction never snaps more than 0.25 m
  - State hashes after N ticks are compared on Linux and on the Windows CI build, as a one-off run recorded in Evidence; the CPUs differ, so the comparison spans compilers and CPUs
  - That pomar's std/net has no UDP is recorded as evidence for the evaluation
  - 'The report draws the line between avatar prediction here and the deferred avatar melee latency item: prediction of movement here, the feel of directional melee later'
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-net

## Purpose
Settle the battle netcode model: snapshots against lockstep of orders, with the avatar's responsiveness under latency. It builds on the sim of s-battle-sim.

## Scope
In: A two-model netcode comparison on the battle sim, with avatar prediction.
Out: Directional melee feel, siege navigation and the campaign's netcode.

## Context & constraints
The estimate of about 3.8 Mbit/s per client for 2,000 agents of snapshots (8 bytes each, 30 Hz, no deltas) is a rough figure, so this spike measures. Lockstep needs identical floats across machines, where the compiler and its flags matter more than the CPU.

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Both models run in `bench/net` (`mise run bench:net`); `bench/net-hash` prints the battle hash (`mise run net:hash`) and `windows.yml` has the step for it. Waiting on the lead to push and trigger the Windows workflow for the hash comparison, and on the owner's netcode call.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
Measured on gpc21 (16 cpus, load 3-12 from other agents' work) for everything virtual-time, which is host-independent: link, bytes, order and avatar numbers are the same on any host. Host-side CPU on deb19 (i5-7500, 4 cpus, idle). Commands: `mise run bench:net` (both models, scenario `eight`: 8 players, the `bench` battle of 5000 agents, 40 s, 100 ms round trip, 20 ms jitter, 1 % loss, seed 20261219). Bytes include 28 B of IPv4+UDP header per datagram and exclude Ethernet framing.

| | snapshots (20 Hz, deltas, near 60 m every snapshot, far every 4th) | lockstep (lead 2 ticks, playout 80 ms) |
|---|---|---|
| host upload per player, mean / worst client / worst 1 s window | 0.874 / 1.038 / 1.375 Mbit/s | 0.030 / 0.030 / 0.032 Mbit/s |
| order shows, p50 / p99 / worst | 200 / 242 / 242 ms | 210 / 242 / 242 ms |
| own avatar answers in the frame the input is read | 171 of 171 | 171 of 171 |
| worst visible correction in a frame / snaps | 0.133 m / 0 | 0.115 m / 0 |
| prediction missed the host, p50 / p99 / worst | 0 / 0.25 / 0.50 m | 0 / 0.25 / 0.26 m |
| host cost of the model per tick, p50 / p99 (deb19) | 2.31 / 2.89 ms | 0.004 / 0.045 ms |
| decoded differently from the host / stalls / desyncs | 0 agents / - / - | - / 0 / 0 of 273 digests |

- Sweeps (gpc21, same seed): snapshots at 30 Hz with every block every time (no tiering) are 2.18 mean and 2.91 Mbit/s worst window, so tiering and deltas are what keep them under the 3 Mbit/s; 30 Hz with the tiering 1.26 / 2.17; 10 Hz 0.50 / 0.78 but orders then show in 295 ms worst; near 30 m with far every 8th 0.48 / 0.87 and 262 ms worst. At 200 ms round trip snapshots show orders in 342 ms worst and lockstep (playout 80) in 297 ms with 37 stalls; at 5 % loss snapshots 253 ms worst, lockstep 248 ms with no stall.
- Lockstep playout sweep (lead 1..3 x playout 0..80, 40 s each): no-stall needs lead x 33 ms + playout of about 146 ms; lead 2 with playout 80 is the first stall-free setting and shows orders in 242 ms worst, 8 ms inside the budget; lead 3 with playout 60 is over it.
- Cross-CPU hash, Linux build: `mise run net:hash` (1200 ticks) gives 0xac4b35f4a34e4399 at tick 300, 0x7a2419c4b68bcb5d at 600, 0xf9d5fd1f5a2940a9 at 1200 on both gpc21 (i7-11700KF) and deb19 (i5-7500), the same binary. The Windows run is not done: the lead pushes and triggers `.github/workflows/windows.yml` (step "Compare the battle's hash after 1200 ticks with Linux's", against the hash its Linux job records for the same commit), and its three hashes must equal these.
- `std/net` of pomar 0.1.2 has `Conn`/`Listener` (TCP) only; `rg -i udp` over its `std/` and `doc/` finds nothing. UDP here is a 114-line C shim (`core/net/c/udp.c`, `#c_source`), exercised by `mise run net:udp`: a command crossed real loopback sockets and decoded as sent on Linux; Winsock is untested until the workflow's step "Send a datagram over loopback UDP" runs.
- The link simulator (`core/net/link.pmr`) delays by half the round trip plus or minus jitter per datagram (so they reorder) and drops independently each way. It does not model a bandwidth cap or queue, bursty loss, MTU or fragmentation, the OS socket cost, or clock drift between machines.
- Line to directional melee: here only the avatar's movement is predicted, with the sim's own motion step under the player's inputs, and a miss is worked off over frames. A blow's start, its direction and its hit reaction are not predicted or shown early; they wait for the host (snapshots) or for the tick (lockstep). Whether a swing must show in the frame it is pressed is the deferred directional-melee item's question, and this spike's two models leave it equally open.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the owner sets the s-net bandwidth per player (set in D-SI2UIL3H3IARI4KM)
- [ ] learning: friction language `or`/`and` operands that hold a comparison or arithmetic must be parenthesised, and a continuation line may not start with `and`; hit a dozen times, always caught by the compiler with the fix in the message
- [ ] learning: toolchain language "stays mut" warnings (deny-warnings) push code into `let x = { let mut a = ...; a }` blocks or per-section helper functions; clean, but it shapes how loops that fill a collection get written
- [ ] learning: friction language passing a `*mut` local on needs `mut x` or `&mut x` depending on how the binding was made (`let mut r = &mut a[i]`, `for mut r in &mut a`, `for mut r in mut a`); the messages say which, but the three forms for the same idea cost many compile rounds
- [ ] learning: FFI library `std/net` has no UDP; a game that wants datagrams must write its own socket shim
- [ ] learning: FFI language `#c_source` plus `#library("ws2_32", only = windows)` made a 114-line BSD/Winsock shim a single-file addition with no build-system change; untested on Windows until the workflow runs
- [ ] learning: correctness design the sim's floats were bit-identical across two Linux CPUs (11th-gen i7 and 7th-gen i5) after 1200 ticks of 5000 agents; the compiler is the same, so this says nothing yet of Windows/MSVC
- [ ] learning: performance design snapshots of a 5000-agent battle fit 3 Mbit/s per player only with deltas against the client's last confirmed state and a near/far tiering (0.87 Mbit/s mean, 1.38 worst window at 20 Hz); the same state sent whole at 30 Hz is 2.9 at its worst second
- [ ] learning: performance design a lockstep of orders is about 29x smaller on the wire (0.03 Mbit/s) but each client must run the whole sim (1.7 ms p99 per tick single threaded on deb19) and an order's delay is set by lead + playout, which has to cover the slowest link: 146 ms of it at 100 ms round trip
- [ ] learning: performance design the snapshot encoder's 714 datagrams a second per player spend about 18 % of the bytes on headers because blocks with different baselines cannot share a datagram; merging them is the next lever
- [ ] learning: performance language the arena's lazily committed address space let a 40 s run of eight machines in one process keep every datagram without a free; no allocator tuning was needed
- [ ] backlog: windows hash comparison: the lead triggers the workflow and compares the three printed hashes with Linux's
- [ ] decision: netcode model for M0: owner's call; the spike recommends host-authoritative snapshots (see the report)

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-net → slice/s-net (parent U-XXRNP3EOL6VJ6M6X → U-X2R623NFC4KSJKA2)
- 2026-12-19 phase initialize → execute
- 2026-12-19 measurements recorded; Windows hash left to the lead
- 2026-12-19 bench, hash printer, mise tasks and the Windows hash step written
- 2026-12-19 net modules written: link simulator, UDP shim, bit codec, snapshots, lockstep turns, avatar prediction
- 2026-12-19 review fixes begun: wire limits refused at load, Winsock truncation, order shown by the ordered formation's own blocks; Windows hash mismatch under diagnosis
- 2026-12-19 Windows hash parts from Linux from tick 150 with orders (run 50515360677); the sim's sine, cosine and arctangent are now its own arithmetic, awaiting a Windows run
