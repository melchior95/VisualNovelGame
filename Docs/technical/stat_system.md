# Stat System Technical Specification

## Overview

The Stat System manages the three core player stats: Body, Mind, and Heart. These stats affect action outcomes, event availability, and character affinities.

**Implementation File**: `game/systems/stat_system.rpy`

---

## Constants

| Constant | Value | Description |
|----------|-------|-------------|
| `STAT_CAP` | 100 | Maximum stat value |
| `STAT_LOW` | 20 | Low threshold |
| `STAT_MED` | 40 | Medium threshold |
| `STAT_HIGH` | 60 | High threshold |
| `STAT_VERY_HIGH` | 80 | Very high threshold |

---

## Stats

### Body
- **Color**: #ff6b6b (Red)
- **Represents**: Physical fitness, health, athleticism
- **Affects**: Outdoor activities, physical challenges
- **Character Affinity**: Hana

### Mind
- **Color**: #4ecdc4 (Teal)
- **Represents**: Knowledge, focus, creativity
- **Affects**: Studying, puzzles, intellectual pursuits
- **Character Affinity**: Yuki

### Heart
- **Color**: #ff85a2 (Pink)
- **Represents**: Social grace, empathy, charm
- **Affects**: Relationships, social situations
- **Character Affinity**: Mei

---

## State Variables

All cycle-based (reset each cycle):

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `stat_body` | int | 10 | Physical fitness |
| `stat_mind` | int | 10 | Mental acuity |
| `stat_heart` | int | 10 | Social grace |

---

## Core Functions

### Initialization

```python
def init_stats():
    """Initialize stats at cycle start."""
    # All stats start at 10
```

### Modification

```python
def modify_stat(stat_name, amount) -> int:
    """Modify stat, returns actual change."""
    # Clamped to 0-100

def clamp_stat(value) -> int:
    """Clamp value to valid range."""

def get_stat(stat_name) -> int:
    """Get current stat value."""

def set_stat(stat_name, value):
    """Set stat to specific value."""
```

### Tier Checking

```python
def get_stat_tier(stat_name) -> str:
    """Get tier based on value."""
    # Returns: 'low', 'medium', 'high', 'very_high', 'max'

def check_stat_requirement(stat_name, threshold) -> bool:
    """Check if stat meets threshold."""

def check_combined_stats(requirements) -> bool:
    """Check multiple stats. Format: {"body": 30, "mind": 20}"""
```

### Analysis

```python
def get_highest_stat() -> str:
    """Return name of highest stat."""

def get_lowest_stat() -> str:
    """Return name of lowest stat."""

def get_total_stats() -> int:
    """Sum of all stats."""

def get_average_stat() -> float:
    """Average of all stats."""
```

---

## Stat Tiers

| Tier | Range | Description |
|------|-------|-------------|
| Low | 0-19 | Struggling |
| Medium | 20-39 | Developing |
| High | 40-59 | Capable |
| Very High | 60-79 | Strong |
| Max | 80-100 | Exceptional |

---

## Growth Mechanics

### Diminishing Returns

Stats grow slower at higher levels:

```python
def calculate_stat_gain(base_gain, stat_name) -> int:
    """Calculate actual gain with diminishing returns."""
    # Current >= 80: 50% of base
    # Current >= 60: 75% of base
    # Current >= 40: 90% of base
    # Current < 40: 100% of base
```

| Current Value | Modifier |
|---------------|----------|
| 80+ | 0.5x |
| 60-79 | 0.75x |
| 40-59 | 0.9x |
| 0-39 | 1.0x |

---

## Stat Synergies

```python
def get_stat_synergy_bonus(stat1, stat2, threshold=40) -> float:
    """Check if two stats have synergy."""
    # Both >= threshold: 1.2x (20% bonus)
    # Otherwise: 1.0x

def check_balanced_stats(tolerance=15) -> bool:
    """Check if stats are within tolerance of each other."""
```

---

## Display Functions

```python
def get_stat_description(stat_name) -> str:
    """Get description of what stat represents."""

def get_stat_flavor_text(stat_name) -> str:
    """Get flavor text based on current tier."""

def get_stat_icon(stat_name) -> str:
    """Get emoji icon."""
    # Body: "💪", Mind: "🧠", Heart: "❤️"

def get_stat_color(stat_name) -> str:
    """Get hex color for UI."""
```

---

## UI Components

```renpy
screen stat_display():
    frame:
        vbox:
            text "Stats"
            hbox:
                text "Body:" color "#ff6b6b"
                text "[stat_body]"
            hbox:
                text "Mind:" color "#4ecdc4"
                text "[stat_mind]"
            hbox:
                text "Heart:" color "#ff85a2"
                text "[stat_heart]"
```

---

## Integration Points

- **Action System**: Actions grant stat gains
- **Event System**: Stat requirements for event eligibility
- **Relationship System**: Character affinities based on stats
- **Exploration**: Stat effects on discoveries

---

## Usage Examples

### Checking Requirements
```python
if check_stat_requirement("mind", STAT_HIGH):
    # Trigger intellectual event

if check_combined_stats({"body": 40, "heart": 30}):
    # Trigger physical+social event
```

### Applying Growth
```python
change = apply_stat_change("body", 5)
# Returns actual change after diminishing returns
```
