# SeasonsVN - Endings
# Character-specific ending scenes and special endings
# Per spec: No bad endings - all endings are "gentle"

# =============================================================================
# HANA ENDINGS
# =============================================================================

label hana_ending_perfect:
    """Hana's perfect ending - max affection and intimacy."""

    scene black with fade

    narrator "The sun is setting as Hana takes your hand."
    narrator "She leads you to the hill - her special place."

    # show hana passionate at center

    hana "I've been thinking about what to say all day."
    hana "And you know me - I usually just say whatever pops into my head."

    narrator "She laughs, but there's something different in her eyes."

    hana "But this is important."
    hana "You're important."

    hana "When I'm with you, I don't feel like I have to keep running."
    hana "I can just... be."

    narrator "The sunset paints the sky in shades of gold and pink."

    hana "I love you."

    narrator "She says it simply, directly - the way she does everything."

    hana "I know this cycle is ending."
    hana "But what we have? That doesn't end."

    menu:
        "I love you too.":
            narrator "Her smile could light up the whole town."
            hana "I knew it. I felt it."
            hana "We're going to be amazing together."

        "I don't want this to end.":
            hana "It won't. Not really."
            hana "Some things are forever. This is one of them."

    narrator "She kisses you as the last rays of sunlight disappear."
    narrator "Tomorrow is a new cycle."
    narrator "But some things carry over."

    $ unlock_cg("cg_hana_ending")
    $ unlock_memory("memory_hana_heart")
    $ unlock_title("title_hana_friend")

    return

label hana_ending_good:
    """Hana's good ending - high affection."""

    scene black with fade

    narrator "Hana catches up to you on the last day."

    hana "Wait up!"

    narrator "She's jogging, as always."

    hana "I wanted to say... these two weeks were great."
    hana "You're different from most people."
    hana "In a good way!"

    narrator "She punches your arm playfully."

    hana "Promise me something."
    hana "Next cycle? Let's hang out even more."

    narrator "Her energy is infectious, even now."

    hana "I have a feeling we're going to be great friends."
    hana "Or maybe... more than friends?"

    narrator "She winks and jogs off before you can respond."
    narrator "Typical Hana."

    return

# =============================================================================
# YUKI ENDINGS
# =============================================================================

label yuki_ending_perfect:
    """Yuki's perfect ending - max affection and intimacy."""

    scene black with fade

    narrator "Yuki is waiting at the cafe, but something is different."
    narrator "She's not sketching. She's just... waiting."

    # show yuki tender at center

    yuki "I wrote something for you."

    narrator "She holds a folded paper in trembling hands."

    yuki "I've never... shown anyone my poetry."
    yuki "But you're not just anyone."

    narrator "She unfolds the paper and reads:"

    yuki "In the quiet spaces between words,"
    yuki "You found me hiding."
    yuki "Not to drag me into the light,"
    yuki "But to sit with me in the shadows."

    yuki "And somehow, the shadows became less dark."

    narrator "Her voice catches."

    yuki "That's... that's what you did for me."

    menu:
        "That was beautiful.":
            narrator "A tear slides down her cheek."
            yuki "You're beautiful. Inside, where it matters."

        "I want to stay in those shadows with you.":
            yuki "..."
            yuki "I'd like that. More than anything."

    narrator "She reaches for your hand."
    narrator "Her fingers are cold, but her grip is firm."

    yuki "I'm not good at saying things."
    yuki "But I love you. I think I have for a while."

    narrator "The cafe is quiet around you."
    narrator "But the silence has never felt so full."

    $ unlock_cg("cg_yuki_ending")
    $ unlock_memory("memory_yuki_poetry")
    $ unlock_title("title_yuki_friend")

    return

label yuki_ending_good:
    """Yuki's good ending - high affection."""

    scene black with fade

    narrator "You find Yuki at her usual spot."
    narrator "She has something in her hands."

    yuki "I made this. For you."

    narrator "It's a small watercolor painting."
    narrator "Two figures sitting together under the stars."

    yuki "So you don't forget."

    narrator "She pushes it across the table."

    yuki "I'm not good at goodbyes."
    yuki "So... this isn't one."

    narrator "She returns to her sketchbook."
    narrator "But there's a small smile on her face."

    yuki "Next time, maybe we can watch the stars again."

    return

# =============================================================================
# MEI ENDINGS
# =============================================================================

