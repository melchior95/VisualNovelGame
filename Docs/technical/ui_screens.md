# UI Screens Technical Specification

## Overview

SeasonsVN uses a portrait-first UI design (720x1280) optimized for mobile and vertical displays. All screens follow a consistent visual language.

**Implementation Files**: `game/screens/*.rpy`

---

## Design System

### Resolution
- **Target**: 720 x 1280 (9:16 aspect ratio)
- **Mode**: Portrait/Mobile-first

### Color Palette

| Usage | Color | Hex |
|-------|-------|-----|
| Background | Dark Navy | #1a1a2e |
| Header/Footer | Darker Navy | #0f0f1a |
| Card/Frame | Muted Purple | #252540 |
| Card Hover | Lighter Purple | #353560 |
| Primary Text | White | #ffffff |
| Secondary Text | Gray | #888899 |
| Accent (Gold) | Yellow | #ffcc44 |
| Success | Green | #88ff88 |
| Warning | Red | #ff8888 |
| Info | Blue | #88aaff |

### Character Colors

| Character | Color |
|-----------|-------|
| Hana | #ffb347 |
| Yuki | #87ceeb |
| Mei | #dda0dd |

---

## Screen Components

### Standard Header (100px)
```
┌──────────────────────────────────────┐
│           Screen Title               │
│        Secondary Info                │
└──────────────────────────────────────┘
```

### Standard Footer (80px)
```
┌──────────────────────────────────────┐
│           [Back Button]              │
└──────────────────────────────────────┘
```

### Card Component
```
┌──────────────────────────────────────┐
│ Title                          Cost  │
│ Description text                     │
│ [Effects/Details]                    │
└──────────────────────────────────────┘
```

---

## Main Screens

### Home Screen (`home_screen.rpy`)

**Purpose**: Main day view and navigation hub

**Layout**:
```
┌──────────────────────────────────────┐
│ Day 5        ☀️ Morning              │
├──────────────────────────────────────┤
│                                      │
│         [Character Sprite]           │
│                                      │
├──────────────────────────────────────┤
│ AP: 6/6   E:70   S:20   $100        │
├──────────────────────────────────────┤
│  [Stats]    [Girls]    [Progress]    │
├──────────────────────────────────────┤
│        [Choose Action]               │
│        [End Day]                     │
└──────────────────────────────────────┘
```

**Key Elements**:
- Day/phase indicator at top
- Resource bar (AP, Energy, Stress, Money)
- Tab navigation for stats/girls/progress
- Action buttons at bottom

---

### Action Screen (`action_screen.rpy`)

**Purpose**: Select actions to perform

**Layout**:
```
┌──────────────────────────────────────┐
│         Choose an Action             │
│         AP: 6/6  Energy: 70          │
├──────────────────────────────────────┤
│  📈  💬  🌙  🔍  ⭐                  │ <- Category tabs
├──────────────────────────────────────┤
│           Growth                     │
│    Improve Body, Mind, Heart         │
├──────────────────────────────────────┤
│ ┌────────────────────────────────┐   │
│ │ Exercise              1 AP     │   │
│ │ Work out...           15 E     │   │
│ │ +5 Body  -5 Stress             │   │
│ └────────────────────────────────┘   │
│ ┌────────────────────────────────┐   │
│ │ Study                 1 AP     │   │
│ │ Hit the books...      10 E     │   │
│ │ +5 Mind                        │   │
│ └────────────────────────────────┘   │
├──────────────────────────────────────┤
│            [Back]                    │
└──────────────────────────────────────┘
```

**Components**:
- `action_card`: Individual action display
- `action_confirm`: Confirmation popup
- `action_result`: Result display

---

### Stats Screen (`stats_screen.rpy`)

**Purpose**: View detailed player stats

**Layout** (3 tabs):

**Stats Tab**:
```
┌──────────────────────────────────────┐
│ Body    ████████░░░░  45/100         │
│ Mind    ██████░░░░░░  30/100         │
│ Heart   ████████████  60/100         │
└──────────────────────────────────────┘
```

**Girls Tab**:
```
┌──────────────────────────────────────┐
│ [H] Hana      ♥♥♥♡♡  Friend          │
│ [Y] Yuki      ♥♡♡♡♡  Acquaintance    │
│ [M] Mei       ♥♥♥♥♡  Close Friend    │
└──────────────────────────────────────┘
```

