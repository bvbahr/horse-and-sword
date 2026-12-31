#!/usr/bin/env python3
"""M vs N observer-only combat fixture runner for Horse & Sword.

Builds an ephemeral overlay content directory under /scratch/$USER/horse-and-sword/
so any combination of M vs N fighters, Model C skills, equipment sets or custom
item loadouts, per-actor AI brains, and A/B cadence curves can be watched live
in the 3D observer client (0 seated players) or measured across N headless trials
via bench-battle --trials, without mutating shipped repo content.
"""

from __future__ import annotations

import argparse
import copy
import json
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
BASE_CONTENT = REPO_ROOT / "content"

CADENCE_PRESETS: dict[str, dict[str, float]] = {
    "current": {},
    # What was shipped before the owner asked for a stronger difference, to compare with.
    "gentle": {
        "slow_at_zero": 1.40,
        "min_multiplier": 0.50,
        "half_gain_above_neutral": 60.0,
    },
}

# Built-in named skill profiles. "auto" applies the rank to whichever weapon proficiency
# the fighter actually wields (so swordsman:veteran gets sword=master and spearman:veteran
# gets spear=master). Explicit weapon profiles (spear_veteran, sword_veteran) test transfer.
SKILL_PRESETS: dict[str, dict[str, Any] | None] = {
    "neutral": None,
    "novice": {"broad": 15.0, "auto_rank": "untried", "profs": {}},
    "levy": {"broad": 30.0, "auto_rank": "novice", "profs": {}},
    "retainer": {"broad": 65.0, "auto_rank": "skilled", "profs": {}},
    "veteran": {"broad": 90.0, "auto_rank": "master", "profs": {}},
    "master": {"broad": 135.0, "auto_rank": "master", "profs": {}},
    "over100": {"broad": 135.0, "auto_rank": "master", "profs": {}},
    "spear_veteran": {"broad": 90.0, "auto_rank": None, "profs": {"spear": "master"}},
    "sword_veteran": {"broad": 90.0, "auto_rank": None, "profs": {"sword": "master"}},
    "lance_veteran": {"broad": 90.0, "auto_rank": None, "profs": {"lance": "master"}},
}

FIGHT_PRESETS: dict[str, dict[str, Any]] = {
    "1v1": {
        "desc": "Base 1v1: veteran swordsman vs novice swordsman (identical kit & brain)",
        "west": ["swordsman:veteran"],
        "east": ["swordsman:novice"],
    },
    "2v1": {
        "desc": "2v1: two novice swordsmen vs one veteran swordsman",
        "west": ["swordsman:novice*2"],
        "east": ["swordsman:veteran"],
    },
    "1v2": {
        "desc": "1v2: one veteran swordsman vs two novice swordsmen",
        "west": ["swordsman:veteran"],
        "east": ["swordsman:novice*2"],
    },
    "2v2": {
        "desc": "2v2 mixed kit, skills & brains: guard+spearman vs rabble-brain swordsman+bare duelist",
        "west": ["household_guard:veteran", "spearman/cap:veteran"],
        "east": ["swordsman:novice@rabble_mob", "swordsman_bare:neutral@bare_duelist"],
    },
    "brains": {
        "desc": "Brain isolation 1v1: identical neutral swordsmen, guard_duelist vs rabble_mob",
        "west": ["swordsman:neutral@guard_duelist"],
        "east": ["swordsman:neutral@rabble_mob"],
    },
    "equipment": {
        "desc": "Equipment isolation 1v1: identical neutral skill & retainer_sword brain, household_guard vs swordsman_bare",
        "west": ["household_guard:neutral@retainer_sword"],
        "east": ["swordsman_bare:neutral@retainer_sword"],
    },
    "transfer": {
        "desc": "Cross-weapon transfer 1v1: unfamiliar spear-veteran on sword vs familiar sword-veteran",
        "west": ["swordsman:spear_veteran"],
        "east": ["swordsman:veteran"],
    },
    "over100": {
        "desc": "Over-100 scaling 1v1: blade master (135) vs veteran (90) on identical swordsman kit",
        "west": ["swordsman:over100"],
        "east": ["swordsman:veteran"],
    },
    "cavalry": {
        "desc": "Mounted vs foot 1v2: veteran horseman vs two neutral spearmen",
        "west": ["horseman:veteran"],
        "east": ["spearman/cap:neutral*2"],
        "dist": 26.0,
    },
}

WEST_BANNERS = [
    "tusk-sprig",
    "tusk-tower",
    "tusk-spur",
    "tusk-key",
    "tusk-crescent",
    "tusk-wheel",
    "tusk-acorn",
    "tusk-bell",
    "tusk-horseshoe",
    "tusk-fish",
]

EAST_BANNERS = [
    "tern-sprig",
    "tern-tower",
    "tern-spur",
    "tern-key",
    "tern-crescent",
    "tern-wheel",
    "tern-acorn",
    "tern-bell",
    "tern-horseshoe",
    "tern-fish",
]


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)
        fh.write("\n")


