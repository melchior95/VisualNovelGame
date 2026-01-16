# SeasonsVN - Stat System
# Core stats: Body, Mind, Heart

# =============================================================================
# STAT INITIALIZATION
# =============================================================================

init python:

    def init_stats():
        """Initialize core stats at the start of a cycle."""
        global stat_body, stat_mind, stat_heart

        stat_body = 10   # Starting physical fitness
        stat_mind = 10   # Starting mental acuity
        stat_heart = 10  # Starting social grace

# =============================================================================
# STAT MODIFICATION
# =============================================================================

init python:

    def modify_stat(stat_name, amount):
        """
        Modify a core stat by the given amount.
        Stats are clamped between 0 and STAT_CAP (100).
        Returns the actual change applied.
        """
        global stat_body, stat_mind, stat_heart

        if stat_name == "body":
            old = stat_body
            stat_body = clamp_stat(stat_body + amount)
            return stat_body - old
        elif stat_name == "mind":
            old = stat_mind
            stat_mind = clamp_stat(stat_mind + amount)
            return stat_mind - old
        elif stat_name == "heart":
            old = stat_heart
            stat_heart = clamp_stat(stat_heart + amount)
            return stat_heart - old

        return 0

    def clamp_stat(value):
        """Clamp a stat value between 0 and STAT_CAP."""
        return max(0, min(STAT_CAP, value))

    def get_stat(stat_name):
        """Get the current value of a stat."""
        if stat_name == "body":
            return stat_body
        elif stat_name == "mind":
            return stat_mind
        elif stat_name == "heart":
            return stat_heart
        return 0

    def set_stat(stat_name, value):
        """Set a stat to a specific value (clamped)."""
        global stat_body, stat_mind, stat_heart

        value = clamp_stat(value)

        if stat_name == "body":
            stat_body = value
        elif stat_name == "mind":
            stat_mind = value
        elif stat_name == "heart":
            stat_heart = value

# =============================================================================
# STAT THRESHOLDS & CHECKS
# =============================================================================

init python:

    def get_stat_tier(stat_name):
        """
        Get the tier of a stat based on its value.
        Returns: 'low', 'medium', 'high', 'very_high', 'max'
        """
        value = get_stat(stat_name)

        if value >= STAT_CAP:
            return "max"
        elif value >= STAT_VERY_HIGH:
            return "very_high"
        elif value >= STAT_HIGH:
            return "high"
        elif value >= STAT_MED:
            return "medium"
        else:
            return "low"

    def check_stat_requirement(stat_name, threshold):
        """Check if a stat meets or exceeds a threshold."""
        return get_stat(stat_name) >= threshold

    def check_combined_stats(requirements):
        """
        Check multiple stat requirements.
        requirements: dict like {"body": 30, "mind": 20}
        Returns True if ALL requirements are met.
        """
        for stat_name, threshold in requirements.items():
            if not check_stat_requirement(stat_name, threshold):
                return False
        return True

    def get_highest_stat():
        """Return the name of the player's highest stat."""
        stats = [
            ("body", stat_body),
            ("mind", stat_mind),
            ("heart", stat_heart)
        ]
        return max(stats, key=lambda x: x[1])[0]

    def get_lowest_stat():
        """Return the name of the player's lowest stat."""
        stats = [
            ("body", stat_body),
            ("mind", stat_mind),
            ("heart", stat_heart)
        ]
        return min(stats, key=lambda x: x[1])[0]

    def get_total_stats():
        """Get the sum of all core stats."""
        return stat_body + stat_mind + stat_heart

    def get_average_stat():
        """Get the average of all core stats."""
        return get_total_stats() / 3.0

# =============================================================================
# STAT DESCRIPTIONS
# =============================================================================

