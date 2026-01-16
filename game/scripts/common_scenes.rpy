# SeasonsVN - Common Scenes
# Shared scene templates and flavor events

# =============================================================================
# SPINE EVENTS (MANDATORY STORY BEATS)
# =============================================================================

label spine_day3_settling:
    """Day 3 - Getting comfortable in town."""

    $ spine_events_completed.add("spine_day3_settling")

    scene black with fade

    narrator "Three days have passed."
    narrator "The town is starting to feel familiar."
    narrator "The coffee shop on the corner. The park where joggers pass."
    narrator "The community center where people gather."

    narrator "You're finding your rhythm here."

    # Reference the girls
    narrator "Hana's energy is hard to miss."
    narrator "Yuki's quiet presence in the cafe has become a fixture."
    narrator "Mei always seems to be organizing something."

    narrator "Maybe it's time to get to know them better."

    return

label spine_day7_midpoint:
    """Day 7 - Halfway through the cycle."""

    $ spine_events_completed.add("spine_day7_midpoint")

    scene black with fade

    narrator "A week has passed."
    narrator "Seven days down. Seven more to go."

    # Reflect based on relationships
    $ best_girl = get_strongest_relationship()
    $ best_affection = get_affection(best_girl)

    if best_affection >= 40:
        $ girl_name = best_girl.capitalize()
        narrator "Your time with [girl_name] has been memorable."
        narrator "There's something special growing there."
    elif best_affection >= 20:
        narrator "You've made some connections."
        narrator "Perhaps they could become something more."
    else:
        narrator "The days have been quiet."
        narrator "There's still time to reach out."

    narrator "The second half awaits."

    return

label spine_day10_turning:
    """Day 10 - The turn toward the ending."""

    $ spine_events_completed.add("spine_day10_turning")

    scene black with fade

    narrator "Day ten."
    narrator "The end is approaching faster than expected."

    narrator "Four more days."
    narrator "Four more chances to make this time meaningful."

    $ best_girl = get_strongest_relationship()
    $ best_affection = get_affection(best_girl)

    if best_affection >= 60:
        $ girl_name = best_girl.capitalize()
        narrator "When you think of [girl_name], something warm stirs in your chest."
        narrator "These feelings... they're real."
    elif best_affection >= 30:
        narrator "There are people here you'll miss when this is over."
    else:
        narrator "Time moves on, whether we're ready or not."

    return

label spine_day14_finale:
    """Day 14 - The final day."""

    $ spine_events_completed.add("spine_day14_finale")

    scene black with fade

    narrator "The final day."
    narrator "Fourteen days felt like both a moment and an eternity."

    $ best_girl = get_strongest_relationship()
    $ best_affection = get_affection(best_girl)
    $ girl_name = best_girl.capitalize()

    if best_affection >= 70:
        narrator "Looking back, one person stands out above all."
        narrator "[girl_name]."
        narrator "Whatever happens after today, you won't forget them."
    elif best_affection >= 40:
        narrator "You've made real connections here."
        narrator "They've left their mark on you."
    else:
        narrator "Two weeks pass quickly."
        narrator "Maybe next time will be different."

    narrator "But today isn't over yet."
    narrator "One more day to live."

    return

# =============================================================================
# FLAVOR EVENTS
# =============================================================================

label flavor_peaceful_morning:
    """A quiet, peaceful morning."""

    scene black with fade

    narrator "The morning light filters through softly."
    narrator "Birds sing in the distance."
    narrator "For a moment, everything feels perfectly still."

    narrator "Sometimes the best moments are the quietest ones."

    $ apply_event_rewards(get_event("flavor_peaceful_morning"))

    return