class Catalog:
    def __init__(self, content_dir: Path) -> None:
        battle = content_dir / "battle"
        render = content_dir / "render"
        self.items_doc = load_json(battle / "items.json")
        self.quality_doc = load_json(battle / "quality.json")
        self.units_doc = load_json(battle / "units.json")
        self.brains_doc = load_json(battle / "brains.json")
        self.skills_doc = load_json(battle / "skills.json")
        self.drills_doc = load_json(battle / "drills.json")
        self.formations_doc = load_json(battle / "formations.json")
        self.tuning_doc = load_json(battle / "tuning.json")
        self.render_units_doc = load_json(render / "units.json")
        self.banners_doc = load_json(render / "banners.json")

        self.items = {row["id"]: row for row in self.items_doc["items"]}
        self.grades = {row["id"]: float(row["factor"]) for row in self.quality_doc["grades"]}
        self.units = {row["id"]: row for row in self.units_doc["units"]}
        self.brains = {row["id"]: row for row in self.brains_doc["brains"]}
        self.drills = {row["id"]: row for row in self.drills_doc["drills"]}
        self.formations = {row["id"]: row for row in self.formations_doc["formations"]}
        self.ranks = {row["id"]: float(row["factor"]) for row in self.skills_doc["ranks"]}
        self.proficiencies = {row["id"] for row in self.skills_doc["proficiencies"]}
        self.weapon_to_prof = {row["weapon"]: row["proficiency"] for row in self.skills_doc["weapons"]}
        self.render_units = {row["unit"]: row for row in self.render_units_doc["units"]}
        self.tick_hz = int(self.tuning_doc["tick_hz"])


def parse_skill_spec(spec: str | None, cat: Catalog) -> dict[str, Any] | None:
    if spec is None or spec == "" or spec == "neutral":
        return None
    if spec in SKILL_PRESETS:
        preset = SKILL_PRESETS[spec]
        if preset is None:
            return None
        return {
            "label": spec,
            "broad": float(preset["broad"]),
            "auto_rank": preset["auto_rank"],
            "profs": dict(preset["profs"]),
        }
    if "/" not in spec:
        raise ValueError(
            f"unknown skill '{spec}' (use a preset: {', '.join(SKILL_PRESETS)} or <score>/<rank> e.g. 90/master or 90/spear=master+sword=novice)"
        )
    broad_str, prof_part = spec.split("/", 1)
    try:
        broad = float(broad_str)
    except ValueError as exc:
        raise ValueError(f"invalid skill score '{broad_str}' in '{spec}'") from exc
    if broad < 0.0:
        raise ValueError(f"skill score must be >= 0, got {broad} in '{spec}'")

    if "=" not in prof_part:
        if prof_part not in cat.ranks:
            raise ValueError(f"unknown rank '{prof_part}' in '{spec}' (valid: {', '.join(cat.ranks)})")
        return {
            "label": spec,
            "broad": broad,
            "auto_rank": prof_part,
            "profs": {},
        }

    profs: dict[str, str] = {}
    for pair in prof_part.split("+"):
        if "=" not in pair:
            raise ValueError(f"expected <prof>=<rank> in '{spec}', got '{pair}'")
        prof_id, rank_id = pair.split("=", 1)
        if prof_id not in cat.proficiencies:
            raise ValueError(f"unknown proficiency '{prof_id}' in '{spec}' (valid: {', '.join(sorted(cat.proficiencies))})")
        if rank_id not in cat.ranks:
            raise ValueError(f"unknown rank '{rank_id}' in '{spec}' (valid: {', '.join(cat.ranks)})")
        profs[prof_id] = rank_id
    return {
        "label": spec,
        "broad": broad,
        "auto_rank": None,
        "profs": profs,
    }


def parse_items_loadout(expr: str, cat: Catalog) -> dict[str, Any]:
    """Parses `items=<item>[:<grade>][+<item>[:<grade>]...][+hp=<N>][+speed=<N>]`."""
    body = expr[len("items=") :]
    if not body:
        raise ValueError("empty items= loadout")
    item_entries: list[dict[str, str]] = []
    seen_slots: set[str] = set()
    health: float | None = None
    max_speed: float | None = None
    weapon_item: dict[str, Any] | None = None
    has_shield = False
    has_horse = False

    for part in body.split("+"):
        if not part:
            continue
        if part.startswith("hp="):
            health = float(part[3:])
            if health <= 0.0:
                raise ValueError(f"hp must be > 0, got {health}")
            continue
        if part.startswith("speed="):
            max_speed = float(part[6:])
            if max_speed <= 0.0:
                raise ValueError(f"speed must be > 0, got {max_speed}")
            continue
        if ":" in part:
            item_id, grade = part.split(":", 1)
            if grade not in cat.grades:
                raise ValueError(f"unknown item grade '{grade}' in '{part}' (valid: {', '.join(cat.grades)})")
        else:
            item_id, grade = part, None
        if item_id not in cat.items:
            raise ValueError(f"unknown item '{item_id}' (valid: {', '.join(cat.items)})")
        meta = cat.items[item_id]
        slot = meta["slot"]
        if slot in seen_slots:
            raise ValueError(f"duplicate item slot '{slot}' in '{expr}'")
        seen_slots.add(slot)
        entry: dict[str, str] = {"item": item_id}
        if grade is not None:
            entry["quality"] = grade
        item_entries.append(entry)
        if slot == "weapon":
            weapon_item = meta
        elif slot == "shield":
            has_shield = True
        elif slot == "horse":
            has_horse = True

    if weapon_item is None:
        raise ValueError(f"custom loadout '{expr}' must include a weapon item")
    wields = weapon_item["wields"]
    if has_horse and wields != "lance":
        raise ValueError(f"mounted custom loadout '{expr}' must wield a lance (got '{wields}')")
    if not has_horse and wields == "lance":
        raise ValueError(f"lance loadout '{expr}' requires 'courser'")
    if has_horse and max_speed is not None:
        raise ValueError(f"mounted loadout '{expr}' gets speed from courser (omit +speed=)")

    return {
        "items": item_entries,
        "wields": wields,
        "weapon_id": weapon_item["id"],
        "has_shield": has_shield,
        "has_horse": has_horse,
        "health": health if health is not None else (160.0 if has_horse else 120.0),
        "max_speed": max_speed if max_speed is not None else 3.6,
    }


