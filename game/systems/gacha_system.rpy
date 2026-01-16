# SeasonsVN - Gacha System
# Memory shards, comfort traits, and randomized rewards
# Per spec: Disclosed odds, pity system, no paywalled story/endings

# =============================================================================
# GACHA CONSTANTS
# =============================================================================

init python:

    # Gacha currency (earned through gameplay, optionally purchasable)
    GACHA_PULL_COST = 100  # Cost per single pull

    # Disclosed odds (as per spec requirement)
    GACHA_ODDS = {
        "common": 0.60,      # 60%
        "uncommon": 0.25,    # 25%
        "rare": 0.12,        # 12%
        "legendary": 0.03    # 3%
    }

    # Pity system thresholds
    PITY_SOFT_THRESHOLD = 50   # Start increasing rare odds
    PITY_HARD_THRESHOLD = 80   # Guaranteed rare or better

    # Gacha pools - items that can be obtained
    GACHA_POOLS = {
        "memory_shards": {
            "common": [
                {"id": "shard_sunshine", "name": "Sunshine Shard", "description": "A warm memory of bright days."},
                {"id": "shard_rain", "name": "Raindrop Shard", "description": "The peaceful sound of rain."},
                {"id": "shard_laughter", "name": "Laughter Shard", "description": "Echoes of joy."},
                {"id": "shard_warmth", "name": "Warmth Shard", "description": "A cozy feeling."},
                {"id": "shard_breeze", "name": "Breeze Shard", "description": "A gentle wind's touch."}
            ],
            "uncommon": [
                {"id": "shard_first_meeting", "name": "First Meeting Shard", "description": "The spark of a new connection."},
                {"id": "shard_shared_meal", "name": "Shared Meal Shard", "description": "Food tastes better together."},
                {"id": "shard_quiet_moment", "name": "Quiet Moment Shard", "description": "Comfortable silence."},
                {"id": "shard_adventure", "name": "Adventure Shard", "description": "The thrill of discovery."}
            ],
            "rare": [
                {"id": "shard_confession", "name": "Confession Shard", "description": "Words that change everything."},
                {"id": "shard_starlight", "name": "Starlight Shard", "description": "A night to remember."},
                {"id": "shard_promise", "name": "Promise Shard", "description": "A bond that won't break."}
            ],
            "legendary": [
                {"id": "shard_eternal", "name": "Eternal Memory Shard", "description": "A memory that transcends time."},
                {"id": "shard_perfect_day", "name": "Perfect Day Shard", "description": "When everything aligned."}
            ]
        },
        "comfort_traits": {
            "common": [
                {"id": "trait_early_bird", "name": "Early Bird", "description": "+5 Energy on morning activities.", "effect": {"morning_energy": 5}},
                {"id": "trait_night_owl", "name": "Night Owl", "description": "-5 Stress from evening rest.", "effect": {"evening_stress": -5}},
                {"id": "trait_bookworm", "name": "Bookworm", "description": "+1 Mind from study actions.", "effect": {"study_mind": 1}}
            ],
            "uncommon": [
                {"id": "trait_charming", "name": "Charming", "description": "+2 Affection from social actions.", "effect": {"social_affection": 2}},
                {"id": "trait_athletic", "name": "Athletic", "description": "+2 Body from exercise.", "effect": {"exercise_body": 2}},
                {"id": "trait_empathetic", "name": "Empathetic", "description": "+2 Heart from helping others.", "effect": {"help_heart": 2}}
            ],
            "rare": [
                {"id": "trait_inspiring", "name": "Inspiring", "description": "+5 Affection with focus girl.", "effect": {"focus_affection": 5}},
                {"id": "trait_resilient", "name": "Resilient", "description": "-10% Stress from all sources.", "effect": {"stress_reduction": 0.1}}
            ],
            "legendary": [
                {"id": "trait_beloved", "name": "Beloved", "description": "+10% Affection from all sources.", "effect": {"affection_bonus": 0.1}}
            ]
        },
        "cosmetics": {
            "common": [
                {"id": "cosmetic_frame_simple", "name": "Simple Frame", "description": "A clean, simple portrait frame."},
                {"id": "cosmetic_bg_sunrise", "name": "Sunrise Background", "description": "A warm sunrise backdrop."},
                {"id": "cosmetic_bg_night", "name": "Night Sky Background", "description": "A starry night backdrop."}
            ],
            "uncommon": [
                {"id": "cosmetic_frame_floral", "name": "Floral Frame", "description": "Decorated with delicate flowers."},
                {"id": "cosmetic_frame_elegant", "name": "Elegant Frame", "description": "Refined and sophisticated."}
            ],
            "rare": [
                {"id": "cosmetic_frame_golden", "name": "Golden Frame", "description": "Shimmering with gold accents."},
                {"id": "cosmetic_bg_special", "name": "Special Background", "description": "A unique animated backdrop."}
            ],
            "legendary": [
                {"id": "cosmetic_frame_legendary", "name": "Legendary Frame", "description": "Reserved for the most dedicated."}
            ]
        }
    }

