# Plan

No code before stage P2 of U-KP5QYBLBPWI2HXXB is on `campaign-spike` and merged in here (agreed with its lead, 2026-12-30).
Steps 1 to 3 wait on nobody else; 4 needs the sheet; 5 needs an order agreed with that lead for `panels.pmr`, `rows.pmr` and
`view.pmr`.

## Steps
- [ ] 0. Design and plan reviewed by an independent Claude; the owner's sheet out and watched.
- [ ] 1. One list: `battle_skill` on a pack's skill, ranks for people, no cap, no factors; loader, digest, save, bench worlds,
      help page, both packs. Outcomes change only where a cap or a factor did something.
- [ ] 2. Into the battle: people in `BattleSpec` and on its wire, fixture and assignments in `BuiltBattle.build`, the enemy's
      leader too. Proof: a two-player live battle in which host and both clients work out the same attack pace for each body.
- [ ] 3. Out of the battle: the room's count for each seat, `BattleResult.practice`, the one function that raises a score, rank
      steps, the aftermath's record of it, saved and digested. Proof: tests for one who fought, one who stood by, one who fell
      and fought on as a soldier, and saved against uninterrupted.
- [ ] 4. The campaign skill the owner picks: its moment of work, credit for both companies' leaders, its effect past 100.
- [ ] 5. What the player sees: the row for a person's skills and who may know it, the aftermath lines, the skills page, Help.
- [ ] 6. Starting values and pace from the owner's answers, in both packs; the table of scores after so many fights.
- [ ] 7. Budgets on deb38.lan; merge `campaign-spike` in, tests, its lead's yes, merge; the owner's playtest sheet.

## Children
Steps 1 to 3 are one line of work through the same files, so one coder at a time. Step 4 can run beside 3 once 1 is in, and 5
beside 4. Each becomes a task under this slice when it starts, with its own reviewer.

## Verification
- Pace of attack: a live two-player test in `core/campaign_net`, comparing `resolve_skill` on the host with the clients'.
- Credit: tests on the room's count and on `apply_combat_outcome`, with a digest of saved and resumed against uninterrupted.
- Growth without a clamp: a property test that every step is above nought and smaller than the one before, up to 300.
- Packs: the same tests run on `vale_alt`.
- What a seat may know: `core/campaign_net/view_test.pmr` and `campaign_client/picture_test.pmr`.
- Budgets: `stress-big 1000 5000 10` and `bench-net --verify` on deb38.lan.
- Files left alone: `git diff --name-only` of the branch's own commits.
