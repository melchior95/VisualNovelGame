# Relationship System Technical Specification

## Overview

The Relationship System manages romantic connections with the three characters: Hana, Yuki, and Mei. Each has Affection, Intimacy, and an Intimacy Tone that evolves.

**Implementation File**: `game/systems/relationship.rpy`

---

## Constants

| Constant | Value | Description |
|----------|-------|-------------|
| `AFFECTION_CAP` | 100 | Maximum affection |
| `INTIMACY_CAP` | 100 | Maximum intimacy |
| `AFFECTION_ACQUAINTANCE` | 20 | Acquaintance threshold |
| `AFFECTION_FRIEND` | 40 | Friend threshold |
| `AFFECTION_CLOSE` | 60 | Close friend threshold |
| `AFFECTION_DEEP` | 80 | Deep connection threshold |

---

## Characters

| ID | Name | Color | Intimacy Tones |
|----|------|-------|----------------|
| `hana` | Hana | #ffb347 | neutral → playful → warm → passionate |
| `yuki` | Yuki | #87ceeb | neutral → reserved → gentle → tender |
| `mei` | Mei | #dda0dd | neutral → friendly → devoted → intimate |

---

## State Variables (Per Character)

All cycle-based (reset each cycle):

| Variable Pattern | Type | Default | Description |
|------------------|------|---------|-------------|
| `[girl]_affection` | int | 0 | General relationship (0-100) |
| `[girl]_intimacy` | int | 0 | Romantic closeness (0-100) |
| `[girl]_intimacy_tone` | str | "neutral" | Current tone |
| `[girl]_events_seen` | set | {} | Events seen with this girl |

Example: `hana_affection`, `yuki_intimacy_tone`, `mei_events_seen`

---

## Affection

### Relationship Levels

| Affection | Level | Display Name |
|-----------|-------|--------------|
| 0-19 | stranger | "Just Met" |
| 20-39 | acquaintance | "Acquaintance" |
| 40-59 | friend | "Friend" |
| 60-79 | close_friend | "Close Friend" |
| 80-100 | intimate | "Special Bond" |

### Functions

```python
def get_affection(girl_id) -> int:
    """Get affection for a girl."""

def modify_affection(girl_id, amount) -> int:
    """Modify affection, returns actual change."""
    # Also triggers intimacy tone check

def set_affection(girl_id, value):
    """Set affection to specific value."""

def get_relationship_level(girl_id) -> str:
    """Get relationship level string."""

def check_relationship_requirement(girl_id, min_level) -> bool:
    """Check if relationship meets requirement."""
```

---

## Intimacy

Intimacy represents romantic closeness. **Key rule: Intimacy cannot exceed Affection.**

```python
def get_intimacy(girl_id) -> int:
    """Get intimacy for a girl."""

def modify_intimacy(girl_id, amount) -> int:
    """Modify intimacy, capped by affection."""
```

---

## Intimacy Tone

Tone evolves automatically based on affection thresholds:

| Affection | Tone Index | Hana | Yuki | Mei |
|-----------|------------|------|------|-----|
| 0-24 | 0 | neutral | neutral | neutral |
| 25-49 | 1 | playful | reserved | friendly |
| 50-74 | 2 | warm | gentle | devoted |
| 75-100 | 3 | passionate | tender | intimate |

```python
def get_intimacy_tone(girl_id) -> str:
    """Get current tone."""

def check_intimacy_tone_advancement(girl_id):
    """Auto-called when affection changes."""
```

---

## Focus Girl

One girl can be designated as "focus" for the cycle, receiving bonus affection.

```python
def set_focus_girl(girl_id):
    """Set focus for this cycle."""

def get_focus_girl() -> str:
    """Get current focus girl ID or None."""

def is_focus_girl(girl_id) -> bool:
    """Check if girl is focus."""

def get_focus_bonus() -> float:
    """Returns 1.5 (50% bonus)."""

def apply_affection_with_focus_bonus(girl_id, base_amount) -> int:
    """Apply affection with bonus if focus."""
```

---

## Event Tracking

```python
def mark_event_seen(girl_id, event_id):
    """Mark event as seen."""

def has_seen_event(girl_id, event_id) -> bool:
    """Check if event was seen."""

def get_events_seen_count(girl_id) -> int:
    """Count events seen with girl."""
```

---

## Utility Functions

```python
def get_all_relationships() -> dict:
    """Get all relationship data as dict."""

def get_strongest_relationship() -> str:
    """Get girl_id with highest affection."""

def get_affection_hearts(girl_id, max_hearts=5) -> str:
    """Get heart display string."""
    # e.g., "♥♥♥♡♡" for 60%

def get_relationship_color(girl_id) -> str:
    """Get character's theme color."""
```

---

## UI Components

```renpy
screen relationship_display():
    frame:
        vbox:
            text "Relationships"
            for girl_id in ["hana", "yuki", "mei"]:
                $ hearts = get_affection_hearts(girl_id)
                $ color = get_relationship_color(girl_id)
                hbox:
                    text "[girl_id.capitalize()]:" color color
                    text "[hearts]" color color

screen relationship_detail(girl_id):
    # Detailed view with affection bar, intimacy bar, tone display
```

---

## Integration Points

- **Action System**: Social actions grant affection/intimacy
- **Event System**: Affection requirements for event eligibility
- **Cycle Flow**: Focus girl selection at cycle end
- **Endings**: Relationship level determines ending

---

## Usage Examples

### Checking Eligibility
```python
if get_affection("hana") >= AFFECTION_FRIEND:
    # Unlock friend-level events

if get_intimacy_tone("yuki") == "gentle":
    # Show gentle-tone dialogue variant
```

### Applying Changes
```python
# Apply 10 affection with focus bonus
change = apply_affection_with_focus_bonus("mei", 10)
# Returns 15 if Mei is focus, 10 otherwise

# Date action
modify_affection("hana", 10)
modify_intimacy("hana", 5)
```
