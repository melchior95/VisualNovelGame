# SeasonsVN - Time System
# Day/Phase/Cycle management

# =============================================================================
# TIME INITIALIZATION
# =============================================================================

init python:

    def init_time_system():
        """Initialize time variables at the start of a cycle."""
        global current_day, current_phase, cycle_started
        global events_triggered_today, actions_taken_today

        current_day = 1
        current_phase = "start_of_day"
        cycle_started = True
        events_triggered_today = []
        actions_taken_today = []

    def advance_day():
        """Move to the next day."""
        global current_day, current_phase
        global events_triggered_today, actions_taken_today

        current_day += 1
        current_phase = "start_of_day"

        # Reset daily tracking
        events_triggered_today = []
        actions_taken_today = []

        # Reset daily AP
        reset_daily_ap()

    def set_phase(phase_name):
        """Set the current phase of the day."""
        global current_phase
        valid_phases = ["start_of_day", "action", "resolution", "end_of_day"]

        if phase_name in valid_phases:
            current_phase = phase_name
        else:
            raise ValueError(f"Invalid phase: {phase_name}")

    def get_day_name(day_number=None):
        """Get a display name for the day."""
        if day_number is None:
            day_number = current_day

        day_names = [
            "Day One",
            "Day Two",
            "Day Three",
            "Day Four",
            "Day Five",
            "Day Six",
            "Day Seven",
            "Day Eight",
            "Day Nine",
            "Day Ten",
            "Day Eleven",
            "Day Twelve",
            "Day Thirteen",
            "The Final Day"
        ]

        if 1 <= day_number <= 14:
            return day_names[day_number - 1]
        return f"Day {day_number}"

    def get_phase_name(phase=None):
        """Get a display name for the phase."""
        if phase is None:
            phase = current_phase

        phase_names = {
            "start_of_day": "Morning",
            "action": "Daytime",
            "resolution": "Evening",
            "end_of_day": "Night"
        }

        return phase_names.get(phase, phase)

    def is_early_cycle():
        """Check if we're in the early part of the cycle (days 1-5)."""
        return current_day <= 5

    def is_mid_cycle():
        """Check if we're in the middle of the cycle (days 6-10)."""
        return 6 <= current_day <= 10

    def is_late_cycle():
        """Check if we're in the late part of the cycle (days 11-14)."""
        return current_day >= 11

    def is_final_day():
        """Check if it's day 14."""
        return current_day == 14

    def get_cycle_progress():
        """Return cycle progress as a percentage (0.0 to 1.0)."""
        return (current_day - 1) / (CYCLE_LENGTH - 1)

    def days_remaining():
        """Return the number of days left in the cycle."""
        return CYCLE_LENGTH - current_day

# =============================================================================
# CYCLE MANAGEMENT
# =============================================================================

init python:

    def complete_cycle():
        """Mark the current cycle as complete and prepare for the next."""
        global persistent

        # Update persistent counters
        persistent.total_cycles_completed += 1
        persistent.current_cycle_number += 1

        # Record which girl was focused this cycle
        if focus_girl:
            if not hasattr(persistent, 'cycle_girl_history'):
                persistent.cycle_girl_history = []
            persistent.cycle_girl_history.append(focus_girl)

    def start_new_cycle():
        """Begin a new 14-day cycle."""
        # Complete the previous cycle if one was in progress
        if cycle_started:
            complete_cycle()

        # Reset all cycle variables
        reset_cycle_variables()

# =============================================================================
# SPECIAL DAY CHECKS
# =============================================================================

init python:

    def is_story_beat_day():
        """
        Check if today is a mandatory story beat day.
        Story beats occur on specific days to ensure narrative pacing.
        """
        story_beat_days = [1, 3, 5, 7, 10, 12, 14]
        return current_day in story_beat_days

    def is_free_day():
        """Check if today has no mandatory events."""
        return not is_story_beat_day()

    def get_day_type():
        """
        Return the type of day for event scheduling.
        Returns: 'intro', 'early', 'mid', 'climax', 'resolution', 'finale'
        """
        if current_day == 1:
            return "intro"
        elif current_day <= 4:
            return "early"
        elif current_day <= 9:
            return "mid"
        elif current_day <= 11:
            return "climax"
        elif current_day <= 13:
            return "resolution"
        else:
            return "finale"

# =============================================================================
# TIME DISPLAY HELPERS
# =============================================================================

init python:

    def get_time_string():
        """Get a formatted string showing current day and phase."""
        day_name = get_day_name()
        phase_name = get_phase_name()
        return f"{day_name} - {phase_name}"

    def get_cycle_string():
        """Get a formatted string showing the current cycle number."""
        cycle_num = persistent.current_cycle_number
        if cycle_num == 1:
            return "First Cycle"
        elif cycle_num == 2:
            return "Second Cycle"
        elif cycle_num == 3:
            return "Third Cycle"
        else:
            return f"Cycle {cycle_num}"

# =============================================================================
# DAY TRANSITION EFFECTS
# =============================================================================

label day_transition:
    # Visual transition between days
    scene black with fade

    $ day_name = get_day_name()

    centered "{size=+20}[day_name]{/size}"

    pause 1.0

    return

label phase_transition:
    # Subtle transition between phases
    $ phase_name = get_phase_name()

    "{i}[phase_name]...{/i}"

    return
