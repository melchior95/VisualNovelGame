# SeasonsVN - Cycle Flow
# End-of-cycle transitions, girl choice, and new cycle setup

# =============================================================================
# END OF CYCLE FLOW
# =============================================================================

label end_of_cycle:
    """
    Main end-of-cycle flow.
    Per spec: Ending Scene → Slice-of-Life Transition → Quiet Beat → Girl Choice → Hidden Reset
    """

    # Day 14 complete - begin ending sequence
    scene black with fade

    # 1. Ending Scene - based on relationships
    call ending_scene

    # 2. Slice-of-Life Transition
    call slice_of_life_transition

    # 3. Quiet Beat - reflection
    call quiet_beat

    # 4. Girl Choice - player picks focus for next cycle
    call girl_choice

    # 5. Hidden Reset - prepare new cycle
    call hidden_reset

    # Award any earned titles
    $ awarded_titles = check_and_award_titles()
    if awarded_titles:
        call show_title_awards(awarded_titles)

    # Check collection milestones
    $ milestone_rewards = get_collection_milestone_rewards()
    if milestone_rewards:
        call show_milestone_rewards(milestone_rewards)

    # Return to start for new cycle
    jump start

# =============================================================================
# 1. ENDING SCENE
# =============================================================================

label ending_scene:
    """
    Determine and play the appropriate ending scene.
    Based on relationship levels - always a "gentle" ending per spec.
    """

    # Determine best relationship
    $ best_girl = get_strongest_relationship()
    $ best_affection = get_affection(best_girl)
    $ best_intimacy = get_intimacy(best_girl)

    # Check for balanced relationships (no clear favorite)
    $ is_balanced = (
        abs(hana_affection - yuki_affection) < 15 and
        abs(yuki_affection - mei_affection) < 15 and
        abs(hana_affection - mei_affection) < 15
    )

    # Route to appropriate ending
    if best_affection >= 80:
        # Deep connection ending
        call ending_deep(best_girl)
    elif best_affection >= 60:
        # Close connection ending
        call ending_close(best_girl)
    elif best_affection >= 40:
        # Friend ending
        call ending_friend(best_girl)
    elif is_balanced and hana_affection >= 25:
        # Balanced friendships ending
        call ending_balanced
    else:
        # Quiet ending (little connection made)
        call ending_quiet

    return

label ending_deep(girl_id):
    """Deep connection ending - max relationship."""

    $ girl_name = girl_id.capitalize()
    $ tone = get_intimacy_tone(girl_id)

    scene black with fade

    narrator "Fourteen days."
    narrator "It's strange how time can stretch and compress."
    narrator "How a few weeks can feel like a lifetime."

    if girl_id == "hana":
        narrator "Hana finds you before you can find her."
        narrator "She's out of breath - she ran here."

        hana "I couldn't let you leave without..."
        hana "Without saying..."

        narrator "She takes your hands in hers."

        hana "These two weeks changed everything."
        hana "You make me want to slow down."
        hana "To appreciate the quiet moments."

        if tone == "passionate":
            hana "I love you. There, I said it."
            narrator "Her eyes are shining."
            $ unlock_memory("memory_hana_heart")
            $ unlock_cg("cg_hana_ending")

    elif girl_id == "yuki":
        narrator "Yuki is waiting at the cafe."
        narrator "She has her sketchbook, but it's closed."

        yuki "I've been trying to find the words."
        yuki "You know how hard that is for me."

        narrator "She slides something across the table."
        narrator "A small watercolor - the two of you, under the stars."

        yuki "I want you to have this."
        yuki "So you remember."

        if tone == "tender":
            yuki "So you remember... how much you mean to me."
            narrator "Her voice is barely a whisper."
            $ unlock_memory("memory_yuki_poetry")
            $ unlock_cg("cg_yuki_ending")

    elif girl_id == "mei":
        narrator "Mei has organized a small farewell."
        narrator "Just the two of you, on the hill overlooking town."

        mei "I wanted this moment to be perfect."
        mei "Because you deserve perfect."

        narrator "She takes your hand."

        mei "You've given me something no one else has."
        mei "The feeling of being truly seen."

        if tone == "intimate":
            mei "I don't want this to end."
            mei "But if it has to... thank you."
            $ unlock_memory("memory_mei_real")
            $ unlock_cg("cg_mei_ending")

    narrator "Some endings aren't really endings."
    narrator "They're beginnings we haven't recognized yet."

    return

