# SeasonsVN - Home Screen (Portrait View)
# Main day view optimized for portrait/mobile layout

# =============================================================================
# MAIN HOME SCREEN - PORTRAIT LAYOUT
# =============================================================================

screen home_screen():
    """
    The primary screen players see during gameplay.
    Portrait layout: vertical stacking of elements.
    """

    tag menu
    modal False

    # Background
    add "#1a1a2e"  # Dark background

    # Top section - Day and Time
    frame:
        xalign 0.5
        yalign 0.0
        xfill True
        ysize 120
        xpadding 20
        ypadding 15
        background "#0f0f1a"

        vbox:
            xalign 0.5
            spacing 5

            # Cycle info
            text get_cycle_string() size 16 color "#666688" xalign 0.5

            # Day name - large and centered
            text get_day_name() size 36 color "#ffffff" xalign 0.5

            # Phase with dots
            hbox:
                xalign 0.5
                spacing 15

                for phase_id, phase_name in [("start_of_day", "Morning"), ("action", "Day"), ("resolution", "Evening"), ("end_of_day", "Night")]:
                    if phase_id == current_phase:
                        text phase_name size 14 color "#ffdd88"
                    else:
                        text phase_name size 14 color "#444466"

    # Resource cards section
    frame:
        xalign 0.5
        ypos 130
        xfill True
        xpadding 15
        ypadding 15
        background None

        vbox:
            spacing 10

            # Row 1: AP and Money
            hbox:
                spacing 10
                xalign 0.5

                # AP Card
                frame:
                    xsize 170
                    ysize 80
                    background "#252540"
                    xpadding 15
                    ypadding 10

                    vbox:
                        text "Action Points" size 12 color "#888899"
                        null height 5
                        hbox:
                            spacing 5
                            text "[current_ap]" size 32 color "#88ff88"
                            text "/" size 20 color "#666677" yalign 1.0
                            text "[max_ap]" size 20 color "#666677" yalign 1.0

                # Money Card
                frame:
                    xsize 170
                    ysize 80
                    background "#252540"
                    xpadding 15
                    ypadding 10

                    vbox:
                        text "Money" size 12 color "#888899"
                        null height 5
                        text "$[current_money]" size 32 color "#ffdd44"

            # Row 2: Energy and Stress
            hbox:
                spacing 10
                xalign 0.5

                # Energy Card
                frame:
                    xsize 170
                    ysize 80
                    background "#252540"
                    xpadding 15
                    ypadding 10

                    vbox:
                        hbox:
                            text "Energy" size 12 color "#888899"
                            text " [current_energy]%" size 12 color get_energy_color() xalign 1.0
                        null height 8
                        bar:
                            value current_energy
                            range 100
                            xsize 140
                            ysize 12
                            left_bar Solid(get_energy_color())
                            right_bar Solid("#1a1a2e")

                # Stress Card
                frame:
                    xsize 170
                    ysize 80
                    background "#252540"
                    xpadding 15
                    ypadding 10

                    vbox:
                        hbox:
                            text "Stress" size 12 color "#888899"
                            text " [current_stress]%" size 12 color get_stress_color() xalign 1.0
                        null height 8
                        bar:
                            value current_stress
                            range 100
                            xsize 140
                            ysize 12
                            left_bar Solid(get_stress_color())
                            right_bar Solid("#1a1a2e")

    # Stats Section
    frame:
        xalign 0.5
        ypos 320
        xfill True
        xpadding 20
        ypadding 15
        background None

        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 15

            vbox:
                spacing 12

                text "Stats" size 18 color "#ffffff"

                # Body
                hbox:
                    text "Body" size 14 color "#ff6b6b" min_width 60
                    bar value stat_body range 100 xsize 200 ysize 14 left_bar Solid("#ff6b6b") right_bar Solid("#1a1a2e")
                    text "[stat_body]" size 14 color "#ff6b6b" min_width 40 xalign 1.0

                # Mind
                hbox:
                    text "Mind" size 14 color "#4ecdc4" min_width 60
                    bar value stat_mind range 100 xsize 200 ysize 14 left_bar Solid("#4ecdc4") right_bar Solid("#1a1a2e")
                    text "[stat_mind]" size 14 color "#4ecdc4" min_width 40 xalign 1.0

                # Heart
                hbox:
                    text "Heart" size 14 color "#ff85a2" min_width 60
                    bar value stat_heart range 100 xsize 200 ysize 14 left_bar Solid("#ff85a2") right_bar Solid("#1a1a2e")
                    text "[stat_heart]" size 14 color "#ff85a2" min_width 40 xalign 1.0

    # Relationships Section
    frame:
        xalign 0.5
        ypos 480
        xfill True
        xpadding 20
        ypadding 15
        background None

        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 15

            vbox:
                spacing 12

                text "Relationships" size 18 color "#ffffff"

                # Hana
                hbox:
                    text "Hana" size 14 color "#ffb347" min_width 60
                    text get_affection_hearts("hana") size 16 color "#ffb347"
                    text get_relationship_level_name("hana") size 12 color "#888899" xalign 1.0

                # Yuki
                hbox:
                    text "Yuki" size 14 color "#87ceeb" min_width 60
                    text get_affection_hearts("yuki") size 16 color "#87ceeb"
                    text get_relationship_level_name("yuki") size 12 color "#888899" xalign 1.0

                # Mei
                hbox:
                    text "Mei" size 14 color "#dda0dd" min_width 60
                    text get_affection_hearts("mei") size 16 color "#dda0dd"
                    text get_relationship_level_name("mei") size 12 color "#888899" xalign 1.0

    # Bottom navigation - Fixed at bottom
    frame:
        xalign 0.5
        yalign 1.0
        xfill True
        ysize 140
        background "#0f0f1a"
        xpadding 15
        ypadding 15

        vbox:
            spacing 10

            # Primary action button
            if current_ap > 0:
                textbutton "Choose Action":
                    xalign 0.5
                    xsize 320
                    ysize 50
                    background "#4a4a8a"
                    hover_background "#5a5a9a"
                    text_size 20
                    text_color "#ffffff"
                    action ShowMenu("action_screen")
            else:
                textbutton "No Actions Left":
                    xalign 0.5
                    xsize 320
                    ysize 50
                    background "#333355"
                    text_size 20
                    text_color "#666688"
                    action None

            # Secondary buttons row
            hbox:
                xalign 0.5
                spacing 15

                textbutton "Status":
                    xsize 100
                    ysize 40
                    background "#252540"
                    hover_background "#353560"
                    text_size 14
                    text_color "#aaaacc"
                    action ShowMenu("stats_screen")

                textbutton "End Day":
                    xsize 100
                    ysize 40
                    background "#252540"
                    hover_background "#353560"
                    text_size 14
                    text_color "#aaaacc"
                    action Return("end_day")

                textbutton "Menu":
                    xsize 100
                    ysize 40
                    background "#252540"
                    hover_background "#353560"
                    text_size 14
                    text_color "#aaaacc"
                    action ShowMenu("save")

