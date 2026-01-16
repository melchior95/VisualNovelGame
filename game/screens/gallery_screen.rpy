# SeasonsVN - Gallery Screen (Portrait View)
# Collection viewer for Memories, CGs, and Titles

# =============================================================================
# MAIN GALLERY SCREEN
# =============================================================================

screen gallery_screen():
    """Main gallery/collection screen."""

    tag menu
    modal True

    add "#1a1a2e"

    # Header with progress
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
            spacing 5

            text "Collection" size 28 color "#ffffff" xalign 0.5

            hbox:
                xalign 0.5
                spacing 15
                $ progress = get_collection_progress()
                text "Completion: [progress]%" size 16 color "#ffcc44"

    # Tab navigation
    frame:
        xalign 0.5
        ypos 110
        xfill True
        ysize 60
        background "#151528"
        xpadding 10
        ypadding 10

        hbox:
            xalign 0.5
            spacing 10

            for tab_id, tab_name in [("memories", "Memories"), ("cgs", "CGs"), ("titles", "Titles"), ("girls", "Girls")]:
                $ is_selected = (getattr(store, 'gallery_tab', 'memories') == tab_id)

                textbutton tab_name:
                    xsize 85
                    ysize 40
                    if is_selected:
                        background "#4a4a8a"
                    else:
                        background "#252540"
                    hover_background "#4a4a8a"
                    text_size 14
                    text_color "#ffffff"
                    action SetVariable("gallery_tab", tab_id)

    # Content area
    frame:
        xalign 0.5
        ypos 180
        xfill True
        ysize 980
        xpadding 15
        ypadding 15
        background None

        viewport:
            scrollbars "vertical"
            mousewheel True
            draggable True

            vbox:
                spacing 15

                if gallery_tab == "memories":
                    use gallery_memories_content
                elif gallery_tab == "cgs":
                    use gallery_cgs_content
                elif gallery_tab == "titles":
                    use gallery_titles_content
                elif gallery_tab == "girls":
                    use gallery_girls_content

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

default gallery_tab = "memories"

# =============================================================================
# MEMORIES TAB
# =============================================================================

screen gallery_memories_content():
    """Content for the Memories tab."""

    $ unlocked = get_unlocked_memories()
    $ total = get_total_memory_count()

    vbox:
        spacing 15

        # Progress header
        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 15

            hbox:
                text "Memories Collected" size 18 color "#ffffff"
                text " [len(unlocked)]/[total]" size 18 color "#ff85a2"

        # Category: Story
        text "Story Memories" size 16 color "#888899"

        for memory_id, memory in MEMORIES.items():
            if memory.get("category") == "story":
                $ is_unlocked = memory_id in persistent.unlocked_memories
                use memory_card(memory, is_unlocked)

        null height 10

        # Category: Character
        text "Character Memories" size 16 color "#888899"

        for memory_id, memory in MEMORIES.items():
            if memory.get("category") == "character":
                $ is_unlocked = memory_id in persistent.unlocked_memories
                use memory_card(memory, is_unlocked)

        null height 10

        # Category: Exploration
        text "Exploration Memories" size 16 color "#888899"

        for memory_id, memory in MEMORIES.items():
            if memory.get("category") == "exploration":
                $ is_unlocked = memory_id in persistent.unlocked_memories
                use memory_card(memory, is_unlocked)

screen memory_card(memory, is_unlocked):
    """Single memory card."""

    frame:
        xfill True
        ysize 80
        if is_unlocked:
            background "#252540"
        else:
            background "#1a1a28"
        xpadding 15
        ypadding 10

        hbox:
            spacing 15
            yalign 0.5

            # Icon based on girl
            $ girl = memory.get("girl")
            frame:
                xsize 50
                ysize 50
                if is_unlocked:
                    if girl == "hana":
                        background "#ffb347"
                    elif girl == "yuki":
                        background "#87ceeb"
                    elif girl == "mei":
                        background "#dda0dd"
                    else:
                        background "#ff85a2"
                else:
                    background "#333355"

                if is_unlocked:
                    text "★" size 24 color "#ffffff" xalign 0.5 yalign 0.5
                else:
                    text "?" size 24 color "#666688" xalign 0.5 yalign 0.5

            vbox:
                spacing 5
                if is_unlocked:
                    text memory["name"] size 16 color "#ffffff"
                    text memory["description"] size 12 color "#aaaacc"
                else:
                    text "???" size 16 color "#666688"
                    text "Not yet discovered" size 12 color "#555566"

# =============================================================================
# CGS TAB
# =============================================================================

screen gallery_cgs_content():
    """Content for the CGs tab."""

    $ unlocked = get_unlocked_cgs()
    $ total = get_total_cg_count()

    vbox:
        spacing 15

        # Progress header
        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 15

            hbox:
                text "CGs Unlocked" size 18 color "#ffffff"
                text " [len(unlocked)]/[total]" size 18 color "#88aaff"

        # Grid of CG thumbnails
        for girl_id in ["hana", "yuki", "mei"]:
            $ girl_name = girl_id.capitalize()
            $ color = get_relationship_color(girl_id)

            text "[girl_name]'s Gallery" size 16 color color

            hbox:
                spacing 10
                xalign 0.5

                for cg_id, cg in CGS.items():
                    if cg.get("girl") == girl_id:
                        $ is_unlocked = cg_id in persistent.unlocked_cgs
                        use cg_thumbnail(cg, is_unlocked)

            null height 15

