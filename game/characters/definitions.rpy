# SeasonsVN - Character Definitions
# Placeholder characters: Hana, Yuki, Mei

# =============================================================================
# CHARACTER OBJECTS
# =============================================================================

# --- Hana: The Sunshine Girl ---
define hana = Character(
    "Hana",
    color="#ffb347",           # Warm orange
    who_color="#ffb347",
    what_prefix='"',
    what_suffix='"'
)

# --- Yuki: The Quiet Type ---
define yuki = Character(
    "Yuki",
    color="#87ceeb",           # Sky blue
    who_color="#87ceeb",
    what_prefix='"',
    what_suffix='"'
)

# --- Mei: The Social Butterfly ---
define mei = Character(
    "Mei",
    color="#dda0dd",           # Plum
    who_color="#dda0dd",
    what_prefix='"',
    what_suffix='"'
)

# --- Player/Narrator ---
define mc = Character(
    "You",
    color="#ffffff",
    what_prefix='"',
    what_suffix='"'
)

define narrator = Character(
    None,                       # No name displayed
    what_italic=True
)

# =============================================================================
# CHARACTER DATA
# =============================================================================

init python:

    # Comprehensive character data for game logic
    CHARACTER_DATA = {
        "hana": {
            "name": "Hana",
            "full_name": "Hana Tanaka",
            "age": 19,
            "color": "#ffb347",

            # Personality
            "archetype": "Sunshine Girl",
            "traits": ["energetic", "optimistic", "athletic", "impulsive"],
            "description": "Bright and energetic, Hana sees the world as an adventure waiting to happen. She loves outdoor activities and has an infectious enthusiasm that draws people to her.",

            # Preferences
            "preferred_stat": "body",
            "preferred_activities": ["jogging", "hiking", "sports", "exploring"],
            "disliked_activities": ["studying", "staying_indoors"],

            # Affinity bonuses
            "stat_affinity": {
                "body": 1.5,    # 50% bonus affection from body activities
                "mind": 0.8,    # Slight penalty
                "heart": 1.0    # Neutral
            },

            # Dialogue style by intimacy tone
            "dialogue_style": {
                "neutral": "friendly and casual",
                "playful": "teasing and energetic",
                "warm": "affectionate and caring",
                "passionate": "deeply emotional and protective"
            },

            # Key background elements
            "background": {
                "occupation": "University student (Sports Science)",
                "hobby": "Track and field",
                "secret": "Afraid of being alone",
                "dream": "To run a marathon in every country"
            }
        },

        "yuki": {
            "name": "Yuki",
            "full_name": "Yuki Shimizu",
            "age": 20,
            "color": "#87ceeb",

            # Personality
            "archetype": "Quiet Type",
            "traits": ["thoughtful", "artistic", "introverted", "observant"],
            "description": "Quiet and contemplative, Yuki finds beauty in small moments others might miss. She expresses herself through art and carefully chosen words.",

            # Preferences
            "preferred_stat": "mind",
            "preferred_activities": ["reading", "art", "music", "stargazing"],
            "disliked_activities": ["crowded_places", "loud_events"],

            # Affinity bonuses
            "stat_affinity": {
                "body": 0.8,
                "mind": 1.5,
                "heart": 1.0
            },

            # Dialogue style by intimacy tone
            "dialogue_style": {
                "neutral": "polite but distant",
                "reserved": "quietly curious",
                "gentle": "softly affectionate",
                "tender": "vulnerably honest"
            },

            # Key background elements
            "background": {
                "occupation": "Art student",
                "hobby": "Watercolor painting",
                "secret": "Writes poetry but never shows anyone",
                "dream": "To have her art displayed in a gallery"
            }
        },

        "mei": {
            "name": "Mei",
            "full_name": "Mei Chen",
            "age": 21,
            "color": "#dda0dd",

            # Personality
            "archetype": "Social Butterfly",
            "traits": ["confident", "caring", "social", "organized"],
            "description": "Warm and sociable, Mei has a gift for making everyone feel included. She's the glue that holds friend groups together and genuinely cares about others' wellbeing.",

            # Preferences
            "preferred_stat": "heart",
            "preferred_activities": ["socializing", "helping_others", "cooking", "parties"],
            "disliked_activities": ["being_ignored", "conflict"],

            # Affinity bonuses
            "stat_affinity": {
                "body": 1.0,
                "mind": 0.8,
                "heart": 1.5
            },

            # Dialogue style by intimacy tone
            "dialogue_style": {
                "neutral": "warm and welcoming",
                "friendly": "openly affectionate",
                "devoted": "deeply caring",
                "intimate": "completely trusting"
            },

            # Key background elements
            "background": {
                "occupation": "Community college student (Social Work)",
                "hobby": "Organizing events and gatherings",
                "secret": "Sometimes feels like she gives more than she receives",
                "dream": "To build a community center in her hometown"
            }
        }
    }

    def get_character_data(girl_id):
        """Get the full data dict for a character."""
        return CHARACTER_DATA.get(girl_id, {})

    def get_character_trait(girl_id, trait_key):
        """Get a specific trait from character data."""
        data = get_character_data(girl_id)
        return data.get(trait_key)

    def get_stat_affinity_bonus(girl_id, stat_name):
        """
        Get the affinity bonus for a stat with a specific girl.
        Returns a multiplier (1.0 = neutral, 1.5 = bonus, 0.8 = penalty).
        """
        data = get_character_data(girl_id)
        affinities = data.get("stat_affinity", {})
        return affinities.get(stat_name, 1.0)

    def get_preferred_stat(girl_id):
        """Get the stat a girl prefers."""
        data = get_character_data(girl_id)
        return data.get("preferred_stat", "heart")

    def is_preferred_activity(girl_id, activity_id):
        """Check if an activity is preferred by a girl."""
        data = get_character_data(girl_id)
        preferred = data.get("preferred_activities", [])
        return activity_id in preferred

    def is_disliked_activity(girl_id, activity_id):
        """Check if an activity is disliked by a girl."""
        data = get_character_data(girl_id)
        disliked = data.get("disliked_activities", [])
        return activity_id in disliked

