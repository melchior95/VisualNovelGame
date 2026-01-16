# SeasonsVN - Exploration System
# Risk postures, discovery pools, and exploration mechanics

# =============================================================================
# EXPLORATION CONSTANTS
# =============================================================================

init python:

    # Risk posture definitions
    RISK_POSTURES = {
        "careful": {
            "name": "Careful",
            "description": "Play it safe. Lower rewards, but no surprises.",
            "discovery_chance": 0.3,
            "rare_multiplier": 0.5,
            "stress_risk": 0,
            "energy_cost": 8
        },
        "focused": {
            "name": "Focused",
            "description": "Balanced approach. Moderate risk and reward.",
            "discovery_chance": 0.5,
            "rare_multiplier": 1.0,
            "stress_risk": 5,
            "energy_cost": 12
        },
        "bold": {
            "name": "Bold",
            "description": "Push your luck. Higher rewards, higher stakes.",
            "discovery_chance": 0.7,
            "rare_multiplier": 1.5,
            "stress_risk": 10,
            "energy_cost": 18
        }
    }

    # Discovery pool - things that can be found while exploring
    DISCOVERY_POOL = {
        "common": [
            {
                "id": "nice_view",
                "name": "Scenic Overlook",
                "description": "A beautiful view of the town.",
                "effects": {"stress": -5},
                "message": "You found a peaceful spot with a lovely view."
            },
            {
                "id": "friendly_local",
                "name": "Friendly Local",
                "description": "A kind townsperson shares a story.",
                "effects": {"heart": 2},
                "message": "A friendly local shares stories about the town."
            },
            {
                "id": "hidden_path",
                "name": "Hidden Path",
                "description": "A shortcut through the trees.",
                "effects": {"body": 1},
                "message": "You discovered a hidden path through the woods."
            },
            {
                "id": "street_food",
                "name": "Street Food Stall",
                "description": "Delicious local treats.",
                "effects": {"energy": 10, "money": -10},
                "message": "A street vendor sells you something delicious."
            },
            {
                "id": "quiet_bench",
                "name": "Quiet Bench",
                "description": "A peaceful place to rest.",
                "effects": {"energy": 15, "stress": -8},
                "message": "You find a quiet bench and take a moment to rest."
            }
        ],
        "uncommon": [
            {
                "id": "old_bookshop",
                "name": "Old Bookshop",
                "description": "Dusty shelves full of mysteries.",
                "effects": {"mind": 5},
                "message": "You stumble upon a charming old bookshop."
            },
            {
                "id": "community_garden",
                "name": "Community Garden",
                "description": "A lovely garden maintained by locals.",
                "effects": {"heart": 3, "stress": -10},
                "message": "A hidden community garden blooms before you."
            },
            {
                "id": "practice_court",
                "name": "Practice Court",
                "description": "An empty sports court.",
                "effects": {"body": 4},
                "message": "An empty court - perfect for some exercise."
            },
            {
                "id": "lost_money",
                "name": "Lucky Find",
                "description": "Someone's lost cash.",
                "effects": {"money": 25},
                "message": "You find some money on the ground!"
            }
        ],
        "rare": [
            {
                "id": "secret_cafe",
                "name": "Secret Cafe",
                "description": "A hidden gem known only to locals.",
                "effects": {"energy": 20, "stress": -15, "heart": 3},
                "message": "You discover a secret cafe tucked away in an alley.",
                "unlocks": "location_secret_cafe"
            },
            {
                "id": "art_installation",
                "name": "Art Installation",
                "description": "A stunning piece of public art.",
                "effects": {"mind": 5, "stress": -10},
                "message": "A breathtaking art installation catches your eye.",
                "unlocks": "memory_art_discovery"
            },
            {
                "id": "stargazing_hill",
                "name": "Stargazing Hill",
                "description": "The perfect spot for watching stars.",
                "effects": {"stress": -20},
                "message": "You find the perfect hill for stargazing.",
                "unlocks": "location_stargazing_hill"
            }
        ],
        "legendary": [
            {
                "id": "festival_grounds",
                "name": "Festival Grounds",
                "description": "Where the town's festivals are held.",
                "effects": {"heart": 10, "stress": -20},
                "message": "You discover the legendary festival grounds!",
                "unlocks": "memory_festival_grounds"
            }
        ]
    }

# =============================================================================
# EXPLORATION STATE
# =============================================================================

