# SeasonsVN - Event System
# Event eligibility, scheduling, and triggering

# =============================================================================
# EVENT DATA STORAGE
# =============================================================================

init python:

    # All events loaded from JSON
    EVENTS = {}

    # Event types as per spec
    EVENT_TYPES = {
        "spine": "Mandatory story beats that always occur",
        "conditional": "Triggered when conditions are met",
        "variant": "Same event with different versions based on state",
        "flavor": "Random gentle moments that add atmosphere"
    }

    def load_events():
        """Load event definitions from JSON file."""
        global EVENTS
        data = load_json_data("events.json")
        if data:
            EVENTS = data.get("events", {})
        else:
            EVENTS = get_default_events()

    def get_default_events():
        """Default event definitions as fallback."""
        return {
            # Spine events (mandatory)
            "spine_day1_intro": {
                "id": "spine_day1_intro",
                "type": "spine",
                "day": 1,
                "label": "spine_day1_intro",
                "title": "First Day",
                "description": "Your arrival in town"
            },
            "spine_day7_midpoint": {
                "id": "spine_day7_midpoint",
                "type": "spine",
                "day": 7,
                "label": "spine_day7_midpoint",
                "title": "Halfway",
                "description": "The week's midpoint reflection"
            },
            "spine_day14_finale": {
                "id": "spine_day14_finale",
                "type": "spine",
                "day": 14,
                "label": "spine_day14_finale",
                "title": "The Final Day",
                "description": "Your last day in town"
            }
        }

# =============================================================================
# EVENT RETRIEVAL
# =============================================================================

init python:

    def get_event(event_id):
        """Get an event by its ID."""
        if not EVENTS:
            load_events()
        return EVENTS.get(event_id)

    def get_events_by_type(event_type):
        """Get all events of a specific type."""
        if not EVENTS:
            load_events()

        return [e for e in EVENTS.values() if e.get("type") == event_type]

    def get_events_for_day(day):
        """Get all events scheduled for a specific day."""
        if not EVENTS:
            load_events()

        result = []
        for event in EVENTS.values():
            event_day = event.get("day")
            if event_day:
                if isinstance(event_day, list):
                    if day in event_day:
                        result.append(event)
                elif event_day == day:
                    result.append(event)
        return result

    def get_events_for_girl(girl_id):
        """Get all events associated with a specific girl."""
        if not EVENTS:
            load_events()

        return [e for e in EVENTS.values() if e.get("girl") == girl_id]

# =============================================================================
# EVENT ELIGIBILITY
# =============================================================================

init python:

    def is_event_eligible(event):
        """Check if an event meets all its conditions."""
        if isinstance(event, str):
            event = get_event(event)

        if not event:
            return False

        event_id = event.get("id")

        # Check if already seen (for non-repeatable events)
        if not event.get("repeatable", False):
            if event_id in events_triggered_today:
                return False
            # Check girl-specific events
            girl_id = event.get("girl")
            if girl_id and has_seen_event(girl_id, event_id):
                return False

        # Check day requirement
        day_req = event.get("day")
        if day_req:
            if isinstance(day_req, list):
                if current_day not in day_req:
                    return False
            elif current_day != day_req:
                return False

        # Check day range
        day_min = event.get("day_min")
        day_max = event.get("day_max")
        if day_min and current_day < day_min:
            return False
        if day_max and current_day > day_max:
            return False

        # Check stat requirements
        stat_reqs = event.get("stat_requirements", {})
        for stat_name, min_value in stat_reqs.items():
            if not check_stat_requirement(stat_name, min_value):
                return False

        # Check affection requirements
        girl_id = event.get("girl")
        if girl_id:
            affection_req = event.get("affection_min", 0)
            if get_affection(girl_id) < affection_req:
                return False

            intimacy_req = event.get("intimacy_min", 0)
            if get_intimacy(girl_id) < intimacy_req:
                return False

        # Check resource requirements
        resource_reqs = event.get("resource_requirements", {})
        if resource_reqs.get("energy_min") and current_energy < resource_reqs["energy_min"]:
            return False
        if resource_reqs.get("stress_max") and current_stress > resource_reqs["stress_max"]:
            return False

        # Check prerequisite events
        prereqs = event.get("prerequisites", [])
        for prereq in prereqs:
            if prereq not in spine_events_completed:
                return False

        return True

    def get_eligible_events(event_type=None, girl_id=None):
        """Get all currently eligible events, optionally filtered."""
        if not EVENTS:
            load_events()

        result = []
        for event in EVENTS.values():
            # Filter by type if specified
            if event_type and event.get("type") != event_type:
                continue

            # Filter by girl if specified
            if girl_id and event.get("girl") != girl_id:
                continue

            # Check eligibility
            if is_event_eligible(event):
                result.append(event)

        return result

# =============================================================================
# EVENT SCHEDULING
# =============================================================================