# =============================================================================
# GACHA CURRENCY
# =============================================================================

default persistent.gacha_currency = 500  # Starting currency

init python:

    def get_gacha_currency():
        """Get current gacha currency amount."""
        return persistent.gacha_currency

    def add_gacha_currency(amount):
        """Add gacha currency."""
        persistent.gacha_currency += amount

    def spend_gacha_currency(amount):
        """Spend gacha currency. Returns True if successful."""
        if persistent.gacha_currency >= amount:
            persistent.gacha_currency -= amount
            return True
        return False

    def can_afford_pull(count=1):
        """Check if player can afford pulls."""
        return persistent.gacha_currency >= (GACHA_PULL_COST * count)

# =============================================================================
# PITY SYSTEM
# =============================================================================

init python:

    def get_pity_counter():
        """Get current pity counter."""
        return persistent.gacha_pity_counter

    def increment_pity():
        """Increment pity counter after a non-rare pull."""
        persistent.gacha_pity_counter += 1

    def reset_pity():
        """Reset pity counter after getting rare or better."""
        persistent.gacha_pity_counter = 0

    def get_pity_bonus():
        """
        Calculate pity bonus to rare odds.
        Starts at soft threshold, guaranteed at hard threshold.
        """
        pity = get_pity_counter()

        if pity >= PITY_HARD_THRESHOLD:
            return 1.0  # Guaranteed rare or better

        if pity >= PITY_SOFT_THRESHOLD:
            # Linear increase from soft to hard threshold
            progress = (pity - PITY_SOFT_THRESHOLD) / (PITY_HARD_THRESHOLD - PITY_SOFT_THRESHOLD)
            return progress * 0.5  # Up to +50% bonus

        return 0.0

    def get_adjusted_odds():
        """Get odds adjusted for pity system."""
        base = GACHA_ODDS.copy()
        pity_bonus = get_pity_bonus()

        if pity_bonus >= 1.0:
            # Hard pity - guaranteed rare or better
            return {
                "common": 0.0,
                "uncommon": 0.0,
                "rare": 0.80,
                "legendary": 0.20
            }

        if pity_bonus > 0:
            # Soft pity - increase rare/legendary, decrease common
            bonus_to_rare = pity_bonus * 0.3
            bonus_to_legendary = pity_bonus * 0.1

            return {
                "common": max(0, base["common"] - bonus_to_rare - bonus_to_legendary),
                "uncommon": base["uncommon"],
                "rare": base["rare"] + bonus_to_rare,
                "legendary": base["legendary"] + bonus_to_legendary
            }

        return base

# =============================================================================
# GACHA PULLING
# =============================================================================

