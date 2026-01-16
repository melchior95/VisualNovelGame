# Resource System Technical Specification

## Overview

The Resource System manages the four primary resources: Action Points (AP), Energy, Stress, and Money. These resources govern what actions players can take and affect gameplay outcomes.

**Implementation File**: `game/systems/resource_system.rpy`

---

## Constants

| Constant | Value | Description |
|----------|-------|-------------|
| `BASE_AP_PER_DAY` | 6 | Default AP each day |
| `MAX_ENERGY` | 100 | Energy cap |
| `MAX_STRESS` | 100 | Stress cap |

---

## State Variables

All cycle-based (reset each cycle):

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `current_ap` | int | 6 | Available action points |
| `max_ap` | int | 6 | Maximum AP for today |
| `current_energy` | int | 70 | Current energy (0-100) |
| `current_stress` | int | 20 | Current stress (0-100) |
| `current_money` | int | 100 | Current currency |

---

## Action Points (AP)

AP determines how many actions a player can take per day.

### Functions

```python
def init_resources():
    """Initialize all resources at cycle start."""
    # AP: 6, Energy: 70, Stress: 20, Money: 100
```

```python
def reset_daily_ap():
    """Reset AP at start of each day."""
    # Base: 6
    # +1 if energy >= 90
    # -1 if stress >= 80
    # Clamped to 3-7 range
```

```python
def spend_ap(amount=1) -> bool:
    """Spend AP. Returns True if successful."""

def restore_ap(amount=1):
    """Restore AP up to daily max."""

def has_ap(amount=1) -> bool:
    """Check if player has enough AP."""
```

### AP Modifiers

| Condition | Modifier |
|-----------|----------|
| Energy >= 90 | +1 AP |
| Stress >= 80 | -1 AP |

---

## Energy

Energy represents physical and mental stamina.

### States

| Range | State | Color |
|-------|-------|-------|
| 0-19 | Exhausted | #ff4444 |
| 20-39 | Tired | #ff8844 |
| 40-59 | Normal | #ffff44 |
| 60-79 | Energized | #88ff44 |
| 80-100 | Peak | #44ff44 |

### Functions

```python
def modify_energy(amount):
    """Add/subtract energy. Clamped to 0-100."""

def is_exhausted() -> bool:
    """Energy < 20"""

def is_energized() -> bool:
    """Energy >= 80"""

def get_energy_state() -> str:
    """Returns state name."""

def get_energy_color() -> str:
    """Returns hex color for UI."""
```

---

## Stress

Stress represents mental burden. Higher is worse.

### States

| Range | State | Color |
|-------|-------|-------|
| 0-19 | Calm | #44ff44 |
| 20-39 | Relaxed | #88ff44 |
| 40-59 | Normal | #ffff44 |
| 60-79 | Tense | #ff8844 |
| 80-100 | Overwhelmed | #ff4444 |

### Functions

```python
def modify_stress(amount):
    """Add/subtract stress. Positive = more stress."""

def is_stressed() -> bool:
    """Stress >= 70"""

def is_relaxed() -> bool:
    """Stress < 30"""

def get_stress_state() -> str:
    """Returns state name."""

def get_stress_color() -> str:
    """Returns hex color for UI."""
```

---

## Money

Money is used for paid activities and gifts.

### Functions

```python
def modify_money(amount):
    """Add/subtract money. Cannot go below 0."""

def spend_money(amount) -> bool:
    """Attempt to spend. Returns True if successful."""

def has_money(amount) -> bool:
    """Check if player has enough."""

def get_money_display() -> str:
    """Returns formatted string like '$100'."""
```

---

## Daily Recovery

End-of-day automatic adjustments:

```python
def apply_daily_recovery():
    """Called during end_of_day phase."""
    # Base: +15 energy, -5 stress
    # If exhausted: +10 extra energy
    # If stressed: -5 energy recovery, +5 stress reduction
```

### Recovery Formula

| Condition | Energy | Stress |
|-----------|--------|--------|
| Normal | +15 | -5 |
| Exhausted | +25 | -5 |
| Stressed | +10 | -10 |
| Both | +20 | -10 |

---

## Condition Checking

For event eligibility:

```python
def check_resource_condition(condition) -> bool:
    """
    Check resource condition.
    Format: {"resource": "energy", "operator": ">=", "value": 50}
    Operators: >=, <=, >, <, ==, !=
    """
```

---

## UI Components

### Resource Bar Screen

```renpy
screen resource_bar():
    frame:
        xalign 0.0
        yalign 0.0
        hbox:
            spacing 30
            text "AP: [current_ap]/[max_ap]"
            text "Energy: [current_energy]" color get_energy_color()
            text "Stress: [current_stress]" color get_stress_color()
            text "$[current_money]"
```

---

## Integration Points

- **Action System**: Actions have energy_cost, money_cost
- **Time System**: `reset_daily_ap()` called on day advance
- **Event System**: Resource conditions for event eligibility
- **Exploration**: Energy cost varies by risk posture

---

## Design Notes

### Balance Philosophy
- Resources should encourage variety, not punish
- Running low should be a gentle nudge, not a wall
- Recovery actions should feel good, not obligatory

### Never Punishing
- Can always do *something* even with low resources
- No "game over" from resource depletion
- High stress/low energy = reduced options, not no options
