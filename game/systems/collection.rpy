# SeasonsVN - Collection System
# Memories, CGs, Titles, and meta-progression that persists across cycles

# =============================================================================
# COLLECTION DATA
# =============================================================================

init python:

    # Memory definitions - unlocked through gameplay
    MEMORIES = {
        # Story memories
        "memory_first_arrival": {
            "id": "memory_first_arrival",
            "name": "First Arrival",
            "description": "The day you first came to this town.",
            "category": "story",
            "girl": None
        },
        "memory_cycle_complete": {
            "id": "memory_cycle_complete",
            "name": "Full Circle",
            "description": "Completing your first 14-day cycle.",
            "category": "story",
            "girl": None
        },

        # Hana memories
        "memory_hana_first_run": {
            "id": "memory_hana_first_run",
            "name": "Running Start",
            "description": "Your first jog with Hana.",
            "category": "character",
            "girl": "hana"
        },
        "memory_hana_sunset": {
            "id": "memory_hana_sunset",
            "name": "Sunset View",
            "description": "Watching the sunset from Hana's secret spot.",
            "category": "character",
            "girl": "hana"
        },
        "memory_hana_heart": {
            "id": "memory_hana_heart",
            "name": "Sunshine Heart",
            "description": "Seeing the real Hana beneath the energy.",
            "category": "character",
            "girl": "hana"
        },

        # Yuki memories
        "memory_yuki_art": {
            "id": "memory_yuki_art",
            "name": "First Sketch",
            "description": "The first time Yuki showed you her art.",
            "category": "character",
            "girl": "yuki"
        },
        "memory_yuki_stars": {
            "id": "memory_yuki_stars",
            "name": "Starlit Night",
            "description": "Watching stars together in comfortable silence.",
            "category": "character",
            "girl": "yuki"
        },
        "memory_yuki_poetry": {
            "id": "memory_yuki_poetry",
            "name": "Words Unspoken",
            "description": "When Yuki shared her secret poetry.",
            "category": "character",
            "girl": "yuki"
        },

        # Mei memories
        "memory_mei_welcome": {
            "id": "memory_mei_welcome",
            "name": "Warm Welcome",
            "description": "Mei's unforgettable first greeting.",
            "category": "character",
            "girl": "mei"
        },
        "memory_mei_cooking": {
            "id": "memory_mei_cooking",
            "name": "Kitchen Warmth",
            "description": "Cooking together in Mei's apartment.",
            "category": "character",
            "girl": "mei"
        },
        "memory_mei_real": {
            "id": "memory_mei_real",
            "name": "The Real Mei",
            "description": "When Mei finally let her guard down.",
            "category": "character",
            "girl": "mei"
        },

        # Exploration memories
        "memory_secret_cafe": {
            "id": "memory_secret_cafe",
            "name": "Hidden Gem",
            "description": "Discovering the secret cafe.",
            "category": "exploration",
            "girl": None
        },
        "memory_festival_grounds": {
            "id": "memory_festival_grounds",
            "name": "Festival Dreams",
            "description": "Finding the legendary festival grounds.",
            "category": "exploration",
            "girl": None
        }
    }

    # CG definitions - special artwork unlocked through events
    CGS = {
        # Hana CGs
        "cg_hana_jogging": {
            "id": "cg_hana_jogging",
            "name": "Morning Run",
            "description": "Hana inviting you to jog together.",
            "girl": "hana",
            "image": "cg/hana_jogging.png"
        },
        "cg_hana_sunset": {
            "id": "cg_hana_sunset",
            "name": "Golden Hour",
            "description": "Watching the sunset from the hill.",
            "girl": "hana",
            "image": "cg/hana_sunset.png"
        },
        "cg_hana_ending": {
            "id": "cg_hana_ending",
            "name": "Endless Energy",
            "description": "Hana's special ending.",
            "girl": "hana",
            "image": "cg/hana_ending.png"
        },

        # Yuki CGs
        "cg_yuki_cafe": {
            "id": "cg_yuki_cafe",
            "name": "Quiet Corner",
            "description": "Yuki sketching in the cafe.",
            "girl": "yuki",
            "image": "cg/yuki_cafe.png"
        },
        "cg_yuki_stargazing": {
            "id": "cg_yuki_stargazing",
            "name": "Starlit Moment",
            "description": "Under the night sky together.",
            "girl": "yuki",
            "image": "cg/yuki_stargazing.png"
        },
        "cg_yuki_ending": {
            "id": "cg_yuki_ending",
            "name": "Gentle Soul",
            "description": "Yuki's special ending.",
            "girl": "yuki",
            "image": "cg/yuki_ending.png"
        },

        # Mei CGs
        "cg_mei_community": {
            "id": "cg_mei_community",
            "name": "Heart of the Town",
            "description": "Mei organizing an event.",
            "girl": "mei",
            "image": "cg/mei_community.png"
        },
        "cg_mei_cooking": {
            "id": "cg_mei_cooking",
            "name": "Home Cooking",
            "description": "Making dinner together.",
            "girl": "mei",
            "image": "cg/mei_cooking.png"
        },
        "cg_mei_ending": {
            "id": "cg_mei_ending",
            "name": "Warm Heart",
            "description": "Mei's special ending.",
            "girl": "mei",
            "image": "cg/mei_ending.png"
        }
    }

    # Title definitions - achievements/badges
    TITLES = {
        # Cycle titles
        "title_newcomer": {
            "id": "title_newcomer",
            "name": "Newcomer",
            "description": "Complete your first cycle.",
            "requirement": "Complete 1 cycle"
        },
        "title_regular": {
            "id": "title_regular",
            "name": "Regular",
            "description": "Complete 5 cycles.",
            "requirement": "Complete 5 cycles"
        },
        "title_veteran": {
            "id": "title_veteran",
            "name": "Veteran",
            "description": "Complete 10 cycles.",
            "requirement": "Complete 10 cycles"
        },

        # Relationship titles
        "title_hana_friend": {
            "id": "title_hana_friend",
            "name": "Hana's Friend",
            "description": "Reach max affection with Hana.",
            "requirement": "100 affection with Hana"
        },
        "title_yuki_friend": {
            "id": "title_yuki_friend",
            "name": "Yuki's Friend",
            "description": "Reach max affection with Yuki.",
            "requirement": "100 affection with Yuki"
        },
        "title_mei_friend": {
            "id": "title_mei_friend",
            "name": "Mei's Friend",
            "description": "Reach max affection with Mei.",
            "requirement": "100 affection with Mei"
        },
        "title_social_butterfly": {
            "id": "title_social_butterfly",
            "name": "Social Butterfly",
            "description": "Reach 50+ affection with all girls in one cycle.",
            "requirement": "50+ affection with all girls"
        },

        # Stat titles
        "title_athlete": {
            "id": "title_athlete",
            "name": "Athlete",
            "description": "Reach 80+ Body in a cycle.",
            "requirement": "80+ Body stat"
        },
        "title_scholar": {
            "id": "title_scholar",
            "name": "Scholar",
            "description": "Reach 80+ Mind in a cycle.",
            "requirement": "80+ Mind stat"
        },
        "title_charmer": {
            "id": "title_charmer",
            "name": "Charmer",
            "description": "Reach 80+ Heart in a cycle.",
            "requirement": "80+ Heart stat"
        },

        # Exploration titles
        "title_explorer": {
            "id": "title_explorer",
            "name": "Explorer",
            "description": "Discover 10 unique locations.",
            "requirement": "10 discoveries"
        },
        "title_lucky": {
            "id": "title_lucky",
            "name": "Lucky",
            "description": "Find a legendary discovery.",
            "requirement": "1 legendary discovery"
        }
    }

