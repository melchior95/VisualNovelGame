# SeasonsVN - Mei Events
# Character-specific events for Mei (The Social Butterfly)

# =============================================================================
# FIRST MEETING
# =============================================================================

label mei_event_first_meeting:
    """First proper meeting with Mei."""

    scene black with fade

    narrator "The community center is bustling with activity."
    narrator "At the center of it all is a young woman with an easy smile."
    narrator "She's organizing something - a bake sale, maybe?"

    narrator "She spots you and her face lights up."

    # show mei warm at center

    mei "Hey! New face!"
    mei "I'm Mei. Mei Chen. Welcome to our little town!"

    narrator "Before you can respond, she's shaking your hand warmly."

    mei "You just moved here, right? Or visiting?"

    menu:
        "Just visiting for a couple weeks.":
            mei "Two weeks? That's perfect!"
            mei "Plenty of time to see everything!"
            $ modify_affection("mei", 2)

        "I'm still figuring things out.":
            mei "Well, you've come to the right place!"
            mei "This town has a way of helping people find what they need."
            $ modify_affection("mei", 3)

    mei "Listen, if you need anything - and I mean anything - just ask."
    mei "I know everyone, and everyone knows me."

    narrator "She laughs, warm and genuine."

    mei "I organize events, help newcomers, that sort of thing."
    mei "It's kind of my thing, you know?"

    menu:
        "That's really kind of you.":
            mei "Oh, it's nothing!"
            mei "I just like seeing people happy."
            $ modify_affection("mei", 3)

        "You must be busy.":
            mei "Ha! You could say that."
            mei "But busy in a good way. Busy matters."

    mei "I've got to run - event prep never ends!"
    mei "But let's hang out soon, okay?"

    narrator "She's already halfway across the room."
    narrator "But she looks back with a wave."
    narrator "Her warmth lingers in her absence."

    $ apply_event_rewards(get_event("mei_first_meeting"))

    return

# =============================================================================
# COMMUNITY HELP EVENT
# =============================================================================

label mei_event_community:
    """Helping Mei with community work."""

    scene black with fade

    narrator "You find Mei at the community center, surrounded by boxes."
    narrator "She's clearly overwhelmed but still smiling."

    # show mei cheerful at center

    mei "Oh! Perfect timing!"
    mei "Any chance you could lend a hand?"

    narrator "She gestures at the mountain of supplies."

    mei "We're setting up for the town fair this weekend."
    mei "Turns out I may have... underestimated the work."

    menu:
        "Of course I'll help.":
            mei "You're a lifesaver!"
            $ modify_affection("mei", 3)

        "What do you need me to do?":
            mei "Everything? No, I'm kidding."
            mei "Mostly just moving boxes and setting up tables."

    narrator "You work together for hours."
    narrator "Mei keeps up a steady stream of chatter."
    narrator "Stories about the town, the people, the traditions."

    mei "And then Mr. Tanaka - that's the baker - he..."

    narrator "She pauses, realizing something."

    mei "I've been talking the whole time, haven't I?"
    mei "I do that. Sorry."

    menu:
        "I like listening to you.":
            narrator "Mei blinks, surprised."
            mei "Really? Most people zone out after five minutes."
            mei "You're... different."
            $ modify_affection("mei", 5)

        "It's fine. You have good stories.":
            mei "The town has good stories. I just remember them."
            $ modify_affection("mei", 3)

    narrator "By the time you're done, the sun is setting."
    narrator "Mei stretches, satisfied."

    mei "We make a good team."
    mei "Maybe we should do this more often."

    $ apply_event_rewards(get_event("mei_community_help"))

    return

# =============================================================================
# COOKING TOGETHER EVENT
# =============================================================================

label mei_event_cooking:
    """Mei invites you to cook together."""

    scene black with fade

    narrator "Mei's apartment is cozy and lived-in."
    narrator "Photos cover the walls - people, events, memories."

    # show mei playful at center

    mei "Welcome to my kitchen!"
    mei "I hope you're ready to learn the secret family recipe."

    narrator "She ties an apron around her waist, offering you another."

    mei "It's not actually secret. I share it with everyone."
    mei "But 'family recipe' sounds more special, right?"

    narrator "The kitchen fills with the sounds of chopping and sizzling."
    narrator "Mei guides you through each step with patient enthusiasm."

    mei "A little more salt... yes, perfect!"
    mei "You're a natural!"

    menu:
        "You're a good teacher.":
            mei "I've had a lot of practice."
            mei "Feeding people is one of my favorite things."
            $ modify_affection("mei", 4)

        "This is really fun.":
            mei "Right? Cooking alone is fine, but together..."
            mei "Food tastes better when it's shared."
            $ modify_affection("mei", 5)

    narrator "The meal comes together beautifully."
    narrator "You sit across from each other at her small table."

    mei "You know, I don't invite many people here."

    narrator "She picks at her food, suddenly thoughtful."

    mei "Most of my life happens... out there."
    mei "This is my space. My quiet place."

    mei "But I wanted to share it with you."

    $ modify_intimacy("mei", 5)

    narrator "Her words hang in the air, warm and significant."

    $ apply_event_rewards(get_event("mei_cooking_together"))

    return

