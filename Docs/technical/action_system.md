# Action System Technical Specification

## Overview

The Action System defines and executes player activities. Actions consume AP and resources while providing stat gains, relationship changes, and triggering events.

**Implementation File**: `game/systems/action_system.rpy`
**Data File**: `game/data/actions.json`

---

## Action Categories

| Category | Icon | Color | Description |
|----------|------|-------|-------------|
| `growth` | 📈 | #88cc88 | Improve Body, Mind, or Heart |
| `social` | 💬 | #ff85a2 | Spend time with characters |
| `recovery` | 🌙 | #88aaff | Rest and reduce stress |
| `exploration` | 🔍 | #ffcc44 | Discover new places |
| `special` | ⭐ | #cc88ff | Time-limited or unique |

---

## Action Definition Schema

```json
{
  "id": "exercise",
  "name": "Exercise",
  "category": "growth",
  "description": "Work out to improve your physical fitness.",
  "ap_cost": 1,
  "energy_cost": 15,
  "money_cost": 0,
  "effects": {
    "body": 5,
    "stress": -5
  },
  "requirements": {
    "body": 0,
    "affection": 0
  },
  "triggers_exploration": false
}
```

### Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | str | Yes | Unique identifier |
| `name` | str | Yes | Display name |
| `category` | str | Yes | Category ID |
| `description` | str | Yes | Tooltip text |
| `ap_cost` | int | Yes | Action points required |
| `energy_cost` | int | No | Energy required (default: 0) |
| `money_cost` | int | No | Money required (default: 0) |
| `effects` | dict | No | Stat/resource changes |
| `requirements` | dict | No | Prerequisites |
| `triggers_exploration` | bool | No | Triggers exploration system |

---

## Default Actions

### Growth Actions
| ID | Name | AP | Energy | Effects |
|----|------|-----|--------|---------|
| `exercise` | Exercise | 1 | 15 | Body +5, Stress -5 |
| `study` | Study | 1 | 10 | Mind +5 |
| `socialize` | Socialize | 1 | 10 | Heart +5 (costs $10) |

### Recovery Actions
| ID | Name | AP | Energy | Effects |
|----|------|-----|--------|---------|
| `rest` | Rest | 1 | 0 | Energy +25, Stress -10 |
| `meditation` | Meditation | 1 | 5 | Stress -20, Mind +2 |

### Social Actions
| ID | Name | AP | Energy | Requirements | Effects |
|----|------|-----|--------|--------------|---------|
| `hangout` | Hang Out | 1 | 10 | None | Affection +5 |
| `date` | Go on a Date | 2 | 15 | Affection 30 | Affection +10, Intimacy +5 (costs $30) |

### Special Actions
| ID | Name | AP | Energy | Effects |
|----|------|-----|--------|---------|
| `work` | Part-time Job | 2 | 25 | Money +50, Stress +10 |
| `explore_town` | Explore Town | 1 | 10 | (triggers exploration) |

---

## Core Functions

### Loading

```python
def load_actions():
    """Load actions from JSON or use defaults."""

def get_default_actions() -> dict:
    """Return hardcoded fallback actions."""
```

### Retrieval

```python
def get_action(action_id) -> dict:
    """Get action by ID."""

def get_actions_by_category(category) -> list:
    """Get all actions in a category."""

def get_all_actions() -> list:
    """Get all available actions."""

def get_available_actions() -> list:
    """Get actions player can currently afford."""
```

### Validation

```python
def can_perform_action(action) -> bool:
    """Check if player can perform action."""
    # Checks: AP, Energy, Money, Requirements

def get_action_unavailable_reason(action) -> str:
    """Get human-readable reason for unavailability."""
```

### Execution

```python
def execute_action(action_id, target_girl=None) -> dict:
    """
    Execute action and return result.
    Returns: {
        "success": bool,
        "action_id": str,
        "action_name": str,
        "stat_changes": dict,
        "message": str
    }
    """
```

---

## Social Action Flow

Social actions require selecting a target character:

```python
def get_social_actions_for_girl(girl_id) -> list:
    """Get social actions available for a specific girl."""
    # Filters by affection requirements

def can_do_social_action_with_girl(action, girl_id) -> bool:
    """Check if action can be done with specific girl."""
```

---

## Scene Triggers

Actions can trigger narrative scenes:

```python
def should_trigger_action_scene(action_id, target_girl=None) -> str:
    """Returns label to call, or None."""

def check_for_social_event(girl_id, action_id) -> str:
    """Check if social action triggers special event."""
```

---

## Result Messages

```python
def generate_action_message(action, result) -> str:
    """Generate flavor message for action result."""
```

Default messages:
| Action | Message |
|--------|---------|
| exercise | "You worked up a good sweat!" |
| study | "Your mind feels sharper." |
| rest | "You feel refreshed." |
| hangout | "You had a nice time together." |

---

## UI Integration

### Action Card Display
```
┌─────────────────────────────────────────┐
│ Exercise                          1 AP  │
│ Work out to improve fitness.      15 E  │
│                                         │
│ +5 Body  -5 Stress                      │
└─────────────────────────────────────────┘
```

### Action Confirmation
Shows action name, description, and costs before execution.

### Action Result
Shows success message and stat changes.

---

## Integration Points

- **Resource System**: Costs (AP, Energy, Money)
- **Stat System**: Effects (Body, Mind, Heart changes)
- **Relationship System**: Social action affection gains
- **Event System**: Action scene triggers
- **Exploration System**: `triggers_exploration` flag

---

## Adding New Actions

1. Add entry to `game/data/actions.json`:
```json
{
  "new_action": {
    "id": "new_action",
    "name": "New Action",
    "category": "growth",
    "description": "Description here.",
    "ap_cost": 1,
    "energy_cost": 10,
    "effects": {"body": 3}
  }
}
```

2. Optionally add scene label if action triggers events
3. Test with `can_perform_action()` validation