init python:

    def get_stat_description(stat_name):
        """Get a description of what a stat represents."""
        descriptions = {
            "body": "Physical fitness, health, and athleticism. Affects outdoor activities and physical challenges.",
            "mind": "Knowledge, focus, and creativity. Affects studying, puzzles, and intellectual pursuits.",
            "heart": "Social grace, empathy, and charm. Affects relationships and social situations."
        }
        return descriptions.get(stat_name, "Unknown stat.")

    def get_stat_flavor_text(stat_name):
        """Get flavor text based on the stat's current tier."""
        tier = get_stat_tier(stat_name)

        flavor = {
            "body": {
                "low": "You feel sluggish and out of shape.",
                "medium": "You're in decent physical condition.",
                "high": "You feel strong and healthy.",
                "very_high": "Your body moves with practiced ease.",
                "max": "Peak physical condition. You feel unstoppable."
            },
            "mind": {
                "low": "Your thoughts feel scattered and foggy.",
                "medium": "Your mind is reasonably sharp.",
                "high": "Ideas come to you with clarity.",
                "very_high": "Your mind is a well-honed instrument.",
                "max": "Brilliant insights flow effortlessly."
            },
            "heart": {
                "low": "Social situations feel awkward and draining.",
                "medium": "You navigate conversations adequately.",
                "high": "People naturally warm up to you.",
                "very_high": "Your presence puts others at ease.",
                "max": "You radiate genuine warmth and understanding."
            }
        }

        return flavor.get(stat_name, {}).get(tier, "")

    def get_stat_icon(stat_name):
        """Get the icon/emoji for a stat."""
        icons = {
            "body": "💪",
            "mind": "🧠",
            "heart": "❤️"
        }
        return icons.get(stat_name, "?")

    def get_stat_color(stat_name):
        """Get the display color for a stat."""
        colors = {
            "body": "#ff6b6b",   # Red-ish
            "mind": "#4ecdc4",   # Teal
            "heart": "#ff85a2"   # Pink
        }
        return colors.get(stat_name, "#ffffff")

# =============================================================================
# STAT GROWTH CALCULATIONS
# =============================================================================

init python:

    def calculate_stat_gain(base_gain, stat_name):
        """
        Calculate actual stat gain based on modifiers.
        Higher stats grow slower (diminishing returns).
        """
        current = get_stat(stat_name)

        # Diminishing returns at higher levels
        if current >= 80:
            modifier = 0.5
        elif current >= 60:
            modifier = 0.75
        elif current >= 40:
            modifier = 0.9
        else:
            modifier = 1.0

        return int(base_gain * modifier)

    def apply_stat_change(stat_name, base_amount, show_message=True):
        """
        Apply a stat change with modifiers and optional message.
        Returns the actual change amount.
        """
        if base_amount > 0:
            actual = calculate_stat_gain(base_amount, stat_name)
        else:
            actual = base_amount  # Losses don't have diminishing returns

        change = modify_stat(stat_name, actual)

        return change

# =============================================================================
# STAT SYNERGIES
# =============================================================================

init python:

    def get_stat_synergy_bonus(stat1, stat2, threshold=40):
        """
        Check if two stats have synergy (both above threshold).
        Returns a bonus multiplier (1.0 = no bonus, 1.2 = 20% bonus).
        """
        if get_stat(stat1) >= threshold and get_stat(stat2) >= threshold:
            return 1.2
        return 1.0

    def check_balanced_stats(tolerance=15):
        """
        Check if all stats are within tolerance of each other.
        Returns True if stats are balanced.
        """
        stats = [stat_body, stat_mind, stat_heart]
        return max(stats) - min(stats) <= tolerance

# =============================================================================
# STAT DISPLAY SCREEN
# =============================================================================

screen stat_display():
    """Display current stats."""

    frame:
        xalign 1.0
        yalign 0.0
        xpadding 20
        ypadding 10

        vbox:
            spacing 10

            text "Stats" size 24

            hbox:
                spacing 10
                text "Body:" color get_stat_color("body")
                text "[stat_body]" color get_stat_color("body")

            hbox:
                spacing 10
                text "Mind:" color get_stat_color("mind")
                text "[stat_mind]" color get_stat_color("mind")

            hbox:
                spacing 10
                text "Heart:" color get_stat_color("heart")
                text "[stat_heart]" color get_stat_color("heart")

screen stat_bar(stat_name, current_value, max_value=100):
    """A visual bar for a single stat."""

    hbox:
        spacing 10

        text "[stat_name]:" size 18 min_width 60

        bar:
            value current_value
            range max_value
            xsize 150
            ysize 20
            left_bar Frame("gui/bar/left.png", 4, 4)
            right_bar Frame("gui/bar/right.png", 4, 4)

        text "[current_value]" size 18 min_width 30
