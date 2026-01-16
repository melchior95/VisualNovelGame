# SeasonsVN - Stats Screen (Portrait View)
# Detailed stats, relationships, and collection view

# =============================================================================
# MAIN STATS SCREEN
# =============================================================================

screen stats_screen():
    """
    Detailed status screen with tabs for different info sections.
    Portrait layout with scrollable content.
    """

    tag menu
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

        text "Status" size 28 color "#ffffff" xalign 0.5

    # Tab buttons
    frame:
        xalign 0.5
        ypos 90
        xfill True
        ysize 60
        background "#151528"
        xpadding 15
        ypadding 10

        hbox:
            xalign 0.5
            spacing 10

            for tab_id, tab_name in [("stats", "Stats"), ("girls", "Girls"), ("progress", "Progress")]:
                $ is_selected = (getattr(store, 'stats_tab', 'stats') == tab_id)

                textbutton tab_name:
                    xsize 110
                    ysize 40
                    if is_selected:
                        background "#4a4a8a"
                    else:
                        background "#252540"
                    hover_background "#4a4a8a"
                    text_size 16
                    text_color "#ffffff"
                    action SetVariable("stats_tab", tab_id)

    # Content area
    frame:
        xalign 0.5
        ypos 160
        xfill True
        ysize 1000
        xpadding 15
        ypadding 15
        background None

        viewport:
            scrollbars "vertical"
            mousewheel True
            draggable True

            vbox:
                spacing 15

                if stats_tab == "stats":
                    use stats_tab_content
                elif stats_tab == "girls":
                    use girls_tab_content
                elif stats_tab == "progress":
                    use progress_tab_content

    # Back button
    frame:
        xalign 0.5
        yalign 1.0
        xfill True
        ysize 70
        background "#0f0f1a"
        xpadding 20
        ypadding 10

        textbutton "Back":
            xalign 0.5
            xsize 200
            ysize 50
            background "#333355"
            hover_background "#444466"
            text_size 18
            text_color "#aaaacc"
            action Return()

# =============================================================================
# STATS TAB
# =============================================================================

screen stats_tab_content():
    """Content for the Stats tab."""

    vbox:
        spacing 20

        # Resources section
        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 20

            vbox:
                spacing 15

                text "Resources" size 20 color "#ffffff"

                # AP
                hbox:
                    text "Action Points" size 16 color "#888899" min_width 150
                    text "[current_ap] / [max_ap]" size 16 color "#88ff88"

                # Energy with bar
                vbox:
                    spacing 5
                    hbox:
                        text "Energy" size 16 color "#888899" min_width 150
                        text "[current_energy] / 100" size 16 color get_energy_color()
                    bar value current_energy range 100 xsize 300 ysize 16 left_bar Solid(get_energy_color()) right_bar Solid("#1a1a2e")
                    text get_energy_state().capitalize() size 12 color "#666688"

                # Stress with bar
                vbox:
                    spacing 5
                    hbox:
                        text "Stress" size 16 color "#888899" min_width 150
                        text "[current_stress] / 100" size 16 color get_stress_color()
                    bar value current_stress range 100 xsize 300 ysize 16 left_bar Solid(get_stress_color()) right_bar Solid("#1a1a2e")
                    text get_stress_state().capitalize() size 12 color "#666688"

                # Money
                hbox:
                    text "Money" size 16 color "#888899" min_width 150
                    text "$[current_money]" size 16 color "#ffdd44"

        # Core Stats section
        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 20

            vbox:
                spacing 15

                text "Core Stats" size 20 color "#ffffff"

                # Body
                vbox:
                    spacing 5
                    hbox:
                        text "Body" size 18 color "#ff6b6b" min_width 80
                        text "[stat_body] / 100" size 16 color "#ff6b6b" xalign 1.0
                    bar value stat_body range 100 xfill True ysize 20 left_bar Solid("#ff6b6b") right_bar Solid("#1a1a2e")
                    text get_stat_flavor_text("body") size 12 color "#888899"

                null height 5

                # Mind
                vbox:
                    spacing 5
                    hbox:
                        text "Mind" size 18 color "#4ecdc4" min_width 80
                        text "[stat_mind] / 100" size 16 color "#4ecdc4" xalign 1.0
                    bar value stat_mind range 100 xfill True ysize 20 left_bar Solid("#4ecdc4") right_bar Solid("#1a1a2e")
                    text get_stat_flavor_text("mind") size 12 color "#888899"

                null height 5

                # Heart
                vbox:
                    spacing 5
                    hbox:
                        text "Heart" size 18 color "#ff85a2" min_width 80
                        text "[stat_heart] / 100" size 16 color "#ff85a2" xalign 1.0
                    bar value stat_heart range 100 xfill True ysize 20 left_bar Solid("#ff85a2") right_bar Solid("#1a1a2e")
                    text get_stat_flavor_text("heart") size 12 color "#888899"

        # Stat summary
        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 15

            hbox:
                spacing 30

                vbox:
                    text "Total" size 14 color "#888899"
                    text "[get_total_stats()]" size 24 color "#ffffff"

                vbox:
                    text "Average" size 14 color "#888899"
                    $ avg = int(get_average_stat())
                    text "[avg]" size 24 color "#ffffff"

                vbox:
                    text "Highest" size 14 color "#888899"
                    $ highest = get_highest_stat().capitalize()
                    text "[highest]" size 24 color "#ffffff"

# =============================================================================
# GIRLS TAB
# =============================================================================

