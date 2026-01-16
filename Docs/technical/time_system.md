# Time System Technical Specification

## Overview

The Time System manages the 14-day cycle structure, daily phases, and all time-related state tracking. It is the backbone of the game's progression.

**Implementation File**: `game/systems/time_system.rpy`

---

## Constants

| Constant | Value | Description |
|----------|-------|-------------|
| `CYCLE_LENGTH` | 14 | Days per cycle |

---

## State Variables

### Cycle-Based (Reset Each Cycle)

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `current_day` | int | 1 | Current day (1-14) |
| `current_phase` | str | "start_of_day" | Current phase of day |
| `cycle_started` | bool | False | Whether a cycle is in progress |
| `events_triggered_today` | list | [] | Events already triggered today |
| `actions_taken_today` | list | [] | Actions taken today |

### Persistent (Cross-Cycle)

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `persistent.total_cycles_completed` | int | 0 | Total cycles finished |
| `persistent.current_cycle_number` | int | 1 | Current cycle number |

---

## Phases

Each day progresses through four phases:

| Phase | Name | Purpose |
|-------|------|---------|
| `start_of_day` | Morning | Daily setup, mandatory events |
| `action` | Daytime | Player performs actions |
| `resolution` | Evening | Day summary, triggered events |
| `end_of_day` | Night | Recovery, transition |

---

## Core Functions

### Initialization

```python
def init_time_system():
    """Initialize time variables at cycle start."""
    # Sets: current_day=1, current_phase="start_of_day"
    # Clears: events_triggered_today, actions_taken_today
```

### Day Progression

```python
def advance_day():
    """Move to the next day."""
    # Increments current_day
    # Resets phase to "start_of_day"
    # Clears daily tracking lists
    # Calls reset_daily_ap()
```

```python
def set_phase(phase_name):
    """Set current phase."""
    # Valid: "start_of_day", "action", "resolution", "end_of_day"
    # Raises ValueError for invalid phase
```

### Day Type Queries

```python
def is_early_cycle() -> bool:
    """Days 1-5"""
    return current_day <= 5

def is_mid_cycle() -> bool:
    """Days 6-10"""
    return 6 <= current_day <= 10

def is_late_cycle() -> bool:
    """Days 11-14"""
    return current_day >= 11

def is_final_day() -> bool:
    """Day 14"""
    return current_day == 14
```

```python
def get_day_type() -> str:
    """Get narrative day type."""
    # Returns: 'intro', 'early', 'mid', 'climax', 'resolution', 'finale'
```

### Cycle Management

```python
def complete_cycle():
    """Mark cycle as complete, update persistent data."""
    # Increments persistent.total_cycles_completed
    # Increments persistent.current_cycle_number
    # Records focus_girl to history
```

```python
def start_new_cycle():
    """Begin a new 14-day cycle."""
    # Calls complete_cycle() if needed
    # Calls reset_cycle_variables()
```

### Display Helpers

```python
def get_day_name(day_number=None) -> str:
    """Get display name for day."""
    # "Day One" through "The Final Day"
```

```python
def get_phase_name(phase=None) -> str:
    """Get display name for phase."""
    # "Morning", "Daytime", "Evening", "Night"
```

```python
def get_time_string() -> str:
    """Formatted 'Day X - Phase' string."""
```

```python
def get_cycle_progress() -> float:
    """Progress through cycle (0.0 to 1.0)."""
    return (current_day - 1) / (CYCLE_LENGTH - 1)
```

---

## Story Beat Days

Certain days have mandatory story events:

| Day | Type | Description |
|-----|------|-------------|
| 1 | Intro | Character introductions |
| 3 | Early | First connections |
| 5 | Checkpoint | Early milestone |
| 7 | Midpoint | Cycle halfway |
| 10 | Climax | Key moments |
| 12 | Resolution | Wrapping up |
| 14 | Finale | Goodbye scenes |

```python
def is_story_beat_day() -> bool:
    """Check if today has mandatory story events."""
    story_beat_days = [1, 3, 5, 7, 10, 12, 14]
    return current_day in story_beat_days
```

---

## Labels

### Transitions

```renpy
label day_transition:
    # Visual transition between days
    scene black with fade
    centered "{size=+20}[day_name]{/size}"
    pause 1.0
    return

label phase_transition:
    # Subtle transition between phases
    "{i}[phase_name]...{/i}"
    return
```

---

## Integration Points

- **Resource System**: `reset_daily_ap()` called on day advance
- **Event System**: `events_triggered_today` tracks daily events
- **Action System**: `actions_taken_today` tracks daily actions
- **Cycle Flow**: `complete_cycle()` and `start_new_cycle()`

---

## Usage Examples

### Checking Time Context
```python
if is_late_cycle() and is_stressed():
    # Show stress-related late-cycle event

if current_phase == "resolution":
    # Evening-specific logic
```

### Advancing Time
```python
# In day_flow.rpy
$ advance_day()
if current_day > 14:
    jump end_of_cycle
```
