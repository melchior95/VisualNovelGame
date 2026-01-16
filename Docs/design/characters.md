# Character Design Document

## Overview

SeasonsVN features three romance-able characters, each representing different aspects of human connection and personal growth. Inspired by classic dating sims like Tokimeki Memorial, characters have stat affinities, interconnected relationships, and reveal depth over multiple cycles.

**Design Principles** (from Tokimeki Memorial):
- Characters have lives and relationships independent of the player
- Stat requirements gate deeper content naturally
- Neglecting characters has consequences (affection decay)
- Childhood/past connections create narrative weight
- Characters can react to player's other relationships

---

## The Legendary Sakura Tree

A town legend claims that **confessing under the old sakura tree on the last day of the season brings eternal happiness**. This tree stands in the town square and becomes the focal point of the cycle's climax.

- The tree blooms only during the final days of each 14-day cycle
- All three characters know of the legend
- The "deep ending" for each character involves the tree
- This parallels Tokimeki Memorial's legendary tree/bell mechanic

---

## Shared Backstory: The Summer Festival

**Eight years ago**, a young player character visited this town during summer vacation. During the festival, they had brief but meaningful encounters with three local girls:

| Character | Childhood Memory | Promise Made |
|-----------|------------------|--------------|
| Hana | Raced her to the festival grounds, she won | "Next time, I'll beat you for sure!" |
| Yuki | Found her crying alone, sat with her quietly | "Sometimes silence is the best comfort." |
| Mei | She shared her festival treats when player lost their money | "Kindness should always be repaid." |

**Now**: The player returns to the town, not immediately recognizing the girls who have grown up. They may not remember the player either—at first.

---

## Hana Yamamoto - The Sunshine Girl

### Basic Information
| Attribute | Value |
|-----------|-------|
| Full Name | Hana Yamamoto |
| Age | 19 |
| Color | #ffb347 (Warm Orange) |
| Affinity Stat | Body |
| Preferred Activities | Outdoor, Physical |
| Location | Park, Sports Field, Mountain Trail |

### Stat Requirements
| Milestone | Body | Other |
|-----------|------|-------|
| Initial Meeting | 0 | - |
| Friendship Events | 20 | - |
| Deep Events | 40 | Heart 20 |
| Romance Route | 60 | Mind 20, Heart 30 |

### Personality Profile

**Surface Level**:
- Energetic, optimistic, athletic
- Wakes at 5 AM for runs, drags friends to activities
- Competitive but good-natured about losing
- Uses physical activity to express care

**Deeper Layer** (Affection 25+):
- Uses constant motion to avoid sitting with difficult emotions
- Lost her mother young; running was how she coped
- Fears being seen as weak or burden
- Genuinely cares but shows it through actions, not words

**Hidden Depth** (Affection 50+):
- Terrified of slowing down because stillness brings grief
- Her cheerfulness is partly armor
- Secretly writes letters to her late mother
- Dreams of running a youth sports program

### Childhood Connection
Eight years ago, young Hana challenged the visiting boy to a race. She won, but he didn't seem upset—he congratulated her genuinely. It was the first time someone was happy for her rather than jealous. She's never forgotten.

**Recognition Trigger**: When player congratulates her on winning without bitterness, she pauses and says "You remind me of someone..."

### Intimacy Tone Progression

| Stage | Tone | Affection | Behavior |
|-------|------|-----------|----------|
| 0 | Neutral | 0-24 | Friendly, invites to group activities |
| 1 | Playful | 25-49 | Teasing, physical (playful punches), nicknames |
| 2 | Warm | 50-74 | Opens up about mother, initiates one-on-one time |
| 3 | Passionate | 75-100 | Fully vulnerable, expresses love directly |

### Writing Guidelines

**Voice Characteristics**:
- Short, punchy sentences with action verbs
- "Let's go!" not "Should we maybe..."
- Sports metaphors ("home stretch," "teamwork")
- Interrupts herself mid-thought
- Rarely physically still in scenes

**Sample Dialogue**:
```renpy
# Early (Neutral)
hana "Hey! Perfect timing. I was just about to do laps."
hana "Come on, you look like you need to move!"

# Mid (Playful) - after stat check passed
hana "Not bad! You've been training, haven't you?"
hana "Don't think I'll go easy on you now~"

# Late (Warm) - childhood recognition
hana "Wait... that thing you said just now."
hana "There was this kid, years ago... never mind. It's silly."

# Deep (Passionate)
hana "I don't do this. Sitting still. Talking about feelings."
hana "But for you... I want to try."
```

