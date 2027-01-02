---
created: 2027-01-02
---

# B-KTKGS3CMKXVXKQ6D Cavalry of a side that holds a flank back never strikes

## Why
In the scenario where one side holds a flank back (`army_refused_flank`), its horsemen are sent round the other side's flank twice in a battle and never get there. Counted over 45 battles and 90 rides on main as of `7c6cc9ee` with the echelon's branch merged in: the first ride is ended by the plan's own change after about 30 s in every battle, and the second comes so late that the battle ends first. Whoever plays against that plan sees the horsemen ride about and do nothing.

## Done-when
- In most battles of that scenario the horsemen who are sent round a flank strike it, or are not sent
- Rides in the other scenarios strike as often as before

## Notes
- The counts and the tool are on the shelf: companies-keep-their-foe/cavalry/ (`design.md`, `counts/rides-leaves.txt`, `tool/rides.pmr`).
- It belongs to what the plans do when they change, not to the way the riders take.
- After U-A2ZA4Q63V2MYT6BS has landed: it changes the same file.
