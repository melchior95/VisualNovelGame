# SeasonsVN - Yuki Events
# Character-specific events for Yuki (The Quiet Type)

# =============================================================================
# FIRST MEETING
# =============================================================================

label yuki_event_first_meeting:
    """First proper meeting with Yuki."""

    scene black with fade

    narrator "The cafe is quiet in the afternoon lull."
    narrator "In the corner, a girl sketches intently."
    narrator "Her pencil moves with practiced grace."

    narrator "You approach carefully, not wanting to disturb her."

    # show yuki neutral at center

    yuki "..."

    narrator "She notices you and looks up."

    yuki "Oh. Hello."

    menu:
        "I didn't mean to interrupt.":
            yuki "It's fine. I was just... sketching."
            narrator "She closes her sketchbook, protective of its contents."
            $ modify_affection("yuki", 3)

        "What are you drawing?":
            narrator "She hesitates."
            yuki "Just... the light. How it falls on the table."
            narrator "She doesn't show you, but she doesn't seem annoyed either."

    yuki "I'm Yuki."
    yuki "Yuki Shimizu."

    narrator "Her voice is soft, measured."

    menu:
        "Nice to meet you, Yuki.":
            yuki "Mm. Likewise."

        "I've seen you here before.":
            narrator "A faint blush colors her cheeks."
            yuki "I... didn't realize anyone noticed."
            $ modify_affection("yuki", 2)

    yuki "The coffee here is good. And the light."
    yuki "It's a good place to think."

    narrator "She returns to her sketchbook, but glances up again."

    yuki "You can... sit. If you want."

    narrator "It's a quiet invitation, but an invitation nonetheless."

    $ apply_event_rewards(get_event("yuki_first_meeting"))

    return

# =============================================================================
# ART APPRECIATION EVENT
# =============================================================================

label yuki_event_art:
    """Yuki shares her artwork."""

    scene black with fade

    narrator "You find Yuki at her usual spot in the cafe."
    narrator "Today, she seems lost in thought."

    # show yuki thoughtful at center

    yuki "Oh... it's you."

    narrator "There's a hint of warmth in her voice now."
    narrator "Her sketchbook sits open on the table."

    menu:
        "What are you working on?":
            narrator "She hesitates, then slowly turns the sketchbook toward you."

        "May I see?":
            narrator "She considers for a long moment."
            yuki "...Okay."
            $ modify_affection("yuki", 2)

    narrator "The page shows delicate watercolor studies."
    narrator "Flowers. Light through windows. A sleeping cat."
    narrator "Each one captures something fleeting and beautiful."

    yuki "They're not finished."

    menu:
        "They're beautiful.":
            narrator "Yuki's eyes widen slightly."
            yuki "You... think so?"
            narrator "Her voice is barely above a whisper."
            $ modify_affection("yuki", 5)

        "You have a real gift.":
            yuki "I just... try to capture what I see."
            yuki "Before it's gone."
            $ modify_affection("yuki", 4)

    yuki "Most people don't understand."
    yuki "Art isn't about making things look pretty."
    yuki "It's about seeing. Really seeing."

    narrator "She meets your eyes for a brief moment."

    yuki "You seem like you understand."

    $ apply_event_rewards(get_event("yuki_art_appreciation"))

    return

# =============================================================================
# STARGAZING EVENT
# =============================================================================

label yuki_event_stargazing:
    """A quiet night watching the stars together."""

    scene black with fade

    narrator "An unexpected text from Yuki:"
    narrator "'The sky is clear tonight. Would you like to see the stars?'"

    narrator "You find her on a hill at the edge of town."
    narrator "She's brought a blanket and a thermos."

    # show yuki calm at center

    yuki "You came."

    narrator "She sounds almost surprised."

    yuki "I wasn't sure if..."
    yuki "Never mind. Sit."

    narrator "You settle beside her on the blanket."
    narrator "Above, a million stars pierce the darkness."

    yuki "I like the night."
    yuki "It's quiet. Honest."
    yuki "No pretending."

    narrator "She pours warm tea into two cups."

    yuki "During the day, everyone wears masks."
    yuki "At night, it's just... us. And the universe."

    menu:
        "Thank you for sharing this with me.":
            narrator "In the starlight, you see her smile."
            yuki "I've never done this with anyone before."
            yuki "It felt right. With you."
            $ modify_affection("yuki", 8)
            $ modify_intimacy("yuki", 5)

        "It's peaceful here.":
            yuki "Mm. This is my secret place."
            yuki "But secrets are better shared."
            $ modify_affection("yuki", 6)

    narrator "You sit in comfortable silence."
    narrator "Words feel unnecessary."

    narrator "At some point, Yuki's shoulder brushes against yours."
    narrator "She doesn't pull away."

    $ apply_event_rewards(get_event("yuki_stargazing"))

    return

