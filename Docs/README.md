# SeasonsVN Documentation

Welcome to the SeasonsVN documentation. This folder contains comprehensive design and technical documentation for the project.

## Documentation Structure

```
docs/
├── README.md                    # This file
├── design/                      # Game Design Documentation
│   ├── game_overview.md         # Core game concept and philosophy
│   ├── characters.md            # Character profiles and writing guides
│   └── narrative_design.md      # Story structure and themes
│
└── technical/                   # Technical Specifications
    ├── time_system.md           # Day/phase/cycle management
    ├── resource_system.md       # AP, Energy, Stress, Money
    ├── stat_system.md           # Body, Mind, Heart stats
    ├── relationship_system.md   # Affection, Intimacy, Tone
    ├── action_system.md         # Player actions and effects
    ├── event_system.md          # Event scheduling and triggers
    ├── exploration_system.md    # Exploration and discoveries
    ├── gacha_system.md          # Memory collection system
    ├── collection_system.md     # Meta-progression and unlocks
    └── ui_screens.md            # Screen specifications
```

## Quick Links

### Design Documents
- [Game Overview](design/game_overview.md) - Start here to understand the project
- [Characters](design/characters.md) - Character profiles and writing guidelines
- [Narrative Design](design/narrative_design.md) - Story structure and themes

### Technical Specifications
- [Time System](technical/time_system.md) - How days and cycles work
- [Resource System](technical/resource_system.md) - AP, Energy, Stress, Money
- [Stat System](technical/stat_system.md) - Body, Mind, Heart mechanics
- [Relationship System](technical/relationship_system.md) - Romance mechanics
- [Action System](technical/action_system.md) - Player actions
- [Event System](technical/event_system.md) - Event scheduling
- [Exploration System](technical/exploration_system.md) - Discovery mechanics
- [Gacha System](technical/gacha_system.md) - Collection mechanics
- [Collection System](technical/collection_system.md) - Meta-progression
- [UI Screens](technical/ui_screens.md) - Screen specifications

## Key Concepts

### The 14-Day Cycle
The game runs in 14-day cycles. Each day has 4 phases:
1. **Start of Day** - Morning events, daily setup
2. **Action** - Player performs actions using AP
3. **Resolution** - Day summary, evening events
4. **End of Day** - Night, recovery, transition

### No Fail States
Every path leads to a gentle ending. There are no "bad ends" - only different experiences based on player choices.

### Persistence Model
- **Resets Each Cycle**: Stats, relationships, resources, events seen
- **Persists Forever**: Memories, CGs, titles, gacha items, cycle count

## Contributing to Documentation

When updating documentation:
1. Keep language clear and concise
2. Include code examples where helpful
3. Update the README if adding new documents
4. Cross-reference related systems