def parse_fighter_token(token: str, cat: Catalog) -> dict[str, Any]:
    raw = token.strip()
    if not raw:
        raise ValueError("empty fighter token")

    count = 1
    if "*" in raw:
        raw, count_str = raw.rsplit("*", 1)
        try:
            count = int(count_str)
        except ValueError as exc:
            raise ValueError(f"invalid repeat count '*{count_str}' in '{token}'") from exc
        if count < 1:
            raise ValueError(f"repeat count must be >= 1 in '{token}'")

    brain: str | None = None
    if "@" in raw:
        raw, brain = raw.rsplit("@", 1)
        if brain not in cat.brains:
            raise ValueError(f"unknown brain '{brain}' in '{token}' (valid: {', '.join(cat.brains)})")

    skill_str: str | None = None
    if raw.startswith("items="):
        # Split on the LAST ':' ONLY if it is NOT an item grade (worn/sound/prized) inside items=...
        # Item grades appear right before '+' or end-of-items; skills are either a preset name or contain '/'.
        # Even cleaner: scan from left across '+' segments; any ':' AFTER the last item token is the skill.
        # Specifically: in `items=arming_sword:prized+round_shield:veteran`, the last '+' segment is
        # `round_shield:veteran` -> `veteran` is not a grade -> skill! If a single item has both grade and skill
        # like `items=arming_sword:prized:veteran`, split the tail segment on ':'.
        plus_parts = raw.split("+")
        last_seg = plus_parts[-1]
        if last_seg.startswith("items="):
            head_prefix = "items="
            seg_body = last_seg[len("items=") :]
        else:
            head_prefix = ""
            seg_body = last_seg
        colon_parts = seg_body.split(":")
        if len(colon_parts) == 3:
            plus_parts[-1] = head_prefix + colon_parts[0] + ":" + colon_parts[1]
            skill_str = colon_parts[2]
        elif len(colon_parts) == 2 and colon_parts[1] not in cat.grades:
            plus_parts[-1] = head_prefix + colon_parts[0]
            skill_str = colon_parts[1]
        elif len(colon_parts) > 3:
            raise ValueError(f"too many ':' separators in '{token}'")
        kit_part = "+".join(plus_parts)
    else:
        if ":" in raw:
            kit_part, skill_str = raw.split(":", 1)
        else:
            kit_part = raw

    skill = parse_skill_spec(skill_str, cat)

    if kit_part.startswith("items="):
        loadout = parse_items_loadout(kit_part, cat)
        return {
            "kind": "custom",
            "kit_label": kit_part,
            "loadout": loadout,
            "skill": skill,
            "brain": brain,
            "count": count,
        }

    unit_id = kit_part
    pinned_set: str | None = None
    if "/" in kit_part:
        unit_id, pinned_set = kit_part.split("/", 1)
    if unit_id not in cat.units:
        raise ValueError(
            f"unknown unit '{unit_id}' in '{token}' (valid: {', '.join(cat.units)}, or items=...)"
        )
    unit_def = cat.units[unit_id]
    if pinned_set is not None:
        valid_sets = [row["id"] for row in unit_def["sets"]]
        if pinned_set not in valid_sets:
            raise ValueError(
                f"unit '{unit_id}' has no set '{pinned_set}' (valid sets: {', '.join(valid_sets)})"
            )
    return {
        "kind": "unit",
        "kit_label": kit_part,
        "unit": unit_id,
        "set": pinned_set,
        "skill": skill,
        "brain": brain,
        "count": count,
    }


def expand_side_specs(raw_specs: list[str], cat: Catalog) -> list[dict[str, Any]]:
    fighters: list[dict[str, Any]] = []
    for chunk in raw_specs:
        for tok in chunk.split(","):
            tok = tok.strip()
            if tok:
                fighters.append(parse_fighter_token(tok, cat))
    if not fighters:
        raise ValueError("side must have at least one fighter")
    return fighters


