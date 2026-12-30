---
created: 2026-12-30
---

# B-VKIASH6IN5WYL5BK A company can be larger than a battle can hold

## Why
`MAX_PARTY_MEN` lets a company grow to 5,000, but the wire of a battle says places in 16 bits, which ends at a field of about 512 m. A review tried equal sides of one troop: 600 a side always fits, 1,000 levies a side does not, and at 5,000 a side 31 of 54 cases are refused. The host then answers `battle_fit_invalid` and the encounter stays open. A pack gets there with larger company numbers, or with a faster pace now that skills rise: a leader in the Vale has 416 men at a Command of 1,000, 600 at 1,460 and 2,016 at 5,000, the most a score may be. At the packs' own pace 10,000 battles of twelve foes, from a start of 1,000, end at 1,217, some 500 men.

## Done-when
- Every company that a pack allows can be fought in a battle, or the loader refuses the pack with a message that says which number is too large.

## Notes
- Found in step 1 of U-QR225ZH2H6TNE3D3 (`core/campaign_net/host.pmr`, `core/campaign_world/encounter.pmr#party_cap_for_person`).
- Two smaller gaps of the same review, neither reachable today: `campaign_client/main.pmr` only warns when the battle's content cannot be loaded for its own host, where `campaign_server/main.pmr` stops; and the Recruit tab does not know the load limit, so in a pack with very heavy loads its "All" would offer more than may be hired.
