# Collection System Technical Specification

## Overview

The Collection System manages meta-progression elements that persist across cycles: Memories, CGs, Titles, and unlocked locations. This provides long-term goals and replayability.

**Implementation File**: `game/systems/collection.rpy`

---

## Collection Types

| Type | Description | Source |
|------|-------------|--------|
| **Memories** | Story moments captured | Events, endings |
| **CGs** | Full-screen artwork | Special scenes |
| **Titles** | Achievement-style honors | Various accomplishments |
| **Locations** | Unlocked areas | Exploration discoveries |

---

## Persistent Variables

All cross-cycle (persist forever):

| Variable | Type | Description |
|----------|------|-------------|
| `persistent.unlocked_memories` | set | Memory IDs collected |
| `persistent.unlocked_cgs` | set | CG IDs unlocked |
| `persistent.unlocked_titles` | set | Title IDs earned |
| `persistent.unlocked_locations` | set | Location IDs discovered |
| `persistent.equipped_title` | str | Currently displayed title |
| `persistent.cycle_girl_history` | list | Girls focused each cycle |

---

## Memory System

### Memory Schema

```python
MEMORIES = {
    "memory_cycle_complete": {
        "id": "memory_cycle_complete",
        "name": "Full Circle",
        "description": "Completed your first 14-day cycle.",
        "category": "milestone"
    },
    "memory_hana_heart": {
        "id": "memory_hana_heart",
        "name": "Hana's Confession",
        "description": "Hana opened her heart to you.",
        "category": "hana"
    }
    # ...
}
```

### Memory Categories
- `milestone`: Progression achievements
- `hana`, `yuki`, `mei`: Character-specific
- `discovery`: Found through exploration
- `special`: Limited or hidden

### Functions

```python
def unlock_memory(memory_id):
    """Add memory to collection."""

def has_memory(memory_id) -> bool:
    """Check if memory is unlocked."""

def get_memory_data(memory_id) -> dict:
    """Get memory details."""

def get_memories_by_category(category) -> list:
    """Get all memories in category."""

def get_memory_count() -> int:
    """Total memories unlocked."""
```

---

## CG System

### CG Schema

```python
CG_GALLERY = {
    "cg_hana_ending": {
        "id": "cg_hana_ending",
        "name": "Hana: Goodbye",
        "thumbnail": "images/cg/thumb_hana_ending.png",
        "full_image": "images/cg/hana_ending.png",
        "character": "hana"
    }
}
```

### Functions

```python
def unlock_cg(cg_id):
    """Add CG to gallery."""

def has_cg(cg_id) -> bool:
    """Check if CG is unlocked."""

def get_cg_data(cg_id) -> dict:
    """Get CG details."""

def get_cgs_for_character(girl_id) -> list:
    """Get all CGs for a character."""

def get_cg_count() -> int:
    """Total CGs unlocked."""
```

---

## Title System

### Title Schema

```python
TITLES = {
    "title_newcomer": {
        "id": "title_newcomer",
        "name": "Newcomer",
        "description": "Completed your first cycle.",
        "condition": "cycles >= 1"
    },
    "title_devoted": {
        "id": "title_devoted",
        "name": "Devoted Heart",
        "description": "Reached max affection with any character.",
        "condition": "max_affection >= 100"
    }
}
```

### Sample Titles

| ID | Name | Condition |
|----|------|-----------|
| `title_newcomer` | Newcomer | Complete 1 cycle |
| `title_veteran` | Veteran | Complete 5 cycles |
| `title_devoted` | Devoted Heart | Max affection with any girl |
| `title_balanced` | Harmonious | End cycle with balanced relationships |
| `title_explorer` | Explorer | Find all exploration discoveries |

### Functions

```python
def check_and_award_titles() -> list:
    """Check conditions and award titles. Returns newly earned."""

def has_title(title_id) -> bool:
    """Check if title is earned."""

def equip_title(title_id):
    """Set title for display."""

def get_equipped_title() -> dict:
    """Get currently equipped title."""
```

---

## Location Unlocks

### Functions

```python
def unlock_location(location_id):
    """Unlock a location."""

def has_location(location_id) -> bool:
    """Check if location is unlocked."""

def get_unlocked_locations() -> list:
    """Get all unlocked location IDs."""
```

### Location IDs

| ID | Name | Source |
|----|------|--------|
| `location_secret_cafe` | Secret Cafe | Exploration (rare) |
| `location_stargazing_hill` | Stargazing Hill | Exploration (rare) |

---

## Collection Milestones

Rewards for collection progress:

```python
COLLECTION_MILESTONES = [
    {"threshold": 25, "reward": {"gacha_currency": 50}},
    {"threshold": 50, "reward": {"gacha_currency": 100}},
    {"threshold": 75, "reward": {"gacha_currency": 150}},
    {"threshold": 100, "reward": {"gacha_currency": 200, "unlock_title": "title_collector"}}
]
```

### Functions

```python
def get_collection_progress() -> float:
    """Overall completion percentage."""

def get_collection_milestone_rewards() -> list:
    """Check and return newly reached milestones."""
```

---

## Utility Functions

### Persistent Set Management

```python
def add_to_persistent_set(set_name, value):
    """Add value to a persistent set."""

def is_in_persistent_set(set_name, value) -> bool:
    """Check if value is in persistent set."""
```

---

## Gallery Screen Integration

The Collection System feeds into the Gallery Screen:

### Tabs
1. **Memories**: Grid of memory cards
2. **CGs**: Image gallery
3. **Titles**: List with equip option
4. **Progress**: Stats and milestones

### Display Logic
- Unlocked items shown normally
- Locked items shown as silhouettes/???
- Progress bars for completion

---

## Integration Points

- **Event System**: Unlocks memories/CGs on event completion
- **Cycle Flow**: Awards titles at cycle end
- **Exploration**: Unlocks locations from discoveries
- **Gacha System**: Awards currency from milestones

---

## Usage Examples

### Unlocking Content
```python
# After deep ending
$ unlock_memory("memory_hana_heart")
$ unlock_cg("cg_hana_ending")

# After exploration
$ unlock_location("location_secret_cafe")
```

### Checking Progress
```python
if get_memory_count() >= 10:
    # Show achievement notification

if has_cg("cg_yuki_ending"):
    # Unlock special dialogue
```