def custom_rig_info(loadout: dict[str, Any]) -> dict[str, Any]:
    wields = loadout["wields"]
    has_shield = loadout["has_shield"]
    has_horse = loadout["has_horse"]
    item_ids = {entry["item"] for entry in loadout["items"]}

    if has_horse:
        return {
            "standing_body": "horse",
            "bearer_body": "horse_standard",
            "avatar_body": "horse_captain",
            "bearer_items": [
                {"item": "lance"},
                {"item": "courser"},
                {"item": "mail_coat"},
                {"item": "iron_cap"},
                {"item": "short_cape"},
            ],
            "default_brain": "shock_cavalry",
            "default_drill": "cavalry_wing",
            "default_formation": "wing",
        }
    if wields in ("sword", "club"):
        if has_shield:
            body = "household_guard" if ("long_mail" in item_ids or "gilt_helm" in item_ids) else "swordsman"
            return {
                "standing_body": body,
                "bearer_body": "standard_bearer",
                "avatar_body": "swordsman_captain",
                "bearer_items": [
                    {"item": "arming_sword"},
                    {"item": "mail_coat"},
                    {"item": "iron_cap"},
                    {"item": "short_cape"},
                ],
                "default_brain": "retainer_sword",
                "default_drill": "brawl",
                "default_formation": "block",
            }
        return {
            "standing_body": "swordsman_bare",
            "bearer_body": "standard_bearer",
            "avatar_body": "swordsman_bare_captain",
            "bearer_items": [
                {"item": "arming_sword"},
                {"item": "mail_coat"},
                {"item": "iron_cap"},
                {"item": "short_cape"},
            ],
            "default_brain": "bare_duelist",
            "default_drill": "brawl",
            "default_formation": "block",
        }
    if wields == "spear":
        if has_shield:
            if "hood" in item_ids:
                body = "spearman_hood"
            elif "long_cloak" in item_ids:
                body = "spearman_cloak"
            else:
                body = "spearman"
            return {
                "standing_body": body,
                "bearer_body": "spearman_standard",
                "avatar_body": "spearman_captain",
                "bearer_items": [
                    {"item": "felt_cap"},
                    {"item": "short_cape"},
                    {"item": "arming_sword", "quality": "worn"},
                ],
                "default_brain": "levy_spear",
                "default_drill": "brawl",
                "default_formation": "block",
            }
        body = "rabble_fork" if "hay_fork" in item_ids else "rabble_spear"
        return {
            "standing_body": body,
            "bearer_body": "rabble_standard",
            "avatar_body": "rabble_captain",
            "bearer_items": [
                {"item": "headcloth"},
                {"item": "cudgel", "quality": "worn"},
            ],
            "default_brain": "rabble_mob",
            "default_drill": "brawl",
            "default_formation": "block",
        }
    raise ValueError(f"unsupported weapon class '{wields}' for custom render rig")


def weapon_info_of_unit(unit_def: dict[str, Any], cat: Catalog) -> tuple[str, int, bool]:
    """Returns (wields, base_cooldown_ticks, mounted) from the unit's first set."""
    items_list = unit_def["sets"][0]["items"]
    wields = "sword"
    base_cd_s = 1.4
    mounted = False
    for entry in items_list:
        meta = cat.items[entry["item"]]
        if meta["slot"] == "weapon":
            wields = meta["wields"]
            base_cd_s = float(meta["cooldown"])
        elif meta["slot"] == "horse":
            mounted = True
    base_ticks = max(1, int(round(base_cd_s * cat.tick_hz)))
    return wields, base_ticks, mounted


def resolve_cadence_preview(
    skill: dict[str, Any] | None,
    wields: str,
    base_ticks: int,
    cadence: dict[str, float],
    cat: Catalog,
) -> tuple[float, float, int]:
    if skill is None:
        return float(cadence["neutral_applied"]), 1.0, base_ticks
    prof_id = cat.weapon_to_prof.get(wields, wields)
    default_rank = cat.skills_doc["default_rank"]
    if prof_id in skill["profs"]:
        rank_id = skill["profs"][prof_id]
    elif skill["auto_rank"] is not None:
        rank_id = skill["auto_rank"]
    else:
        rank_id = default_rank
    factor = cat.ranks[rank_id]
    applied = float(skill["broad"]) * factor
    neutral = float(cadence["neutral_applied"])
    slow_at_zero = float(cadence["slow_at_zero"])
    min_mult = float(cadence["min_multiplier"])
    half_gain = float(cadence["half_gain_above_neutral"])
    if applied <= neutral:
        mult = 1.0 + (slow_at_zero - 1.0) * ((neutral - applied) / neutral)
    else:
        over = applied - neutral
        mult = min_mult + (1.0 - min_mult) * (half_gain / (half_gain + over))
    cd = max(1, int(round(base_ticks * mult)))
    return applied, mult, cd


def build_config_from_args(args: argparse.Namespace, cat: Catalog) -> dict[str, Any]:
    if args.config:
        cfg = load_json(Path(args.config))
        # Allow CLI overrides on top of loaded JSON config.
        if args.seed is not None:
            cfg["seed"] = args.seed
        if args.dist is not None:
            cfg["dist"] = args.dist
        if args.spacing is not None:
            cfg["spacing"] = args.spacing
        if args.unkillable:
            cfg["unkillable"] = True
        if args.cadence is not None:
            cfg["cadence"] = args.cadence
        if args.slow_at_zero is not None:
            cfg.setdefault("cadence_overrides", {})["slow_at_zero"] = args.slow_at_zero
        if args.min_mult is not None:
            cfg.setdefault("cadence_overrides", {})["min_multiplier"] = args.min_mult
        if args.half_gain is not None:
            cfg.setdefault("cadence_overrides", {})["half_gain_above_neutral"] = args.half_gain
        return cfg

    preset_name = args.preset or "1v1"
    if preset_name not in FIGHT_PRESETS:
        raise ValueError(f"unknown preset '{preset_name}' (valid: {', '.join(FIGHT_PRESETS)}, list)")
    preset = FIGHT_PRESETS[preset_name]

    west_raw = args.west if args.west else list(preset["west"])
    east_raw = args.east if args.east else list(preset["east"])
    west_fighters = expand_side_specs(west_raw, cat)
    east_fighters = expand_side_specs(east_raw, cat)

    cadence_overrides: dict[str, float] = {}
    if args.slow_at_zero is not None:
        cadence_overrides["slow_at_zero"] = args.slow_at_zero
    if args.min_mult is not None:
        cadence_overrides["min_multiplier"] = args.min_mult
    if args.half_gain is not None:
        cadence_overrides["half_gain_above_neutral"] = args.half_gain

    cfg: dict[str, Any] = {
        "name": preset_name if (not args.west and not args.east) else "custom",
        "seed": args.seed if args.seed is not None else 20261222,
        "unkillable": bool(args.unkillable),
        "dist": args.dist if args.dist is not None else preset.get("dist"),
        "spacing": args.spacing if args.spacing is not None else 2.4,
        "drill": args.drill,
        "formation": args.formation,
        "cadence": args.cadence or "current",
        "cadence_overrides": cadence_overrides,
        "west": west_fighters,
        "east": east_fighters,
    }
    return cfg


