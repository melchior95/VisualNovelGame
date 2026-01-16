# SeasonsVN - Action System
# Action definitions, execution, and effects

# =============================================================================
# ACTION DATA STORAGE
# =============================================================================

init python:

    # All available actions loaded from JSON or defined here
    ACTIONS = {}

    def load_actions():
        """Load action definitions from JSON file."""
        global ACTIONS
        data = load_json_data("actions.json")
        if data:
            ACTIONS = data.get("actions", {})
        else:
            # Fallback to hardcoded actions if JSON fails
            ACTIONS = get_default_actions()

    def get_default_actions():
        """Default action definitions as fallback."""
        return {
            # Growth actions
            "exercise": {
                "id": "exercise",
                "name": "Exercise",
                "category": "growth",
                "description": "Work out to improve your physical fitness.",
                "ap_cost": 1,
                "energy_cost": 15,
                "money_cost": 0,
                "effects": {"body": 5, "stress": -5},
                "requirements": {}
            },
            "study": {
                "id": "study",
                "name": "Study",
                "category": "growth",
                "description": "Hit the books and expand your knowledge.",
                "ap_cost": 1,
                "energy_cost": 10,
                "money_cost": 0,
                "effects": {"mind": 5},
                "requirements": {}
            },
            "socialize": {
                "id": "socialize",
                "name": "Socialize",
                "category": "growth",
                "description": "Hang out at popular spots to improve social skills.",
                "ap_cost": 1,
                "energy_cost": 10,
                "money_cost": 10,
                "effects": {"heart": 5},
                "requirements": {}
            },

            # Recovery actions
            "rest": {
                "id": "rest",
                "name": "Rest",
                "category": "recovery",
                "description": "Take it easy and recover energy.",
                "ap_cost": 1,
                "energy_cost": 0,
                "money_cost": 0,
                "effects": {"energy": 25, "stress": -10},
                "requirements": {}
            },
            "meditation": {
                "id": "meditation",
                "name": "Meditation",
                "category": "recovery",
                "description": "Clear your mind and find inner peace.",
                "ap_cost": 1,
                "energy_cost": 5,
                "money_cost": 0,
                "effects": {"stress": -20, "mind": 2},
                "requirements": {}
            },

            # Social actions (generic - specific girl is chosen at runtime)
            "hangout": {
                "id": "hangout",
                "name": "Hang Out",
                "category": "social",
                "description": "Spend casual time together.",
                "ap_cost": 1,
                "energy_cost": 10,
                "money_cost": 0,
                "effects": {"affection": 5},
                "requirements": {}
            },
            "date": {
                "id": "date",
                "name": "Go on a Date",
                "category": "social",
                "description": "Plan something special together.",
                "ap_cost": 2,
                "energy_cost": 15,
                "money_cost": 30,
                "effects": {"affection": 10, "intimacy": 5},
                "requirements": {"affection": 30}
            },

            # Exploration actions
            "explore_town": {
                "id": "explore_town",
                "name": "Explore Town",
                "category": "exploration",
                "description": "Wander around and see what you find.",
                "ap_cost": 1,
                "energy_cost": 10,
                "money_cost": 0,
                "effects": {},
                "requirements": {},
                "triggers_exploration": True
            },

            # Special actions
            "work": {
                "id": "work",
                "name": "Part-time Job",
                "category": "special",
                "description": "Earn some money with a part-time job.",
                "ap_cost": 2,
                "energy_cost": 25,
                "money_cost": 0,
                "effects": {"money": 50, "stress": 10},
                "requirements": {}
            }
        }

# =============================================================================
# ACTION RETRIEVAL
# =============================================================================

init python:

    def get_action(action_id):
        """Get an action by its ID."""
        if not ACTIONS:
            load_actions()
        return ACTIONS.get(action_id)

    def get_actions_by_category(category):
        """Get all actions in a category."""
        if not ACTIONS:
            load_actions()

        result = []
        for action_id, action in ACTIONS.items():
            if action.get("category") == category:
                result.append(action)

        # Sort by name
        result.sort(key=lambda x: x.get("name", ""))
        return result

    def get_all_actions():
        """Get all available actions."""
        if not ACTIONS:
            load_actions()
        return list(ACTIONS.values())

    def get_available_actions():
        """Get all actions the player can currently afford."""
        if not ACTIONS:
            load_actions()

        result = []
        for action in ACTIONS.values():
            if can_perform_action(action):
                result.append(action)
        return result

# =============================================================================
# ACTION VALIDATION
# =============================================================================

init python:

    def can_perform_action(action):
        """Check if the player can perform an action."""
        if isinstance(action, str):
            action = get_action(action)

        if not action:
            return False

        # Check AP
        if not has_ap(action.get("ap_cost", 1)):
            return False

        # Check energy
        energy_cost = action.get("energy_cost", 0)
        if current_energy < energy_cost:
            return False

        # Check money
        money_cost = action.get("money_cost", 0)
        if not has_money(money_cost):
            return False

        # Check stat requirements
        requirements = action.get("requirements", {})
        for req_type, req_value in requirements.items():
            if req_type in ["body", "mind", "heart"]:
                if not check_stat_requirement(req_type, req_value):
                    return False
            elif req_type == "affection":
                # For social actions, we check this at girl selection
                pass
            elif req_type == "day":
                if current_day not in req_value if isinstance(req_value, list) else current_day != req_value:
                    return False

        return True

    def get_action_unavailable_reason(action):
        """Get a human-readable reason why an action can't be performed."""
        if isinstance(action, str):
            action = get_action(action)

        if not action:
            return "Action not found"

        if not has_ap(action.get("ap_cost", 1)):
            return "Not enough Action Points"

        if current_energy < action.get("energy_cost", 0):
            return "Not enough Energy"

        if not has_money(action.get("money_cost", 0)):
            return "Not enough Money"

        return "Requirements not met"

