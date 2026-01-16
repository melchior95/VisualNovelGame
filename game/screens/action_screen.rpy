# SeasonsVN - Action Screen (Portrait View)
# Action selection interface optimized for portrait layout

# =============================================================================
# ACTION CATEGORY DATA
# =============================================================================

init python:

    # Action categories with display info
    ACTION_CATEGORIES = {
        "growth": {
            "name": "Growth",
            "icon": "📈",
            "color": "#88cc88",
            "description": "Improve your Body, Mind, or Heart"
        },
        "social": {
            "name": "Social",
            "icon": "💬",
            "color": "#ff85a2",
            "description": "Spend time with Hana, Yuki, or Mei"
        },
        "recovery": {
            "name": "Recovery",
            "icon": "🌙",
            "color": "#88aaff",
            "description": "Rest and reduce stress"
        },
        "exploration": {
            "name": "Explore",
            "icon": "🔍",
            "color": "#ffcc44",
            "description": "Discover new places and events"
        },
        "special": {
            "name": "Special",
            "icon": "⭐",
            "color": "#cc88ff",
            "description": "Time-limited or unique actions"
        }
    }

# =============================================================================
# MAIN ACTION SCREEN
# =============================================================================

screen action_screen():
    """
    Action selection screen - Portrait layout.
    Shows categories, then actions within selected category.
    """

    tag menu
    modal True

    # Background
    add "#1a1a2e"

    # Header
    frame:
        xalign 0.5
        yalign 0.0
        xfill True
        ysize 100
        background "#0f0f1a"
        xpadding 20
        ypadding 15

        vbox:
            xalign 0.5
            spacing 8

            text "Choose an Action" size 28 color "#ffffff" xalign 0.5

            hbox:
                xalign 0.5
                spacing 20
                text "AP: [current_ap]/[max_ap]" size 16 color "#88ff88"
                text "Energy: [current_energy]" size 16 color get_energy_color()

    # Category tabs
    frame:
        xalign 0.5
        ypos 110
        xfill True
        ysize 70
        background "#151528"
        xpadding 10
        ypadding 10

        hbox:
            xalign 0.5
            spacing 8

            for cat_id, cat_data in ACTION_CATEGORIES.items():
                $ is_selected = (getattr(store, 'selected_category', None) == cat_id)

                textbutton cat_data["icon"]:
                    xsize 60
                    ysize 50
                    if is_selected:
                        background cat_data["color"]
                    else:
                        background "#252540"
                    hover_background cat_data["color"]
                    text_size 24
                    text_color "#ffffff"
                    action SetVariable("selected_category", cat_id)

    # Selected category info
    if selected_category:
        $ cat = ACTION_CATEGORIES.get(selected_category, {})

        frame:
            xalign 0.5
            ypos 190
            xfill True
            xpadding 20
            ypadding 10
            background None

            vbox:
                spacing 5
                text cat.get("name", "") size 22 color cat.get("color", "#ffffff") xalign 0.5
                text cat.get("description", "") size 14 color "#888899" xalign 0.5

    # Action list
    frame:
        xalign 0.5
        ypos 260
        xfill True
        ysize 800
        xpadding 15
        ypadding 10
        background None

        viewport:
            scrollbars "vertical"
            mousewheel True
            draggable True

            vbox:
                spacing 12

                if selected_category:
                    $ actions = get_actions_by_category(selected_category)

                    for action in actions:
                        use action_card(action)
                else:
                    text "Select a category above" size 18 color "#666688" xalign 0.5

    # Bottom bar - Cancel button
    frame:
        xalign 0.5
        yalign 1.0
        xfill True
        ysize 80
        background "#0f0f1a"
        xpadding 20
        ypadding 15

        textbutton "Back":
            xalign 0.5
            xsize 200
            ysize 50
            background "#333355"
            hover_background "#444466"
            text_size 18
            text_color "#aaaacc"
            action Return(None)

    # Show confirmation popup when action is selected
    if selected_action:
        use action_confirm_overlay(selected_action)