label mei_ending_perfect:
    """Mei's perfect ending - max affection and intimacy."""

    scene black with fade

    narrator "Mei has arranged everything perfectly."
    narrator "A small table on the hill overlooking town."
    narrator "Candles. Food she made herself."

    # show mei intimate at center

    mei "I wanted our last night to be special."

    narrator "She's smiling, but there are tears in her eyes."

    mei "You know what's funny?"
    mei "I spend my whole life taking care of people."
    mei "Making sure everyone else is happy."

    mei "But with you... you take care of me."
    mei "And I didn't know how much I needed that."

    narrator "She takes your hands across the table."

    mei "I love you."
    mei "Not because of what you do for me."
    mei "But because of who you are."

    menu:
        "I love you too, Mei.":
            narrator "The tears spill over, but she's laughing too."
            mei "I was so scared you wouldn't say it back."
            mei "But I knew. Deep down, I knew."

        "You deserve to be taken care of.":
            mei "And you're the one I want to do it."
            mei "Forever, if you'll have me."

    narrator "The candles flicker in the evening breeze."
    narrator "Above you, the first stars appear."

    mei "New cycles will come."
    mei "But this feeling? It stays."

    narrator "She leans across the table and kisses you."
    narrator "The town glitters below like earthbound stars."

    $ unlock_cg("cg_mei_ending")
    $ unlock_memory("memory_mei_real")
    $ unlock_title("title_mei_friend")

    return

label mei_ending_good:
    """Mei's good ending - high affection."""

    scene black with fade

    narrator "Mei insists on a proper farewell dinner."

    mei "It's the least I can do!"
    mei "After all the time we've spent together."

    narrator "The meal is delicious, as always."
    narrator "But Mei seems distracted."

    mei "Can I tell you something?"

    narrator "She sets down her chopsticks."

    mei "You're special."
    mei "Not in the 'everyone is special' way."
    mei "Actually special."

    mei "I hope next cycle, we can be even closer."

    narrator "Her smile is warm and genuine."
    narrator "A promise of things to come."

    return

# =============================================================================
# SPECIAL ENDINGS
# =============================================================================

label ending_true:
    """True ending - unlocked after completing all girl routes."""

    scene black with fade

    narrator "You've walked many paths in this town."
    narrator "Known many hearts."
    narrator "And in doing so, you've come to understand something."

    narrator "Connection isn't about choosing one person over another."
    narrator "It's about being open. Being present."
    narrator "Being truly there."

    narrator "Hana taught you to embrace life's energy."
    narrator "Yuki showed you the beauty in stillness."
    narrator "Mei reminded you that caring is never weakness."

    narrator "Each of them left a mark on you."
    narrator "And you on them."

    narrator "The town feels different now."
    narrator "Not because it changed."
    narrator "Because you did."

    narrator "And that's the real journey."
    narrator "Not the fourteen days."
    narrator "But who you become along the way."

    $ unlock_memory("memory_true_ending")
    $ unlock_title("title_true")

    return

label ending_peaceful:
    """Peaceful ending - for those who took it easy."""

    scene black with fade

    narrator "Fourteen days of peace."
    narrator "No drama. No pressure. No rush."

    narrator "You walked. You rested. You breathed."

    narrator "Sometimes the greatest journey is learning to be still."

    narrator "The town accepted you as you were."
    narrator "And you accepted yourself."

    narrator "There's a quiet strength in that."

    return

# =============================================================================
# ENDING CREDITS
# =============================================================================

label ending_credits:
    """Rolling credits after any ending."""

    scene black with fade

    centered "{size=+30}SeasonsVN{/size}"

    pause 2.0

    centered "A slice of life visual novel"
    centered "About connection, growth, and gentle moments"

    pause 2.0

    centered "{size=+10}Thank you for playing{/size}"

    pause 2.0

    # Stats summary
    $ cycles = persistent.total_cycles_completed
    $ memories = get_memory_count()
    $ cgs = get_cg_count()
    $ titles = get_title_count()

    centered "Your Journey"

    pause 1.0

    centered "Cycles Completed: [cycles]"
    centered "Memories Collected: [memories]"
    centered "CGs Unlocked: [cgs]"
    centered "Titles Earned: [titles]"

    pause 3.0

    return

# =============================================================================
# POST-ENDING OPTIONS
# =============================================================================

label post_ending_menu:
    """Menu shown after ending credits."""

    scene black with fade

    menu:
        "Start New Cycle":
            jump start

        "View Gallery":
            call screen gallery_screen
            jump post_ending_menu

        "Return to Title":
            return