# =============================================================================
# HIGH AFFECTION EVENTS
# =============================================================================

label mei_event_real_mei:
    """Mei shows her vulnerable side (requires high affection)."""

    scene black with fade

    narrator "You find Mei sitting alone in the park."
    narrator "No clipboard. No event. Just her."
    narrator "She's staring at nothing."

    # show mei sad at center

    mei "Oh... hey."

    narrator "Her usual brightness is dimmed."

    menu:
        "Are you okay?":
            mei "Am I okay? Ha."
            mei "I'm always okay. That's my job."
            narrator "There's an edge to her voice you've never heard."

        "You seem different today.":
            mei "Different. Yeah."
            mei "Maybe this is who I really am."
            $ modify_affection("mei", 3)

    narrator "She sighs deeply."

    mei "Can I tell you something?"

    mc "Always."

    mei "Sometimes I feel like... I give and give and give."
    mei "And everyone takes. Not in a mean way."
    mei "They just... take. And I let them."

    mei "Because if I stop giving, who am I?"
    mei "What's my purpose?"

    narrator "Her voice cracks slightly."

    menu:
        "You're more than what you do for others.":
            mei "Am I? Sometimes I'm not sure."
            mei "But when you say it... I almost believe it."
            $ modify_affection("mei", 12)
            $ modify_intimacy("mei", 8)

        "You deserve to receive too.":
            mei "Receiving is... hard for me."
            mei "But maybe I could learn."
            mei "With the right person."
            $ modify_affection("mei", 10)
            $ modify_intimacy("mei", 6)

    narrator "She wipes her eyes, embarrassed."

    mei "Sorry. This isn't like me."

    mc "Maybe it's exactly like you. The real you."

    narrator "She looks at you for a long moment."
    narrator "Then she takes your hand."

    mei "Stay with me? Just for a while?"

    narrator "You sit together in the fading light."
    narrator "For once, Mei doesn't need to be anything but herself."

    return

label mei_event_late_night:
    """A late-night conversation with Mei (requires high intimacy)."""

    scene black with fade

    narrator "Your phone buzzes late at night."
    narrator "'Can't sleep. You up?'"

    narrator "You call her back."

    mei "Hey... thanks for answering."

    narrator "Her voice is softer at night. More honest."

    mei "I was just thinking."
    mei "About us. About... what this is."

    menu:
        "What do you mean?":
            mei "I care about you. Really care."
            mei "And that scares me."

        "I've been thinking about it too.":
            mei "You have?"
            mei "That makes me feel less crazy."
            $ modify_affection("mei", 5)

    mei "I'm so used to taking care of everyone."
    mei "But with you... I want to be taken care of too."
    mei "Is that selfish?"

    mc "That's not selfish. That's human."

    narrator "You hear her breath catch."

    mei "You know what I want right now?"

    mc "What?"

    mei "I want to fall asleep knowing someone is thinking about me."
    mei "The way I'm thinking about them."

    menu:
        "I'm thinking about you.":
            mei "..."
            mei "I know. I can feel it."
            $ modify_affection("mei", 10)
            $ modify_intimacy("mei", 10)

        "You're not alone, Mei.":
            mei "When you say it, I believe it."
            $ modify_affection("mei", 8)
            $ modify_intimacy("mei", 8)

    mei "Stay on the line? Until I fall asleep?"

    narrator "You do."
    narrator "And somehow, through the phone, the distance feels like nothing."

    return

# =============================================================================
# INTIMACY TONE EVOLUTION SCENES
# =============================================================================

label mei_tone_friendly:
    """Transition to friendly intimacy tone."""

    mei "You know what I love about you?"
    mei "You actually listen. Like, really listen."

    narrator "She squeezes your arm affectionately."

    mei "Don't ever change."

    return

label mei_tone_devoted:
    """Transition to devoted intimacy tone."""

    narrator "Mei greets you with a hug - longer than usual."

    mei "I made your favorite today. Just because."

    narrator "Her thoughtfulness is overwhelming sometimes."

    mei "You deserve someone who remembers the little things."
    mei "I want to be that someone."

    return

label mei_tone_intimate:
    """Transition to intimate intimacy tone."""

    narrator "Mei's hand rests on your cheek."

    mei "I've spent my whole life giving pieces of myself away."
    mei "But with you... I want to give everything."

    narrator "Her eyes are shining."

    mei "Is that too much? Tell me if it's too much."

    mc "It's not too much. It's perfect."

    mei "Then... let me love you. Properly."

    return
