# SeasonsVN - Resource System
# Action Points, Energy, Stress, and Money management

# =============================================================================
# RESOURCE INITIALIZATION
# =============================================================================

init python:

    def init_resources():
        """Initialize resource variables at the start of a cycle."""
        global current_ap, max_ap, current_energy, current_stress, current_money

        current_ap = BASE_AP_PER_DAY
        max_ap = BASE_AP_PER_DAY
        current_energy = 70    # Start moderately energized
        current_stress = 20    # Start with low stress
        current_money = 100    # Starting money

    def reset_daily_ap():
        """Reset AP at the start of each new day."""
        global current_ap

        # Base AP modified by energy and stress
        bonus = 0

        # High energy can grant bonus AP
        if current_energy >= 90:
            bonus += 1

        # High stress reduces AP
        if current_stress >= 80:
            bonus -= 1

        current_ap = max(3, min(7, BASE_AP_PER_DAY + bonus))

# =============================================================================
# ACTION POINTS
# =============================================================================

init python:

    def spend_ap(amount=1):
        """
        Spend action points. Returns True if successful, False if not enough AP.
        """
        global current_ap

        if current_ap >= amount:
            current_ap -= amount
            return True
        return False

    def restore_ap(amount=1):
        """Restore action points, up to the daily maximum."""
        global current_ap
        current_ap = min(max_ap, current_ap + amount)

    def has_ap(amount=1):
        """Check if player has enough AP for an action."""
        return current_ap >= amount

    def get_ap_display():
        """Get AP as a display string."""
        return f"{current_ap}/{max_ap}"

# =============================================================================
# ENERGY
# =============================================================================

init python:

    def modify_energy(amount):
        """
        Modify energy level. Positive adds, negative subtracts.
        Energy is clamped between 0 and MAX_ENERGY.
        """
        global current_energy
        current_energy = max(0, min(MAX_ENERGY, current_energy + amount))

    def is_exhausted():
        """Check if energy is critically low (below 20)."""
        return current_energy < 20

    def is_energized():
        """Check if energy is high (above 80)."""
        return current_energy >= 80

    def get_energy_state():
        """
        Get the current energy state as a string.
        Returns: 'exhausted', 'tired', 'normal', 'energized', 'peak'
        """
        if current_energy < 20:
            return "exhausted"
        elif current_energy < 40:
            return "tired"
        elif current_energy < 60:
            return "normal"
        elif current_energy < 80:
            return "energized"
        else:
            return "peak"

    def get_energy_color():
        """Get a color code for energy display."""
        state = get_energy_state()
        colors = {
            "exhausted": "#ff4444",
            "tired": "#ff8844",
            "normal": "#ffff44",
            "energized": "#88ff44",
            "peak": "#44ff44"
        }
        return colors.get(state, "#ffffff")

# =============================================================================
# STRESS
# =============================================================================

init python:

    def modify_stress(amount):
        """
        Modify stress level. Positive adds stress, negative reduces it.
        Stress is clamped between 0 and MAX_STRESS.
        """
        global current_stress
        current_stress = max(0, min(MAX_STRESS, current_stress + amount))

    def is_stressed():
        """Check if stress is high (above 70)."""
        return current_stress >= 70

    def is_relaxed():
        """Check if stress is low (below 30)."""
        return current_stress < 30

    def get_stress_state():
        """
        Get the current stress state as a string.
        Returns: 'calm', 'relaxed', 'normal', 'tense', 'overwhelmed'
        """
        if current_stress < 20:
            return "calm"
        elif current_stress < 40:
            return "relaxed"
        elif current_stress < 60:
            return "normal"
        elif current_stress < 80:
            return "tense"
        else:
            return "overwhelmed"

    def get_stress_color():
        """Get a color code for stress display."""
        state = get_stress_state()
        colors = {
            "calm": "#44ff44",
            "relaxed": "#88ff44",
            "normal": "#ffff44",
            "tense": "#ff8844",
            "overwhelmed": "#ff4444"
        }
        return colors.get(state, "#ffffff")

# =============================================================================
# MONEY
# =============================================================================

init python:

    def modify_money(amount):
        """
        Modify money. Positive adds, negative subtracts.
        Money cannot go below 0.
        """
        global current_money
        current_money = max(0, current_money + amount)

    def spend_money(amount):
        """
        Attempt to spend money. Returns True if successful, False if not enough.
        """
        global current_money

        if current_money >= amount:
            current_money -= amount
            return True
        return False

    def has_money(amount):
        """Check if player has enough money."""
        return current_money >= amount

    def get_money_display():
        """Get money as a display string."""
        return f"${current_money}"

# =============================================================================
# DAILY RECOVERY
# =============================================================================

init python:

    def apply_daily_recovery():
        """
        Apply end-of-day recovery effects.
        Called during end_of_day phase.
        """
        # Natural energy recovery (rest at night)
        energy_recovery = 15

        # Stress naturally decreases a bit overnight
        stress_recovery = 5

        # Modify based on current state
        if is_exhausted():
            energy_recovery += 10  # Exhausted people recover more
        if is_stressed():
            stress_recovery -= 5   # Hard to relax when stressed
            energy_recovery -= 5   # Stress affects sleep

        modify_energy(energy_recovery)
        modify_stress(-stress_recovery)

    def apply_action_costs(energy_cost=0, stress_cost=0, money_cost=0):
        """
        Apply the costs of an action.
        Returns True if all costs can be paid, False otherwise.
        """
        # Check money first (it's the hard requirement)
        if money_cost > 0 and not has_money(money_cost):
            return False

        # Apply all costs
        if money_cost > 0:
            spend_money(money_cost)

        modify_energy(-energy_cost)
        modify_stress(stress_cost)

        return True

# =============================================================================
# RESOURCE THRESHOLDS FOR EVENTS
# =============================================================================

init python:

    def check_resource_condition(condition):
        """
        Check if a resource condition is met.
        condition format: {"resource": "energy", "operator": ">=", "value": 50}
        """
        resource = condition.get("resource")
        operator = condition.get("operator", ">=")
        value = condition.get("value", 0)

        # Get current resource value
        current = 0
        if resource == "energy":
            current = current_energy
        elif resource == "stress":
            current = current_stress
        elif resource == "money":
            current = current_money
        elif resource == "ap":
            current = current_ap

        # Compare
        if operator == ">=":
            return current >= value
        elif operator == "<=":
            return current <= value
        elif operator == ">":
            return current > value
        elif operator == "<":
            return current < value
        elif operator == "==":
            return current == value
        elif operator == "!=":
            return current != value

        return False

# =============================================================================
# RESOURCE DISPLAY SCREEN
# =============================================================================

screen resource_bar():
    """Simple resource display bar for the HUD."""

    frame:
        xalign 0.0
        yalign 0.0
        xpadding 20
        ypadding 10

        hbox:
            spacing 30

            # AP Display
            hbox:
                spacing 5
                text "AP:"
                text "[current_ap]/[max_ap]"

            # Energy Display
            hbox:
                spacing 5
                text "Energy:"
                text "[current_energy]" color get_energy_color()

            # Stress Display
            hbox:
                spacing 5
                text "Stress:"
                text "[current_stress]" color get_stress_color()

            # Money Display
            hbox:
                spacing 5
                text "$[current_money]"