# =============================================================================
# ACTION CARD COMPONENT
# =============================================================================

screen action_card(action):
    """Individual action card component."""

    $ action_id = action.get("id", "unknown")
    $ action_name = action.get("name", "Unknown")
    $ action_desc = action.get("description", "")
    $ ap_cost = action.get("ap_cost", 1)
    $ energy_cost = action.get("energy_cost", 0)
    $ money_cost = action.get("money_cost", 0)
    $ can_afford = can_perform_action(action)
    $ effects = action.get("effects", {})

    button:
        xfill True
        ysize 120
        if can_afford:
            background "#252540"
            hover_background "#353560"
            action SetVariable("selected_action", action)
        else:
            background "#1a1a28"
            action None

        hbox:
            xfill True
            yalign 0.5
            spacing 15

            # Left side - Action info
            vbox:
                xsize 420
                spacing 5

                text action_name size 18:
                    if can_afford:
                        color "#ffffff"
                    else:
                        color "#666688"

                text action_desc size 12 color "#888899"

                # Effects preview
                if effects:
                    hbox:
                        spacing 10
                        if effects.get("body"):
                            text "+[effects['body']] Body" size 11 color "#ff6b6b"
                        if effects.get("mind"):
                            text "+[effects['mind']] Mind" size 11 color "#4ecdc4"
                        if effects.get("heart"):
                            text "+[effects['heart']] Heart" size 11 color "#ff85a2"
                        if effects.get("energy"):
                            text "+[effects['energy']] Energy" size 11 color "#88ff88"
                        if effects.get("stress"):
                            $ stress_val = effects['stress']
                            if stress_val < 0:
                                text "[stress_val] Stress" size 11 color "#88aaff"

            # Right side - Costs
            vbox:
                xalign 1.0
                yalign 0.5
                spacing 3

                text "[ap_cost] AP" size 14:
                    if has_ap(ap_cost):
                        color "#88ff88"
                    else:
                        color "#ff6666"

                if energy_cost > 0:
                    text "[energy_cost] E" size 12:
                        if current_energy >= energy_cost:
                            color "#88aaff"
                        else:
                            color "#ff6666"

                if money_cost > 0:
                    text "$[money_cost]" size 12:
                        if has_money(money_cost):
                            color "#ffdd44"
                        else:
                            color "#ff6666"

# =============================================================================
# ACTION CONFIRMATION OVERLAY (inline in action_screen)
# =============================================================================

screen action_confirm_overlay(action):
    """Confirmation popup overlay shown within action_screen."""

    zorder 200

    # Dimmed background - clicking cancels
    button:
        xfill True
        yfill True
        background "#000000aa"
        action SetVariable("selected_action", None)

    $ action_name = action.get("name", "Unknown")
    $ action_desc = action.get("description", "")
    $ action_id = action.get("id", "unknown")
    $ ap_cost = action.get("ap_cost", 1)
    $ energy_cost = action.get("energy_cost", 0)
    $ effects = action.get("effects", {})

    frame:
        xalign 0.5
        yalign 0.4
        xsize 360
        xpadding 25
        ypadding 25
        background "#252540"

        vbox:
            spacing 15

            text action_name size 26 color "#ffffff" xalign 0.5

            text action_desc size 14 color "#888899" xalign 0.5 text_align 0.5

            null height 5

            # Costs
            frame:
                xfill True
                background "#1a1a2e"
                xpadding 15
                ypadding 10

                vbox:
                    spacing 5
                    text "Cost:" size 14 color "#666688"
                    hbox:
                        spacing 20
                        text "[ap_cost] AP" size 16 color "#88ff88"
                        if energy_cost > 0:
                            text "[energy_cost] Energy" size 16 color "#88aaff"

            # Effects preview
            if effects:
                frame:
                    xfill True
                    background "#1a1a2e"
                    xpadding 15
                    ypadding 10

                    vbox:
                        spacing 5
                        text "Effects:" size 14 color "#666688"
                        hbox:
                            spacing 15
                            if effects.get("body"):
                                text "+[effects['body']] Body" size 14 color "#ff6b6b"
                            if effects.get("mind"):
                                text "+[effects['mind']] Mind" size 14 color "#4ecdc4"
                            if effects.get("heart"):
                                text "+[effects['heart']] Heart" size 14 color "#ff85a2"
                            if effects.get("energy"):
                                text "+[effects['energy']] E" size 14 color "#88ff88"
                            if effects.get("stress"):
                                $ sv = effects['stress']
                                if sv < 0:
                                    text "[sv] Stress" size 14 color "#88aaff"
                                else:
                                    text "+[sv] Stress" size 14 color "#ff8888"

            null height 10

            hbox:
                xalign 0.5
                spacing 20

                textbutton "Cancel":
                    xsize 130
                    ysize 50
                    background "#333355"
                    hover_background "#444466"
                    text_size 18
                    text_color "#aaaacc"
                    action SetVariable("selected_action", None)

                textbutton "Confirm":
                    xsize 130
                    ysize 50
                    background "#4a8a4a"
                    hover_background "#5a9a5a"
                    text_size 18
                    text_color "#ffffff"
                    action [Function(execute_and_return_action, action_id), SetVariable("selected_action", None)]

