import random
import json


# =====================================================
# INITIAL MAP GRAPH
# =====================================================

def create_map_world():

    return {
        "player": {
            "position": [50, 50],
            "health": 100,
            "popped": 0
        },

        "nodes": {
            "zone_1": {
                "bounds": [0, 0, 400, 400],
                "difficulty": 0.2,
                "unlocked": True,
                "connections": ["zone_2"]
            },

            "zone_2": {
                "bounds": [400, 0, 800, 400],
                "difficulty": 0.4,
                "unlocked": False,
                "connections": []
            }
        },

        "entities": [],

        "rules": {
            "damage_on_touch": True,
            "balloon_damage": 10,
            "visibility_radius": 250
        }
    }


# =====================================================
# ZONE UNLOCK LOGIC
# =====================================================

def update_zone_progress(world):

    popped = world["player"]["popped"]

    for name, node in world["nodes"].items():

        if popped > node.get("difficulty", 0) * 10:

            node["unlocked"] = True


# =====================================================
# GRAPH EXPANSION (LLM CONTROLLED)
# =====================================================

def apply_llm_map_patch(world, patch):

    if not isinstance(patch, dict):
        return world

    # --------------------------
    # ADD NEW ZONES
    # --------------------------
    for zone in patch.get("nodes", []):

        name = zone.get("id", f"zone_{random.randint(1000,9999)}")

        world["nodes"][name] = {
            "bounds": zone.get("bounds", [0, 0, 300, 300]),
            "difficulty": zone.get("difficulty", 0.5),
            "unlocked": False,
            "connections": zone.get("connections", [])
        }

    # --------------------------
    # CONNECT ZONES
    # --------------------------
    for link in patch.get("connections", []):

        a = link["from"]
        b = link["to"]

        if a in world["nodes"]:
            world["nodes"][a]["connections"].append(b)

    return world


# =====================================================
# LLM PROMPT CONTEXT BUILDER
# =====================================================

def build_map_context(world):

    return {
        "nodes": world["nodes"],
        "player": world["player"]
    }


# =====================================================
# SIMPLE RENDER FEED
# =====================================================

def get_visible_map(world):

    return {
        "nodes": world["nodes"],
        "player": world["player"]
    }