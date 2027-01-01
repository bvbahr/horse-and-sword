---
created: 2026-12-23
---

# B-QKDGGTMTYRE3N5QP On an old Intel chip the client waits for ever for a frame with near soldiers

## Why
On deb15.lan (Intel HD 4600, Mesa 25.0.7) the client never finishes a frame that shows a soldier near by in the game's usual style: 40 of them at 320x180 gave none in 60 s. The main thread sits in the driver's wait for a timer query (client/render.pmr#gpu_nanos, 330,000 DRM_IOCTL_SYNCOBJ_WAIT calls in 4 s, each returning at once) while the chip idles, which looks like a batch the chip dropped; the kernel's log is closed to us, so a reset is inferred, not seen. With the soldiers' leather drawn as wood the same scene takes 18 ms; skin, cloth, metal or faces changed alone do not help. The leather branch of the blocks' shader is plain arithmetic. That shader is one for all styles and surfaces, 30,000 instructions with 1,075 spilled registers on this chip, so the driver's handling of it is the first suspect. A player with such a chip would see the game freeze without a word.

## Done-when
- The owner has said what the oldest graphics chip is that the game is meant for
- A frame the chip drops ends in a message or a retry, not in an endless wait
- If chips like this one count: near soldiers draw on it in the usual style

## Notes
- Found on 2026-12-23 with the client of bef800d. L-WIQTFDSEZWY7XQXT has the times.
- Ways not tried: a shader for each style, so that the usual one is smaller; asking whether a query is ready before reading it.
- The endless wait is taken up by U-G24VVUOXGXN5S3IL. agent1 may not use deb15.lan's graphics chip (groups render and video), which the rest of this needs.
- 2027-01-01: the second line of Done-when is done, tried with a stand-in (25b77654, D-N4OWCUK2CNFCYQSI). If the owner opens the chip of deb15.lan to agent1 (sheet drive-calls/2027-01-01-crash-words, test-on-the-chip): run the client there offscreen with --shots and --bench on a scene with near soldiers, and see it end after some 20 s with status 1 and the card's name in its output.