# =============================================================================
# COLLECTION FUNCTIONS
# =============================================================================

init python:

    def unlock_memory(memory_id):
        """Unlock a memory."""
        if memory_id in MEMORIES:
            add_to_persistent_set("unlocked_memories", memory_id)
            return True
        return False

    def has_memory(memory_id):
        """Check if a memory is unlocked."""
        return memory_id in persistent.unlocked_memories

    def get_unlocked_memories():
        """Get list of all unlocked memories."""
        return [MEMORIES[m] for m in persistent.unlocked_memories if m in MEMORIES]

    def get_memories_by_girl(girl_id):
        """Get memories for a specific girl."""
        all_memories = get_unlocked_memories()
        return [m for m in all_memories if m.get("girl") == girl_id]

    def get_memory_count():
        """Get count of unlocked memories."""
        return len(persistent.unlocked_memories)

    def get_total_memory_count():
        """Get total number of memories available."""
        return len(MEMORIES)

    # CG functions
    def unlock_cg(cg_id):
        """Unlock a CG."""
        if cg_id in CGS:
            add_to_persistent_set("unlocked_cgs", cg_id)
            return True
        return False

    def has_cg(cg_id):
        """Check if a CG is unlocked."""
        return cg_id in persistent.unlocked_cgs

    def get_unlocked_cgs():
        """Get list of all unlocked CGs."""
        return [CGS[c] for c in persistent.unlocked_cgs if c in CGS]

    def get_cgs_by_girl(girl_id):
        """Get CGs for a specific girl."""
        all_cgs = get_unlocked_cgs()
        return [c for c in all_cgs if c.get("girl") == girl_id]

    def get_cg_count():
        """Get count of unlocked CGs."""
        return len(persistent.unlocked_cgs)

    def get_total_cg_count():
        """Get total number of CGs available."""
        return len(CGS)

    # Title functions
    def unlock_title(title_id):
        """Unlock a title."""
        if title_id in TITLES:
            add_to_persistent_set("unlocked_titles", title_id)
            return True
        return False

    def has_title(title_id):
        """Check if a title is unlocked."""
        return title_id in persistent.unlocked_titles

    def get_unlocked_titles():
        """Get list of all unlocked titles."""
        return [TITLES[t] for t in persistent.unlocked_titles if t in TITLES]

    def get_title_count():
        """Get count of unlocked titles."""
        return len(persistent.unlocked_titles)

    def get_total_title_count():
        """Get total number of titles available."""
        return len(TITLES)