# =============================================================================
# CHARACTER EXPRESSIONS (Placeholder for sprites)
# =============================================================================

init python:

    # Expression tags for character sprites
    # These will map to actual image files when art is added
    EXPRESSIONS = {
        "hana": [
            "neutral", "happy", "excited", "surprised",
            "sad", "embarrassed", "thoughtful", "determined"
        ],
        "yuki": [
            "neutral", "calm", "curious", "surprised",
            "sad", "shy", "focused", "gentle"
        ],
        "mei": [
            "neutral", "warm", "cheerful", "surprised",
            "concerned", "playful", "proud", "tender"
        ]
    }

    def get_expression_image(girl_id, expression="neutral"):
        """
        Get the image tag for a character expression.
        Returns a string like 'hana happy' for use with show statements.
        """
        if expression not in EXPRESSIONS.get(girl_id, []):
            expression = "neutral"
        return f"{girl_id} {expression}"

# =============================================================================
# CHARACTER INTRODUCTION LABELS
# =============================================================================

label meet_hana:
    # First meeting with Hana
    scene black with fade

    "You notice a girl jogging past, her ponytail bouncing with each step."
    "She slows down as she spots you, a bright smile spreading across her face."

    # show hana happy at center  # Uncomment when sprites are added

    hana "Hey there! Nice day for a walk, isn't it?"
    hana "I'm Hana. I don't think I've seen you around here before!"

    $ modify_affection("hana", 5)
    $ mark_event_seen("hana", "first_meeting")

    return

label meet_yuki:
    # First meeting with Yuki
    scene black with fade

    "In the corner of the coffee shop, a girl sits alone with a sketchbook."
    "Her pencil moves across the page with practiced ease."
    "She looks up, noticing your gaze, and offers a small, polite smile."

    # show yuki calm at center  # Uncomment when sprites are added

    yuki "Oh... hello."
    yuki "I'm Yuki. I come here to draw sometimes. The light is nice."

    $ modify_affection("yuki", 5)
    $ mark_event_seen("yuki", "first_meeting")

    return

label meet_mei:
    # First meeting with Mei
    scene black with fade

    "A cheerful voice calls out from across the community center."
    "A young woman waves enthusiastically, already walking toward you."

    # show mei warm at center  # Uncomment when sprites are added

    mei "Hi! You must be new here!"
    mei "I'm Mei. I help organize events around town."
    mei "If you ever need anything or want to meet people, just let me know!"

    $ modify_affection("mei", 5)
    $ mark_event_seen("mei", "first_meeting")

    return

# =============================================================================
# CHARACTER UTILITY FUNCTIONS
# =============================================================================

init python:

    def get_character_greeting(girl_id):
        """Get a contextual greeting based on relationship level."""
        level = get_relationship_level(girl_id)
        tone = get_intimacy_tone(girl_id)

        greetings = {
            "hana": {
                "stranger": "Hey!",
                "acquaintance": "Oh, hey there!",
                "friend": "There you are!",
                "close_friend": "I was hoping I'd see you today!",
                "intimate": "I missed you..."
            },
            "yuki": {
                "stranger": "Hello.",
                "acquaintance": "Oh... hi.",
                "friend": "It's nice to see you.",
                "close_friend": "I was thinking about you.",
                "intimate": "...I'm glad you're here."
            },
            "mei": {
                "stranger": "Hi there!",
                "acquaintance": "Hey, good to see you!",
                "friend": "There's my favorite person!",
                "close_friend": "I was just about to call you!",
                "intimate": "I always feel better when you're around."
            }
        }

        return greetings.get(girl_id, {}).get(level, "Hello.")

    def get_all_girl_names():
        """Get a list of all girl names."""
        return ["Hana", "Yuki", "Mei"]

    def get_girl_id_by_name(name):
        """Get girl_id from display name."""
        name_map = {
            "Hana": "hana",
            "Yuki": "yuki",
            "Mei": "mei"
        }
        return name_map.get(name)