def materialize_overlay(cfg: dict[str, Any], cat: Catalog, overlay_root: Path) -> tuple[str, list[str]]:
    content_out = overlay_root / "content"
    battle_out = content_out / "battle"
    render_out = content_out / "render"
    battle_out.mkdir(parents=True, exist_ok=True)
    render_out.mkdir(parents=True, exist_ok=True)

    # Symlink content/net untouched.
    os.symlink(BASE_CONTENT / "net", content_out / "net")

    # Symlink unchanged battle files.
    for child in (BASE_CONTENT / "battle").iterdir():
        if child.name in ("units.json", "skills.json", "scenarios", "skill_fixtures"):
            continue
        os.symlink(child, battle_out / child.name)
    (battle_out / "scenarios").mkdir()
    (battle_out / "skill_fixtures").mkdir()
    for child in (BASE_CONTENT / "battle" / "skill_fixtures").iterdir():
        os.symlink(child, battle_out / "skill_fixtures" / child.name)

    # Symlink unchanged render files.
    for child in (BASE_CONTENT / "render").iterdir():
        if child.name in ("units.json", "banners.json", "scenarios"):
            continue
        os.symlink(child, render_out / child.name)
    (render_out / "scenarios").mkdir()

    # Skills document with optional cadence overrides.
    skills_doc = copy.deepcopy(cat.skills_doc)
    cadence_name = cfg.get("cadence", "current")
    if cadence_name not in CADENCE_PRESETS:
        raise ValueError(f"unknown cadence preset '{cadence_name}' (valid: {', '.join(CADENCE_PRESETS)})")
    for key, val in CADENCE_PRESETS[cadence_name].items():
        skills_doc["cadence"][key] = val
    for key, val in (cfg.get("cadence_overrides") or {}).items():
        skills_doc["cadence"][key] = float(val)
    write_json(battle_out / "skills.json", skills_doc)

    # Units + render units (clone shipped lists, append synthesized pinned-set / custom-loadout units).
    units_doc = copy.deepcopy(cat.units_doc)
    render_units_doc = copy.deepcopy(cat.render_units_doc)
    synth_cache: dict[str, tuple[str, dict[str, Any]]] = {}

    def ensure_unit(spec: dict[str, Any]) -> tuple[str, dict[str, Any]]:
        if spec["kind"] == "unit" and not spec.get("set"):
            uid = spec["unit"]
            return uid, cat.units[uid]
        if spec["kind"] == "unit":
            uid = spec["unit"]
            set_id = spec["set"]
            cache_key = f"set:{uid}/{set_id}"
            if cache_key in synth_cache:
                return synth_cache[cache_key]
            base_u = copy.deepcopy(cat.units[uid])
            chosen_set = next(row for row in base_u["sets"] if row["id"] == set_id)
            synth_id = f"obs_{uid}_{set_id}"
            base_u["id"] = synth_id
            base_u["sets"] = [chosen_set]
            units_doc["units"].append(base_u)

            base_ru = copy.deepcopy(cat.render_units[uid])
            chosen_body = next(row for row in base_ru["standing"] if row["set"] == set_id)
            base_ru["unit"] = synth_id
            base_ru["standing"] = [chosen_body]
            render_units_doc["units"].append(base_ru)
            synth_cache[cache_key] = (synth_id, base_u)
            return synth_id, base_u

        # Custom items=... loadout
        loadout = spec["loadout"]
        cache_key = "custom:" + json.dumps(loadout, sort_keys=True)
        if cache_key in synth_cache:
            return synth_cache[cache_key]
        rig = custom_rig_info(loadout)
        synth_id = f"obs_custom_{len(synth_cache)}"
        unit_obj: dict[str, Any] = {
            "id": synth_id,
            "drill": rig["default_drill"],
            "brain": rig["default_brain"],
            "health": float(loadout["health"]),
            "captain": copy.deepcopy(loadout["items"]),
            "bearer": copy.deepcopy(rig["bearer_items"]),
            "sets": [{"id": "kit", "items": copy.deepcopy(loadout["items"])}],
        }
        if not loadout["has_horse"]:
            unit_obj["radius"] = 0.4
            unit_obj["max_speed"] = float(loadout["max_speed"])
            unit_obj["max_accel"] = 16.0
        units_doc["units"].append(unit_obj)

        render_units_doc["units"].append(
            {
                "unit": synth_id,
                "standing": [{"set": "kit", "body": rig["standing_body"]}],
                "bearer": rig["bearer_body"],
                "avatar": rig["avatar_body"],
            }
        )
        synth_cache[cache_key] = (synth_id, unit_obj)
        return synth_id, unit_obj

    # Resolve all fighters on both sides, determine if any is mounted for default separation.
    resolved_sides: dict[str, list[tuple[dict[str, Any], str, dict[str, Any], str, int, bool]]] = {
        "west": [],
        "east": [],
    }
    any_mounted = False
    for side_name in ("west", "east"):
        for spec in cfg[side_name]:
            unit_id, unit_def = ensure_unit(spec)
            wields, base_ticks, mounted = weapon_info_of_unit(unit_def, cat)
            if mounted:
                any_mounted = True
            # Validate brain vs mounted constraint early for clear error messages.
            brain_id = spec.get("brain") or unit_def["brain"]
            brain_style = cat.brains[brain_id]["style"]
            if mounted and brain_style != "shock_cavalry":
                raise ValueError(f"mounted fighter '{spec['kit_label']}' must use brain 'shock_cavalry' (got '{brain_id}')")
            if not mounted and brain_style == "shock_cavalry":
                raise ValueError(f"foot fighter '{spec['kit_label']}' cannot use mounted brain '{brain_id}'")
            resolved_sides[side_name].append((spec, unit_id, unit_def, wields, base_ticks, mounted))

    write_json(battle_out / "units.json", units_doc)
    write_json(render_out / "units.json", render_units_doc)

    # Field geometry & placement.
    dist = float(cfg["dist"]) if cfg.get("dist") is not None else (26.0 if any_mounted else 12.0)
    spacing = float(cfg.get("spacing", 2.4))
    width = max(400.0, dist + 160.0)
    height = 320.0
    mid_x = width * 0.5
    mid_y = height * 0.5

    people: list[dict[str, Any]] = []
    assignments: list[dict[str, Any]] = []
    banner_entries: list[dict[str, str]] = []
    sides_json: list[dict[str, Any]] = []
    summary_lines: list[str] = []

    cad = skills_doc["cadence"]
    summary_lines.append(
        f"cadence ({cadence_name}): neutral={cad['neutral_applied']:.1f}, slow_at_zero={cad['slow_at_zero']:.2f}, "
        f"min_mult={cad['min_multiplier']:.2f}, half_gain={cad['half_gain_above_neutral']:.1f}"
    )

    for side_idx, side_name in enumerate(("west", "east")):
        entries = resolved_sides[side_name]
        total_actors = sum(int(item[0].get("count", 1)) for item in entries)
        # Keep 1-man groups when <= 64 actors/side so every fighter acts independently with zero standard bearer override.
        split_single = total_actors <= 64
        expanded: list[tuple[dict[str, Any], str, dict[str, Any], str, int, bool, int]] = []
        if split_single:
            for spec, uid, udef, wields, base_t, mounted in entries:
                for _ in range(int(spec.get("count", 1))):
                    expanded.append((spec, uid, udef, wields, base_t, mounted, 1))
        else:
            if len(entries) > 64:
                raise ValueError(f"side '{side_name}' has {len(entries)} groups, exceeding engine cap 64")
            for spec, uid, udef, wields, base_t, mounted in entries:
                expanded.append((spec, uid, udef, wields, base_t, mounted, int(spec.get("count", 1))))

        groups: list[dict[str, Any]] = []
        group_count = len(expanded)
        x_pos = (mid_x - dist * 0.5) if side_idx == 0 else (mid_x + dist * 0.5)
        heading = 0.0 if side_idx == 0 else 180.0
        palette = WEST_BANNERS if side_idx == 0 else EAST_BANNERS

        for g_idx, (spec, uid, udef, wields, base_t, mounted, cnt) in enumerate(expanded):
            gid = f"{side_name}-{g_idx + 1}"
            y_off = (g_idx - (group_count - 1) * 0.5) * spacing
            y_pos = max(10.0, min(height - 10.0, mid_y + y_off))
            drill = cfg.get("drill") or ("cavalry_wing" if mounted else "brawl")
            formation = cfg.get("formation") or ("wing" if mounted else "block")
            if drill not in cat.drills:
                raise ValueError(f"unknown drill '{drill}' (valid: {', '.join(cat.drills)})")
            if formation not in cat.formations:
                raise ValueError(f"unknown formation '{formation}' (valid: {', '.join(cat.formations)})")

            grp: dict[str, Any] = {
                "id": gid,
                "formation": formation,
                "drill": drill,
                "unit": uid,
                "count": cnt,
                "x": round(x_pos, 3),
                "y": round(y_pos, 3),
                "heading": heading,
            }
            if spec.get("brain"):
                grp["brain"] = spec["brain"]
            groups.append(grp)
            banner_entries.append({"formation": gid, "banner": palette[g_idx % len(palette)]})

            eff_brain = spec.get("brain") or udef["brain"]
            skill = spec.get("skill")
            applied, mult, cd_t = resolve_cadence_preview(skill, wields, base_t, cad, cat)
            skill_lbl = skill["label"] if skill else "neutral"
            cnt_tag = f" x{cnt}" if cnt > 1 else ""
            summary_lines.append(
                f"  [{side_name}] {gid}{cnt_tag}: kit={spec['kit_label']} brain={eff_brain} skill={skill_lbl} "
                f"-> applied={applied:.1f} mult={mult:.3f} cd={cd_t}t ({cd_t / cat.tick_hz:.2f}s vs base {base_t}t)"
            )

            if skill is not None:
                prof_map: dict[str, str] = dict(skill["profs"])
                if skill["auto_rank"] is not None:
                    w_prof = cat.weapon_to_prof.get(wields, wields)
                    prof_map.setdefault(w_prof, skill["auto_rank"])
                for member_idx in range(cnt):
                    pid = f"{gid}_{skill_lbl.replace('/', '_').replace('=', '_').replace('+', '_')}"
                    if cnt > 1:
                        pid = f"{pid}_m{member_idx}"
                    people.append(
                        {
                            "id": pid,
                            "skills": [{"skill": "one_handed", "score": float(skill["broad"])}],
                            "proficiencies": [
                                {"proficiency": p_id, "rank": r_id} for p_id, r_id in sorted(prof_map.items())
                            ],
                        }
                    )
                    assignments.append({"group": gid, "member": member_idx, "person": pid})

        sides_json.append({"id": side_name, "groups": groups})

    scenario_name = "observe_custom"
    scenario_doc: dict[str, Any] = {
        "seed": int(cfg.get("seed", 20261222)),
        "unkillable": bool(cfg.get("unkillable", False)),
        "field": {"width": width, "height": height},
        "sides": sides_json,
    }
    if people:
        write_json(battle_out / "skill_fixtures" / "observe_people.json", {"people": people})
        scenario_doc["skills"] = {
            "fixture": "observe_people",
            "assignments": assignments,
        }
    write_json(battle_out / "scenarios" / f"{scenario_name}.json", scenario_doc)

    render_scen = {
        "feed": "battle",
        "battle": {"scenario": scenario_name},
        "camera": "follow_avatar",
    }
    write_json(render_out / "scenarios" / f"{scenario_name}.json", render_scen)

    banners_doc = copy.deepcopy(cat.banners_doc)
    banners_doc["battles"].append({"scenario": scenario_name, "formations": banner_entries})
    write_json(render_out / "banners.json", banners_doc)

    return scenario_name, summary_lines


