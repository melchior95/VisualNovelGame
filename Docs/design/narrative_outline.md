# SeasonsVN Placeholder Narrative Outline

## Overview

This document outlines the complete 14-day cycle narrative structure, including spine events (mandatory story beats), character events, and the ending system. Inspired by Tokimeki Memorial's approach to pacing and character revelation.

---

## Setting: Himawari Town

A small coastal town known for three things:
1. **The Legendary Sakura Tree** - Said to grant eternal happiness to couples who confess beneath it
2. **The Summer Festival** - An annual celebration that draws visitors from across the region
3. **The Seasonal Flowers** - Different blooms mark each season, giving the town its name

### Key Locations

| Location | Associated Character | Available Actions |
|----------|---------------------|-------------------|
| Town Park | Hana | Exercise, Social |
| Quiet Cafe | Yuki | Rest, Social |
| Community Center | Mei | Social, Work |
| Library | Yuki | Study |
| Sports Field | Hana | Exercise |
| Mountain Trail | Hana | Exploration |
| Town Square | All | Exploration, Events |
| Family Restaurant | Mei | Rest, Work |
| Art Gallery | Yuki | Study (Art) |
| Beach | All | Exploration |

---

## Backstory: Eight Years Ago

### The Summer Festival Memory

The player visited Himawari Town as a child during summer vacation, staying with a relative. During the festival, they had three meaningful encounters:

**Morning - The Race (Hana)**
```
Young Hana: "Hey! You look fast. Race me to the shrine!"
[Player races but loses]
Young Hana: "Hah! I win! ...Hey, why aren't you mad?"
Young Player: "Because it was fun. You're really fast!"
Young Hana: [surprised, then beaming] "...Next time, I'll beat you even FASTER!"
```

**Afternoon - The Silence (Yuki)**
```
[Player finds young Yuki crying behind food stalls, torn drawing in her hands]
[Player sits down beside her without saying anything]
[Long silence - 30 seconds of just ambient festival sounds]
Young Yuki: [sniff] "...You're not going to ask what's wrong?"
Young Player: "Do you want me to?"
Young Yuki: "...No."
[More silence]
Young Player: [getting up to leave] "Your drawing was good. I saw it."
Young Yuki: [clutches the torn paper closer]
```

**Evening - The Kindness (Mei)**
```
[Player realizes they've lost their wallet, no money for food]
Young Mei: "Hey! You look sad. What's wrong?"
Young Player: "I lost my money..."
Young Mei: [without hesitation, offers her festival food] "Here! We can share!"
Young Player: "But... that's yours. I can't—"
Young Mei: "Silly! Food tastes better when you share it."
[They eat together]
Young Player: "I'll pay you back someday. I promise."
Young Mei: [laughing] "Don't be silly. Just be kind to someone else. That's payment enough!"
```

### The Departure

The next morning, the player had to leave suddenly. They never got to say goodbye to any of the girls. For eight years, they carried these memories—faded but present.

---

## Cycle Structure: 14 Days

### Act 1: Arrival (Days 1-4)
**Theme**: Rediscovery and first impressions

### Act 2: Connection (Days 5-9)
**Theme**: Building relationships and revealing depth

### Act 3: Revelation (Days 10-13)
**Theme**: Childhood memories resurface, deeper truths emerge

### Act 4: Resolution (Day 14)
**Theme**: Endings and new beginnings

---

## Spine Events (Mandatory)

### Day 1: Arrival
**Label**: `spine_day1_intro`

```
[Train arriving at Himawari Station]

narrator "The train pulls into Himawari Station."
narrator "It's been eight years since I last visited this town."
narrator "Back then, it was just a summer vacation."
narrator "This time... I don't know how long I'll stay."

[Player steps onto platform, stretches]

narrator "The air is different here. Cleaner. Slower."
narrator "I have two weeks to figure out my next move."
narrator "Two weeks in a town I barely remember."

[Town square - establishing shot of the sakura tree]

narrator "There's a tree in the square. Massive. Ancient."
narrator "Something about it feels... familiar."

random_local "Ah, admiring the Sakura Tree?"
random_local "They say if you confess your love beneath it on the last day of the season..."
random_local "You'll be together forever. Romantic, isn't it?"

[Player dismisses it as superstition, moves on]

narrator "Legends and fairy tales."
narrator "I'm here to figure out my life, not fall in love."

[End scene - return control to player]
```