### Relationship with Other Characters
- **With Yuki**: Protective, doesn't understand art but respects it. Sometimes drags Yuki outside "for fresh air."
- **With Mei**: Close friends. Mei organizes events Hana participates in. They have sisterly energy.
- **Jealousy Trigger**: Seeing player spend time with Mei (since they're close, it feels like betrayal)

---

## Yuki Tanaka - The Quiet Type

### Basic Information
| Attribute | Value |
|-----------|-------|
| Full Name | Yuki Tanaka |
| Age | 18 |
| Color | #87ceeb (Sky Blue) |
| Affinity Stat | Mind |
| Preferred Activities | Indoor, Creative, Solitary |
| Location | Cafe, Library, Art Gallery, Quiet Bench |

### Stat Requirements
| Milestone | Mind | Other |
|-----------|------|-------|
| Initial Meeting | 0 | - |
| Friendship Events | 25 | - |
| Deep Events | 45 | Heart 25 |
| Romance Route | 65 | Body 15, Heart 35 |

*Note: Yuki has the highest stat requirements, similar to Tokimeki Memorial's Shiori—representing someone who values intellectual/emotional depth.*

### Personality Profile

**Surface Level**:
- Quiet, observant, prefers solitude or small groups
- Always carrying a sketchbook
- Speaks in short sentences, comfortable with silence
- Night owl, often tired in mornings

**Deeper Layer** (Affection 25+):
- Intensely creative, sees the world in colors and shapes
- Struggles to verbalize emotions—draws them instead
- Past experience with being misunderstood made her withdraw
- Writes poetry she never shows anyone

**Hidden Depth** (Affection 50+):
- Fear of being truly seen stems from childhood bullying
- Her art is deeply personal; sharing it is her form of confession
- Dreams of illustrating a book but doubts her worth
- Once had a sketchbook destroyed by cruel classmates

### Childhood Connection
Eight years ago, young Yuki was crying behind the festival stalls after other kids mocked her drawings. A boy found her and simply sat beside her in silence. He didn't ask what was wrong or try to fix it. When she finally stopped crying, he said "Your drawing was good" and left. She kept that ruined drawing.

**Recognition Trigger**: When player sits with her in comfortable silence instead of forcing conversation, she whispers "You understand."

### Intimacy Tone Progression

| Stage | Tone | Affection | Behavior |
|-------|------|-----------|----------|
| 0 | Neutral | 0-24 | Polite but distant, minimal eye contact |
| 1 | Reserved | 25-49 | Longer glances, shares small observations |
| 2 | Gentle | 50-74 | Shows artwork, comfortable silences, initiates meetings |
| 3 | Tender | 75-100 | Shares poetry, physical closeness, quiet devotion |

### Writing Guidelines

**Voice Characteristics**:
- Economy of words—every word matters
- "..." used meaningfully, not constantly
- Observational statements about environment
- Speaks more as affection increases
- Sometimes responds with actions (showing drawing) instead of words

**Sample Dialogue**:
```renpy
# Early (Neutral)
yuki "..."
yuki "The light is nice here."

# Mid (Reserved) - noticing player
yuki "You came again."
yuki "I... don't mind."

# Late (Gentle) - sharing art
yuki "This is... it's you. How I see you."
yuki "You don't have to say anything."

# Deep (Tender) - childhood recognition
yuki "That summer. The festival. It was you, wasn't it?"
yuki "You sat with me. You didn't try to fix it."
yuki "No one had ever done that before."
```

### Relationship with Other Characters
- **With Hana**: Appreciates Hana's energy from a distance. Lets Hana drag her outside sometimes.
- **With Mei**: Mei checks on her, brings her food. Yuki is grateful but struggles to reciprocate.
- **Jealousy Trigger**: Seeing player engage deeply with anyone else's creative work

---

## Mei Suzuki - The Social Butterfly

### Basic Information
| Attribute | Value |
|-----------|-------|
| Full Name | Mei Suzuki |
| Age | 20 |
| Color | #dda0dd (Plum) |
| Affinity Stat | Heart |
| Preferred Activities | Social, Community, Caregiving |
| Location | Community Center, Town Square, Family Restaurant |

### Stat Requirements
| Milestone | Heart | Other |
|-----------|-------|-------|
| Initial Meeting | 0 | - |
| Friendship Events | 20 | - |
| Deep Events | 40 | Mind 20 |
| Romance Route | 55 | Body 20, Mind 25 |

*Note: Mei has the lowest stat requirements—she's the most accessible route, but her true depth is hidden.*

### Personality Profile

**Surface Level**:
- Warm, welcoming, natural organizer
- Knows everyone in town, remembers every detail
- Runs the community center's events
- Always putting others first

**Deeper Layer** (Affection 25+):
- Uses caring for others to feel needed/valued
- Struggles with boundaries—says yes when she means no
- Exhausted but hides it behind smiles
- Oldest of four siblings; became "little mom" early

**Hidden Depth** (Affection 50+):
- Fears being alone and unneeded
- Has never let anyone take care of HER
- Secretly dreams of being selfish for once
- Guilt over wanting things for herself

### Childhood Connection
Eight years ago, a lost boy at the festival had no money for food after losing his wallet. Young Mei shared her entire festival allowance with him without hesitation. When he promised to repay her someday, she laughed and said "Just be kind to someone else." She's spent her whole life following that philosophy.

**Recognition Trigger**: When player does something selfless for her (not accepting her help, but offering his own), she tears up: "Why does this feel so familiar?"

### Intimacy Tone Progression

| Stage | Tone | Affection | Behavior |
|-------|------|-----------|----------|
| 0 | Neutral | 0-24 | Warmly welcoming, treats player as valued community member |
| 1 | Friendly | 25-49 | Remembers details, makes time specifically for player |
| 2 | Devoted | 50-74 | Prioritizes player, begins sharing struggles |
| 3 | Intimate | 75-100 | Allows player to care for her, fully reciprocal love |

### Writing Guidelines

**Voice Characteristics**:
- Warm, inclusive ("we," "together," "everyone")
- Deflects to others' needs
- Remembers and references past conversations
- Organized, speaks in plans and schedules
- Voice cracks when discussing her own needs

**Sample Dialogue**:
```renpy
# Early (Neutral)
mei "Welcome! It's so nice to have a new face around here."
mei "Let me know if there's anything—anything at all—I can help with!"

# Mid (Friendly) - remembering details
mei "I remembered you mentioned you liked these, so..."
mei "Oh, it's nothing! I just happened to think of you."

# Late (Devoted) - vulnerability
mei "Can I... can I ask you something strange?"
mei "What does it feel like to be taken care of?"

# Deep (Intimate) - childhood recognition
mei "That boy at the festival. He promised to repay kindness."
mei "And here you are. Taking care of me. After all these years."
mei "The universe has a funny sense of timing."
```

### Relationship with Other Characters
- **With Hana**: Best friends. Mei organizes, Hana participates. Mei worries Hana overworks herself.
- **With Yuki**: Mei is gentle with Yuki, brings her food, doesn't force interaction.
- **Jealousy Trigger**: Seeing player need someone else (asking Hana for help, not her)

---

## Inter-Character Dynamics (Tokimeki-Inspired)

### The Friendship Web
Unlike games where characters exist in isolation, these three have their own relationships:

```
       Hana
      /    \
   close    protective
   friends  of
    /         \
  Mei ------- Yuki
      gentle
      caretaker
```

### Jealousy/Bomb System
Inspired by Tokimeki Memorial's bomb system, neglecting characters has consequences:

| Neglect Period | Consequence |
|----------------|-------------|
| 3+ days no interaction | Affection decay begins (-2/day) |
| 5+ days | Character mentions feeling ignored |
| 7+ days | Other characters comment ("Hana seemed sad...") |
| 10+ days | Potential affection loss with ALL characters (they talk to each other) |

### Character Reactions to Rivalry
If player is clearly pursuing multiple routes:

- **Hana**: Becomes more competitive, challenges player to "choose"
- **Yuki**: Withdraws, stops showing artwork
- **Mei**: Hides hurt behind extra helpfulness, then breaks down

### Positive Interactions
Characters can also support the player's relationships:

- Mei might arrange for player to "accidentally" meet Hana
- Hana might encourage player to check on Yuki
- Yuki might give player art advice for impressing Mei

---

## Stat Influence on Dialogue

Characters react to player's stats, creating natural gatekeeping:

### Low Stat Reactions
```renpy
# Body too low for Hana's event
hana "You look a little tired... maybe another time?"

# Mind too low for Yuki's deep conversation
yuki "..."
yuki "I don't think you'd understand yet."

# Heart too low for Mei's vulnerability
mei "I almost told you something just now."
mei "But... never mind. It's nothing!"
```

### High Stat Reactions
```renpy
# High Body impresses Hana
hana "Whoa, you've really been working out!"
hana "Okay, NOW we can have a real race."

# High Mind unlocks Yuki
yuki "You read Murakami? I..."
yuki "I have thoughts. Would you... want to hear them?"

# High Heart touches Mei
mei "You always know exactly what to say."
mei "How do you do that?"
```

---

## Character Endings Summary

Each character has three ending types based on affection at Day 14:

| Ending | Affection | Description |
|--------|-----------|-------------|
| Acquaintance | 0-39 | Friendly goodbye, hints at potential |
| Friend | 40-69 | Meaningful farewell, promise to stay in touch |
| Deep/Romance | 70-100 | Confession under the sakura tree |

### Deep Ending Requirements
Beyond affection, deep endings require:

| Character | Additional Requirements |
|-----------|------------------------|
| Hana | Body 60+, witnessed her vulnerable moment |
| Yuki | Mind 65+, received her personal artwork |
| Mei | Heart 55+, successfully cared for HER |

---

## Voice and Tone Quick Reference

| Character | Speech Pattern | Emotional Tell | Comfort Zone |
|-----------|----------------|----------------|--------------|
| Hana | Short, energetic, action-focused | Gets MORE active when upset | Movement |
| Yuki | Minimal, observational, meaningful pauses | Withdraws and creates art | Silence |
| Mei | Warm, inclusive, deflecting | Over-helps when struggling | Caretaking |
