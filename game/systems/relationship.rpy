# SeasonsVN - Relationship System
# Per-girl Affection, Intimacy, and Intimacy Tone

# =============================================================================
# RELATIONSHIP INITIALIZATION
# =============================================================================

init python:

    # Valid girl IDs
    GIRL_IDS = ["hana", "yuki", "mei"]

    # Intimacy tone progressions for each girl
    INTIMACY_TONES = {
        "hana": ["neutral", "playful", "warm", "passionate"],
        "yuki": ["neutral", "reserved", "gentle", "tender"],
        "mei": ["neutral", "friendly", "devoted", "intimate"]
    }

    def init_relationships():
        """Initialize relationship variables at the start of a cycle."""
        global hana_affection, hana_intimacy, hana_intimacy_tone, hana_events_seen
        global yuki_affection, yuki_intimacy, yuki_intimacy_tone, yuki_events_seen
        global mei_affection, mei_intimacy, mei_intimacy_tone, mei_events_seen
        global focus_girl

        # Hana
        hana_affection = 0
        hana_intimacy = 0
        hana_intimacy_tone = "neutral"
        hana_events_seen = set()

        # Yuki
        yuki_affection = 0
        yuki_intimacy = 0
        yuki_intimacy_tone = "neutral"
        yuki_events_seen = set()

        # Mei
        mei_affection = 0
        mei_intimacy = 0
        mei_intimacy_tone = "neutral"
        mei_events_seen = set()

        # No focus girl initially
        focus_girl = None

# =============================================================================
# AFFECTION MANAGEMENT
# =============================================================================

init python:

    def get_affection(girl_id):
        """Get the current affection level for a girl."""
        if girl_id == "hana":
            return hana_affection
        elif girl_id == "yuki":
            return yuki_affection
        elif girl_id == "mei":
            return mei_affection
        return 0

    def modify_affection(girl_id, amount):
        """
        Modify affection for a girl.
        Returns the actual change applied.
        """
        global hana_affection, yuki_affection, mei_affection

        if girl_id == "hana":
            old = hana_affection
            hana_affection = clamp_affection(hana_affection + amount)
            change = hana_affection - old
        elif girl_id == "yuki":
            old = yuki_affection
            yuki_affection = clamp_affection(yuki_affection + amount)
            change = yuki_affection - old
        elif girl_id == "mei":
            old = mei_affection
            mei_affection = clamp_affection(mei_affection + amount)
            change = mei_affection - old
        else:
            return 0

        # Check for intimacy tone advancement
        check_intimacy_tone_advancement(girl_id)

        return change

    def clamp_affection(value):
        """Clamp affection between 0 and AFFECTION_CAP."""
        return max(0, min(AFFECTION_CAP, value))

    def set_affection(girl_id, value):
        """Set affection to a specific value."""
        global hana_affection, yuki_affection, mei_affection

        value = clamp_affection(value)

        if girl_id == "hana":
            hana_affection = value
        elif girl_id == "yuki":
            yuki_affection = value
        elif girl_id == "mei":
            mei_affection = value

        check_intimacy_tone_advancement(girl_id)

# =============================================================================
# INTIMACY MANAGEMENT
# =============================================================================