# =============================================================================
# ACTION CONFIRMATION POPUP (standalone - for call screen)
# =============================================================================

screen action_confirm(action):
    """Confirmation popup before executing an action."""

    modal True
    zorder 200

    # Dimmed background
    add "#00000088"

    $ action_name = action.get("name", "Unknown")
    $ action_desc = action.get("description", "")
    $ ap_cost = action.get("ap_cost", 1)

    frame:
        xalign 0.5
        yalign 0.4
        xsize 340
        xpadding 25
        ypadding 25
        background "#252540"

        vbox:
            spacing 20

            text action_name size 24 color "#ffffff" xalign 0.5

            text action_desc size 14 color "#888899" xalign 0.5

            null height 10

            text "Cost: [ap_cost] AP" size 16 color "#88ff88" xalign 0.5

            null height 10

            hbox:
                xalign 0.5
                spacing 20

                textbutton "Cancel":
                    xsize 120
                    ysize 45
                    background "#333355"
                    hover_background "#444466"
                    text_size 16
                    text_color "#aaaacc"
                    action Return(False)

                textbutton "Confirm":
                    xsize 120
                    ysize 45
                    background "#4a8a4a"
                    hover_background "#5a9a5a"
                    text_size 16
                    text_color "#ffffff"
                    action Return(True)

# =============================================================================
# ACTION RESULT POPUP
# =============================================================================

screen action_result(result):
    """Shows the result of an action."""

    modal True
    zorder 200

    add "#00000088"

    $ action_name = result.get("action_name", "Action")
    $ success = result.get("success", True)
    $ stat_changes = result.get("stat_changes", {})
    $ resource_changes = result.get("resource_changes", {})
    $ message = result.get("message", "")

    frame:
        xalign 0.5
        yalign 0.4
        xsize 360
        xpadding 25
        ypadding 25
        background "#252540"

        vbox:
            spacing 15

            if success:
                text action_name size 24 color "#88ff88" xalign 0.5
            else:
                text action_name size 24 color "#ff8888" xalign 0.5

            if message:
                text message size 14 color "#cccccc" xalign 0.5 text_align 0.5

            null height 5

            # Show stat changes
            if stat_changes:
                frame:
                    xfill True
                    background "#1a1a2e"
                    xpadding 15
                    ypadding 10

                    vbox:
                        spacing 8
                        xalign 0.5

                        for stat_name, change in stat_changes.items():
                            if change > 0:
                                text "+[change] [stat_name.capitalize()]" size 16 color "#88ff88" xalign 0.5
                            elif change < 0:
                                text "[change] [stat_name.capitalize()]" size 16 color "#ff8888" xalign 0.5

            # Show resource changes
            if resource_changes:
                frame:
                    xfill True
                    background "#1a1a2e"
                    xpadding 15
                    ypadding 10

                    vbox:
                        spacing 8
                        xalign 0.5

                        for res_name, change in resource_changes.items():
                            if change > 0:
                                text "+[change] [res_name.capitalize()]" size 16 color "#88aaff" xalign 0.5
                            elif change < 0:
                                text "[change] [res_name.capitalize()]" size 16 color "#ffaa88" xalign 0.5

            null height 15

            textbutton "Continue":
                xalign 0.5
                xsize 180
                ysize 50
                background "#4a4a8a"
                hover_background "#5a5a9a"
                text_size 18
                text_color "#ffffff"
                action Hide("action_result")