label flavor_cat:
    """Encountering a friendly cat."""

    scene black with fade

    narrator "A cat sits on a low wall, watching you with curious eyes."
    narrator "It blinks slowly, as if approving of your presence."

    menu:
        "Pet the cat":
            narrator "You reach out gently."
            narrator "The cat accepts your affection with a soft purr."
            narrator "A simple pleasure."

        "Just admire from afar":
            narrator "You smile and continue on your way."
            narrator "The cat watches you go with quiet dignity."

    $ apply_event_rewards(get_event("flavor_cat_encounter"))

    return

label flavor_sunset:
    """Watching a beautiful sunset."""

    scene black with fade

    narrator "The sky turns gold, then pink, then deep purple."
    narrator "You pause to watch the colors shift and blend."
    narrator "The day ends as it began - with quiet beauty."

    $ apply_event_rewards(get_event("flavor_sunset"))

    return

label flavor_rain:
    """Listening to gentle rain."""

    scene black with fade

    narrator "Rain begins to fall, a gentle patter against the windows."
    narrator "The world outside softens, wrapped in a grey embrace."
    narrator "There's something comforting about rain."
    narrator "It gives you permission to slow down."

    $ apply_event_rewards(get_event("flavor_rain"))

    return

# =============================================================================
# GENERIC SOCIAL SCENES
# =============================================================================

label generic_hangout(girl_id):
    """Generic hangout scene template."""

    $ girl_name = girl_id.capitalize()
    $ greeting = get_character_greeting(girl_id)

    scene black with fade

    narrator "You spend some time with [girl_name]."

    if girl_id == "hana":
        hana "[greeting]"
        narrator "Hana's energy is infectious."
        narrator "Even just hanging out feels like an adventure with her."

    elif girl_id == "yuki":
        yuki "[greeting]"
        narrator "Yuki doesn't say much, but her presence is calming."
        narrator "You share a comfortable silence together."

    elif girl_id == "mei":
        mei "[greeting]"
        narrator "Mei makes you feel like the most important person in the room."
        narrator "Her warmth is genuine and comforting."

    narrator "Time passes pleasantly."

    return

label generic_date(girl_id):
    """Generic date scene template."""

    $ girl_name = girl_id.capitalize()
    $ tone = get_intimacy_tone(girl_id)

    scene black with fade

    narrator "You planned something special with [girl_name] today."

    if girl_id == "hana":
        if tone == "warm" or tone == "passionate":
            narrator "Hana holds your hand as you walk together."
            hana "I really like spending time with you, you know?"
        else:
            narrator "Hana bounces excitedly beside you."
            hana "This is going to be so much fun!"

    elif girl_id == "yuki":
        if tone == "gentle" or tone == "tender":
            narrator "Yuki walks close to you, occasionally glancing your way."
            yuki "I... I'm glad we could do this."
        else:
            narrator "Yuki seems slightly nervous but happy."
            yuki "Thank you for inviting me."

    elif girl_id == "mei":
        if tone == "devoted" or tone == "intimate":
            narrator "Mei's smile is radiant as she links her arm with yours."
            mei "I've been looking forward to this all week."
        else:
            narrator "Mei has planned everything perfectly, as always."
            mei "I know just the place!"

    narrator "The date goes wonderfully."
    narrator "You feel closer than before."

    return

# =============================================================================
# SCENE UTILITIES
# =============================================================================

label show_stat_change_feedback(changes):
    """Display feedback for stat changes."""

    python:
        messages = []
        for stat, value in changes.items():
            if value > 0:
                messages.append(f"+{value} {stat.capitalize()}")
            elif value < 0:
                messages.append(f"{value} {stat.capitalize()}")

        if messages:
            feedback = ", ".join(messages)

    if messages:
        narrator "{i}[feedback]{/i}"

    return

label scene_transition_morning:
    scene black with fade
    narrator "{i}Morning...{/i}"
    return

label scene_transition_afternoon:
    scene black with fade
    narrator "{i}Afternoon...{/i}"
    return

label scene_transition_evening:
    scene black with fade
    narrator "{i}Evening...{/i}"
    return

label scene_transition_night:
    scene black with fade
    narrator "{i}Night...{/i}"
    return