init python:

    def set_risk_posture(posture):
        """Set the current exploration risk posture."""
        global exploration_risk_posture
        if posture in RISK_POSTURES:
            exploration_risk_posture = posture

    def get_risk_posture():
        """Get current risk posture data."""
        return RISK_POSTURES.get(exploration_risk_posture, RISK_POSTURES["careful"])

    def increment_exploration_streak():
        """Increment consecutive exploration days."""
        global exploration_streak
        exploration_streak += 1

    def reset_exploration_streak():
        """Reset exploration streak (called when not exploring)."""
        global exploration_streak
        exploration_streak = 0

    def get_exploration_streak_bonus():
        """Get bonus from consecutive exploration days."""
        # Each day of streak adds 5% discovery chance
        return min(exploration_streak * 0.05, 0.25)

# =============================================================================
# DISCOVERY MECHANICS
# =============================================================================

init python:

    def roll_for_discovery():
        """
        Roll to see if exploration yields a discovery.
        Returns a discovery dict or None.
        """
        import random

        posture = get_risk_posture()
        base_chance = posture["discovery_chance"]
        streak_bonus = get_exploration_streak_bonus()

        total_chance = min(base_chance + streak_bonus, 0.9)

        if random.random() > total_chance:
            return None

        # Determine rarity
        rarity = roll_discovery_rarity(posture["rare_multiplier"])

        # Get discovery from pool
        discovery = get_random_discovery(rarity)

        return discovery

    def roll_discovery_rarity(rare_multiplier=1.0):
        """Roll for discovery rarity tier."""
        import random

        roll = random.random() * rare_multiplier

        if roll >= 0.98:
            return "legendary"
        elif roll >= 0.85:
            return "rare"
        elif roll >= 0.60:
            return "uncommon"
        else:
            return "common"

    def get_random_discovery(rarity):
        """Get a random discovery from the specified rarity pool."""
        import random

        pool = DISCOVERY_POOL.get(rarity, DISCOVERY_POOL["common"])

        # Filter out already discovered items (for unique discoveries)
        available = [d for d in pool if d["id"] not in discoveries_this_cycle]

        if not available:
            # Fall back to common if all discovered
            available = DISCOVERY_POOL["common"]

        return random.choice(available)

    def apply_discovery(discovery):
        """Apply the effects of a discovery."""
        global discoveries_this_cycle

        if not discovery:
            return {}

        discovery_id = discovery.get("id")
        effects = discovery.get("effects", {})
        changes = {}

        # Track discovery
        discoveries_this_cycle.add(discovery_id)

        # Apply stat effects
        for stat in ["body", "mind", "heart"]:
            if stat in effects:
                change = modify_stat(stat, effects[stat])
                if change:
                    changes[stat] = change

        # Apply resource effects
        if "energy" in effects:
            modify_energy(effects["energy"])
            changes["energy"] = effects["energy"]

        if "stress" in effects:
            modify_stress(effects["stress"])
            changes["stress"] = effects["stress"]

        if "money" in effects:
            modify_money(effects["money"])
            changes["money"] = effects["money"]

        # Handle unlocks
        if "unlocks" in discovery:
            unlock_id = discovery["unlocks"]
            if unlock_id.startswith("memory_"):
                add_to_persistent_set("unlocked_memories", unlock_id)
            elif unlock_id.startswith("location_"):
                add_to_persistent_set("unlocked_locations", unlock_id)

        return changes

    def apply_exploration_stress_risk():
        """Apply stress risk based on posture."""
        import random

        posture = get_risk_posture()
        stress_risk = posture.get("stress_risk", 0)

        if stress_risk > 0 and random.random() < 0.3:
            modify_stress(stress_risk)
            return stress_risk

        return 0

# =============================================================================
# EXPLORATION EXECUTION
# =============================================================================

init python:

    def execute_exploration(posture=None):
        """
        Execute an exploration action.
        Returns a result dict.
        """
        if posture:
            set_risk_posture(posture)

        posture_data = get_risk_posture()
        result = {
            "success": True,
            "posture": exploration_risk_posture,
            "discovery": None,
            "changes": {},
            "stress_gained": 0,
            "message": ""
        }

        # Pay energy cost
        energy_cost = posture_data.get("energy_cost", 10)
        modify_energy(-energy_cost)

        # Increment streak
        increment_exploration_streak()

        # Roll for discovery
        discovery = roll_for_discovery()

        if discovery:
            result["discovery"] = discovery
            result["changes"] = apply_discovery(discovery)
            result["message"] = discovery.get("message", "You found something interesting!")
        else:
            result["message"] = "You wandered around but didn't find anything special."

        # Apply stress risk
        stress = apply_exploration_stress_risk()
        if stress:
            result["stress_gained"] = stress

        return result

# =============================================================================
# EXPLORATION SCREENS
# =============================================================================

