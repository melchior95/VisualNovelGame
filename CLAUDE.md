# SeasonsVN - Claude Project Guide

## Project Overview

**SeasonsVN** is a slice-of-life visual novel built with Ren'Py 8.x, featuring 14-day repeating cycles and three romance-able characters. The game emphasizes a gentle, cozy experience with no fail states or bad endings.

---

## Core Philosophy

1. **No Fail States**: Every ending is gentle. Stats reset each cycle, but memories persist.
2. **Story Over Systems**: Narrative comes before mechanical optimization.
3. **Tone Matters**: Cozy, contemplative atmosphere takes priority.
4. **Player Agency**: Meaningful choices without punishment.

---

## Technology Stack

- **Engine**: Ren'Py 8.x
- **Resolution**: 720x1280 (Portrait/Mobile-first)
- **Scripts**: Ren'Py (.rpy) for dialogue + Python for game logic
- **Data**: JSON for actions/events definitions
- **Persistence**: Ren'Py `persistent` object for cross-cycle data

---

## Project Structure

```
SeasonsVN/
├── game/
│   ├── script.rpy              # Main entry point
│   ├── options.rpy             # Ren'Py configuration
│   │
│   ├── screens/                # UI screens
│   │   ├── home_screen.rpy     # Main day view
│   │   ├── action_screen.rpy   # Action selection
│   │   ├── stats_screen.rpy    # Stats/progress display
│   │   └── gallery_screen.rpy  # Collection viewer
│   │
│   ├── scripts/                # Flow scripts
│   │   ├── day_flow.rpy        # Day phase progression
│   │   ├── cycle_flow.rpy      # Cycle start/end logic
│   │   ├── endings.rpy         # End-of-cycle scenes
│   │   └── common_scenes.rpy   # Shared scene templates
│   │
│   ├── characters/             # Character data and events
│   │   ├── definitions.rpy     # Character definitions
│   │   ├── hana_events.rpy     # Hana-specific events
│   │   ├── yuki_events.rpy     # Yuki-specific events
│   │   └── mei_events.rpy      # Mei-specific events
│   │
│   ├── systems/                # Game systems
│   │   ├── game_state.rpy      # Core state variables
│   │   ├── time_system.rpy     # Day/phase/cycle management
│   │   ├── resource_system.rpy # AP, Energy, Stress, Money
│   │   ├── stat_system.rpy     # Body, Mind, Heart
│   │   ├── relationship.rpy    # Affection, Intimacy
│   │   ├── action_system.rpy   # Action definitions
│   │   ├── event_system.rpy    # Event scheduling
│   │   ├── exploration.rpy     # Risk postures, discoveries
│   │   ├── gacha_system.rpy    # Memory collection
│   │   └── collection.rpy      # Meta-progression
│   │
│   ├── data/                   # JSON data files
│   │   ├── actions.json
│   │   └── events.json
│   │
│   └── images/                 # Art assets
│       ├── bg/                 # Backgrounds
│       ├── char/               # Character sprites
│       └── ui/                 # UI elements
│
├── docs/                       # Documentation
│   ├── README.md
│   ├── design/                 # Game design docs
│   └── technical/              # Technical specs
│
└── CLAUDE.md                   # This file
```

---

## Development Guidelines

### File Organization
- Each file has a single responsibility
- Target ≤500 lines per file
- Use imports/labels, never duplicate code

### Coding Standards
- Use docstrings for all Python functions
- Use Ren'Py labels for flow control, not Python conditionals
- Keep UI layout in screen files, logic in system files

### Ren'Py-Specific Rules
- **No `xpadding` in hbox/vbox**: Use `spacing` or wrap in frame
- **No `for` loops in labels**: Use `while` with index variable
- **No duplicate labels**: Each label must be unique across all files
- **Screen variables**: Use `default` for screen state, not `define`

---

## Key Constants

| Constant | Value | Description |
|----------|-------|-------------|
| CYCLE_LENGTH | 14 | Days per cycle |
| BASE_AP_PER_DAY | 6 | Action points daily |
| MAX_ENERGY | 100 | Energy cap |
| MAX_STRESS | 100 | Stress cap |
| STAT_CAP | 100 | Body/Mind/Heart cap |
| AFFECTION_CAP | 100 | Relationship cap |

---

## Characters

| Character | Archetype | Color | Affinity Stat |
|-----------|-----------|-------|---------------|
| Hana | Sunshine Girl | #ffb347 | Body |
| Yuki | Quiet Type | #87ceeb | Mind |
| Mei | Social Butterfly | #dda0dd | Heart |

---

## Common Tasks

### Adding a New Action
1. Add definition to `game/data/actions.json`
2. Add scene label to appropriate events file if needed
3. Test with `can_perform_action()` validation

### Adding a New Event
1. Add definition to `game/data/events.json`
2. Create label in `scripts/common_scenes.rpy` or character file
3. Set eligibility conditions (day, stats, affection)

### Adding a New Screen
1. Create file in `game/screens/`
2. Use portrait-first layout (720x1280)
3. Test on multiple aspect ratios

---

## Testing Checklist

- [ ] Game launches without errors
- [ ] Day 1-14 progression works
- [ ] Actions apply correct effects
- [ ] Events trigger on correct days
- [ ] Relationship levels advance properly
- [ ] Cycle reset preserves persistent data
- [ ] Save/Load maintains state consistency

---

## Documentation

Full documentation is in the `docs/` folder:
- **Design**: Game design, characters, narrative
- **Technical**: System specifications, API reference

---

## Quick Reference

### Key Labels
- `start` - Game entry point
- `main_game_loop` - Day cycling
- `day_loop` - Single day phases
- `end_of_cycle` - Cycle completion

### Key Functions
- `advance_day()` - Move to next day
- `execute_action(id, girl)` - Run an action
- `modify_affection(girl, amount)` - Change relationship
- `trigger_event(event)` - Trigger an event

### Key Variables
- `current_day` - 1-14
- `current_phase` - start_of_day/action/resolution/end_of_day
- `current_ap` - Available action points
- `focus_girl` - Selected focus for cycle
