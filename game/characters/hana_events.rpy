# SeasonsVN - Hana Events
# Character-specific events for Hana (The Sunshine Girl)

# =============================================================================
# FIRST MEETING
# =============================================================================

label hana_event_first_meeting:
    """First proper meeting with Hana."""

    scene black with fade

    narrator "The morning sun is bright as you walk through the park."
    narrator "A familiar figure jogs past, ponytail bouncing."
    narrator "She spots you and slows to a stop, barely out of breath."

    # show hana happy at center

    hana "Hey! I remember you from before!"
    hana "I'm Hana. Hana Tanaka."

    menu:
        "Nice to meet you properly.":
            hana "Right? Quick hellos don't really count."
            hana "We should hang out sometime!"
            $ modify_affection("hana", 3)

        "Do you always run in the morning?":
            hana "Every day! Well, almost every day."
            hana "Running clears my head, you know?"
            hana "You should try it sometime!"
            $ modify_affection("hana", 2)

    hana "Hey, I gotta finish my run, but..."
    hana "Let's definitely hang out, okay?"

    narrator "With a wave and a bright smile, she's off again."
    narrator "Her energy is contagious."

    $ apply_event_rewards(get_event("hana_first_meeting"))

    return

# =============================================================================
# JOGGING PARTNER EVENT
# =============================================================================

label hana_event_jogging:
    """Hana invites you to jog together."""

    scene black with fade

    narrator "You're stretching near the park entrance when Hana appears."

    # show hana excited at center

    hana "Perfect timing! I was hoping I'd run into you!"
    hana "Literally!"

    narrator "She laughs at her own joke."

    hana "Want to jog together? It's way more fun with company!"

    menu:
        "Sure, let's do it!":
            hana "Yes! Try to keep up!"

            narrator "You jog together through the park."
            narrator "Hana sets a steady pace, occasionally glancing back."
            narrator "It's harder than it looks, but you manage."

            hana "Not bad! You've got potential!"
            $ modify_stat("body", 3)
            $ modify_affection("hana", 5)

        "I'll try, but I might slow you down.":
            hana "That's okay! We'll go at your pace."

            narrator "True to her word, Hana matches your speed."
            narrator "She chats easily the whole time."

            hana "See? That wasn't so bad!"
            $ modify_stat("body", 2)
            $ modify_affection("hana", 6)

    hana "Same time tomorrow?"

    narrator "Her enthusiasm is hard to refuse."

    $ apply_event_rewards(get_event("hana_jogging_partner"))

    return

# =============================================================================
# ENCOURAGEMENT EVENT
# =============================================================================

label hana_event_encouragement:
    """Hana notices you're working hard and offers support."""

    scene black with fade

    $ tone = get_intimacy_tone("hana")

    narrator "You're sitting on a bench, feeling exhausted."
    narrator "The past few days have been demanding."

    # show hana concerned at center

    hana "Hey... you okay?"

    narrator "Hana sits down beside you, her usual energy subdued."

    if tone in ["warm", "passionate"]:
        hana "I've been watching you, you know."
        hana "You push yourself so hard."
        narrator "She places a hand on your shoulder."
    else:
        hana "You look tired."
        hana "Like, really tired."

    menu:
        "I'm fine, just a lot going on.":
            hana "Fine? You look like you haven't slept in days."

            if tone in ["warm", "passionate"]:
                hana "You can talk to me, you know. About anything."
            else:
                hana "Hey, even I take rest days. It's important!"

        "Maybe I've been overdoing it.":
            hana "Maybe? Definitely!"
            hana "Rest is part of training too, you know."
            $ modify_affection("hana", 2)

    hana "Look..."
    hana "You don't have to do everything alone."

    if tone == "passionate":
        narrator "She takes your hand gently."
        hana "I'm here for you. Always."
        $ modify_affection("hana", 5)
    elif tone == "warm":
        narrator "She bumps her shoulder against yours."
        hana "Lean on me when you need to, okay?"
        $ modify_affection("hana", 3)
    else:
        narrator "She gives you an encouraging pat on the back."
        hana "You've got this. But take a break!"

    narrator "Her words lift some of the weight from your shoulders."

    $ apply_event_rewards(get_event("hana_encouragement"))

    return

