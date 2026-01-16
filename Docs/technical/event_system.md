# Event System Technical Specification

## Overview

The Event System manages narrative events including mandatory story beats (Spine), conditional character events, variant events, and random flavor moments.

**Implementation File**: `game/systems/event_system.rpy`
**Data File**: `game/data/events.json`

---

## Event Types

| Type | Description | Trigger |
|------|-------------|---------|
| `spine` | Mandatory story beats | Specific days |
| `conditional` | Unlocked by conditions | Affection/stats |
| `variant` | Same event, different content | Context-based |
| `flavor` | Random gentle moments | Chance-based |

---

## Event Definition Schema

```json
{
  "id": "spine_day1_intro",
  "type": "spine",
  "day": 1,
  "label": "spine_day1_intro",
  "title": "First Day",
  "description": "Your arrival in town",
  "girl": null,
  "affection_min": 0,
  "intimacy_min": 0,
  "stat_requirements": {},
  "resource_requirements": {},
  "prerequisites": [],
  "repeatable": false,
  "priority": 10,
  "weight": 1,
  "contexts": ["morning"],
  "rewards": {},
  "variants": []
}
```

### Core Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | str | Unique identifier |
| `type` | str | Event type |
| `label` | str | Ren'Py label to call |
| `title` | str | Display name |
| `description` | str | Brief description |

### Scheduling Fields

| Field | Type | Description |
|-------|------|-------------|
| `day` | int/list | Specific day(s) or null |
| `day_min` | int | Earliest day |
| `day_max` | int | Latest day |
| `contexts` | list | Valid contexts ("morning", "action", "evening") |

### Requirement Fields

| Field | Type | Description |
|-------|------|-------------|
| `girl` | str | Associated character or null |
| `affection_min` | int | Minimum affection required |
| `intimacy_min` | int | Minimum intimacy required |
| `stat_requirements` | dict | {"body": 30, "mind": 20} |
| `resource_requirements` | dict | {"energy_min": 50} |
| `prerequisites` | list | Event IDs that must be completed |

### Other Fields

| Field | Type | Description |
|-------|------|-------------|
| `repeatable` | bool | Can trigger multiple times |
| `priority` | int | Higher = checked first |
| `weight` | int | Random selection weight |
| `rewards` | dict | Stat/resource changes on completion |
| `variants` | list | Alternative versions |

---

## Default Events

### Spine Events

| ID | Day | Title |
|----|-----|-------|
| `spine_day1_intro` | 1 | First Day |
| `spine_day7_midpoint` | 7 | Halfway |
| `spine_day14_finale` | 14 | The Final Day |

---

## Core Functions

### Loading

```python
def load_events():
    """Load events from JSON or use defaults."""

def get_default_events() -> dict:
    """Return hardcoded fallback events."""
```

### Retrieval

```python
def get_event(event_id) -> dict:
    """Get event by ID."""

def get_events_by_type(event_type) -> list:
    """Get all events of a type."""

def get_events_for_day(day) -> list:
    """Get events scheduled for a day."""

def get_events_for_girl(girl_id) -> list:
    """Get events for a character."""
```

### Eligibility

```python
def is_event_eligible(event) -> bool:
    """Check if event meets all conditions."""
    # Checks: day, stats, affection, prerequisites, not seen

def get_eligible_events(event_type=None, girl_id=None) -> list:
    """Get all currently eligible events."""
```

---

## Scheduling Functions

```python
def get_spine_event_for_today() -> dict:
    """Get mandatory spine event for today, if any."""

def get_random_flavor_event() -> dict:
    """Get random eligible flavor event."""

def get_conditional_events_for_context(context) -> list:
    """Get conditional events matching context."""
    # Contexts: 'morning', 'action', 'evening', 'night', 'social'
```

---

## Triggering Functions

```python
def trigger_event(event) -> str:
    """
    Trigger event, mark as seen, return label.
    - Adds to events_triggered_today
    - Marks event seen for girl (if applicable)
    - Marks spine events as completed
    """

def check_for_spine_event() -> str:
    """Check and trigger spine event. Returns label or None."""

def check_for_conditional_event(context) -> str:
    """Check and trigger conditional event. Returns label or None."""

def roll_for_flavor_event(chance=0.3) -> str:
    """Roll for and trigger flavor event. Returns label or None."""
```

---

## Variant System

Variants allow the same event to play differently based on state:

```python
def get_event_variant(base_event_id) -> dict:
    """
    Get appropriate variant based on current state.
    Checks variant conditions in order, returns first match.
    """
```

### Variant Schema

```json
{
  "variants": [
    {
      "conditions": {
        "stats": {"heart": 50},
        "affection_min": 60,
        "intimacy_tone": "warm"
      },
      "label": "event_variant_high",
      "title": "Special Version"
    }
  ]
}
```

---

## Reward System

```python
def apply_event_rewards(event) -> dict:
    """
    Apply rewards from completing event.
    Returns dict of changes made.
    """
```

### Reward Fields

| Field | Description |
|-------|-------------|
| `body`, `mind`, `heart` | Stat changes |
| `energy`, `stress`, `money` | Resource changes |
| `affection`, `intimacy` | Relationship changes (for girl events) |
| `unlock_memory` | Memory ID to unlock |
| `unlock_cg` | CG ID to unlock |

---

## State Tracking

### Cycle-Based (Reset Each Cycle)

| Variable | Type | Description |
|----------|------|-------------|
| `events_triggered_today` | list | Events triggered this day |
| `spine_events_completed` | set | Spine events completed this cycle |

### Per-Character

| Variable | Description |
|----------|-------------|
| `[girl]_events_seen` | Events seen with this girl this cycle |

---

## Flow Integration

### Day Flow

```renpy
label start_of_day_phase:
    # Check for spine events
    $ spine_label = check_for_spine_event()
    if spine_label:
        call expression spine_label

    # Roll for morning flavor
    $ flavor_label = roll_for_flavor_event(0.2)
    if flavor_label:
        call expression flavor_label
```

### Resolution Phase

```renpy
label resolution_phase:
    # Check for conditional events
    $ cond_label = check_for_conditional_event("evening")
    if cond_label:
        call expression cond_label
```

---

## Adding New Events

1. Add to `game/data/events.json`:
```json
{
  "new_event": {
    "id": "new_event",
    "type": "conditional",
    "girl": "hana",
    "affection_min": 40,
    "label": "hana_event_new",
    "title": "New Event",
    "description": "Description here"
  }
}
```

2. Create label in character events file:
```renpy
label hana_event_new:
    hana "This is the new event!"
    return
```

3. Test eligibility conditions