def print_listing(cat: Catalog) -> None:
    print("Presets (mise run run:observe -- [preset] [options]):")
    for name, info in FIGHT_PRESETS.items():
        w = ",".join(info["west"])
        e = ",".join(info["east"])
        print(f"  {name:<11} {info['desc']}")
        print(f"              west={w}  vs  east={e}")
    print("\nFighter spec syntax (--west / --east, comma-separated or repeatable):")
    print("  <unit>[/<set>][:<skill>][@<brain>][*<count>]")
    print("  items=<item>[:<grade>][+<item>...][+hp=<N>][+speed=<N>][:<skill>][@<brain>][*<count>]")
    print("\nShipped units (and sets):")
    for unit in cat.units_doc["units"]:
        sets = ", ".join(s["id"] for s in unit["sets"])
        print(f"  {unit['id']:<16} brain={unit['brain']:<15} hp={unit['health']:<5.0f} sets=[{sets}]")
    print("\nBrains (--west ...@<brain>):")
    for brain in cat.brains_doc["brains"]:
        print(f"  {brain['id']:<16} style={brain['style']:<14} read={brain['read_chance']:.2f} feint={brain['feint_chance']:.2f} riposte={brain['riposte_window_ms']}ms")
    print("\nSkill presets (or inline <score>/<rank> or <score>/<prof>=<rank>+<prof>=<rank>):")
    print("  " + ", ".join(SKILL_PRESETS.keys()))
    print("  ranks: " + ", ".join(f"{r['id']}({r['factor']:.2f})" for r in cat.skills_doc["ranks"]))
    print("\nItems (grades: " + ", ".join(f"{g['id']}({g['factor']:.1f}x)" for g in cat.quality_doc["grades"]) + "):")
    by_slot: dict[str, list[str]] = {}
    for item in cat.items_doc["items"]:
        by_slot.setdefault(item["slot"], []).append(item["id"])
    for slot, ids in by_slot.items():
        print(f"  {slot:<8} {', '.join(ids)}")
    print("\nCadence presets (--cadence): current, gentle (or --slow-at-zero / --min-mult / --half-gain)")
    print("Observer keys: WASD/Space/C fly, Mouse look, Left Alt cursor, P pause, -/= speed, R replay, N next seed, T recenter")


