---
created: 2026-12-29
---

# B-7D7QM3VCXFDZGQ5N Choose where a small local language model earns its place, and spike the first use

## Why
The owner asked on 2026-12-29 what small local language models could do in the campaign and in battle. They suit work that can wait a second or more and ends in text or in a pick from a fixed list, and nothing that runs for each soldier, each tick or each AI party. Which use is worth its memory, download and upkeep is not known, and nothing has been measured on our hosts.

## Done-when
- The owner has picked a first use, or none, from a dert sheet whose recommendation was independently reviewed
- If a use was picked, a spike reports the model's answer time, memory and effect on the sim and frame gates on the named bench hosts, against limits set before measuring

## Notes
Campaign options:
- Chronicle and rumours: words campaign events (famine, riot, raid) and changes no state. Needs a text UI.
- Lords' letters and talk: words an outcome the rules have already decided. Needs lords and factions, which do not exist yet.
- Free-text diplomacy: reads a player's letter into a typed offer that the rules judge. Needs the same, and typed offers.
- Faction intent: picks one goal from the legal ones every few days. Needs factions, and goals as content.
- Steward: answers questions such as why a town riots, from real stats and rules. Needs a text UI and a state lookup.

Battle options:
- Spoken or typed orders, read into ordinary orders (core/battle/orders.pmr#Order). Fits avatars who give orders (D-4V36OLH2HLC3LFL4). Speech needs a second model, and "wait for my horn" needs conditional orders.
- Enemy commander: picks a persona from content/battle/ai.json while the battle loads, from its history with the player. The existing planner still fights the battle.
- Captains' lines: written in a batch before the battle, and rules choose when each is said.
- After-battle report, told from the recorded outcome. Feeds the chronicle.

With no model shipped: draft names, lines, event text and personas offline, and review them as ordinary content. Works for both.

Constraints:
- The host runs whatever changes state and saves the result as data, so a replay never calls the model again. Reading an order may run on the player's machine, since the host still validates the order.
- A grammar or JSON schema fixes the shape of an answer and not its sense, so the rules still check it. Prompts and schemas are content, and the model never writes rules or effects (D-OXAJUIKOOHG66WDQ).
- General models leak real history and other games' names, so names come from our lists (D-RKB3FDOC64LEBHNY).
- The game plays fully without the model.
- Weights must allow commercial use (D-472JAFC3SW525AZP).

To check, not verified:
- Qwen3.5 0.8B to 4B and Gemma 4 E2B are reported as Apache 2.0, seen only second-hand: read the model cards.
- At 4 bits a 1B model is estimated at 0.7 GB and a 4B at 2.5 GB. No speed was found for hardware like ours.
- Steam is reported to ask for disclosure of live-generated content and its guardrails: read Valve's own text.

Sources: https://developer.nvidia.com/ace (Total War: PHARAOH's on-device advisor, the closest precedent found), https://raw.github.com/ggerganov/llama.cpp/master/./grammars/README.md, https://en.wikipedia.org/wiki/Gemma_(language_model), https://www.promptquorum.com/local-llms/small-local-llm-models, https://pcgamer.com/valve-updates-its-steam-policy-on-ai-so-it-can-release-the-vast-majority-of-games-that-use-it
