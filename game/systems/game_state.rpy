# SeasonsVN - Core Game State
# Central state management for all game variables

# =============================================================================
# PERSISTENT DATA (Survives across cycles)
# =============================================================================

# Meta-progression
default persistent.has_played_before = False
default persistent.total_cycles_completed = 0
default persistent.current_cycle_number = 1

# Collection unlocks
default persistent.unlocked_memories = set()      # Set of memory IDs
default persistent.unlocked_cgs = set()           # Set of CG IDs
default persistent.unlocked_titles = set()        # Set of title IDs
default persistent.unlocked_cosmetics = set()     # Set of cosmetic IDs

# Gacha tracking
default persistent.gacha_pity_counter = 0         # Pulls since last rare
default persistent.total_gacha_pulls = 0

# Girl history (which girl was focused each cycle)
default persistent.cycle_girl_history = []        # List of girl IDs

# =============================================================================
# CYCLE-BASED DATA (Resets each 14-day cycle)
# =============================================================================

# --- Time ---
default current_day = 1                           # 1-14
default current_phase = "start_of_day"            # start_of_day, action, resolution, end_of_day
default cycle_started = False

# --- Resources ---
default current_ap = 6                            # Action Points (5-6 per day)
default max_ap = 6
default current_energy = 70                       # 0-100
default current_stress = 20                       # 0-100 (higher = worse)
default current_money = 100                       # Currency

# --- Core Stats (Body, Mind, Heart) ---
default stat_body = 10                            # Physical fitness, health
default stat_mind = 10                            # Knowledge, focus, creativity
default stat_heart = 10                           # Social grace, empathy, charm

# --- Relationship: Hana ---
default hana_affection = 0                        # 0-100, general relationship
default hana_intimacy = 0                         # 0-100, romantic closeness
default hana_intimacy_tone = "neutral"            # playful, warm, etc.
default hana_events_seen = set()                  # Set of event IDs

# --- Relationship: Yuki ---
default yuki_affection = 0
default yuki_intimacy = 0
default yuki_intimacy_tone = "neutral"            # reserved, gentle, etc.
default yuki_events_seen = set()

# --- Relationship: Mei ---
default mei_affection = 0
default mei_intimacy = 0
default mei_intimacy_tone = "neutral"             # friendly, devoted, etc.
default mei_events_seen = set()

# --- Focus Girl ---
default focus_girl = None                         # "hana", "yuki", or "mei"

# --- Event Tracking ---
default events_triggered_today = []               # Events already triggered this day
default spine_events_completed = set()            # Mandatory story beats completed

# --- Exploration ---
default exploration_risk_posture = "careful"      # careful, focused, bold
default discoveries_this_cycle = set()            # Things discovered this cycle
default exploration_streak = 0                    # Consecutive exploration days

# --- Actions Today ---
default actions_taken_today = []                  # List of action IDs taken today

# =============================================================================
# TEMPORARY STATE (Not saved, resets on load)
# =============================================================================

default temp_action_result = None                 # Result of last action
default temp_event_queue = []                     # Events queued to trigger
default temp_dialogue_flags = {}                  # Flags for current dialogue

# =============================================================================
# CONSTANTS
# =============================================================================

define CYCLE_LENGTH = 14                          # Days per cycle
define BASE_AP_PER_DAY = 6                        # Starting AP each day
define MAX_ENERGY = 100
define MAX_STRESS = 100
define STAT_CAP = 100                             # Max for Body/Mind/Heart

define AFFECTION_CAP = 100
define INTIMACY_CAP = 100

# Stat thresholds for events
define STAT_LOW = 20
define STAT_MED = 40
define STAT_HIGH = 60
define STAT_VERY_HIGH = 80

# Relationship thresholds
define AFFECTION_ACQUAINTANCE = 20
define AFFECTION_FRIEND = 40
define AFFECTION_CLOSE = 60
define AFFECTION_DEEP = 80

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

init python:

    def get_girl_data(girl_id):
        """Get the affection/intimacy data for a specific girl."""
        if girl_id == "hana":
            return {
                "affection": hana_affection,
                "intimacy": hana_intimacy,
                "tone": hana_intimacy_tone,
                "events_seen": hana_events_seen
            }
        elif girl_id == "yuki":
            return {
                "affection": yuki_affection,
                "intimacy": yuki_intimacy,
                "tone": yuki_intimacy_tone,
                "events_seen": yuki_events_seen
            }
        elif girl_id == "mei":
            return {
                "affection": mei_affection,
                "intimacy": mei_intimacy,
                "tone": mei_intimacy_tone,
                "events_seen": mei_events_seen
            }
        return None

    def get_highest_affection_girl():
        """Return the girl ID with the highest affection."""
        girls = [
            ("hana", hana_affection),
            ("yuki", yuki_affection),
            ("mei", mei_affection)
        ]
        return max(girls, key=lambda x: x[1])[0]

    def is_stat_check_passed(stat_name, threshold):
        """Check if a stat meets or exceeds a threshold."""
        stat_value = 0
        if stat_name == "body":
            stat_value = stat_body
        elif stat_name == "mind":
            stat_value = stat_mind
        elif stat_name == "heart":
            stat_value = stat_heart
        return stat_value >= threshold

    def reset_cycle_variables():
        """Reset all cycle-based variables to defaults."""
        global current_day, current_phase, cycle_started
        global current_ap, max_ap, current_energy, current_stress, current_money
        global stat_body, stat_mind, stat_heart
        global hana_affection, hana_intimacy, hana_intimacy_tone, hana_events_seen
        global yuki_affection, yuki_intimacy, yuki_intimacy_tone, yuki_events_seen
        global mei_affection, mei_intimacy, mei_intimacy_tone, mei_events_seen
        global focus_girl, events_triggered_today, spine_events_completed
        global exploration_risk_posture, discoveries_this_cycle, exploration_streak
        global actions_taken_today

        # Time
        current_day = 1
        current_phase = "start_of_day"
        cycle_started = True

        # Resources
        current_ap = 6
        max_ap = 6
        current_energy = 70
        current_stress = 20
        current_money = 100

        # Stats
        stat_body = 10
        stat_mind = 10
        stat_heart = 10

        # Relationships
        hana_affection = 0
        hana_intimacy = 0
        hana_intimacy_tone = "neutral"
        hana_events_seen = set()

        yuki_affection = 0
        yuki_intimacy = 0
        yuki_intimacy_tone = "neutral"
        yuki_events_seen = set()

        mei_affection = 0
        mei_intimacy = 0
        mei_intimacy_tone = "neutral"
        mei_events_seen = set()

        # Other
        focus_girl = None
        events_triggered_today = []
        spine_events_completed = set()
        exploration_risk_posture = "careful"
        discoveries_this_cycle = set()
        exploration_streak = 0
        actions_taken_today = []

    def increment_persistent_counter(counter_name, amount=1):
        """Safely increment a persistent counter."""
        current = getattr(persistent, counter_name, 0)
        setattr(persistent, counter_name, current + amount)

    def add_to_persistent_set(set_name, item):
        """Add an item to a persistent set."""
        current_set = getattr(persistent, set_name, set())
        current_set.add(item)
        setattr(persistent, set_name, current_set)
