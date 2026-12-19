---
phase: finalize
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
Finalize: set content/net/net.json to 20 Hz / 66 ms interpolation, record the netcode decision as the owner's choice, harvest every item, close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
Virtual-time numbers (link, bytes, orders, avatar) are host-independent and were measured on gpc21 (16 cpus, load from other agents' work). Scenario `eight`: 8 players (host and 7 clients), the `bench` battle of 5000 agents, 40 s, 100 ms round trip, 20 ms jitter, 1 % loss, 108 orders (one every 0.33 s, to all three formations of the west in turn, so the ordered formation is sometimes near its player's avatar and sometimes far from it). Orders are pooled over 5 runs with the link's and bots' seeds moved on (540 orders), so a p99 is a sample of 540. Bytes include 28 B of IPv4+UDP header per datagram and exclude Ethernet framing. An order shows, for snapshots, when the client holds a snapshot taken after the host took the order that carries the ordered formation's own agents, plus the interpolation delay (100 ms); for lockstep, when the issuer's replica runs the tick that lists it. Commands: `bench-net --model snapshot|lockstep --seeds 5`.

Analytic bounds, no loss, as `bench-net` prints them. Snapshots: up 50 + tick wait 0..33 + snapshot wait 0..50 (a formation far from the avatar 0..200) + down 50 + interpolation 100 = 200..283 ms near, up to 433 far, plus or minus 40 ms of jitter, and one lost datagram adds a snapshot wait. Lockstep: up 50 + tick wait 0..33 + lead 66 + playout 80 = 196..229 ms plus or minus 20 ms, and one lost command adds a tick (33 ms).

| | snapshots (20 Hz, 100 ms interpolation as measured before the owner chose 66, deltas, near 60 m every snapshot, far every 4th) | lockstep (lead 2 ticks, playout 80 ms) |
|---|---|---|
| host upload per player, mean / worst client / worst sliding 1 s window | 0.939 / 1.096 / 1.68 Mbit/s (worst second of 5 seeds) | 0.030 / 0.031 / 0.033 Mbit/s |
| host upload to the 7 clients together, mean | 6.58 Mbit/s | 0.21 Mbit/s |
| headers' share of the bytes (28 B IP/UDP plus the model's own 16 B or 8 B) | 27 % | 28 % |
| order shows, 540 orders, p50 / p99 / worst | 211 / 267 / 277 ms, 27 over 250 | 212 / 241 / 245 ms, 0 over 250 |
| own avatar answers in the frame the input is read | 171 of 171 | 171 of 171 |
| worst visible correction in a frame / snaps | 0.132 m / 0 | 0.106 m / 0 |
| prediction missed the host, p50 / p99 / worst | 0 / 0.25 / 0.36 m | 0 / 0.25 / 0.31 m |
| an error stood on screen, p50 / p99 / worst | 267 ms / 3.5 s / 5.6 s | 267 ms / 4.1 s / 7.0 s |
| host cost of the model per tick, p50 / p99 (gpc21; deb19 earlier 2.31 / 2.89 ms) | 1.40 / 1.69 ms | 0.005 / 0.031 ms |
| decoded differently from the host / stalls / desyncs | 0 agents / - / - | - / 0 / 0 of 273 digests |