screen cg_thumbnail(cg, is_unlocked):
    """CG thumbnail button."""

    button:
        xsize 100
        ysize 75
        if is_unlocked:
            background "#353560"
            hover_background "#454580"
            action Show("cg_viewer", cg=cg)
        else:
            background "#1a1a28"

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 3

            if is_unlocked:
                text "🖼" size 24 color "#88aaff" xalign 0.5
                text cg["name"][:12] size 10 color "#aaaacc" xalign 0.5
            else:
                text "🔒" size 24 color "#444466" xalign 0.5
                text "Locked" size 10 color "#555566" xalign 0.5

screen cg_viewer(cg):
    """Full screen CG viewer."""

    modal True
    add "#000000"

    # Placeholder - would show actual CG image
    frame:
        xalign 0.5
        yalign 0.4
        xsize 600
        ysize 400
        background "#252540"

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 20

            text cg["name"] size 28 color "#ffffff" xalign 0.5
            text cg["description"] size 16 color "#aaaacc" xalign 0.5
            text "(CG image would display here)" size 14 color "#666688" xalign 0.5

    # Close button
    textbutton "Close":
        xalign 0.5
        yalign 0.9
        xsize 150
        ysize 50
        background "#333355"
        hover_background "#444466"
        text_size 18
        text_color "#ffffff"
        action Hide("cg_viewer")

# =============================================================================
# TITLES TAB
# =============================================================================

screen gallery_titles_content():
    """Content for the Titles tab."""

    $ unlocked = get_unlocked_titles()
    $ total = get_total_title_count()

    vbox:
        spacing 15

        # Progress header
        frame:
            xfill True
            background "#252540"
            xpadding 20
            ypadding 15

            hbox:
                text "Titles Earned" size 18 color "#ffffff"
                text " [len(unlocked)]/[total]" size 18 color "#ffcc44"

        # All titles
        for title_id, title in TITLES.items():
            $ is_unlocked = title_id in persistent.unlocked_titles
            use title_card(title, is_unlocked)

screen title_card(title, is_unlocked):
    """Single title card."""

    frame:
        xfill True
        ysize 90
        if is_unlocked:
            background "#252540"
        else:
            background "#1a1a28"
        xpadding 15
        ypadding 12

        hbox:
            spacing 15
            yalign 0.5

            # Badge icon
            frame:
                xsize 55
                ysize 55
                if is_unlocked:
                    background "#ffcc44"
                else:
                    background "#333355"

                if is_unlocked:
                    text "🏆" size 28 xalign 0.5 yalign 0.5
                else:
                    text "🔒" size 20 color "#666688" xalign 0.5 yalign 0.5

            vbox:
                spacing 5
                if is_unlocked:
                    text title["name"] size 18 color "#ffcc44"
                    text title["description"] size 12 color "#aaaacc"
                else:
                    text "???" size 18 color "#666688"
                    text title["requirement"] size 12 color "#555566"

# =============================================================================
# GIRLS TAB
# =============================================================================

screen gallery_girls_content():
    """Content showing collection progress per girl."""

    vbox:
        spacing 20

        for girl_id in ["hana", "yuki", "mei"]:
            $ girl_data = get_character_data(girl_id)
            $ girl_name = girl_data.get("name", girl_id.capitalize())
            $ color = get_relationship_color(girl_id)
            $ progress = get_girl_collection_progress(girl_id)
            $ memories = get_memories_by_girl(girl_id)
            $ cgs = get_cgs_by_girl(girl_id)

            frame:
                xfill True
                background "#252540"
                xpadding 20
                ypadding 20

                vbox:
                    spacing 15

                    # Header
                    hbox:
                        # Portrait placeholder
                        frame:
                            xsize 70
                            ysize 70
                            background color
                            text girl_name[0] size 32 color "#ffffff" xalign 0.5 yalign 0.5

                        null width 15

                        vbox:
                            spacing 5
                            text girl_name size 24 color color
                            text girl_data.get("archetype", "") size 14 color "#888899"
                            text "Collection: [progress]%" size 14 color "#aaaacc"

                    # Progress bar
                    bar value progress range 100 xfill True ysize 12 left_bar Solid(color) right_bar Solid("#1a1a2e")

                    # Stats
                    hbox:
                        spacing 30

                        vbox:
                            text "Memories" size 12 color "#888899"
                            text "[len(memories)]" size 18 color "#ff85a2"

                        vbox:
                            text "CGs" size 12 color "#888899"
                            text "[len(cgs)]" size 18 color "#88aaff"

                        vbox:
                            text "Events" size 12 color "#888899"
                            $ events = get_events_seen_count(girl_id)
                            text "[events]" size 18 color "#88ff88"

# =============================================================================
# GALLERY ACCESS FROM MAIN MENU
# =============================================================================

screen gallery_button():
    """Gallery button for main menu."""

    textbutton "Gallery":
        xsize 200
        ysize 50
        background "#353560"
        hover_background "#454580"
        text_size 18
        text_color "#ffffff"
        action ShowMenu("gallery_screen")