init python:

    def perform_gacha_pull(pool_type="memory_shards"):
        """
        Perform a single gacha pull.
        Returns the item pulled or None if can't afford.
        """
        import random

        if not spend_gacha_currency(GACHA_PULL_COST):
            return None

        # Increment total pulls
        persistent.total_gacha_pulls += 1

        # Get adjusted odds
        odds = get_adjusted_odds()

        # Roll for rarity
        roll = random.random()
        cumulative = 0

        rarity = "common"
        for r in ["legendary", "rare", "uncommon", "common"]:
            cumulative += odds[r]
            if roll <= cumulative:
                rarity = r
                break

        # Handle pity
        if rarity in ["rare", "legendary"]:
            reset_pity()
        else:
            increment_pity()

        # Get item from pool
        pool = GACHA_POOLS.get(pool_type, GACHA_POOLS["memory_shards"])
        items = pool.get(rarity, pool["common"])

        if not items:
            items = pool["common"]

        item = random.choice(items)

        # Create result
        result = {
            "item": item,
            "rarity": rarity,
            "is_new": item["id"] not in persistent.unlocked_gacha_items
        }

        # Add to collection
        if result["is_new"]:
            if not hasattr(persistent, 'unlocked_gacha_items'):
                persistent.unlocked_gacha_items = set()
            persistent.unlocked_gacha_items.add(item["id"])

        return result

    def perform_multi_pull(count=10, pool_type="memory_shards"):
        """Perform multiple pulls at once."""
        results = []

        for _ in range(count):
            result = perform_gacha_pull(pool_type)
            if result:
                results.append(result)
            else:
                break  # Ran out of currency

        return results

# =============================================================================
# GACHA SCREENS
# =============================================================================

screen gacha_main():
    """Main gacha screen."""

    tag menu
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
        ypadding 15

        vbox:
            xalign 0.5
            spacing 5
            text "Memory Collection" size 28 color "#ffffff" xalign 0.5

            hbox:
                xalign 0.5
                spacing 10
                text "Currency:" size 16 color "#888899"
                text "[persistent.gacha_currency]" size 16 color "#ffcc44"

    # Odds display (per spec requirement: disclosed odds)
    frame:
        xalign 0.5
        ypos 110
        xfill True
        xpadding 20
        ypadding 15
        background None

        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 15

            vbox:
                spacing 8
                text "Drop Rates" size 16 color "#ffffff"

                hbox:
                    spacing 20
                    text "Common: 60%" size 12 color "#aaaaaa"
                    text "Uncommon: 25%" size 12 color "#88ff88"
                    text "Rare: 12%" size 12 color "#88aaff"
                    text "Legendary: 3%" size 12 color "#ffcc44"

                hbox:
                    spacing 10
                    text "Pity: [persistent.gacha_pity_counter]/[PITY_HARD_THRESHOLD]" size 12 color "#cc88ff"
                    if persistent.gacha_pity_counter >= PITY_SOFT_THRESHOLD:
                        text "(Boosted rates!)" size 12 color "#88ff88"

    # Pool selection
    frame:
        xalign 0.5
        ypos 220
        xfill True
        xpadding 20
        ypadding 15
        background None

        vbox:
            spacing 15

            text "Choose a pool:" size 18 color "#ffffff" xalign 0.5

            hbox:
                xalign 0.5
                spacing 15

                for pool_id, pool_name in [("memory_shards", "Memories"), ("comfort_traits", "Traits"), ("cosmetics", "Cosmetics")]:
                    textbutton pool_name:
                        xsize 110
                        ysize 50
                        background "#353560"
                        hover_background "#454580"
                        text_size 14
                        text_color "#ffffff"
                        action SetVariable("selected_gacha_pool", pool_id)

    # Pull buttons
    frame:
        xalign 0.5
        ypos 380
        xfill True
        xpadding 30
        background None

        vbox:
            spacing 20
            xalign 0.5

            # Single pull
            if can_afford_pull(1):
                textbutton "Pull x1 ([GACHA_PULL_COST] currency)":
                    xalign 0.5
                    xsize 300
                    ysize 60
                    background "#4a4a8a"
                    hover_background "#5a5a9a"
                    text_size 18
                    text_color "#ffffff"
                    action Return(("pull", 1, selected_gacha_pool))
            else:
                textbutton "Pull x1 (Not enough)":
                    xalign 0.5
                    xsize 300
                    ysize 60
                    background "#333355"
                    text_size 18
                    text_color "#666688"

            # Multi pull (10)
            $ multi_cost = GACHA_PULL_COST * 10
            if can_afford_pull(10):
                textbutton "Pull x10 ([multi_cost] currency)":
                    xalign 0.5
                    xsize 300
                    ysize 60
                    background "#6a4a8a"
                    hover_background "#7a5a9a"
                    text_size 18
                    text_color "#ffffff"
                    action Return(("pull", 10, selected_gacha_pool))
            else:
                textbutton "Pull x10 (Not enough)":
                    xalign 0.5
                    xsize 300
                    ysize 60
                    background "#333355"
                    text_size 18
                    text_color "#666688"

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