label ending_close(girl_id):
    """Close connection ending - strong relationship."""

    $ girl_name = girl_id.capitalize()

    scene black with fade

    narrator "The final day arrives too quickly."
    narrator "But at least you're not spending it alone."

    if girl_id == "hana":
        narrator "Hana suggests one last run together."

        hana "For old times' sake!"

        narrator "You jog through familiar paths."
        narrator "Neither of you mentions that this is goodbye."

        hana "You know, you're pretty cool."
        hana "Don't be a stranger, okay?"

    elif girl_id == "yuki":
        narrator "Yuki meets you at your usual spot."
        narrator "The cafe is quiet, as always."

        yuki "I'll remember these afternoons."
        yuki "The silence we shared."

        narrator "She hands you a small sketch."

        yuki "I hope you'll remember too."

    elif girl_id == "mei":
        narrator "Mei insists on cooking you a farewell meal."

        mei "It's the least I can do."
        mei "After everything."

        narrator "The food is delicious, as always."
        narrator "But the company is what makes it special."

        mei "Come back and visit sometime, okay?"

    narrator "Good connections don't fade easily."
    narrator "They wait, patient, for the next chapter."

    return

label ending_friend(girl_id):
    """Friend ending - moderate relationship."""

    $ girl_name = girl_id.capitalize()

    scene black with fade

    narrator "As the cycle ends, you think of the people you've met."
    narrator "One face stands out more than the others."

    if girl_id == "hana":
        narrator "Hana waves enthusiastically as you pass the park."
        hana "See you around!"
        narrator "Her energy, as always, is contagious."

    elif girl_id == "yuki":
        narrator "Yuki offers a small nod from her corner of the cafe."
        yuki "Goodbye."
        narrator "For Yuki, that's practically a speech."

    elif girl_id == "mei":
        narrator "Mei gives you a warm hug at the community center."
        mei "Take care of yourself!"
        narrator "Her kindness leaves a lasting impression."

    narrator "Not every connection becomes a story."
    narrator "But every connection matters."

    return

label ending_balanced:
    """Balanced ending - spread affection across all girls."""

    scene black with fade

    narrator "You've spent these two weeks getting to know everyone."
    narrator "No one person stands out above the rest."
    narrator "And maybe that's okay."

    narrator "Hana waves from the park."
    narrator "Yuki nods from her cafe corner."
    narrator "Mei smiles from the community center door."

    narrator "Three people. Three different worlds."
    narrator "All of them touched yours."

    narrator "There's something beautiful in that."

    return

label ending_quiet:
    """Quiet ending - little connection made."""

    scene black with fade

    narrator "Fourteen days pass like clouds across the sky."
    narrator "Present, then gone."

    narrator "You kept to yourself, mostly."
    narrator "Maybe that's what you needed."

    narrator "There were faces you recognized."
    narrator "Names you learned."
    narrator "But nothing that held."

    narrator "And that's okay too."
    narrator "Not every cycle needs to change everything."
    narrator "Sometimes, rest is its own reward."

    return

# =============================================================================
# 2. SLICE-OF-LIFE TRANSITION
# =============================================================================

label slice_of_life_transition:
    """A gentle montage of ordinary moments."""

    scene black with fade

    narrator "{i}The town settles into evening...{/i}"

    pause 0.5

    narrator "Somewhere, a shop owner closes up for the night."
    narrator "Children are called home for dinner."
    narrator "The streetlights flicker on, one by one."

    pause 0.5

    narrator "These ordinary moments."
    narrator "They're what make a place feel like home."

    return

# =============================================================================
# 3. QUIET BEAT
# =============================================================================

label quiet_beat:
    """A moment of reflection before the new cycle."""

    scene black with fade

    narrator "You take a moment to breathe."
    narrator "To remember."

    # Reflect based on cycle stats
    if persistent.total_cycles_completed == 0:
        narrator "Your first cycle here is ending."
        narrator "What have you learned?"
    else:
        $ cycle_num = persistent.total_cycles_completed + 1
        narrator "This was your cycle number [cycle_num]."
        narrator "Each one teaches something new."

    pause 1.0

    narrator "..."

    narrator "A new cycle waits."
    narrator "A fresh start."
    narrator "The same town, but different possibilities."

    return