# =============================================================================
# HIGH AFFECTION EVENTS
# =============================================================================

label yuki_event_poetry:
    """Yuki shares her secret poetry (requires high affection)."""

    scene black with fade

    narrator "Yuki is waiting for you at the cafe."
    narrator "Something is different today."
    narrator "She's holding a small notebook, separate from her sketchbook."

    # show yuki nervous at center

    yuki "I... wanted to show you something."

    narrator "Her fingers trace the notebook's cover."

    yuki "I've never shown anyone this."
    yuki "But you... I think you'll understand."

    narrator "She opens the notebook."
    narrator "The pages are filled with neat, careful handwriting."
    narrator "Poetry."

    yuki "I write about... feelings I can't say out loud."
    yuki "Things that are too big for conversation."

    narrator "She reads one softly:"

    yuki "In the space between words"
    yuki "Lives everything I mean to say"
    yuki "But my voice is too small"
    yuki "For such vast landscapes"

    narrator "Her voice trembles slightly."

    menu:
        "That's beautiful, Yuki.":
            narrator "Tears glisten in her eyes."
            yuki "You really think so?"
            yuki "I was so afraid..."
            $ modify_affection("yuki", 15)
            $ modify_intimacy("yuki", 10)

        "Thank you for trusting me with this.":
            yuki "Trust is... hard for me."
            yuki "But with you, it feels safe."
            $ modify_affection("yuki", 12)
            $ modify_intimacy("yuki", 8)

    yuki "There are poems about you in here."
    yuki "Maybe... someday... I'll read them to you."

    narrator "Her cheeks are flushed, but she's smiling."
    narrator "A real, unguarded smile."

    return

label yuki_event_rainy_day:
    """Finding comfort in Yuki's company on a rainy day."""

    scene black with fade

    narrator "Rain lashes the windows of the cafe."
    narrator "Most people have gone home, but Yuki is here."
    narrator "And so are you."

    # show yuki gentle at center

    yuki "The rain is beautiful, isn't it?"
    yuki "So many people hate it."
    yuki "But rain washes things clean."

    narrator "She's looking out the window, her reflection ghostly in the glass."

    yuki "When I was little, I was afraid of storms."
    yuki "Now... they feel like permission."

    menu:
        "Permission for what?":
            yuki "To be still. To feel."
            yuki "The world stops demanding things."
            $ modify_affection("yuki", 5)

        "I find them peaceful too.":
            narrator "She turns to look at you."
            yuki "We're alike in that way."
            $ modify_affection("yuki", 6)

    narrator "Lightning flickers in the distance."
    narrator "Yuki's hand finds yours under the table."

    yuki "Is this okay?"

    mc "Yes."

    narrator "You sit together, watching the storm."
    narrator "Her hand is warm in yours."

    yuki "I'm glad you're here."

    return

# =============================================================================
# INTIMACY TONE EVOLUTION SCENES
# =============================================================================

label yuki_tone_reserved:
    """Transition to reserved intimacy tone."""

    narrator "Yuki glances at you more often now."
    narrator "Quick looks, easily missed."
    narrator "But you notice."

    yuki "You're... interesting."
    yuki "In a good way."

    return

label yuki_tone_gentle:
    """Transition to gentle intimacy tone."""

    narrator "Yuki's walls are coming down, slowly."

    yuki "I made you something."

    narrator "She slides a small watercolor across the table."
    narrator "It's a scene from one of your times together."

    yuki "So you don't forget."

    return

label yuki_tone_tender:
    """Transition to tender intimacy tone."""

    narrator "Yuki reaches for your hand before you can reach for hers."

    yuki "I've been thinking about what I want to say."
    yuki "For once, the words feel... possible."

    narrator "She takes a breath."

    yuki "You make me feel less alone in the world."
    yuki "And that's everything."

    return