init python:

    def get_spine_event_for_today():
        """Get the mandatory spine event for today, if any."""
        spine_events = get_events_by_type("spine")

        for event in spine_events:
            if event.get("day") == current_day:
                if is_event_eligible(event):
                    return event

        return None

    def get_random_flavor_event():
        """Get a random eligible flavor event."""
        import random

        flavor_events = get_eligible_events("flavor")

        if not flavor_events:
            return None

        # Weight by priority if specified
        weighted = []
        for event in flavor_events:
            weight = event.get("weight", 1)
            weighted.extend([event] * weight)

        if weighted:
            return random.choice(weighted)

        return None

    def get_conditional_events_for_context(context):
        """
        Get conditional events that match the current context.
        Context can be: 'morning', 'action', 'evening', 'night', 'social'
        """
        conditional = get_eligible_events("conditional")

        return [e for e in conditional if context in e.get("contexts", [])]

# =============================================================================
# EVENT TRIGGERING
# =============================================================================

init python:

    def trigger_event(event):
        """
        Trigger an event and mark it as seen.
        Returns the label to call.
        """
        if isinstance(event, str):
            event = get_event(event)

        if not event:
            return None

        event_id = event.get("id")
        label = event.get("label")
        girl_id = event.get("girl")

        # Mark as triggered today
        global events_triggered_today
        events_triggered_today.append(event_id)

        # Mark as seen for girl if applicable
        if girl_id:
            mark_event_seen(girl_id, event_id)

        # Mark spine events as completed
        if event.get("type") == "spine":
            global spine_events_completed
            spine_events_completed.add(event_id)

        return label

    def check_for_spine_event():
        """Check if there's a mandatory story event for today."""
        event = get_spine_event_for_today()
        if event:
            return trigger_event(event)
        return None

    def check_for_conditional_event(context):
        """Check for and potentially trigger a conditional event."""
        events = get_conditional_events_for_context(context)

        if events:
            # Take the highest priority one
            events.sort(key=lambda e: e.get("priority", 0), reverse=True)
            return trigger_event(events[0])

        return None

    def roll_for_flavor_event(chance=0.3):
        """Roll for a random flavor event. Returns label or None."""
        import random

        if random.random() > chance:
            return None

        event = get_random_flavor_event()
        if event:
            return trigger_event(event)

        return None

# =============================================================================
# VARIANT EVENT HANDLING
# =============================================================================

init python:

    def get_event_variant(base_event_id):
        """
        Get the appropriate variant of an event based on current state.
        Variants allow the same event to play differently based on
        relationship levels, stats, or other conditions.
        """
        event = get_event(base_event_id)
        if not event:
            return None

        variants = event.get("variants", [])
        if not variants:
            return event  # Return base event if no variants

        # Check variants in order (first matching wins)
        for variant in variants:
            conditions = variant.get("conditions", {})
            matches = True

            # Check stat conditions
            for stat, value in conditions.get("stats", {}).items():
                if not check_stat_requirement(stat, value):
                    matches = False
                    break

            # Check affection conditions
            girl_id = event.get("girl")
            if girl_id and matches:
                aff_min = conditions.get("affection_min", 0)
                if get_affection(girl_id) < aff_min:
                    matches = False

            # Check intimacy tone
            if girl_id and matches:
                req_tone = conditions.get("intimacy_tone")
                if req_tone and get_intimacy_tone(girl_id) != req_tone:
                    matches = False

            if matches:
                return {**event, **variant, "id": event["id"]}

        # Return base event if no variants match
        return event

# =============================================================================
# EVENT REWARDS
# =============================================================================

init python:

    def apply_event_rewards(event):
        """Apply rewards from completing an event."""
        if isinstance(event, str):
            event = get_event(event)

        if not event:
            return {}

        rewards = event.get("rewards", {})
        changes = {}

        # Stat rewards
        for stat in ["body", "mind", "heart"]:
            if stat in rewards:
                change = modify_stat(stat, rewards[stat])
                if change:
                    changes[stat] = change

        # Resource rewards
        if "energy" in rewards:
            modify_energy(rewards["energy"])
            changes["energy"] = rewards["energy"]

        if "stress" in rewards:
            modify_stress(rewards["stress"])
            changes["stress"] = rewards["stress"]

        if "money" in rewards:
            modify_money(rewards["money"])
            changes["money"] = rewards["money"]

        # Affection rewards
        girl_id = event.get("girl")
        if girl_id:
            if "affection" in rewards:
                change = apply_affection_with_focus_bonus(girl_id, rewards["affection"])
                changes["affection"] = change

            if "intimacy" in rewards:
                change = modify_intimacy(girl_id, rewards["intimacy"])
                changes["intimacy"] = change

        # Unlock rewards
        if "unlock_memory" in rewards:
            add_to_persistent_set("unlocked_memories", rewards["unlock_memory"])
            changes["memory"] = rewards["unlock_memory"]

        if "unlock_cg" in rewards:
            add_to_persistent_set("unlocked_cgs", rewards["unlock_cg"])
            changes["cg"] = rewards["unlock_cg"]

        return changes

# =============================================================================
# LOAD EVENTS ON INIT
# =============================================================================

init 10 python:
    load_events()