def parse_cli(argv: list[str]) -> tuple[argparse.Namespace, list[str]]:
    extra: list[str] = []
    if "--" in argv:
        idx = argv.index("--")
        extra = argv[idx + 1 :]
        argv = argv[:idx]

    parser = argparse.ArgumentParser(
        prog="mise run run:observe --",
        description="Observer-only M vs N fight fixture (0 players) with custom skills, equipment, brains, and cadence A/B.",
    )
    parser.add_argument("preset", nargs="?", default=None, help="Named preset (1v1, 2v1, 1v2, 2v2, brains, equipment, transfer, over100, cavalry, or list)")
    parser.add_argument("--west", action="append", default=[], help="West side fighters (comma-separated or repeatable)")
    parser.add_argument("--east", action="append", default=[], help="East side fighters (comma-separated or repeatable)")
    parser.add_argument("--config", default=None, help="Load fight configuration from JSON file")
    parser.add_argument("--dump-config", action="store_true", help="Print resolved fight JSON config and exit")
    parser.add_argument("--dist", type=float, default=None, help="Initial West-to-East separation in metres")
    parser.add_argument("--spacing", type=float, default=None, help="Lateral spacing between fighters on the same side in metres (default 2.4)")
    parser.add_argument("--seed", type=int, default=None, help="Deterministic battle seed (default 20261222)")
    parser.add_argument("--unkillable", action="store_true", help="Keep fighters alive indefinitely to watch continuous cadence")
    parser.add_argument("--drill", default=None, help="Override formation drill profile (default: brawl for foot, cavalry_wing for mounted)")
    parser.add_argument("--formation", default=None, help="Override formation shape (default: block for foot, wing for mounted)")
    parser.add_argument("--cadence", default=None, choices=sorted(CADENCE_PRESETS.keys()), help="Ephemeral Model C cadence curve preset (current or gentle)")
    parser.add_argument("--slow-at-zero", type=float, default=None, help="Override skills.json cadence.slow_at_zero in ephemeral overlay")
    parser.add_argument("--min-mult", type=float, default=None, help="Override skills.json cadence.min_multiplier in ephemeral overlay")
    parser.add_argument("--half-gain", type=float, default=None, help="Override skills.json cadence.half_gain_above_neutral in ephemeral overlay")
    parser.add_argument("--trials", type=int, default=0, help="Run N headless trials via bench-battle instead of opening the 3D observer")
    parser.add_argument("--max-ticks", type=int, default=3600, help="Max ticks per headless trial (default 3600)")
    parser.add_argument("--keep-scratch", action="store_true", help="Keep generated /scratch overlay directory after exit")
    parser.add_argument("--rebuild", action="store_true", help="Force rebuilding the client-release or bench-battle binary before running")
    parser.add_argument("--client", default=None, help=argparse.SUPPRESS)
    parser.add_argument("--bench", default=None, help=argparse.SUPPRESS)
    return parser.parse_args(argv), extra


