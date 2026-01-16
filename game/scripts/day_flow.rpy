# SeasonsVN - Day Flow
# Day phase progression and core gameplay loop

# =============================================================================
# MAIN DAY LOOP
# =============================================================================

label day_loop:
    """Main loop for a single day."""

    # Start of day
    call start_of_day_phase

    # Action phase
    call action_phase_loop

    # Resolution phase
    call resolution_phase

    # End of day
    call end_of_day_phase

    return

# =============================================================================
# START OF DAY PHASE
# =============================================================================

label start_of_day_phase:
    """Beginning of a new day."""

    $ set_phase("start_of_day")

    # Show day transition
    call screen day_transition_screen

    # Morning flavor text
    $ day_type = get_day_type()

    if current_day == 1:
        narrator "A new cycle begins. Fourteen days stretch before you, full of possibility."
    elif current_day == 14:
        narrator "The final day. Whatever happens today will shape how this cycle ends."
    else:
        if is_early_cycle():
            narrator "Morning light filters through the window. The day awaits."
        elif is_mid_cycle():
            narrator "Another day begins. You've found your rhythm now."
        else:
            narrator "Time moves quickly now. Each moment feels more precious."

    # Check for mandatory spine events
    $ spine_event = check_for_spine_event()
    if spine_event:
        call expression spine_event

    return

# =============================================================================
# ACTION PHASE
# =============================================================================

label action_phase_loop:
    """Player action selection loop."""

    $ set_phase("action")

    label action_loop_start:

    # Check if player has AP
    if current_ap <= 0:
        jump action_phase_end

    # Show home screen and wait for player choice
    call screen home_screen

    $ choice = _return

    if choice == "end_day":
        # Player chose to end day early
        jump action_phase_end

    # If we got here from action screen, choice is an action ID
    if choice and choice != "end_day":
        # This shouldn't happen from home_screen directly
        # Actions come from action_screen
        pass

    jump action_loop_start

label action_phase_end:
    return

# =============================================================================
# ACTION EXECUTION FLOW
# =============================================================================

label execute_player_action(action_id, target_girl=None):
    """Execute a player-selected action with scenes."""

    $ action = get_action(action_id)

    if not action:
        return

    # Check for special action scene
    $ scene_label = should_trigger_action_scene(action_id, target_girl)

    if scene_label:
        # Play the special scene
        call expression scene_label
    else:
        # Execute action with generic feedback
        $ result = execute_action(action_id, target_girl)

        if result["success"]:
            # Show result popup
            call screen action_result(result)
        else:
            # Show error
            call screen notification_popup(result["message"], "error")

    return

# =============================================================================
# SOCIAL ACTION FLOW
# =============================================================================

label social_action_flow:
    """Handle social action selection."""

    # First, select which girl
    call screen girl_select

    $ selected_girl = _return

    if not selected_girl:
        # Cancelled
        return

    # Show social actions available for this girl
    $ social_actions = get_social_actions_for_girl(selected_girl)

    if not social_actions:
        call screen notification_popup("No actions available right now.", "warning")
        return

    # For now, use the generic action screen filtered to social
    # In a full implementation, this would be a dedicated screen
    call screen action_screen

    $ chosen_action = _return

    if chosen_action:
        call execute_player_action(chosen_action, selected_girl)

    return

# =============================================================================
# RESOLUTION PHASE
# =============================================================================

label resolution_phase:
    """End of action phase, before night."""

    $ set_phase("resolution")

    # Summary of the day's activities
    $ actions_count = len(actions_taken_today)

    if actions_count == 0:
        narrator "A quiet day. Sometimes that's exactly what's needed."
    elif actions_count <= 2:
        narrator "A gentle day with time to spare."
    elif actions_count <= 4:
        narrator "A full day, well spent."
    else:
        narrator "An eventful day. You made the most of every moment."

    # Check for evening events
    $ evening_event = check_for_evening_event()
    if evening_event:
        call expression evening_event

    return

# =============================================================================
# END OF DAY PHASE
# =============================================================================

