# Game Design Overview

## Concept Statement

**SeasonsVN** is a cozy slice-of-life visual novel where players experience 14-day cycles in a small town, building relationships with three unique characters. The game emphasizes gentle storytelling, meaningful choices, and the beauty of everyday moments.

---

## Core Philosophy

### 1. No Fail States
Every ending is a gentle ending. There are no "bad ends" - only different experiences and outcomes based on player choices. The goal is to create a stress-free experience where players can explore without fear of "doing it wrong."

### 2. Story Over Systems
While the game has robust mechanical systems (stats, resources, relationships), these exist to serve the narrative, not the other way around. Systems should feel natural and intuitive, never requiring min-maxing or optimal play.

### 3. Tone Matters
The overall atmosphere should be:
- **Cozy**: Like a warm blanket on a rainy day
- **Contemplative**: Space for reflection and quiet moments
- **Hopeful**: Even melancholy moments carry seeds of growth
- **Authentic**: Real emotions, not melodrama

### 4. Player Agency
Choices should feel meaningful but never punishing. The player should feel like they're shaping their own story, not trying to unlock the "correct" path.

---

## The 14-Day Cycle

The game operates on a 14-day repeating cycle. This structure provides:

- **Familiarity**: Players learn the rhythm of the town
- **Replayability**: Each cycle can be approached differently
- **Progression**: Persistent unlocks reward continued play
- **Low Stakes**: Knowing the cycle repeats removes anxiety about "missing" content

### Day Types

| Day Range | Type | Focus |
|-----------|------|-------|
| Day 1 | Intro | Setting establishment, character introductions |
| Days 2-4 | Early | Building initial connections |
| Days 5-9 | Mid | Deepening relationships, character events |
| Days 10-11 | Climax | Dramatic moments, key decisions |
| Days 12-13 | Resolution | Processing events, wrapping up |
| Day 14 | Finale | Cycle conclusion, goodbye scenes |

### Daily Structure

Each day has four phases:
1. **Start of Day (Morning)**: Wake up, check in, mandatory events
2. **Action Phase (Daytime)**: Player spends Action Points on activities
3. **Resolution (Evening)**: Day summary, triggered events
4. **End of Day (Night)**: Recovery, reflection, transition

---

## Gameplay Loop

```
┌─────────────────────────────────────────────────┐
│                  START CYCLE                     │
│                    (Day 1)                       │
└───────────────────────┬─────────────────────────┘
                        ▼
┌─────────────────────────────────────────────────┐
│                 DAILY LOOP                       │
│  ┌─────────────────────────────────────────┐    │
│  │  Morning → Actions → Evening → Night     │    │
│  └─────────────────────────────────────────┘    │
│         ↓                                        │
│    Advance Day                                   │
│         ↓                                        │
│    Day ≤ 14? ──Yes──→ Loop                      │
└───────────────────────┬─────────────────────────┘
                        │ No
                        ▼
┌─────────────────────────────────────────────────┐
│                END OF CYCLE                      │
│  • Ending Scene (based on relationships)        │
│  • Slice-of-Life Transition                     │
│  • Quiet Beat (reflection)                      │
│  • Girl Choice (for next cycle)                 │
│  • Hidden Reset (preserve persistent data)      │
└───────────────────────┬─────────────────────────┘
                        ▼
              Return to START CYCLE
```

---

## Resource Economy

### Action Points (AP)
- **Per Day**: 5-6 (modified by Energy/Stress)
- **Purpose**: Gate how many activities per day
- **Design Goal**: Force meaningful choices, prevent exhaustive exploration

### Energy (0-100)
- **Starting**: 70
- **Role**: Required for actions, affects daily AP
- **Recovery**: Natural overnight recovery, rest actions

### Stress (0-100)
- **Starting**: 20
- **Role**: Reduces effectiveness at high levels
- **Management**: Recovery actions, certain discoveries
- **Design Note**: Never punishing, just a gentle nudge toward self-care

### Money
- **Starting**: 100
- **Purpose**: Unlock premium activities, gifts
- **Earning**: Part-time jobs, discoveries

---

## Relationship Model

Each of the three romance-able characters has:

### Affection (0-100)
General relationship strength. Increases through:
- Spending time together
- Giving gifts
- Choosing supportive dialogue options

### Intimacy (0-100)
Romantic closeness. Gated by Affection (can't exceed it). Increases through:
- Romantic activities (dates)
- Intimate conversations
- Milestone events

### Intimacy Tone
Character-specific relationship "flavor" that evolves:

| Character | Neutral → Tier 1 → Tier 2 → Max |
|-----------|----------------------------------|
| Hana | Neutral → Playful → Warm → Passionate |
| Yuki | Neutral → Reserved → Gentle → Tender |
| Mei | Neutral → Friendly → Devoted → Intimate |

---

## Progression Systems

### Within-Cycle (Resets)
- Stats: Body, Mind, Heart
- Resources: AP, Energy, Stress, Money
- Relationships: Affection, Intimacy, Events Seen

### Cross-Cycle (Persists)
- **Memories**: Story moments captured
- **CGs**: Unlocked artwork
- **Titles**: Achievement-style honors
- **Gacha Collection**: Memory shards, traits, cosmetics
- **Cycle Count**: Total completions tracked

---

## Target Experience

### Ideal Session
A play session should feel like:
- Curling up with a good book
- Visiting old friends
- A peaceful afternoon walk
- Tea on a rainy day

### Emotional Range
- Primary: Warmth, comfort, gentle happiness
- Secondary: Bittersweet moments, tender melancholy
- Avoided: Stress, anxiety, frustration, tragedy

### Pacing
- Slow and contemplative, not rushed
- Breathing room between significant moments
- Player controls the pace through action choices

---

## Influences and Inspirations

- **Harvest Moon/Stardew Valley**: Daily routine, relationship building
- **Coffee Talk**: Cozy atmosphere, gentle conversations
- **Persona (Social Links)**: Character-focused relationship progression
- **Florence**: Intimate storytelling, emotional resonance
- **Animal Crossing**: Low-stakes, player-driven experience