# =============================================================================
# 4. GIRL CHOICE
# =============================================================================

label girl_choice:
    """Player chooses which girl to focus on in the next cycle."""

    scene black with fade

    narrator "As one chapter closes, another opens."
    narrator "Who will be in your thoughts as the new cycle begins?"

    call screen girl_choice_screen

    $ chosen = _return

    if chosen:
        $ set_focus_girl(chosen)
        $ girl_name = chosen.capitalize()

        narrator "You'll carry [girl_name] with you into the next cycle."
        narrator "A focus that might lead somewhere special."

        # Unlock first-cycle-focus memory if this is their first time as focus
        if chosen not in persistent.cycle_girl_history:
            $ unlock_memory(f"memory_{chosen}_first_focus")
    else:
        narrator "You choose to keep an open mind."
        narrator "Let the cycle take you where it will."

    return

screen girl_choice_screen():
    """Screen for choosing focus girl."""

    modal True
    add "#0f0f1a"

    # Header
    frame:
        xalign 0.5
        ypos 50
        xpadding 30
        ypadding 20
        background None

        vbox:
            spacing 10
            text "Who will you focus on?" size 28 color "#ffffff" xalign 0.5
            text "This girl will receive bonus affection next cycle" size 14 color "#888899" xalign 0.5

    # Girl options
    frame:
        xalign 0.5
        ypos 180
        xfill True
        xpadding 20
        background None

        vbox:
            spacing 20

            for girl_id in ["hana", "yuki", "mei"]:
                $ girl_data = get_character_data(girl_id)
                $ girl_name = girl_data.get("name", girl_id.capitalize())
                $ color = get_relationship_color(girl_id)
                $ archetype = girl_data.get("archetype", "")

                button:
                    xfill True
                    ysize 120
                    background "#252540"
                    hover_background "#353560"
                    action Return(girl_id)

                    hbox:
                        yalign 0.5
                        spacing 20
                        xoffset 20

                        frame:
                            xsize 80
                            ysize 80
                            background color
                            text girl_name[0] size 40 color "#ffffff" xalign 0.5 yalign 0.5

                        vbox:
                            spacing 8
                            text girl_name size 24 color color
                            text archetype size 14 color "#888899"

    # No focus option
    frame:
        xalign 0.5
        ypos 620
        xpadding 20
        background None

        textbutton "Keep an open mind":
            xalign 0.5
            xsize 280
            ysize 50
            background "#333355"
            hover_background "#444466"
            text_size 16
            text_color "#aaaacc"
            action Return(None)

# =============================================================================
# 5. HIDDEN RESET
# =============================================================================

label hidden_reset:
    """Reset cycle variables while preserving persistent data."""

    scene black with fade

    narrator "The night deepens."
    narrator "And with it, the world resets."

    # Complete the cycle
    $ complete_cycle()

    # Award gacha currency for completing a cycle
    $ add_gacha_currency(50)

    # Unlock cycle completion memory (first time only)
    if persistent.total_cycles_completed == 1:
        $ unlock_memory("memory_cycle_complete")

    # Start new cycle
    $ start_new_cycle()

    narrator "A new dawn approaches."

    return

# =============================================================================
# REWARD DISPLAYS
# =============================================================================

label show_title_awards(titles):
    """Display newly earned titles."""

    scene black with fade

    narrator "Achievements unlocked!"

    $ _title_index = 0
    while _title_index < len(titles):
        $ _title = titles[_title_index]
        $ _title_name = _title["name"]
        $ _title_desc = _title["description"]

        narrator "{color=#ffcc44}[_title_name]{/color}"
        narrator "[_title_desc]"

        $ _title_index += 1

    return

label show_milestone_rewards(milestones):
    """Display milestone rewards."""

    scene black with fade

    $ _milestone_index = 0
    while _milestone_index < len(milestones):
        $ _milestone = milestones[_milestone_index]
        $ _threshold = _milestone["threshold"]
        $ _reward = _milestone["reward"]
        $ _currency = _reward.get("gacha_currency", 0)

        narrator "Collection Milestone: [_threshold]% Complete!"

        if _currency > 0:
            narrator "Reward: +[_currency] Gacha Currency!"

        $ _milestone_index += 1

    return