label end_of_day_phase:
    """Night time, preparing for next day."""

    $ set_phase("end_of_day")

    # Night flavor
    narrator "Night falls gently over the town."

    # Apply daily recovery
    $ apply_daily_recovery()

    # Check stress levels
    if is_stressed():
        narrator "The weight of the day lingers. Tomorrow, perhaps some rest is in order."
    elif is_exhausted():
        narrator "You're running on empty. Take care of yourself."

    # Check for night events (rare)
    $ night_event = check_for_night_event()
    if night_event:
        call expression night_event

    # Reflection on relationships
    $ strongest = get_strongest_relationship()
    $ strongest_affection = get_affection(strongest)

    if strongest_affection >= 50:
        $ girl_name = strongest.capitalize()
        narrator "Your thoughts drift to [girl_name] as you fall asleep..."

    return

# =============================================================================
# EVENT CHECKING HELPERS
# =============================================================================

init python:

    def check_for_spine_event():
        """Check if there's a mandatory story event for today."""
        # This will be expanded in event_system.rpy
        if current_day == 1 and "day1_intro" not in spine_events_completed:
            return "spine_day1_intro"
        return None

    def check_for_evening_event():
        """Check for optional evening events."""
        # Placeholder for event system
        return None

    def check_for_night_event():
        """Check for rare night events."""
        # Placeholder for event system
        return None

# =============================================================================
# SPINE EVENTS (MANDATORY STORY BEATS)
# =============================================================================

label spine_day1_intro:
    """Day 1 introduction - meeting the town."""

    $ spine_events_completed.add("day1_intro")

    scene black with fade

    narrator "This small town has a peaceful rhythm all its own."
    narrator "Fourteen days. That's how long you'll be here."
    narrator "Time to meet the locals."

    # Brief intro to each girl
    narrator "At the park, a cheerful girl waves as she jogs by."
    hana "Hey there! New in town?"

    narrator "At the cafe, a quiet girl sketches in the corner."
    yuki "Oh... hello."

    narrator "At the community center, someone greets you warmly."
    mei "Welcome! I'm so glad to have someone new here!"

    narrator "Three people. Fourteen days. Where will your path lead?"

    return

# =============================================================================
# CYCLE END CHECK
# =============================================================================

label check_cycle_end:
    """Called after each day to check if cycle should end."""

    if current_day > 14:
        jump cycle_ending_flow

    return

label cycle_ending_flow:
    """Handle the end of a 14-day cycle."""

    scene black with fade

    narrator "Your fourteen days have come to an end."

    # Determine ending based on relationships
    $ best_girl = get_strongest_relationship()
    $ best_affection = get_affection(best_girl)

    if best_affection >= 80:
        call cycle_ending_deep(best_girl)
    elif best_affection >= 50:
        call cycle_ending_close(best_girl)
    elif best_affection >= 25:
        call cycle_ending_friend(best_girl)
    else:
        call cycle_ending_alone

    # Girl choice for next cycle
    call girl_choice_flow

    # Prepare new cycle
    call prepare_new_cycle_flow

    return

label cycle_ending_deep(girl_id):
    $ girl_name = girl_id.capitalize()
    narrator "These fourteen days brought you closer to [girl_name] than you ever expected."
    narrator "Some connections transcend the ordinary."
    return

label cycle_ending_close(girl_id):
    $ girl_name = girl_id.capitalize()
    narrator "You and [girl_name] have grown close during these two weeks."
    narrator "A friendship worth cherishing."
    return

label cycle_ending_friend(girl_id):
    $ girl_name = girl_id.capitalize()
    narrator "You've made a friend in [girl_name]."
    narrator "Perhaps next time, you'll grow even closer."
    return

label cycle_ending_alone:
    narrator "These two weeks passed quietly."
    narrator "There's always next time to make connections."
    return

label girl_choice_flow:
    """Let player choose focus girl for next cycle."""

    narrator "As one cycle ends, another begins."
    narrator "Who will you focus on next time?"

    call screen girl_select

    $ chosen_girl = _return

    if chosen_girl:
        $ set_focus_girl(chosen_girl)
        $ girl_name = chosen_girl.capitalize()
        narrator "You'll carry thoughts of [girl_name] into the next cycle."

    return

label prepare_new_cycle_flow:
    """Reset for a new cycle."""

    $ complete_cycle()
    $ start_new_cycle()

    narrator "A new cycle begins..."

    return