init python:

    def get_intimacy(girl_id):
        """Get the current intimacy level for a girl."""
        if girl_id == "hana":
            return hana_intimacy
        elif girl_id == "yuki":
            return yuki_intimacy
        elif girl_id == "mei":
            return mei_intimacy
        return 0

    def modify_intimacy(girl_id, amount):
        """
        Modify intimacy for a girl.
        Intimacy growth is gated by affection level.
        """
        global hana_intimacy, yuki_intimacy, mei_intimacy

        affection = get_affection(girl_id)

        # Intimacy can't exceed affection
        if girl_id == "hana":
            old = hana_intimacy
            max_intimacy = min(INTIMACY_CAP, affection)
            hana_intimacy = max(0, min(max_intimacy, hana_intimacy + amount))
            return hana_intimacy - old
        elif girl_id == "yuki":
            old = yuki_intimacy
            max_intimacy = min(INTIMACY_CAP, affection)
            yuki_intimacy = max(0, min(max_intimacy, yuki_intimacy + amount))
            return yuki_intimacy - old
        elif girl_id == "mei":
            old = mei_intimacy
            max_intimacy = min(INTIMACY_CAP, affection)
            mei_intimacy = max(0, min(max_intimacy, mei_intimacy + amount))
            return mei_intimacy - old

        return 0

    def get_intimacy_tone(girl_id):
        """Get the current intimacy tone for a girl."""
        if girl_id == "hana":
            return hana_intimacy_tone
        elif girl_id == "yuki":
            return yuki_intimacy_tone
        elif girl_id == "mei":
            return mei_intimacy_tone
        return "neutral"

    def check_intimacy_tone_advancement(girl_id):
        """
        Check if intimacy tone should advance based on affection level.
        Tone advances at affection thresholds: 25, 50, 75
        """
        global hana_intimacy_tone, yuki_intimacy_tone, mei_intimacy_tone

        affection = get_affection(girl_id)
        tones = INTIMACY_TONES.get(girl_id, ["neutral"])

        # Determine which tone tier we should be at
        if affection >= 75:
            target_index = 3
        elif affection >= 50:
            target_index = 2
        elif affection >= 25:
            target_index = 1
        else:
            target_index = 0

        target_index = min(target_index, len(tones) - 1)
        new_tone = tones[target_index]

        # Update the tone
        if girl_id == "hana":
            hana_intimacy_tone = new_tone
        elif girl_id == "yuki":
            yuki_intimacy_tone = new_tone
        elif girl_id == "mei":
            mei_intimacy_tone = new_tone

# =============================================================================
# RELATIONSHIP LEVEL CHECKS
# =============================================================================

init python:

    def get_relationship_level(girl_id):
        """
        Get the relationship level as a string.
        Returns: 'stranger', 'acquaintance', 'friend', 'close_friend', 'intimate'
        """
        affection = get_affection(girl_id)

        if affection >= AFFECTION_DEEP:
            return "intimate"
        elif affection >= AFFECTION_CLOSE:
            return "close_friend"
        elif affection >= AFFECTION_FRIEND:
            return "friend"
        elif affection >= AFFECTION_ACQUAINTANCE:
            return "acquaintance"
        else:
            return "stranger"

    def get_relationship_level_name(girl_id):
        """Get a display-friendly relationship level name."""
        level = get_relationship_level(girl_id)
        names = {
            "stranger": "Just Met",
            "acquaintance": "Acquaintance",
            "friend": "Friend",
            "close_friend": "Close Friend",
            "intimate": "Special Bond"
        }
        return names.get(level, level)

    def check_relationship_requirement(girl_id, min_level):
        """
        Check if relationship with a girl meets a minimum level.
        min_level can be a number or a level string.
        """
        if isinstance(min_level, str):
            levels = ["stranger", "acquaintance", "friend", "close_friend", "intimate"]
            current = get_relationship_level(girl_id)
            return levels.index(current) >= levels.index(min_level)
        else:
            return get_affection(girl_id) >= min_level

# =============================================================================
# FOCUS GIRL
# =============================================================================

init python:

    def set_focus_girl(girl_id):
        """Set the focus girl for this cycle."""
        global focus_girl

        if girl_id in GIRL_IDS or girl_id is None:
            focus_girl = girl_id

    def get_focus_girl():
        """Get the current focus girl."""
        return focus_girl

    def is_focus_girl(girl_id):
        """Check if a girl is the current focus."""
        return focus_girl == girl_id

    def get_focus_bonus():
        """
        Get bonus multiplier for focus girl interactions.
        Focus girl gets 1.5x affection gains.
        """
        return 1.5

# =============================================================================
# EVENT TRACKING
# =============================================================================