screen girls_tab_content():
    """Content for the Girls/Relationships tab."""

    vbox:
        spacing 15

        # Focus girl indicator
        if focus_girl:
            frame:
                xfill True
                background "#353560"
                xpadding 20
                ypadding 15

                hbox:
                    text "Focus: " size 16 color "#888899"
                    text focus_girl.capitalize() size 16 color get_relationship_color(focus_girl)
                    text " (+50% affection)" size 14 color "#888899"

        # Hana
        use girl_detail_card("hana")

        # Yuki
        use girl_detail_card("yuki")

        # Mei
        use girl_detail_card("mei")

screen girl_detail_card(girl_id):
    """Detailed card for a single girl."""

    $ girl_data = get_character_data(girl_id)
    $ girl_name = girl_data.get("name", girl_id.capitalize())
    $ archetype = girl_data.get("archetype", "")
    $ affection = get_affection(girl_id)
    $ intimacy = get_intimacy(girl_id)
    $ tone = get_intimacy_tone(girl_id)
    $ level = get_relationship_level_name(girl_id)
    $ color = get_relationship_color(girl_id)
    $ events_count = get_events_seen_count(girl_id)

    frame:
        xfill True
        background "#252540"
        xpadding 20
        ypadding 20

        vbox:
            spacing 12

            # Header
            hbox:
                # Portrait placeholder
                frame:
                    xsize 80
                    ysize 80
                    background color
                    text girl_name[0] size 36 color "#ffffff" xalign 0.5 yalign 0.5

                null width 15

                vbox:
                    spacing 5
                    text girl_name size 24 color color
                    text archetype size 14 color "#888899"
                    text level size 14 color "#aaaaaa"

            # Affection bar
            vbox:
                spacing 5
                hbox:
                    text "Affection" size 14 color "#888899" min_width 100
                    text "[affection] / 100" size 14 color color xalign 1.0
                bar value affection range 100 xfill True ysize 14 left_bar Solid(color) right_bar Solid("#1a1a2e")

            # Intimacy bar
            vbox:
                spacing 5
                hbox:
                    text "Intimacy" size 14 color "#888899" min_width 100
                    text "[intimacy] / 100" size 14 color color xalign 1.0
                bar value intimacy range 100 xfill True ysize 14 left_bar Solid(color) right_bar Solid("#1a1a2e")

            # Tone and events
            hbox:
                spacing 30
                vbox:
                    text "Tone" size 12 color "#666688"
                    text tone.capitalize() size 14 color "#aaaaaa"
                vbox:
                    text "Events Seen" size 12 color "#666688"
                    text "[events_count]" size 14 color "#aaaaaa"

# =============================================================================
# PROGRESS TAB
# =============================================================================

screen progress_tab_content():
    """Content for the Progress/Meta tab."""

    vbox:
        spacing 15

        # Cycle info
        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 20

            vbox:
                spacing 12

                text "Current Cycle" size 20 color "#ffffff"

                hbox:
                    spacing 40

                    vbox:
                        text "Day" size 14 color "#888899"
                        text "[current_day] / 14" size 20 color "#ffffff"

                    vbox:
                        text "Cycle #" size 14 color "#888899"
                        text "[persistent.current_cycle_number]" size 20 color "#ffffff"

                # Day progress bar
                bar value current_day range 14 xfill True ysize 12 left_bar Solid("#4a4a8a") right_bar Solid("#1a1a2e")

        # Lifetime stats
        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 20

            vbox:
                spacing 12

                text "Lifetime Progress" size 20 color "#ffffff"

                hbox:
                    spacing 20

                    vbox:
                        text "Cycles" size 14 color "#888899"
                        text "[persistent.total_cycles_completed]" size 20 color "#ffdd44"

                    vbox:
                        text "Memories" size 14 color "#888899"
                        $ mem_count = len(persistent.unlocked_memories)
                        text "[mem_count]" size 20 color "#ff85a2"

                    vbox:
                        text "CGs" size 14 color "#888899"
                        $ cg_count = len(persistent.unlocked_cgs)
                        text "[cg_count]" size 20 color "#88aaff"

        # Collection preview
        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 20

            vbox:
                spacing 12

                text "Collections" size 20 color "#ffffff"

                hbox:
                    spacing 15

                    # Memories
                    frame:
                        xsize 100
                        ysize 80
                        background "#353560"

                        vbox:
                            xalign 0.5
                            yalign 0.5
                            $ mem_count = len(persistent.unlocked_memories)
                            text "[mem_count]" size 24 color "#ff85a2" xalign 0.5
                            text "Memories" size 12 color "#888899" xalign 0.5

                    # CGs
                    frame:
                        xsize 100
                        ysize 80
                        background "#353560"

                        vbox:
                            xalign 0.5
                            yalign 0.5
                            $ cg_count = len(persistent.unlocked_cgs)
                            text "[cg_count]" size 24 color "#88aaff" xalign 0.5
                            text "CGs" size 12 color "#888899" xalign 0.5

                    # Titles
                    frame:
                        xsize 100
                        ysize 80
                        background "#353560"

                        vbox:
                            xalign 0.5
                            yalign 0.5
                            $ title_count = len(persistent.unlocked_titles)
                            text "[title_count]" size 24 color "#ffdd44" xalign 0.5
                            text "Titles" size 12 color "#888899" xalign 0.5

        # Gacha info
        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 20

            vbox:
                spacing 12

                text "Gacha" size 20 color "#ffffff"

                hbox:
                    spacing 30

                    vbox:
                        text "Total Pulls" size 14 color "#888899"
                        text "[persistent.total_gacha_pulls]" size 18 color "#ffffff"

                    vbox:
                        text "Pity Counter" size 14 color "#888899"
                        text "[persistent.gacha_pity_counter]" size 18 color "#cc88ff"

# =============================================================================
# INITIALIZATION
# =============================================================================

default stats_tab = "stats"
