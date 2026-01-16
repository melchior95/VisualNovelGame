# Gacha System Technical Specification

## Overview

The Gacha System provides a collectible element with memory shards, comfort traits, and cosmetics. Per spec requirements: **disclosed odds** and **pity system** with no paywalled story content.

**Implementation File**: `game/systems/gacha_system.rpy`

---

## Design Principles

1. **Disclosed Odds**: All rates are visible to players
2. **Pity System**: Guaranteed rare at 80 pulls
3. **No Paywalled Story**: All narrative content is free
4. **Optional**: Gacha is supplementary, not required

---

## Constants

| Constant | Value | Description |
|----------|-------|-------------|
| `GACHA_PULL_COST` | 100 | Currency per pull |
| `PITY_SOFT_THRESHOLD` | 50 | Start boosting rates |
| `PITY_HARD_THRESHOLD` | 80 | Guaranteed rare+ |

---

## Base Odds (Disclosed)

| Rarity | Chance |
|--------|--------|
| Common | 60% |
| Uncommon | 25% |
| Rare | 12% |
| Legendary | 3% |

---

## Pity System

### Soft Pity (50+ pulls)
Linear increase in rare/legendary odds from pull 50 to 80.

### Hard Pity (80 pulls)
Guaranteed rare (80%) or legendary (20%).

```python
def get_pity_bonus() -> float:
    """Calculate pity bonus to rare odds."""
    # >= 80: 1.0 (guaranteed)
    # 50-79: linear increase up to 0.5
    # < 50: 0.0

def get_adjusted_odds() -> dict:
    """Get odds adjusted for pity."""
```

---

## Gacha Pools

### Memory Shards
Collectible fragments representing memories.

| Rarity | Examples |
|--------|----------|
| Common | Sunshine Shard, Raindrop Shard, Laughter Shard |
| Uncommon | First Meeting Shard, Shared Meal Shard |
| Rare | Confession Shard, Starlight Shard |
| Legendary | Eternal Memory Shard, Perfect Day Shard |

### Comfort Traits
Passive bonuses for future cycles.

| Rarity | Example | Effect |
|--------|---------|--------|
| Common | Early Bird | +5 Energy on morning activities |
| Uncommon | Charming | +2 Affection from social actions |
| Rare | Inspiring | +5 Affection with focus girl |
| Legendary | Beloved | +10% Affection from all sources |

### Cosmetics
Visual customization items.

| Rarity | Type |
|--------|------|
| Common | Simple frames, basic backgrounds |
| Uncommon | Floral frame, elegant frame |
| Rare | Golden frame, animated backgrounds |
| Legendary | Legendary frame |

---

## State Variables

### Persistent (Cross-Cycle)

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `persistent.gacha_currency` | int | 500 | Starting currency |
| `persistent.gacha_pity_counter` | int | 0 | Pulls since last rare |
| `persistent.total_gacha_pulls` | int | 0 | Lifetime pulls |
| `persistent.unlocked_gacha_items` | set | {} | Items obtained |

---

## Core Functions

### Currency

```python
def get_gacha_currency() -> int:
    """Get current currency."""

def add_gacha_currency(amount):
    """Add currency (from gameplay rewards)."""

def spend_gacha_currency(amount) -> bool:
    """Spend currency. Returns True if successful."""

def can_afford_pull(count=1) -> bool:
    """Check if player can afford pulls."""
```

### Pity

```python
def get_pity_counter() -> int:
    """Get current pity counter."""

def increment_pity():
    """Increment after non-rare pull."""

def reset_pity():
    """Reset after rare+ pull."""
```

### Pulling

```python
def perform_gacha_pull(pool_type="memory_shards") -> dict:
    """
    Perform single pull.
    Returns: {
        "item": dict,
        "rarity": str,
        "is_new": bool
    }
    """

def perform_multi_pull(count=10, pool_type="memory_shards") -> list:
    """Perform multiple pulls."""
```

---

## Currency Sources

| Source | Amount |
|--------|--------|
| Cycle Completion | 50 |
| Collection Milestones | 25-100 |
| Rare Discoveries | 10-25 |

---

## Screens

### `gacha_main`
- Shows current currency
- Displays drop rates (disclosed)
- Shows pity counter
- Pool selection (Memories, Traits, Cosmetics)
- Pull buttons (x1, x10)

### `gacha_result`
- Shows pulled items with rarity indicators
- Highlights new items
- Shows count of rares obtained

---

## Flow

### Label: `gacha_menu`

```renpy
label gacha_menu:
    label gacha_loop:
        call screen gacha_main
        $ action = _return

        if action is None:
            return

        if action[0] == "pull":
            $ count = action[1]
            $ pool = action[2]

            if count == 1:
                $ results = [perform_gacha_pull(pool)]
            else:
                $ results = perform_multi_pull(count, pool)

            if results:
                call screen gacha_result(results)

        jump gacha_loop
```

---

## Integration Points

- **Cycle Flow**: Currency awarded on completion
- **Collection System**: Tracks unlocked items
- **Exploration**: Discoveries can award currency

---

## Ethical Design Notes

- Rates are always visible
- Pity system prevents worst-case spending
- No story content locked behind gacha
- Currency earnable through gameplay
- Optional cosmetic/bonus focus