**Progress Tab**:
```
┌──────────────────────────────────────┐
│ Cycle: 3                             │
│ Day: 5/14                            │
│ Memories: 12/50                      │
│ CGs: 3/20                            │
└──────────────────────────────────────┘
```

---

### Gallery Screen (`gallery_screen.rpy`)

**Purpose**: View collected memories, CGs, titles

**Layout**:
```
┌──────────────────────────────────────┐
│            Gallery                   │
├──────────────────────────────────────┤
│ [Memories] [CGs] [Titles]            │
├──────────────────────────────────────┤
│ ┌────┐ ┌────┐ ┌────┐ ┌────┐         │
│ │ 🔓 │ │ 🔓 │ │ 🔒 │ │ 🔒 │         │
│ └────┘ └────┘ └────┘ └────┘         │
│ ┌────┐ ┌────┐ ┌────┐ ┌────┐         │
│ │ 🔓 │ │ 🔒 │ │ 🔒 │ │ 🔒 │         │
│ └────┘ └────┘ └────┘ └────┘         │
│                                      │
│ Progress: 25%  █████░░░░░░░░░░░      │
├──────────────────────────────────────┤
│            [Back]                    │
└──────────────────────────────────────┘
```

---

### Girl Select Screen (`girl_select`)

**Purpose**: Choose character for social actions

**Layout**:
```
┌──────────────────────────────────────┐
│     Who would you like to see?       │
├──────────────────────────────────────┤
│ ┌──────────────────────────────────┐ │
│ │ [H]  Hana          ♥♥♥♡♡        │ │
│ │      Sunshine Girl  Friend       │ │
│ └──────────────────────────────────┘ │
│ ┌──────────────────────────────────┐ │
│ │ [Y]  Yuki          ♥♡♡♡♡        │ │
│ │      Quiet Type     Acquaintance │ │
│ └──────────────────────────────────┘ │
│ ┌──────────────────────────────────┐ │
│ │ [M]  Mei           ♥♥♥♥♡        │ │
│ │      Social Butterfly Close     │ │
│ └──────────────────────────────────┘ │
├──────────────────────────────────────┤
│            [Back]                    │
└──────────────────────────────────────┘
```

---

### Exploration Screens

**Posture Select**:
```
┌──────────────────────────────────────┐
│       How will you explore?          │
├──────────────────────────────────────┤
│ ┌──────────────────────────────────┐ │
│ │ Careful                          │ │
│ │ Play it safe...                  │ │
│ │ Discovery: 30%  Energy: -8       │ │
│ └──────────────────────────────────┘ │
│ ┌──────────────────────────────────┐ │
│ │ Focused                          │ │
│ │ Balanced approach...             │ │
│ │ Discovery: 50%  Energy: -12      │ │
│ │ Stress risk: +5                  │ │
│ └──────────────────────────────────┘ │
│ ┌──────────────────────────────────┐ │
│ │ Bold                             │ │
│ │ Push your luck...                │ │
│ │ Discovery: 70%  Energy: -18      │ │
│ │ Stress risk: +10                 │ │
│ └──────────────────────────────────┘ │
├──────────────────────────────────────┤
│ Streak: 3 days (+15% discovery)      │
├──────────────────────────────────────┤
│            [Back]                    │
└──────────────────────────────────────┘
```

---

### Gacha Screens

**Main**:
- Currency display
- Drop rates (disclosed)
- Pity counter
- Pool selection
- Pull buttons

**Result**:
- Item cards with rarity border colors
- "NEW!" badge for first-time items
- Summary count

---

## Common Patterns

### Modal Popup
```renpy
screen popup_template(title, content):
    modal True
    add "#00000088"  # Dim background

    frame:
        xalign 0.5
        yalign 0.4
        xsize 340
        # ...content
```

### Scrollable Content
```renpy
viewport:
    scrollbars "vertical"
    mousewheel True
    draggable True

    vbox:
        # Content here
```

### Conditional Styling
```renpy
if can_afford:
    background "#252540"
    hover_background "#353560"
else:
    background "#1a1a28"
```

---

## Ren'Py Notes

### Avoid
- `xpadding` directly in hbox/vbox (use frame wrapper)
- `for` loops in labels (use `while` with index)
- Duplicate label names across files

### Prefer
- `frame` for padding containers
- `spacing` for gaps in hbox/vbox
- `default` for screen variables