def binary_needs_build(bin_path: Path, source_dirs: list[Path], force_rebuild: bool) -> bool:
    if force_rebuild or not bin_path.exists():
        return True
    bin_mtime = bin_path.stat().st_mtime
    for extra_file in (REPO_ROOT / "mise.toml", REPO_ROOT / "mise.lock"):
        if extra_file.exists() and extra_file.stat().st_mtime > bin_mtime:
            return True
    for src_dir in source_dirs:
        if not src_dir.exists():
            continue
        for root, _, files in os.walk(src_dir):
            for fname in files:
                fpath = Path(root) / fname
                try:
                    if fpath.stat().st_mtime > bin_mtime:
                        return True
                except OSError:
                    continue
    return False


def ensure_binary(bin_path: Path, build_task: str, source_dirs: list[Path], force_rebuild: bool) -> int:
    if not binary_needs_build(bin_path, source_dirs, force_rebuild):
        return 0
    if force_rebuild:
        # build:client-release skips the build while it finds nothing changed and the program there.
        bin_path.unlink(missing_ok=True)
    print(f"observe: building {build_task}...", flush=True)
    return subprocess.call(["mise", "run", build_task], cwd=str(REPO_ROOT))


def main(argv: list[str]) -> int:
    cat = Catalog(BASE_CONTENT)
    args, extra = parse_cli(argv)

    if args.preset == "list":
        print_listing(cat)
        return 0

    try:
        cfg = build_config_from_args(args, cat)
    except ValueError as err:
        print(f"observe: {err}", file=sys.stderr)
        return 2

    if args.dump_config:
        print(json.dumps(cfg, indent=2))
        return 0

    user = os.environ.get("USER") or "agent"
    scratch_root = Path(f"/scratch/{user}/horse-and-sword/observe-{os.getpid()}")
    if scratch_root.exists():
        shutil.rmtree(scratch_root)
    scratch_root.mkdir(parents=True, exist_ok=True)

    try:
        scenario_name, summary_lines = materialize_overlay(cfg, cat, scratch_root)
        print("=== M vs N observer fixture ===")
        for line in summary_lines:
            print(line)
        if args.keep_scratch:
            print(f"scratch overlay: {scratch_root / 'content'}")
        sys.stdout.flush()

        if args.trials > 0:
            if not args.bench:
                print("observe: --bench path not set (run via `mise run run:observe`)", file=sys.stderr)
                return 2
            bench_path = Path(args.bench)
            rc = ensure_binary(
                bench_path,
                "build:bench-battle",
                [REPO_ROOT / "core", REPO_ROOT / "bench" / "battle"],
                args.rebuild,
            )
            if rc != 0:
                return rc
            cmd = [
                str(bench_path),
                "--content",
                str(scratch_root / "content" / "battle"),
                "--scenario",
                scenario_name,
                "--trials",
                str(args.trials),
                "--max-ticks",
                str(args.max_ticks),
            ]
            return subprocess.call(cmd)

        if not args.client:
            print("observe: --client path not set (run via `mise run run:observe`)", file=sys.stderr)
            return 2
        client_path = Path(args.client)
        rc = ensure_binary(
            client_path,
            "build:client-release",
            [REPO_ROOT / "core", REPO_ROOT / "client"],
            args.rebuild,
        )
        if rc != 0:
            return rc
        cmd = [
            str(client_path),
            "--observe",
            "--content",
            str(scratch_root / "content"),
            "--scenario",
            scenario_name,
            "--skill-readout",
            *extra,
        ]
        return subprocess.call(cmd)
    except ValueError as err:
        print(f"observe: {err}", file=sys.stderr)
        return 2
    finally:
        if not args.keep_scratch and scratch_root.exists():
            shutil.rmtree(scratch_root, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