init python:

    def mark_event_seen(girl_id, event_id):
        """Mark an event as seen for a specific girl."""
        global hana_events_seen, yuki_events_seen, mei_events_seen

        if girl_id == "hana":
            hana_events_seen.add(event_id)
        elif girl_id == "yuki":
            yuki_events_seen.add(event_id)
        elif girl_id == "mei":
            mei_events_seen.add(event_id)

    def has_seen_event(girl_id, event_id):
        """Check if a specific event has been seen."""
        if girl_id == "hana":
            return event_id in hana_events_seen
        elif girl_id == "yuki":
            return event_id in yuki_events_seen
        elif girl_id == "mei":
            return event_id in mei_events_seen
        return False

    def get_events_seen_count(girl_id):
        """Get the number of events seen with a girl."""
        if girl_id == "hana":
            return len(hana_events_seen)
        elif girl_id == "yuki":
            return len(yuki_events_seen)
        elif girl_id == "mei":
            return len(mei_events_seen)
        return 0

# =============================================================================
# RELATIONSHIP UTILITIES
# =============================================================================

init python:

    def get_all_relationships():
        """Get a dict of all relationship data."""
        return {
            "hana": {
                "affection": hana_affection,
                "intimacy": hana_intimacy,
                "tone": hana_intimacy_tone,
                "level": get_relationship_level("hana")
            },
            "yuki": {
                "affection": yuki_affection,
                "intimacy": yuki_intimacy,
                "tone": yuki_intimacy_tone,
                "level": get_relationship_level("yuki")
            },
            "mei": {
                "affection": mei_affection,
                "intimacy": mei_intimacy,
                "tone": mei_intimacy_tone,
                "level": get_relationship_level("mei")
            }
        }

    def get_strongest_relationship():
        """Return the girl_id with the highest affection."""
        relationships = [
            ("hana", hana_affection),
            ("yuki", yuki_affection),
            ("mei", mei_affection)
        ]
        return max(relationships, key=lambda x: x[1])[0]

    def apply_affection_with_focus_bonus(girl_id, base_amount):
        """
        Apply affection gain with focus girl bonus if applicable.
        """
        if is_focus_girl(girl_id) and base_amount > 0:
            amount = int(base_amount * get_focus_bonus())
        else:
            amount = base_amount

        return modify_affection(girl_id, amount)

# =============================================================================
# RELATIONSHIP DISPLAY
# =============================================================================

init python:

    def get_affection_hearts(girl_id, max_hearts=5):
        """Get a heart-based display string for affection."""
        affection = get_affection(girl_id)
        filled = int((affection / AFFECTION_CAP) * max_hearts)
        empty = max_hearts - filled

        return "♥" * filled + "♡" * empty

    def get_relationship_color(girl_id):
        """Get the color associated with a girl."""
        colors = {
            "hana": "#ffb347",   # Warm orange
            "yuki": "#87ceeb",   # Sky blue
            "mei": "#dda0dd"     # Plum
        }
        return colors.get(girl_id, "#ffffff")

screen relationship_display():
    """Display relationship status for all girls."""

    frame:
        xalign 1.0
        yalign 0.3
        xpadding 20
        ypadding 15

        vbox:
            spacing 15

            text "Relationships" size 24

            for girl_id in GIRL_IDS:
                $ girl_name = girl_id.capitalize()
                $ affection = get_affection(girl_id)
                $ hearts = get_affection_hearts(girl_id)
                $ color = get_relationship_color(girl_id)

                hbox:
                    spacing 10
                    text "[girl_name]:" color color min_width 60
                    text "[hearts]" color color

screen relationship_detail(girl_id):
    """Detailed relationship view for a specific girl."""

    $ girl_name = girl_id.capitalize()
    $ affection = get_affection(girl_id)
    $ intimacy = get_intimacy(girl_id)
    $ tone = get_intimacy_tone(girl_id)
    $ level = get_relationship_level_name(girl_id)
    $ color = get_relationship_color(girl_id)

    frame:
        xalign 0.5
        yalign 0.5
        xpadding 30
        ypadding 20

        vbox:
            spacing 15

            text "[girl_name]" size 32 color color xalign 0.5

            null height 10

            hbox:
                spacing 20
                text "Status:"
                text "[level]" color color

            hbox:
                spacing 20
                text "Affection:"
                bar value affection range AFFECTION_CAP xsize 200

            hbox:
                spacing 20
                text "Intimacy:"
                bar value intimacy range INTIMACY_CAP xsize 200

            hbox:
                spacing 20
                text "Tone:"
                text "[tone]" style "italic"
