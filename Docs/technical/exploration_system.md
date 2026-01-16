# Exploration System Technical Specification

## Overview

The Exploration System handles town exploration with risk postures, discovery pools, and streak bonuses. It provides a roguelike-lite element to the otherwise deterministic gameplay.

**Implementation File**: `game/systems/exploration.rpy`

---

## Risk Postures

| Posture | Discovery | Rare Mult | Stress Risk | Energy |
|---------|-----------|-----------|-------------|--------|
| `careful` | 30% | 0.5x | 0 | 8 |
| `focused` | 50% | 1.0x | 5 | 12 |
| `bold` | 70% | 1.5x | 10 | 18 |

### Posture Data

```python
RISK_POSTURES = {
    "careful": {
        "name": "Careful",
        "description": "Play it safe. Lower rewards, but no surprises.",
        "discovery_chance": 0.3,
        "rare_multiplier": 0.5,
        "stress_risk": 0,
        "energy_cost": 8
    },
    # ... focused, bold
}
```

---

## Discovery Pools

### Rarities

| Rarity | Roll Range | Examples |
|--------|------------|----------|
| `common` | 0-0.59 | Nice View, Friendly Local, Hidden Path |
| `uncommon` | 0.60-0.84 | Old Bookshop, Community Garden |
| `rare` | 0.85-0.97 | Secret Cafe, Stargazing Hill |
| `legendary` | 0.98-1.0 | Festival Grounds |

### Discovery Schema

```python
{
    "id": "nice_view",
    "name": "Scenic Overlook",
    "description": "A beautiful view of the town.",
    "effects": {"stress": -5},
    "message": "You found a peaceful spot with a lovely view.",
    "unlocks": None  # or "location_secret_cafe"
}
```

### Sample Discoveries

**Common**:
- Scenic Overlook: Stress -5
- Friendly Local: Heart +2
- Hidden Path: Body +1
- Street Food Stall: Energy +10, Money -10
- Quiet Bench: Energy +15, Stress -8

**Rare**:
- Secret Cafe: Energy +20, Stress -15, Heart +3, unlocks location
- Stargazing Hill: Stress -20, unlocks location
- Art Installation: Mind +5, Stress -10, unlocks memory

**Legendary**:
- Festival Grounds: Heart +10, Stress -20, unlocks memory

---

## State Variables

### Cycle-Based (Reset Each Cycle)

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `exploration_risk_posture` | str | "careful" | Current posture |
| `exploration_streak` | int | 0 | Consecutive exploration days |
| `discoveries_this_cycle` | set | {} | Discoveries found this cycle |

---

## Core Functions

### Posture Management

```python
def set_risk_posture(posture):
    """Set current exploration risk posture."""

def get_risk_posture() -> dict:
    """Get current posture data."""
```

### Streak System

```python
def increment_exploration_streak():
    """Increment after exploring."""

def reset_exploration_streak():
    """Reset when not exploring."""

def get_exploration_streak_bonus() -> float:
    """Get bonus from streak."""
    # Each day: +5% discovery chance
    # Max: +25% (5 day streak)
```

---

## Discovery Mechanics

### Rolling

```python
def roll_for_discovery() -> dict:
    """
    Roll for discovery.
    Returns discovery dict or None.
    """
    # 1. Calculate total chance (base + streak bonus, max 90%)
    # 2. If roll succeeds, determine rarity
    # 3. Get random discovery from pool
```

```python
def roll_discovery_rarity(rare_multiplier=1.0) -> str:
    """Roll for rarity tier."""
    # roll * multiplier determines tier
    # >= 0.98: legendary
    # >= 0.85: rare
    # >= 0.60: uncommon
    # else: common
```

```python
def get_random_discovery(rarity) -> dict:
    """Get random discovery from pool."""
    # Filters out already discovered items
    # Falls back to common if pool exhausted
```

### Applying Effects

```python
def apply_discovery(discovery) -> dict:
    """Apply discovery effects, return changes."""
    # Applies stat effects
    # Applies resource effects
    # Handles unlocks (locations, memories)
    # Tracks discovery
```

```python
def apply_exploration_stress_risk() -> int:
    """Apply stress risk based on posture."""
    # 30% chance of stress gain (if posture has risk)
```

---

## Execution

```python
def execute_exploration(posture=None) -> dict:
    """
    Execute exploration action.
    Returns result dict:
    {
        "success": True,
        "posture": str,
        "discovery": dict or None,
        "changes": dict,
        "stress_gained": int,
        "message": str
    }
    """
```

---

## Flow

### Label: `explore_action`

```renpy
label explore_action:
    # 1. Show posture selection screen
    call screen exploration_posture_select
    $ chosen_posture = _return

    if not chosen_posture:
        return

    # 2. Execute exploration
    $ result = execute_exploration(chosen_posture)

    # 3. Show result screen
    call screen exploration_result(result)

    # 4. Check for special discovery events
    if result["discovery"]:
        $ event_label = "discovery_" + result["discovery"]["id"]
        if renpy.has_label(event_label):
            call expression event_label

    return
```

---

## Screens

### `exploration_posture_select`
- Shows three posture options
- Displays discovery chance, energy cost, stress risk
- Shows current streak bonus

### `exploration_result`
- Shows discovery name and description (if found)
- Shows stat/resource changes
- Shows "Nothing Found" if unsuccessful

---

## Discovery Event Labels

Optional flavor scenes triggered by specific discoveries:

```renpy
label discovery_secret_cafe:
    narrator "This hidden cafe has a magical quality to it."
    return

label discovery_stargazing_hill:
    narrator "From this hill, the stars seem close enough to touch."
    return
```

---

## Integration Points

- **Action System**: `explore_town` action triggers exploration
- **Resource System**: Energy cost varies by posture
- **Collection System**: Discoveries can unlock locations/memories
- **Time System**: Streak resets if not exploring daily

---

## Balance Notes

- **Careful** posture: Safe for low-energy days, lower rewards
- **Focused** posture: Best value for most players
- **Bold** posture: High reward potential, stress risk

Streak system rewards consistent exploration without punishing breaks too harshly.