### Day 3: The Community Center
**Label**: `spine_day3_community`
**Trigger**: Automatic if player hasn't met Mei yet

```
[Community Center - Mei organizing an event]

mei "Oh! A new face!"
mei "Welcome to Himawari! I'm Mei. I help run things around here."
mei "Are you visiting? Staying a while?"

[Player explains situation]

mei "Two weeks! That's perfect."
mei "We have our Spring Festival coming up on Day 14."
mei "Everyone in town participates. You should join us!"

[Player can agree or be noncommittal]

mei "Either way, feel free to stop by anytime."
mei "I know everyone in town. If you need anything—anything at all..."
mei "I'm your girl!"

[Mei's smile is warm but her eyes look tired]

narrator "She seems... genuinely kind."
narrator "Almost aggressively kind."
```

### Day 7: Midpoint
**Label**: `spine_day7_midpoint`

```
[Evening - Player at their lodging, reflective]

narrator "One week."
narrator "I've been here one week already."

[Montage of memories from the week - varies based on what player did]

narrator "This town is smaller than I remembered."
narrator "But the people..."

[Shows brief flashes of each girl the player has met]

narrator "There's something about this place."
narrator "Something I can't quite put into words."

[Optional: If player has high affection with anyone]
narrator "And someone I can't stop thinking about."

[Player looks out window at the night sky]

narrator "One more week."
narrator "I wonder what it will bring."
```

### Day 10: The Memory Stirs
**Label**: `spine_day10_memory`

```
[Player walking through town, passes the festival grounds]

narrator "The festival grounds."
narrator "They're setting up for the Spring Festival."

[Flash of childhood memory - indistinct, dreamlike]

narrator "Wait..."
narrator "I've been here before. Not just last time I visited."
narrator "Something happened here. Years ago."

[Player tries to remember, can't quite grasp it]

narrator "A race. A drawing. Shared food."
narrator "Three memories. Three... people?"

[Headache, memory fades]

narrator "It's gone."
narrator "But something tells me I'll remember soon."
```

### Day 14: The Final Day
**Label**: `spine_day14_finale`

```
[Morning - Festival day]

narrator "The last day."
narrator "The Spring Festival."
narrator "And... my last day in Himawari."

[Town is decorated, bustling with activity]

narrator "Everyone's talking about the Sakura Tree."
narrator "The legend. The confessions."
narrator "It all felt so silly two weeks ago."

[Player looks at the tree, now in full bloom]

narrator "Now..."
narrator "Now I'm not so sure."

[Branch based on relationship status - leads to different endings]
```

---

## Character Events

### Hana Events

**Event H1: First Meeting (Day 1-3)**
- Location: Park, morning
- Trigger: Player chooses Exercise action
- Hana is doing morning laps, challenges player to race

**Event H2: Training Partner (Day 4-6)**
- Requirements: Met Hana, Body 20+
- Hana invites player to be regular training partner
- First hint of competitive but friendly dynamic

**Event H3: Why She Runs (Day 7-9)**
- Requirements: Affection 30+, Body 35+
- After a run, Hana opens up about her mother
- First vulnerable moment

**Event H4: The Race Memory (Day 10-12)**
- Requirements: Affection 50+, witnessed H3
- Hana recalls the childhood race
- "There was this kid... wait. Was that YOU?"

**Event H5: Sakura Confession (Day 14)**
- Requirements: Affection 70+, Body 60+, all previous events
- Deep ending: Hana confesses under the tree
- "I've been running my whole life. But I don't want to run from this."

### Yuki Events