# =============================================================================
# DAY TRANSITION SCREEN
# =============================================================================

screen day_transition_screen():
    """Displayed when transitioning between days."""

    modal True
    add "#0f0f1a"

    vbox:
        xalign 0.5
        yalign 0.4
        spacing 30

        text get_day_name() size 48 color "#ffffff" xalign 0.5

        # Day number indicator
        hbox:
            xalign 0.5
            spacing 8
            for i in range(1, 15):
                if i < current_day:
                    text "●" size 14 color "#4a4a8a"
                elif i == current_day:
                    text "●" size 18 color "#ffdd88"
                else:
                    text "○" size 14 color "#333355"

        text get_cycle_string() size 18 color "#666688" xalign 0.5

    timer 2.0 action Return()

# =============================================================================
# NOTIFICATION OVERLAY
# =============================================================================

screen notification_popup(message, message_type="info"):
    """Notification popup overlay."""

    zorder 200
    modal False

    frame:
        xalign 0.5
        yalign 0.15
        xpadding 30
        ypadding 15

        if message_type == "success":
            background "#22663388"
        elif message_type == "warning":
            background "#665522"
        elif message_type == "error":
            background "#662222"
        else:
            background "#333366"

        text message size 16 color "#ffffff"

    timer 2.5 action Hide("notification_popup")

# =============================================================================
# QUICK STATUS OVERLAY (for scenes)
# =============================================================================

screen quick_status():
    """Minimal status overlay for use during scenes."""

    zorder 100

    frame:
        xalign 0.5
        yalign 0.0
        xpadding 20
        ypadding 8
        background "#00000088"

        hbox:
            spacing 20
            text "Day [current_day]" size 14 color "#ffffff"
            text "AP [current_ap]" size 14 color "#88ff88"
            text "E [current_energy]" size 14 color get_energy_color()
