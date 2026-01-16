# SeasonsVN - Game Configuration
# Ren'Py options and preferences

# =============================================================================
# BASIC CONFIGURATION
# =============================================================================

define config.name = _("SeasonsVN")
define config.version = "0.1.0"

define gui.show_name = True
define gui.about = _p("""
SeasonsVN - A Slice of Life Visual Novel

A gentle story about connection, growth, and the
quiet moments that make life meaningful.

No bad endings. No failures. Just life.
""")

define build.name = "SeasonsVN"

# =============================================================================
# SAVE/LOAD CONFIGURATION
# =============================================================================

define config.save_directory = "SeasonsVN-saves"
define config.has_autosave = True
define config.autosave_on_quit = True
define config.autosave_slots = 5

# =============================================================================
# SOUND CONFIGURATION
# =============================================================================

define config.has_sound = True
define config.has_music = True
define config.has_voice = False

define config.default_music_volume = 0.7
define config.default_sfx_volume = 0.8

# =============================================================================
# WINDOW CONFIGURATION
# =============================================================================

# Portrait mode dimensions (9:16 aspect ratio)
define config.screen_width = 720
define config.screen_height = 1280
define config.window_title = "SeasonsVN"

# Allow window resize
define config.gl_resize = True

# =============================================================================
# TRANSITIONS
# =============================================================================

define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.after_load_transition = dissolve
define config.end_game_transition = fade

# Default transition for scene changes
define config.intra_transition = dissolve

# =============================================================================
# TEXT DISPLAY
# =============================================================================

# Characters per second for text display (0 = instant)
default preferences.text_cps = 50

# Time to wait after text is fully displayed (auto mode)
default preferences.afm_time = 15

# Allow skipping unseen text
define config.allow_skipping = True

# =============================================================================
# ROLLBACK
# =============================================================================

# Allow players to rollback to earlier dialogue
define config.rollback_enabled = True
define config.hard_rollback_limit = 100
define config.rollback_length = 128

# =============================================================================
# BUILD CONFIGURATION
# =============================================================================

init python:
    # Archives to build
    build.archive("scripts", "all")
    build.archive("images", "all")

    # File classifications
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('**.rpy', None)
    build.classify('**.psd', None)
    build.classify('**.xcf', None)

    # Documentation in distribution
    build.documentation('*.html')
    build.documentation('*.txt')

# =============================================================================
# DEVELOPER MODE
# =============================================================================

# Enable developer tools in debug builds
init python:
    if config.developer:
        config.console = True
