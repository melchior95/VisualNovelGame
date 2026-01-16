# Narrative Design Document

## Story Philosophy

SeasonsVN tells stories through accumulation rather than revelation. There are no plot twists or dramatic turns. Instead, meaning emerges from the small moments that build into something greater over time.

---

## Themes

### Primary Theme: The Beauty of Ordinary Time

The game celebrates everyday moments:
- Morning routines
- Shared meals
- Quiet conversations
- Watching the sunset

These moments matter. The game never apologizes for being "just" a slice-of-life.

### Secondary Themes

**Connection**
- We find ourselves in relationship to others
- Different people bring out different aspects of ourselves
- Loneliness vs. solitude

**Impermanence**
- The 14-day cycle makes time precious
- Knowing something will end changes how we experience it
- Beauty in transience

**Growth**
- Personal development through daily habits
- Relationships as mirrors for self-understanding
- Small changes accumulate into transformation

**Rest**
- Recovery is not weakness
- Sometimes slowing down is the bravest choice
- Self-care as an act of defiance

---

## Narrative Structure

### Event Types

| Type | Description | Triggers |
|------|-------------|----------|
| **Spine** | Mandatory story beats | Specific days (1, 7, 14) |
| **Conditional** | Character-specific events | Affection/stat thresholds |
| **Variant** | Same event, different based on state | Context-dependent |
| **Flavor** | Random gentle moments | Chance-based |

### Story Beats by Day

**Day 1 (Intro)**
- Player arrives in town
- Brief introduction to all three characters
- Establish the peaceful atmosphere

**Days 2-4 (Early)**
- Deepen one or two character connections
- Learn about the town
- Establish daily routines

**Days 5-9 (Mid)**
- Character-specific events unlock
- Deeper conversations become available
- Relationships can become romantic

**Days 10-11 (Climax)**
- Meaningful moments with deepened relationships
- Characters reveal hidden depths
- Player makes implicit choices about priorities

**Days 12-13 (Resolution)**
- Processing what's happened
- Quiet reflection scenes
- Preparation for ending

**Day 14 (Finale)**
- Goodbye scenes (varies by relationship level)
- Cycle ending narration
- Girl choice for next cycle

---

## Ending Structure

Every cycle ends. There are no fail states, only different experiences.

### Ending Types

**Deep Connection (Affection 80+)**
- Emotional farewell with chosen character
- Vulnerable moments
- Unlocks CG and Memory

**Close Connection (Affection 60-79)**
- Warm goodbye
- Acknowledgment of bond
- Promise to remember

**Friend (Affection 40-59)**
- Friendly farewell
- Appreciation expressed
- Door left open

**Acquaintance (Affection 20-39)**
- Brief goodbye
- Pleasant memory
- No promises

**Quiet (Affection <20 for all)**
- Solo reflection
- Town appreciation
- Self-focused ending

### Ending Tone Guidelines

All endings should:
- Feel complete, not truncated
- Contain hope or warmth
- Respect the player's choices
- Never punish for "wrong" choices

---

## Dialogue Writing Guidelines

### Voice Consistency

**Narrator**: Contemplative, warm, occasionally poetic
```
narrator "The afternoon stretched on, golden and slow."
narrator "Some moments don't need to go anywhere."
narrator "They just need to be."
```

**Characters**: Distinct voices (see Character Document)

### Pacing

- Leave space between emotional moments
- Use scene transitions for breathing room
- Don't rush significant revelations
- Silence can be powerful

### Avoiding Common Pitfalls

**Don't**:
- Explain emotions the player should feel
- Rush relationships
- Create artificial drama
- Use clichéd dialogue

**Do**:
- Show through action and detail
- Let relationships build naturally
- Find drama in small stakes
- Find fresh ways to express familiar feelings

---

## Scene Templates

### Chance Encounter Scene
```renpy
label chance_encounter_template:
    # Setup
    narrator "[Brief location/time context]"

    # The encounter
    show [character] at center
    [character] "[Greeting]"

    # Brief exchange
    menu:
        "Option A":
            # Response A
        "Option B":
            # Response B

    # Resolution
    [character] "[Farewell]"
    hide [character]

    return
```

### Quiet Moment Scene
```renpy
label quiet_moment_template:
    scene [background]

    narrator "[Atmospheric description]"
    pause 0.5

    narrator "[Reflection or observation]"
    narrator "[Deeper thought]"

    # Optional: character appears

    return
```

### Character Event Scene
```renpy
label character_event_template:
    # Context
    narrator "[Setup]"

    show [character] at center

    # Conversation
    [character] "[Opening]"

    # Player choice
    menu:
        "[Response 1]":
            $ [stat_change]
            [character] "[Reaction 1]"
        "[Response 2]":
            $ [stat_change]
            [character] "[Reaction 2]"

    # Aftermath
    narrator "[Reflection on the exchange]"

    return
```

---

## Memory and CG Unlock Criteria

### Memories
Memories are unlocked through:
- Key story moments
- Relationship milestones
- Discoveries during exploration
- Completing cycles

### CGs
CGs are reserved for:
- Deep relationship endings
- Major character moments
- Special discoveries

### Naming Convention
```
memory_[character]_[moment]
cg_[character]_[scene]
```

Examples:
- `memory_hana_first_run`
- `memory_yuki_poetry`
- `cg_mei_ending`

---

## Tone Calibration

### Warmth Scale (1-5)

| Level | Description | When to Use |
|-------|-------------|-------------|
| 1 | Melancholy | Endings, reflections on time |
| 2 | Contemplative | Quiet moments, observations |
| 3 | Comfortable | Default state, daily life |
| 4 | Warm | Positive interactions, milestones |
| 5 | Joyful | Rare peaks, special moments |

The game should primarily exist at levels 2-4, with occasional dips to 1 and rare peaks to 5.

### Emotional Boundaries

The game does NOT include:
- Death or serious illness
- Abuse or trauma
- Irredeemable conflicts
- Lasting sadness or regret

The game MAY include:
- Gentle melancholy
- Bittersweet farewells
- Minor disagreements (always resolved)
- Loneliness (as a temporary state)