# =============================================================================
# ACTION EXECUTION
# =============================================================================

init python:

    def execute_action(action_id, target_girl=None):
        """
        Execute an action and apply its effects.
        Returns a result dict with changes made.
        """
        action = get_action(action_id)
        if not action:
            return {"success": False, "message": "Invalid action"}

        if not can_perform_action(action):
            return {"success": False, "message": get_action_unavailable_reason(action)}

        result = {
            "success": True,
            "action_id": action_id,
            "action_name": action.get("name", "Action"),
            "stat_changes": {},
            "message": ""
        }

        # Pay costs
        ap_cost = action.get("ap_cost", 1)
        energy_cost = action.get("energy_cost", 0)
        money_cost = action.get("money_cost", 0)

        spend_ap(ap_cost)
        modify_energy(-energy_cost)
        if money_cost > 0:
            spend_money(money_cost)

        # Apply effects
        effects = action.get("effects", {})

        # Stat effects
        for stat in ["body", "mind", "heart"]:
            if stat in effects:
                change = apply_stat_change(stat, effects[stat])
                if change != 0:
                    result["stat_changes"][stat] = change

        # Resource effects
        if "energy" in effects:
            modify_energy(effects["energy"])
            result["stat_changes"]["energy"] = effects["energy"]

        if "stress" in effects:
            modify_stress(effects["stress"])
            result["stat_changes"]["stress"] = effects["stress"]

        if "money" in effects:
            modify_money(effects["money"])
            result["stat_changes"]["money"] = effects["money"]

        # Relationship effects (for social actions)
        if target_girl and action.get("category") == "social":
            affection_gain = effects.get("affection", 0)
            intimacy_gain = effects.get("intimacy", 0)

            if affection_gain > 0:
                actual_gain = apply_affection_with_focus_bonus(target_girl, affection_gain)
                result["stat_changes"]["affection"] = actual_gain

            if intimacy_gain > 0:
                actual_gain = modify_intimacy(target_girl, intimacy_gain)
                result["stat_changes"]["intimacy"] = actual_gain

        # Track action
        global actions_taken_today
        actions_taken_today.append(action_id)

        # Generate result message
        result["message"] = generate_action_message(action, result)

        return result

    def generate_action_message(action, result):
        """Generate a flavor message for the action result."""
        category = action.get("category", "")
        action_id = action.get("id", "")

        messages = {
            "exercise": "You worked up a good sweat!",
            "study": "Your mind feels sharper.",
            "socialize": "You had some good conversations.",
            "rest": "You feel refreshed.",
            "meditation": "Your mind is calm and clear.",
            "work": "Hard work pays off!",
            "hangout": "You had a nice time together.",
            "date": "It was a special time together.",
            "explore_town": "You wandered around and took in the sights."
        }

        return messages.get(action_id, "Action completed.")

# =============================================================================
# SOCIAL ACTION HANDLING
# =============================================================================

init python:

    def get_social_actions_for_girl(girl_id):
        """Get social actions available for a specific girl."""
        actions = get_actions_by_category("social")
        available = []

        affection = get_affection(girl_id)

        for action in actions:
            # Check affection requirement
            req_affection = action.get("requirements", {}).get("affection", 0)
            if affection >= req_affection:
                # Check if can afford
                if can_perform_action(action):
                    available.append(action)

        return available

    def can_do_social_action_with_girl(action, girl_id):
        """Check if a social action can be done with a specific girl."""
        if not can_perform_action(action):
            return False

        req_affection = action.get("requirements", {}).get("affection", 0)
        if get_affection(girl_id) < req_affection:
            return False

        return True

# =============================================================================
# ACTION SCENE TRIGGERS
# =============================================================================

init python:

    def should_trigger_action_scene(action_id, target_girl=None):
        """
        Determine if an action should trigger a scene.
        Returns a label to jump to, or None.
        """
        action = get_action(action_id)
        if not action:
            return None

        # Social actions can trigger girl events
        if action.get("category") == "social" and target_girl:
            return check_for_social_event(target_girl, action_id)

        # Exploration can trigger discoveries
        if action.get("triggers_exploration"):
            return check_for_exploration_event()

        return None

    def check_for_social_event(girl_id, action_id):
        """Check if a social action triggers a special event."""
        # This will be expanded in the event system
        return None

    def check_for_exploration_event():
        """Check if exploration triggers a discovery event."""
        # This will be expanded in the exploration system
        return None

# =============================================================================
# LOAD ACTIONS ON INIT
# =============================================================================

init 10 python:
    load_actions()