- Snapshots at the content's 20 Hz do not meet the 250 ms order budget: 27 of 540 orders (5 %) show later, p99 267 ms, worst 277. The shortfall is the sum of the stages, not the far tier: with no loss at all the p99 is 264 ms, and sending every block every snapshot (far every 1) is no better (p99 287 ms at 1 % loss, 278 with none; more datagrams per snapshot, so the latest of several jittered arrivals is later) and costs 1.64 Mbit/s mean, 2.15 worst window. Levers, pooled 5 runs: 30 Hz gives p99 238, worst 248, 0 late, at 1.33 mean / 2.43 worst-second (5 seeds) Mbit/s and about half as much again host work per second; interpolation 66 ms gives p99 233, 0 late, at no bandwidth cost but with less room to ride out a late or lost snapshot before the client must extrapolate (interpolating 33 ms behind a 50 ms snapshot interval always extrapolates, p99 200); far every 2 leaves it at p99 262, 22 late; keeping the ordered formation in the near tier is not built, and would help only for the far-tier share of the stage, which the numbers say is small. At 200 ms round trip snapshots take p99 359 and lockstep 291 (both over, 540 and 378 of 540 late); at 5 % loss snapshots take p99 274, worst 299 (36 late) and lockstep p99 246, worst 273 (4 late).
- Shipped setting, the owner's choice (`content/net/net.json`: snapshots at 20 Hz, 66 ms interpolation), `bench-net --model snapshot --seeds 5` on gpc21 at load 0.7 (1 min, /proc/loadavg; the link is seeded virtual time, so load does not move these): pooled 540 orders p50 177 / p99 233 / worst 243 ms, 0 over 250, as the earlier lever measure; per seed p99 219 to 238, worst 231 to 243. Upload per player 0.90 to 0.95 Mbit/s mean, worst client 1.01 to 1.13, worst second 1.39 to 1.68 over the seeds; a frame's visible correction worst 0.132 to 0.158 m, 0 snaps, 171 of 171 inputs answered in the frame. Single run at the shipped setting (seed 1): p99 238, worst 239, 0 late; lockstep in the same run p99 239, worst 240. At 66 ms the margin to 250 ms is 17 ms at p99 against lockstep's 9, and 7 at worst against 5.
- Lockstep (lead 2, playout 80) meets the budget by 9 ms at p99 (241) and 5 ms worst (245), 0 stalls: it is the first stall-free setting of the sweep (no stalls needs lead x 33 ms + playout of about 146 ms), and has no margin: lead 3 with playout 60 shows p99 254, 21 late. Its upload is 31 times smaller (0.030 against 0.939 Mbit/s per player, the host sending 0.21 against 6.58 Mbit/s to the 7 clients; the worst second of all 7 together is not measured, only each client's, and 7 times the worst client's 1.096 is its ceiling).
- The correction cap equals the budget (0.25 m a frame is the content's `correction_cap_m`, which is what the criterion measures), so that no frame is over it is by construction; and an input moving the avatar in the frame it is read is by construction too (the predictor steps on the input before drawing). What the spike can say about prediction is the miss: the host's avatar differed from the prediction by 0.25 m at p99 (0.36 m worst) in both models, because bodies the client cannot know about push the avatar in a crowd, so the correction keeps running (an error stood on screen for 267 ms at the median, and for seconds in the tail as the pushes keep coming). Whether that is acceptable to play is for the owner's eyes, and a bigger client-side separation model is the lever.
- Windows, criterion 4. Run 50514649010 (commit 9406af8, the sim using the C library's trig): UDP works over Winsock; the plain sim matches Linux at all 15 checkpoints at 1, 3 and 4 threads; the net battle hash did not (alive 4751 against 4750 at tick 600, 2460 against 2487 at tick 1200). Run 50515360677 (0c27461, with per-25-tick hashes of the agents and formations, with and without orders and steering) put the first part at tick 150 with orders on, steering on or off, and everything matching with orders off: orders turn formations to angles the plain bench never makes. A trace of the angle functions' arguments, and the sim's own arithmetic-only versions (`core/battle/trig.pmr`: f64 sums from + - * / and floor, rounded to f32, within 2e-6 of the library's all round the circle), settled it. Run 50516999967 (3237412, the sim using its own trig, 108 orders): both jobs green, `net:hash` equal to Linux's at all three ticks (tick 300 alive 5000 hash 0xdb677e8303cee092, tick 600 alive 4775 0x435ef678b4a4a825, tick 1200 alive 2378 0xdf1762b40fa86fbb), 145 lines matching, and the one differing line was the library's sin at tick 137, formation 2, heading 0xbe02b640: glibc gave 0xbe025b74, the Windows runtime 0xbe025b73, and the sim's own function gave 0xbe025b73 on both. So the cause is the C library (glibc one ulp off at that argument), neither our code nor the compiler, and the own functions are bit-identical across the platforms. The hashes differ from the 36-order scenario's (0x27387e407adba714 at tick 300 with the own trig on Linux, which equalled the Windows library's result) because the scenario now has 108 orders. The plain sim's digests do not change (0x603eb6f787f6cd34 at 600 ticks of `bench`). What lockstep requires of the sim: no C library transcendentals (sin, cos, atan2, and anything like pow, exp, log) in what decides the state, and no flags that fuse or reorder floats; sqrt, + - * / and floor are exact under IEEE. The cost of that is a few multiplies per formation per tick. The per-angle trace was taken out of the workflow once it had found this; `net:hash` against Linux's stays as the standing check.
- Cross-CPU hash, Linux build, before the trig change: 0xac4b35f4a34e4399 at tick 300, 0x7a2419c4b68bcb5d at 600, 0xf9d5fd1f5a2940a9 at 1200, identical on gpc21 (i7-11700KF) and deb19 (i5-7500).
- What lockstep costs that is not measured here: a player who joins a battle in progress, or a client that has desynced, needs the whole state sent to it, which is a snapshot encoder and decoder anyway, so lockstep includes the snapshot codec as well as its own; and every client runs the whole sim (1.7 ms p99 a tick single-threaded for 5000 agents on deb19, growing with the battle), where snapshots let a weak client draw. Lockstep also gives up the host's authority over the state: a client that computes differently is a desync, not a wrong picture.
- `std/net` of pomar 0.1.2 has `Conn`/`Listener` (TCP) only; `rg -i udp` over its `std/` and `doc/` finds nothing. UDP here is a C shim (`core/net/c/udp.c`, `#c_source`), exercised by `mise run net:udp`: a command crossed real loopback sockets and decoded as sent on Linux and, in the workflow, over Winsock. The shim reports a datagram longer than the buffer as truncated, treats WSAECONNRESET from an earlier send as nothing on a UDP socket, and checks WSAStartup.
- The link simulator (`core/net/link.pmr`) delays by half the round trip plus or minus jitter per datagram (so they reorder) and drops independently each way. It does not model a bandwidth cap or queue, bursty loss, MTU or fragmentation, the OS socket cost, or clock drift between machines.
- Content the wire cannot carry is refused at load with a reason, through the shared reader: a history over the u8 delta age, a block of agents that cannot fit a datagram at its worst, a field that the position steps cannot number or a unit faster than the velocity steps can say.
- Line to directional melee: here only the avatar's movement is predicted, with the sim's own motion step under the player's inputs, and a miss is worked off over frames. A blow's start, its direction and its hit reaction are not predicted or shown early; they wait for the host (snapshots) or for the tick (lockstep). Whether a swing must show in the frame it is pressed is the deferred directional-melee item's question, and this spike's two models leave it equally open.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the owner sets the s-net bandwidth per player (set in D-SI2UIL3H3IARI4KM)
- [x] learning: friction language `or`/`and` operands that hold a comparison or arithmetic must be parenthesised, and a continuation line may not start with `and`; hit a dozen times, always caught by the compiler with the fix in the message
- [x] learning: toolchain language "stays mut" warnings (deny-warnings) push code into `let x = { let mut a = ...; a }` blocks or per-section helper functions; clean, but it shapes how loops that fill a collection get written
- [x] learning: friction language passing a `*mut` local on needs `mut x` or `&mut x` depending on how the binding was made (`let mut r = &mut a[i]`, `for mut r in &mut a`, `for mut r in mut a`); the messages say which, but the three forms for the same idea cost many compile rounds
- [x] learning: FFI library `std/net` has no UDP; a game that wants datagrams must write its own socket shim
- [x] learning: FFI language `#c_source` plus `#library("ws2_32", only = windows)` made a 114-line BSD/Winsock shim a single-file addition with no build-system change; untested on Windows until the workflow runs
- [x] learning: correctness library the C library's atan2, sin and cos differ between glibc and the Windows runtime for some arguments (sin of 0xbe02b640 is 0xbe025b74 on glibc, 0xbe025b73 on Windows), so a sim that calls them is not bit-identical across the two once orders turn formations to new angles (net hash parted at tick 150); pomar's `std/math` offers nothing that is its own, so the sim carries f64 arithmetic versions (`core/battle/trig.pmr`); the plain sim matched at 15 of 15 checkpoints before and gave no hint of it
- [x] learning: correctness design the sim's floats were bit-identical across two Linux CPUs (11th-gen i7 and 7th-gen i5) after 1200 ticks of 5000 agents: the CPU is not the risk, the C library is
- [x] learning: toolchain design hashes every 25 ticks with and without each input (orders, steering), then the bits of the angle functions' arguments and results, found the divergence in two Windows runs; the way to bisect a cross-platform desync (the flags stay in net-hash; the trace steps do not)
- [x] learning: performance design snapshots of a 5000-agent battle fit 3 Mbit/s per player only with deltas against the client's last confirmed state and a near/far tiering (0.94 Mbit/s mean, 1.51 worst sliding second at 20 Hz); the same state sent whole at 30 Hz is 2.9 at its worst second
- [x] learning: performance design a lockstep of orders is about 31x smaller on the wire (0.03 Mbit/s) but each client must run the whole sim (1.7 ms p99 per tick single threaded on deb19) and an order's delay is set by lead + playout, which has to cover the slowest link: 146 ms of it at 100 ms round trip
- [x] learning: performance design the snapshot encoder's datagrams a second per player spend about 27 % of the bytes on headers (28 B IP/UDP and 16 B of snapshot header) because blocks with different baselines cannot share a datagram; merging them is the next lever
- [x] learning: correctness design a snapshot model's order latency is the sum of its stages (up, tick wait, snapshot wait, down, interpolation) and at 20 Hz with 100 ms interpolation the sum has a p99 of 267 ms; measuring an order as shown at the first acknowledgement made it look 242 ms, so the measure must wait for the ordered formation's own agents
- [x] learning: performance language the arena's lazily committed address space let a 40 s run of eight machines in one process keep every datagram without a free; no allocator tuning was needed
- [x] decision: netcode model for M0, proposed and the owner's call: host-authoritative snapshots at 30 Hz, or at 20 Hz with 66 ms interpolation. Why: it meets the 250 ms order budget (p99 238 and 233 ms against lockstep's 241, 5 ms inside, with nothing to spare at 5 % loss or 200 ms round trip), fits the 3 Mbit/s with room (1.33 mean and 2.15 worst second at 30 Hz), needs no bit-identical floats across machines (the Windows run showed that this costs the sim its use of the C library), and lets a joining or desynced client be served by the codec it needs anyway. Lockstep's one clear win is bandwidth (0.03 against 0.94 to 1.33 Mbit/s a player) and a host that does 0.005 ms a tick; it would be the choice if the budget were a hard 1 Mbit/s or the battles grow far past 5000 agents, at the price of the full-state transfer, every client running the sim, and the float discipline.
- [x] backlog: the snapshot header's size is written in three places (the encoder in core/net/snapshot.pmr, `SNAPSHOT_HEADER_BYTES` in core/net/content.pmr, a literal 16 in bench/net/snapshot_run.pmr); the encoder should own it so the content check and the bench cannot drift
- [x] learning: update L-2WBD3TEPZOA4AU25, which says the digest agrees across platforms despite libm: glibc's sin is one ulp off the Windows runtime's at an argument only orders make, and the sim now uses its own trig
- [x] process: at finalize, correct the lockstep margin in Evidence and in the decision item (9 ms inside at p99, 5 ms at worst), use the 5-seed worst seconds (1.68 Mbit/s a client at 20 Hz, 2.43 at 30 Hz), and set content/net/net.json to the model the owner picks

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-net → slice/s-net (parent U-XXRNP3EOL6VJ6M6X → U-X2R623NFC4KSJKA2)
- 2026-12-19 phase initialize → execute
- 2026-12-19 measurements recorded; Windows hash left to the lead
- 2026-12-19 bench, hash printer, mise tasks and the Windows hash step written
- 2026-12-19 net modules written: link simulator, UDP shim, bit codec, snapshots, lockstep turns, avatar prediction
- 2026-12-19 review fixes begun: wire limits refused at load, Winsock truncation, order shown by the ordered formation's own blocks; Windows hash mismatch under diagnosis
- 2026-12-19 Windows hash parts from Linux from tick 150 with orders (run 50515360677); the sim's sine, cosine and arctangent are now its own arithmetic, awaiting a Windows run
- 2026-12-19 Windows run 50516999967 matches Linux at all net hashes with the sim's own trig; the trace steps removed
- 2026-12-19 orders widened to 108 and pooled over 5 seeds; snapshot order latency measured by the ordered formation's own agents (p99 267 ms, over the budget); evidence and the recommendation rewritten; Windows hash cause found, awaiting the run with the sim's own trig
- 2026-12-19 owner: netcode-model answered snapshots-66ms on drive-calls/2026-12-19c (host-authoritative snapshots at 20 Hz with 66 ms interpolation)
- 2026-12-19 phase execute → finalize
