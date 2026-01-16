# SeasonsVN - Main Entry Point
# A slice-of-life visual novel with 14-day repeating cycles

# =============================================================================
# INITIALIZATION
# =============================================================================

init python:
    import json
    import os

    # Helper function to load JSON data files
    def load_json_data(filename):
        """Load a JSON file from the data directory."""
        path = os.path.join(config.gamedir, "data", filename)
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
        except json.JSONDecodeError:
            return {}

# =============================================================================
# GAME START
# =============================================================================

label start:
    # Initialize or reset cycle-based variables
    call initialize_new_cycle

    # Show intro or skip to day 1 based on first play
    if not persistent.has_played_before:
        call intro_sequence
        $ persistent.has_played_before = True

    # Main game loop
    call main_game_loop

    return

# =============================================================================
# INTRO SEQUENCE
# =============================================================================

label intro_sequence:
    scene black with fade

    "Welcome to a small town where seasons change slowly..."
    "...and every day is a chance to connect."

    "You have 14 days ahead of you."
    "What you do with them is up to you."

    return

# =============================================================================
# MAIN GAME LOOP
# =============================================================================

label main_game_loop:
    # Loop through all 14 days using day_flow.rpy
    while current_day <= 14:
        # Use the day loop from day_flow.rpy
        call day_loop

        # Advance to next day
        $ advance_day()

    # Cycle complete - go to ending (in cycle_flow.rpy)
    jump end_of_cycle

# =============================================================================
# INITIALIZATION LABELS
# =============================================================================

label initialize_new_cycle:
    # Initialize all cycle-based variables
    $ init_time_system()
    $ init_resources()
    $ init_stats()
    $ init_relationships()
    return