**Event Y1: First Meeting (Day 1-4)**
- Location: Cafe or Library
- Trigger: Player chooses Rest or Study action
- Yuki is sketching alone, barely acknowledges player

**Event Y2: The Sketchbook (Day 5-7)**
- Requirements: Met Yuki, Mind 25+
- Yuki "accidentally" leaves sketchbook where player can see
- Landscapes and abstract emotions, no faces

**Event Y3: Shared Silence (Day 6-9)**
- Requirements: Affection 25+
- Player sits with Yuki without talking
- She appreciates that they don't force conversation

**Event Y4: The Drawing of You (Day 9-11)**
- Requirements: Affection 45+, Mind 45+, witnessed Y3
- Yuki shows player a drawing—it's them
- "This is how I see you."

**Event Y5: The Ruined Drawing (Day 11-13)**
- Requirements: Affection 55+, witnessed Y4
- Yuki shares about the festival, the cruel kids, the torn drawing
- "Someone sat with me. They didn't try to fix it. Was that...?"

**Event Y6: Sakura Confession (Day 14)**
- Requirements: Affection 70+, Mind 65+, all previous events
- Deep ending: Yuki brings player to the tree
- Gives them the original torn drawing she kept for 8 years
- "I kept it. Because you said it was good."

### Mei Events

**Event M1: First Meeting (Day 1-3)**
- Location: Community Center or Town Square
- Trigger: Player explores or takes Social action
- Mei welcomes them warmly, offers help

**Event M2: The Helper (Day 4-6)**
- Requirements: Met Mei, Heart 20+
- Mei asks player to help with festival prep
- Player notices she never stops working

**Event M3: Everyone's Friend (Day 6-8)**
- Requirements: Affection 25+
- Player sees Mei helping everyone, running herself ragged
- First hint that she needs care too

**Event M4: The Breakdown (Day 9-11)**
- Requirements: Affection 40+, Heart 40+, witnessed M3
- Player finds Mei crying alone
- "I'm fine. I'm always fine. I have to be fine."

**Event M5: Role Reversal (Day 11-13)**
- Requirements: Affection 55+, witnessed M4
- Player insists on taking care of Mei for once
- She resists, then crumbles: "Why does this feel so familiar?"

**Event M6: Sakura Confession (Day 14)**
- Requirements: Affection 70+, Heart 55+, all previous events
- Deep ending: Under the tree, Mei finally receives instead of gives
- "You came back. You kept your promise. After all this time."

---

## Flavor Events (Random)

Small moments that add texture without advancing plot:

| Event | Location | Description |
|-------|----------|-------------|
| Cat Encounter | Town Square | A friendly stray, Stress -5 |
| Beautiful Sunset | Beach | Contemplative moment, Energy +5 |
| Rain Shelter | Cafe | Waiting out rain, chance to meet Yuki |
| Local Festival Prep | Community Center | Townsfolk working together |
| Morning Mist | Mountain Trail | Peaceful hike, Stress -10 |
| Street Performer | Town Square | Music fills the air |
| Old Photo | Library | Picture of town from years ago |
| Shared Umbrella | Random | Another character offers umbrella |

---

## Ending Structure

### Per-Character Endings

Each character has three possible endings:

**Acquaintance Ending (Affection 0-39)**
```
[Character waves goodbye at station]
character "It was nice meeting you."
character "If you ever come back to Himawari..."
character "Look me up, okay?"
narrator "A friendly goodbye. Nothing more."
narrator "But somehow... I feel like I'm forgetting something."
```

**Friend Ending (Affection 40-69)**
```
[More emotional farewell]
character "I'm really glad we met."
character "These two weeks... they meant a lot to me."
narrator "We exchange contact information."
narrator "Promises to stay in touch."
narrator "I wonder if we will."
[Post-credits hint that they do stay in touch]
```

**Deep/Romance Ending (Affection 70+, requirements met)**
```
[Sakura tree, full bloom]
[Character-specific confession scene]
narrator "Under the legendary tree, on the last day of the season..."
narrator "The legend says we'll be together forever."
narrator "I don't know about forever."
narrator "But I know about now."
narrator "And now... now is pretty perfect."
```