screen exploration_posture_select():
    """Screen to select exploration risk posture."""

    modal True
    add "#1a1a2e"

    # Header
    frame:
        xalign 0.5
        yalign 0.0
        xfill True
        ysize 100
        background "#0f0f1a"
        xpadding 20
        ypadding 20

        vbox:
            xalign 0.5
            text "How will you explore?" size 24 color "#ffffff" xalign 0.5
            text "Choose your approach" size 14 color "#888899" xalign 0.5

    # Posture cards
    frame:
        xalign 0.5
        ypos 120
        xfill True
        xpadding 20
        ypadding 20
        background None

        vbox:
            spacing 20

            for posture_id, posture_data in RISK_POSTURES.items():
                button:
                    xfill True
                    ysize 140
                    background "#252540"
                    hover_background "#353560"
                    action Return(posture_id)

                    frame:
                        xfill True
                        yfill True
                        xpadding 20
                        ypadding 15
                        background None

                        vbox:
                            spacing 8

                            text posture_data["name"] size 22 color "#ffcc44"
                            text posture_data["description"] size 14 color "#aaaacc"

                            hbox:
                                spacing 20
                                text "Discovery: [int(posture_data['discovery_chance'] * 100)]%" size 12 color "#88ff88"
                                text "Energy: -[posture_data['energy_cost']]" size 12 color "#88aaff"
                                if posture_data["stress_risk"] > 0:
                                    text "Stress risk: +[posture_data['stress_risk']]" size 12 color "#ff8888"

    # Current streak
    frame:
        xalign 0.5
        ypos 560
        xfill True
        xpadding 20
        background None

        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 15

            hbox:
                text "Exploration Streak: " size 16 color "#888899"
                text "[exploration_streak] days" size 16 color "#ffcc44"
                if exploration_streak > 0:
                    $ bonus = int(get_exploration_streak_bonus() * 100)
                    text " (+[bonus]% discovery)" size 14 color "#88ff88"

    # Back button
    frame:
        xalign 0.5
        yalign 1.0
        xfill True
        ysize 80
        background "#0f0f1a"
        xpadding 20
        ypadding 15

        textbutton "Back":
            xalign 0.5
            xsize 200
            ysize 50
            background "#333355"
            hover_background "#444466"
            text_size 18
            text_color "#aaaacc"
            action Return(None)

screen exploration_result(result):
    """Show exploration result."""

    modal True
    add "#1a1a2e"

    $ discovery = result.get("discovery")
    $ changes = result.get("changes", {})

    frame:
        xalign 0.5
        yalign 0.4
        xsize 360
        xpadding 30
        ypadding 30
        background "#252540"

        vbox:
            spacing 20
            xalign 0.5

            if discovery:
                text discovery["name"] size 26 color "#ffcc44" xalign 0.5
                text discovery.get("description", "") size 14 color "#aaaacc" xalign 0.5

                null height 10

                text result["message"] size 16 color "#ffffff" xalign 0.5

                if changes:
                    null height 10
                    vbox:
                        spacing 5
                        xalign 0.5
                        for stat, value in changes.items():
                            if value > 0:
                                text "+[value] [stat.capitalize()]" size 14 color "#88ff88" xalign 0.5
                            elif value < 0:
                                text "[value] [stat.capitalize()]" size 14 color "#ff8888" xalign 0.5
            else:
                text "Nothing Found" size 26 color "#888899" xalign 0.5
                text result["message"] size 16 color "#aaaacc" xalign 0.5

            if result.get("stress_gained", 0) > 0:
                $ stress = result["stress_gained"]
                text "+[stress] Stress (risk)" size 14 color "#ff8888" xalign 0.5

            null height 15

            textbutton "Continue":
                xalign 0.5
                xsize 150
                ysize 45
                background "#4a4a8a"
                hover_background "#5a5a9a"
                text_size 16
                text_color "#ffffff"
                action Return()

# =============================================================================
# EXPLORATION LABELS
# =============================================================================

label explore_action:
    """Main exploration action flow."""

    # Select posture
    call screen exploration_posture_select

    $ chosen_posture = _return

    if not chosen_posture:
        return

    # Execute exploration
    $ result = execute_exploration(chosen_posture)

    # Show result
    call screen exploration_result(result)

    # Check for special discovery events
    if result["discovery"]:
        $ discovery_id = result["discovery"]["id"]
        $ event_label = "discovery_" + discovery_id

        if renpy.has_label(event_label):
            call expression event_label

    return

# Discovery event labels (optional flavor scenes)
label discovery_secret_cafe:
    narrator "This hidden cafe has a magical quality to it."
    narrator "The owner smiles knowingly as you enter."
    narrator "You have a feeling you'll be back."
    return

label discovery_stargazing_hill:
    narrator "From this hill, the stars seem close enough to touch."
    narrator "You make a mental note of this place."
    narrator "It would be perfect to share with someone special."
    return