# =============================================================================
# TITLE CHECKING
# =============================================================================

init python:

    def check_and_award_titles():
        """Check all title conditions and award any earned."""
        awarded = []

        # Cycle titles
        cycles = persistent.total_cycles_completed
        if cycles >= 1 and not has_title("title_newcomer"):
            unlock_title("title_newcomer")
            awarded.append(TITLES["title_newcomer"])
        if cycles >= 5 and not has_title("title_regular"):
            unlock_title("title_regular")
            awarded.append(TITLES["title_regular"])
        if cycles >= 10 and not has_title("title_veteran"):
            unlock_title("title_veteran")
            awarded.append(TITLES["title_veteran"])

        # Stat titles (check current cycle stats)
        if stat_body >= 80 and not has_title("title_athlete"):
            unlock_title("title_athlete")
            awarded.append(TITLES["title_athlete"])
        if stat_mind >= 80 and not has_title("title_scholar"):
            unlock_title("title_scholar")
            awarded.append(TITLES["title_scholar"])
        if stat_heart >= 80 and not has_title("title_charmer"):
            unlock_title("title_charmer")
            awarded.append(TITLES["title_charmer"])

        # Relationship titles
        if hana_affection >= 100 and not has_title("title_hana_friend"):
            unlock_title("title_hana_friend")
            awarded.append(TITLES["title_hana_friend"])
        if yuki_affection >= 100 and not has_title("title_yuki_friend"):
            unlock_title("title_yuki_friend")
            awarded.append(TITLES["title_yuki_friend"])
        if mei_affection >= 100 and not has_title("title_mei_friend"):
            unlock_title("title_mei_friend")
            awarded.append(TITLES["title_mei_friend"])

        # Social butterfly
        if (hana_affection >= 50 and yuki_affection >= 50 and mei_affection >= 50
            and not has_title("title_social_butterfly")):
            unlock_title("title_social_butterfly")
            awarded.append(TITLES["title_social_butterfly"])

        return awarded

# =============================================================================
# COLLECTION PROGRESS
# =============================================================================

init python:

    def get_collection_progress():
        """Get overall collection completion percentage."""
        total = get_total_memory_count() + get_total_cg_count() + get_total_title_count()
        unlocked = get_memory_count() + get_cg_count() + get_title_count()

        if total == 0:
            return 0

        return int((unlocked / total) * 100)

    def get_girl_collection_progress(girl_id):
        """Get collection progress for a specific girl."""
        # Count girl-specific items
        girl_memories = len([m for m in MEMORIES.values() if m.get("girl") == girl_id])
        girl_cgs = len([c for c in CGS.values() if c.get("girl") == girl_id])

        unlocked_memories = len(get_memories_by_girl(girl_id))
        unlocked_cgs = len(get_cgs_by_girl(girl_id))

        total = girl_memories + girl_cgs
        unlocked = unlocked_memories + unlocked_cgs

        if total == 0:
            return 0

        return int((unlocked / total) * 100)

# =============================================================================
# COLLECTION REWARDS
# =============================================================================

init python:

    def get_collection_milestone_rewards():
        """Check if any collection milestones are reached and return rewards."""
        progress = get_collection_progress()
        rewards = []

        milestones = {
            25: {"gacha_currency": 200, "title": "Collector"},
            50: {"gacha_currency": 500, "title": "Curator"},
            75: {"gacha_currency": 1000, "title": "Archivist"},
            100: {"gacha_currency": 2000, "title": "Completionist"}
        }

        for threshold, reward in milestones.items():
            milestone_key = f"milestone_{threshold}"
            if progress >= threshold and milestone_key not in persistent.claimed_milestones:
                if not hasattr(persistent, 'claimed_milestones'):
                    persistent.claimed_milestones = set()
                persistent.claimed_milestones.add(milestone_key)
                rewards.append({"threshold": threshold, "reward": reward})

                # Apply rewards
                if "gacha_currency" in reward:
                    add_gacha_currency(reward["gacha_currency"])
                if "title" in reward:
                    unlock_title(f"title_{reward['title'].lower()}")

        return rewards

# =============================================================================
# INITIALIZATION
# =============================================================================

init python:
    if not hasattr(persistent, 'claimed_milestones'):
        persistent.claimed_milestones = set()