# =============================================================================
# HIGH AFFECTION EVENTS
# =============================================================================

label hana_event_sunset_run:
    """A special evening run with Hana (requires high affection)."""

    scene black with fade

    narrator "The sun is starting to set as Hana texts you."
    narrator "'Meet me at the park. Sunset run. Trust me.'"

    # show hana happy at center

    hana "You came!"
    hana "I wanted to show you something."

    narrator "You run together along a trail you haven't taken before."
    narrator "It winds up a gentle hill."

    hana "Almost there..."

    narrator "At the top, the view opens up."
    narrator "The town spreads below, bathed in golden light."
    narrator "The sky is painted in shades of orange and pink."

    hana "Beautiful, right?"

    narrator "She's slightly out of breath, but her eyes are shining."

    hana "I come here when I need to think."
    hana "I've never shown anyone else."

    menu:
        "Thank you for sharing this with me.":
            narrator "Hana's cheeks flush, and not just from the run."
            hana "Yeah, well... you're special."
            $ modify_affection("hana", 10)
            $ modify_intimacy("hana", 5)

        "It's incredible up here.":
            hana "Right? The whole world feels so... possible."
            hana "Like you could do anything."
            $ modify_affection("hana", 8)

    narrator "You stand together, watching the sun sink below the horizon."
    narrator "Neither of you speaks."
    narrator "Some moments don't need words."

    return

label hana_event_vulnerable:
    """Hana opens up about her fears (requires intimacy)."""

    scene black with fade

    narrator "You find Hana sitting alone in the park."
    narrator "She's not running. She's just... sitting."
    narrator "That's unusual."

    # show hana sad at center

    hana "Oh. Hey."

    narrator "Her smile is forced."

    menu:
        "What's wrong?":
            hana "Nothing! I'm fine!"
            narrator "..."
            hana "...Okay, maybe not totally fine."

        "You don't have to pretend with me.":
            narrator "Her shoulders drop slightly."
            hana "You always see right through me, huh?"
            $ modify_affection("hana", 3)

    narrator "She stares at the ground."

    hana "Do you ever wonder... if people actually like you?"
    hana "Or if they just like the idea of you?"

    narrator "This is a side of Hana you rarely see."

    hana "I'm always so upbeat, you know?"
    hana "Sometimes I wonder if anyone would stick around if I wasn't."

    menu:
        "I would.":
            narrator "Hana looks up, surprised."
            hana "You mean that?"
            mc "I'm here for all of you. Not just the sunny parts."
            narrator "Tears well up in her eyes, but she blinks them away."
            hana "That's... thank you."
            $ modify_affection("hana", 15)
            $ modify_intimacy("hana", 10)

        "Everyone has quiet moments. That's normal.":
            hana "I guess... I just feel like I have to be 'on' all the time."
            hana "Thanks for not expecting that from me."
            $ modify_affection("hana", 10)
            $ modify_intimacy("hana", 5)

    narrator "Hana wipes her eyes and manages a real smile."

    hana "Sorry for getting heavy on you."
    hana "But... I'm glad you're here."

    return

# =============================================================================
# INTIMACY TONE EVOLUTION SCENES
# =============================================================================

label hana_tone_playful:
    """Transition to playful intimacy tone."""

    hana "Hey, bet I can beat you to that tree!"
    hana "Loser buys coffee!"

    narrator "Before you can respond, she's already running."
    narrator "Her laughter echoes behind her."

    return

label hana_tone_warm:
    """Transition to warm intimacy tone."""

    narrator "Hana sits closer than usual."

    hana "You know... I really enjoy our time together."
    hana "Like, really really."

    narrator "There's something softer in her voice today."

    return

label hana_tone_passionate:
    """Transition to passionate intimacy tone."""

    narrator "Hana's hand finds yours."

    hana "I've been thinking..."
    hana "About us."

    narrator "Her usual energy is focused, intense."

    hana "You make me want to be my best self."
    hana "And you make it okay when I'm not."

    return