### No Focus Ending

If player spread attention evenly without pursuing anyone deeply:

```
[Player at station, alone]
narrator "Two weeks."
narrator "I met people. Made connections."
narrator "But I never let anyone get too close."

[Montage of all three characters, each doing their own thing]

narrator "Hana's probably running right now."
narrator "Yuki's probably drawing."
narrator "Mei's probably helping someone."
narrator "And me?"

[Train arrives]

narrator "I'm leaving."
narrator "Maybe that's for the best."
narrator "Maybe next time, I'll have the courage to stay."

[Hint: This ending unlocks a "second chance" bonus in the next cycle]
```

### True Ending (Post Multiple Cycles)

After completing deep endings with all three characters across multiple cycles:

```
[Special scene unlocked]
narrator "I've lived this season many times now."
narrator "Each time, I've found something precious."
narrator "Each time, I've left something behind."

[All three characters together under the tree]

hana "You know, we were talking..."
yuki "...About you."
mei "About how you seem to... know us."

narrator "They've noticed the loop."
narrator "Or at least... they sense something."

[Leads to unique "true ending" content]
```

---

## Dialogue Samples by Scene Type

### Morning Greeting (Varies by Affection)

**Low Affection:**
```
hana "Oh, hey. You're up early."
yuki "...Morning."
mei "Good morning! How can I help?"
```

**Mid Affection:**
```
hana "There you are! I was hoping I'd see you."
yuki "You came." [small smile]
mei "I saved you a seat! Come, sit with me."
```

**High Affection:**
```
hana "Finally! Come on, we're burning daylight!" [grabs hand]
yuki [immediately moves closer, says nothing, but the proximity speaks]
mei "I made this for you. I was thinking about you this morning."
```

### Rejection Dialogue (When Requirements Not Met)

```
# Hana - Body too low
hana "Hey, I'd love to show you this trail, but..."
hana "It's pretty intense. Maybe when you've built up more stamina?"
hana "We could do something easier today instead!"

# Yuki - Mind too low
yuki "There's this book I wanted to discuss..."
yuki "...No. Never mind. You wouldn't—"
yuki "It's nothing. Forget I mentioned it."

# Mei - Heart too low
mei "I almost told you something important just now."
mei "But... I don't think you're ready to hear it."
mei "When you are, I'll be here. I'm always here."
```

---

## Scene Direction Notes

### Visual Storytelling

- **Hana scenes**: Dynamic, movement, outdoor lighting, warm colors
- **Yuki scenes**: Static, intimate spaces, cool colors, emphasis on hands/art
- **Mei scenes**: Warm interiors, community spaces, soft lighting, other people in background

### Audio Cues

- **Hana**: Upbeat BGM, nature sounds, footsteps
- **Yuki**: Quiet BGM, ambient cafe sounds, pencil on paper
- **Mei**: Warm BGM, bustling background noise, laughter

### Emotional Beats

Each character arc follows: **Meeting → Curiosity → Connection → Vulnerability → Recognition → Choice**

The recognition moment (remembering childhood) should feel earned, not forced. Plant subtle clues before the revelation.

---

## Implementation Notes

### Event Flags to Track

```python
# Childhood memories
childhood_race_remembered = False      # Hana
childhood_silence_remembered = False   # Yuki
childhood_kindness_remembered = False  # Mei

# Key story moments
hana_vulnerable_moment_seen = False
yuki_drawing_received = False
mei_cared_for = False

# Recognition flags
hana_recognized_player = False
yuki_recognized_player = False
mei_recognized_player = False
```

### Ending Priority

If multiple endings are possible, priority order:
1. Deep ending with Focus Girl
2. Deep ending with highest affection
3. Friend ending with Focus Girl
4. Friend ending with highest affection
5. Acquaintance ending with most time spent
6. Neutral (no focus) ending