default selected_gacha_pool = "memory_shards"

screen gacha_result(results):
    """Display gacha pull results."""

    modal True
    add "#0f0f1a"

    $ total = len(results)
    $ rares = len([r for r in results if r["rarity"] in ["rare", "legendary"]])
    $ new_items = len([r for r in results if r["is_new"]])

    frame:
        xalign 0.5
        yalign 0.1
        xpadding 30
        ypadding 20
        background None

        vbox:
            spacing 10
            text "Results" size 32 color "#ffffff" xalign 0.5
            if rares > 0:
                text "[rares] rare or better!" size 18 color "#ffcc44" xalign 0.5
            if new_items > 0:
                text "[new_items] new!" size 16 color "#88ff88" xalign 0.5

    # Results grid
    viewport:
        xalign 0.5
        ypos 180
        xsize 680
        ysize 800
        scrollbars "vertical"
        mousewheel True

        vbox:
            spacing 15

            for result in results:
                $ item = result["item"]
                $ rarity = result["rarity"]
                $ is_new = result["is_new"]

                frame:
                    xfill True
                    ysize 90
                    if rarity == "legendary":
                        background "#4a3a2a"
                    elif rarity == "rare":
                        background "#2a3a4a"
                    elif rarity == "uncommon":
                        background "#2a4a3a"
                    else:
                        background "#252540"
                    xpadding 15
                    ypadding 10

                    hbox:
                        spacing 15
                        yalign 0.5

                        # Rarity indicator
                        frame:
                            xsize 8
                            ysize 60
                            if rarity == "legendary":
                                background "#ffcc44"
                            elif rarity == "rare":
                                background "#88aaff"
                            elif rarity == "uncommon":
                                background "#88ff88"
                            else:
                                background "#888899"

                        vbox:
                            spacing 5
                            hbox:
                                spacing 10
                                text item["name"] size 18 color "#ffffff"
                                if is_new:
                                    text "NEW!" size 14 color "#ff88aa"
                            text item["description"] size 12 color "#aaaacc"
                            text rarity.capitalize() size 11 color "#888899"

    # Continue button
    frame:
        xalign 0.5
        yalign 1.0
        xfill True
        ysize 80
        background "#0f0f1a"

        textbutton "Continue":
            xalign 0.5
            yalign 0.5
            xsize 200
            ysize 50
            background "#4a4a8a"
            hover_background "#5a5a9a"
            text_size 18
            text_color "#ffffff"
            action Return()

# =============================================================================
# GACHA FLOW
# =============================================================================

label gacha_menu:
    """Main gacha menu flow."""

    label gacha_loop:

    call screen gacha_main

    $ action = _return

    if action is None:
        return

    if action[0] == "pull":
        $ count = action[1]
        $ pool = action[2]

        if count == 1:
            $ results = [perform_gacha_pull(pool)]
            $ results = [r for r in results if r]  # Filter None
        else:
            $ results = perform_multi_pull(count, pool)

        if results:
            call screen gacha_result(results)

    jump gacha_loop

# =============================================================================
# GACHA INITIALIZATION
# =============================================================================

init python:
    if not hasattr(persistent, 'unlocked_gacha_items'):
        persistent.unlocked_gacha_items = set()