# =============================================================================
# SOCIAL ACTION - GIRL SELECTION
# =============================================================================

screen girl_select():
    """Screen to select which girl to spend time with."""

    modal True
    add "#1a1a2e"

    # Header
    frame:
        xalign 0.5
        yalign 0.0
        xfill True
        ysize 80
        background "#0f0f1a"
        xpadding 20
        ypadding 20

        text "Who would you like to see?" size 24 color "#ffffff" xalign 0.5

    # Girl cards
    frame:
        xalign 0.5
        ypos 100
        xfill True
        xpadding 20
        ypadding 20
        background None

        vbox:
            spacing 20

            # Hana
            button:
                xfill True
                ysize 150
                background "#252540"
                hover_background "#353560"
                action Return("hana")

                hbox:
                    yalign 0.5
                    spacing 20
                    xoffset 20

                    # Placeholder for portrait
                    frame:
                        xsize 100
                        ysize 100
                        background "#ffb347"
                        text "H" size 48 color "#ffffff" xalign 0.5 yalign 0.5

                    vbox:
                        spacing 8
                        text "Hana" size 24 color "#ffb347"
                        text get_affection_hearts("hana") size 18 color "#ffb347"
                        text get_relationship_level_name("hana") size 14 color "#888899"

            # Yuki
            button:
                xfill True
                ysize 150
                background "#252540"
                hover_background "#353560"
                action Return("yuki")

                hbox:
                    yalign 0.5
                    spacing 20
                    xoffset 20

                    frame:
                        xsize 100
                        ysize 100
                        background "#87ceeb"
                        text "Y" size 48 color "#ffffff" xalign 0.5 yalign 0.5

                    vbox:
                        spacing 8
                        text "Yuki" size 24 color "#87ceeb"
                        text get_affection_hearts("yuki") size 18 color "#87ceeb"
                        text get_relationship_level_name("yuki") size 14 color "#888899"

            # Mei
            button:
                xfill True
                ysize 150
                background "#252540"
                hover_background "#353560"
                action Return("mei")

                hbox:
                    yalign 0.5
                    spacing 20
                    xoffset 20

                    frame:
                        xsize 100
                        ysize 100
                        background "#dda0dd"
                        text "M" size 48 color "#ffffff" xalign 0.5 yalign 0.5

                    vbox:
                        spacing 8
                        text "Mei" size 24 color "#dda0dd"
                        text get_affection_hearts("mei") size 18 color "#dda0dd"
                        text get_relationship_level_name("mei") size 14 color "#888899"

    # Back button
    frame:
        xalign 0.5
        yalign 1.0
        xfill True
        ysize 80
        background "#0f0f1a"
        xpadding 20
        ypadding 15

        textbutton "Back":
            xalign 0.5
            xsize 200
            ysize 50
            background "#333355"
            hover_background "#444466"
            text_size 18
            text_color "#aaaacc"
            action Return(None)

# =============================================================================
# ACTION EXECUTION HELPER
# =============================================================================

init python:

    def execute_and_return_action(action_id):
        """Execute an action and store result for display, then close action screen."""
        global last_action_result

        # Execute the action
        result = execute_action(action_id)
        last_action_result = result

        # Close action screen and return to home
        renpy.hide_screen("action_screen")

        # Show result notification
        if result and result.get("success"):
            renpy.show_screen("action_result", result)

# =============================================================================
# INITIALIZATION
# =============================================================================

default selected_category = "growth"
default selected_action = None
default last_action_result = None
