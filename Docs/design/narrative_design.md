# Narrative Design Document

## Story Philosophy

SeasonsVN tells stories through accumulation rather than revelation. Inspired by Tokimeki Memorial's approach to romance simulation, the game builds meaning through small moments, childhood connections, and the weight of choices that accumulate over time.

**See also**: [Narrative Outline](narrative_outline.md) for detailed scene scripts and event sequences.

---

## Core Narrative Hook: The Childhood Connection

Eight years ago, the player visited Himawari Town during summer vacation. During the annual festival, they had three brief but meaningful encounters with three young girls—encounters that shaped those girls in ways neither party realized at the time.

Now, the player returns. The girls have grown up. None of them immediately recognize each other. But as the 14-day cycle progresses, memories stir.

**This hook provides:**
- Emotional weight to every interaction (the player and characters have history)
- Natural pacing for revelations (memories return gradually)
- Multiple "recognition scenes" that serve as emotional climaxes
- Justification for instant connection (they've already met)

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
- Past connections echo into the present
- Loneliness vs. solitude

**Memory and Recognition**
- How the past shapes the present
- The power of being remembered
- Small kindnesses have lasting impact
- Recognition as a form of love

**Impermanence**
- The 14-day cycle makes time precious
- Knowing something will end changes how we experience it
- Beauty in transience
- The sakura tree as symbol

**Growth**
- Personal development through daily habits
- Relationships as mirrors for self-understanding
- Small changes accumulate into transformation

**Rest**
- Recovery is not weakness
- Sometimes slowing down is the bravest choice
- Self-care as an act of defiance

---

## The Legendary Sakura Tree

The town's centerpiece is an ancient sakura tree in the town square. Local legend says:

> "If you confess your love beneath the sakura tree on the last day of the season, you'll be together forever."

**Narrative functions:**
- Provides a clear goal for romance routes (confession scene)
- Creates anticipation throughout the cycle
- Serves as location for deep endings
- Parallels Tokimeki Memorial's legendary tree/bell mechanic
- Symbol of the cycle itself (blooms, then fades)

---

## Narrative Structure

### The Four Acts

| Act | Days | Theme | Key Events |
|-----|------|-------|------------|
| **Arrival** | 1-4 | Rediscovery | Introductions, establishing routine |
| **Connection** | 5-9 | Building bonds | Character events, deepening relationships |
| **Revelation** | 10-13 | Memories surface | Recognition scenes, vulnerability |
| **Resolution** | 14 | Endings | Confession or farewell |

### Event Types

| Type | Description | Triggers |
|------|-------------|----------|
| **Spine** | Mandatory story beats | Specific days (1, 3, 7, 10, 14) |
| **Conditional** | Character-specific events | Affection/stat thresholds |
| **Recognition** | Childhood memory resurfaces | Affection + specific trigger |
| **Variant** | Same event, different based on state | Context-dependent |
| **Flavor** | Random gentle moments | Chance-based |

### Story Beats by Day

**Day 1 (Intro) - SPINE**
- Player arrives in Himawari Town
- First glimpse of the sakura tree
- Town legend introduced
- Can encounter any of the three girls

**Days 2-4 (Establishing)**
- Deepen initial character connections
- Learn about the town and locations
- Establish daily routines
- Day 3: Automatic Mei meeting (if not yet met)

**Days 5-6 (First Connections)**
- Friendship events unlock
- Characters begin remembering "something familiar"
- First hints of stat requirements

**Day 7 (Midpoint) - SPINE**
- Reflection on the first week
- What has the player accomplished?
- Who have they grown close to?

**Days 8-9 (Deepening)**
- Character-specific deep events
- Vulnerability begins to show
- Romantic possibilities emerge

**Day 10 (Memory Stirs) - SPINE**
- Player experiences flash of childhood memory
- Can't quite grasp it yet
- Foreshadowing of recognition scenes

**Days 11-12 (Climax)**
- Recognition events trigger (if affection high enough)
- "It was YOU?"
- Emotional peak of character arcs

**Day 13 (Quiet Before)**
- Processing what's happened
- Quiet reflection scenes
- Preparation for ending

**Day 14 (Finale) - SPINE**
- Spring Festival
- Sakura tree in full bloom
- Ending scenes based on relationship status

---

## Recognition Scenes

The emotional climax for each character route is the "recognition scene"—the moment when they (and the player) realize they met before, eight years ago.

### Recognition Requirements

| Character | Affection | Stat | Additional |
|-----------|-----------|------|------------|
| Hana | 50+ | Body 40+ | Player congratulated her without jealousy |
| Yuki | 45+ | Mind 45+ | Player sat in silence with her |
| Mei | 40+ | Heart 40+ | Player cared for her instead of accepting help |

### Recognition Scene Structure

```
1. Trigger moment (player does something that echoes childhood)
2. Character pauses, confused
3. Fragmented memory surfaces
4. "Wait... that time at the festival..."
5. Realization
6. Emotional payoff
7. Relationship deepens significantly
```

### Sample Recognition Scene (Hana)

```renpy
# After player loses a race but congratulates Hana genuinely

hana "Ha! I win again!"
hana "...Wait."

narrator "She stops. Something crosses her face."

hana "Why are you smiling like that?"
hana "You just lost. Most people get frustrated."

menu:
    "It was a good race.":
        $ hana_recognition_path = True
    "I'll get you next time.":
        $ hana_recognition_path = False

if hana_recognition_path:
    hana "..."
    hana "There was this kid. At the summer festival."
    hana "Years ago. I challenged him to a race."
    hana "I won. And he just... smiled."
    hana "He said 'You're really fast!' Like he meant it."

    narrator "Her eyes widen."

    hana "That was you."
    hana "That was YOU, wasn't it?!"

    $ hana_recognized_player = True
    $ change_affection("hana", 20)
```

---

## Ending Structure

Every cycle ends. There are no fail states, only different experiences.

### Ending Types

| Ending | Affection | Requirements | Description |
|--------|-----------|--------------|-------------|
| **Deep** | 70-100 | Stat gates + recognition | Confession under sakura tree |
| **Friend** | 40-69 | None | Meaningful farewell, stay in touch |
| **Acquaintance** | 0-39 | None | Brief goodbye, hints at potential |
| **Quiet** | All <20 | None | Solo reflection, self-focused |

### Deep Ending Additional Requirements

Beyond affection, deep endings require:

| Character | Stat | Event |
|-----------|------|-------|
| Hana | Body 60+ | Witnessed vulnerable moment (H3) |
| Yuki | Mind 65+ | Received personal artwork (Y4) |
| Mei | Heart 55+ | Successfully cared for her (M5) |

### Ending Tone Guidelines

All endings should:
- Feel complete, not truncated
- Contain hope or warmth
- Respect the player's choices
- Never punish for "wrong" choices
- Reference the cycle's transience

---

## Dialogue Writing Guidelines

### Voice Consistency

**Narrator**: Contemplative, warm, occasionally poetic
```renpy
narrator "The afternoon stretched on, golden and slow."
narrator "Some moments don't need to go anywhere."
narrator "They just need to be."
```

**Characters**: Distinct voices (see [Character Document](characters.md))

### Stat-Based Dialogue Variations

Characters react to player's stats, creating natural gatekeeping:

```renpy
# When stat requirement not met
if body < 40:
    hana "I'd love to take you on that trail, but..."
    hana "It's pretty intense. Maybe another time?"
else:
    hana "Ready for something challenging? Follow me!"
```

### Relationship-Aware Dialogue

Characters reference their relationships with each other:

```renpy
# Mei mentioning Hana
mei "Have you seen Hana today?"
mei "She pushes herself so hard. I worry sometimes."

# Hana mentioning Yuki
hana "That quiet girl at the cafe? Yuki?"
hana "She's actually pretty cool. Just... takes a while to open up."
```

### Pacing

- Leave space between emotional moments
- Use scene transitions for breathing room
- Don't rush significant revelations
- Silence can be powerful (especially for Yuki)

### Avoiding Common Pitfalls

**Don't**:
- Explain emotions the player should feel
- Rush relationships
- Create artificial drama
- Use clichéd dialogue
- Have characters immediately recognize the player

**Do**:
- Show through action and detail
- Let relationships build naturally
- Find drama in small stakes
- Find fresh ways to express familiar feelings
- Build to recognition gradually

---

## Scene Templates

### Chance Encounter Scene
```renpy
label chance_encounter_template:
    # Setup
    narrator "[Brief location/time context]"

    # The encounter
    show [character] at center
    [character] "[Greeting - varies by affection]"

    # Brief exchange
    menu:
        "[Option A]":
            $ [stat_change]
            [character] "[Response A]"
        "[Option B]":
            $ [stat_change]
            [character] "[Response B]"

    # Resolution
    [character] "[Farewell]"
    hide [character]

    return
```

### Recognition Scene
```renpy
label recognition_scene_template:
    # Trigger moment
    narrator "[Player does something that echoes childhood]"

    # Character reaction
    [character] "..."
    [character] "[Confused pause]"

    # Memory fragment
    [character] "There was someone... years ago..."
    [character] "[Describe childhood memory]"

    # Realization
    [character] "That was you."
    [character] "It was you, wasn't it?"

    # Emotional payoff
    $ [character]_recognized_player = True
    $ change_affection("[character]", 20)

    [character] "[Character-specific emotional response]"

    return
```

### Deep Ending Scene
```renpy
label deep_ending_template:
    # Setting
    scene sakura_tree_night
    play music "confession_theme"

    narrator "The sakura tree stands in full bloom."
    narrator "Its petals catch the last light of day."

    show [character] at center

    # Character-specific confession
    [character] "[Opening - nervous]"
    [character] "[Reference to journey together]"
    [character] "[The confession]"

    # Player response (always positive in deep ending)
    narrator "I take their hand."
    narrator "No words needed."

    # Resolution
    narrator "Under the legendary tree, on the last day..."
    narrator "The legend says we'll be together forever."
    narrator "I don't know about forever."
    narrator "But this moment? This is enough."

    # Unlock rewards
    $ unlock_memory("[character]_confession")
    $ unlock_cg("[character]_ending")

    return
```

---

## Memory and CG Unlock Criteria

### Memories

| Memory | Trigger | Description |
|--------|---------|-------------|
| `memory_cycle_complete` | Complete any cycle | First full 14-day cycle |
| `memory_[char]_first_meeting` | Meet character | First encounter |
| `memory_[char]_recognition` | Recognition scene | They remember you |
| `memory_[char]_confession` | Deep ending | Confession under tree |

### CGs

| CG | Trigger | Description |
|----|---------|-------------|
| `cg_[char]_ending` | Deep ending | Confession scene art |
| `cg_festival` | Day 14 | Spring festival panorama |
| `cg_childhood` | True ending | Childhood flashback |

---

## Tone Calibration

### Warmth Scale (1-5)

| Level | Description | When to Use |
|-------|-------------|-------------|
| 1 | Melancholy | Cycle endings, reflections on time |
| 2 | Contemplative | Quiet moments, observations |
| 3 | Comfortable | Default state, daily life |
| 4 | Warm | Positive interactions, milestones |
| 5 | Joyful | Recognition scenes, deep endings |

The game should primarily exist at levels 2-4, with occasional dips to 1 and peaks to 5 for climactic moments.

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
- Past pain (referenced, not shown)
- Vulnerability (as strength)
