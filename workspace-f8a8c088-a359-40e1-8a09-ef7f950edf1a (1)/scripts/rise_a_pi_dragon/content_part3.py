"""
Part III — Combat, World & Progression (Chapters 17–26)
~22 pages covering real-time combat, open world, breeding, guilds, and progression.
"""

PART_III_EXEC = ('exec_summary',
    'PART III  ·  EXECUTIVE SUMMARY',
    'Combat, World & Progression',
    'Part III covers the systems that determine whether players stay engaged past the first month: real-time action combat with skill expression, nine open-world regions worth exploring for their own sake, the pet bond system that creates emotional permanence, the breeding engine that produces rare offspring, eight dragon professions with dedicated mission trees, the master progression map, floating-island land ownership, guild warfare, seasonal events, and seven leaderboards. Together these systems produce the medium- and long-term retention loops that justify a five-year live-ops commitment.',
    [
        'Real-time action combat supports dodging, flying, ground combat, skill combos, and ultimate attacks — the design rejects auto-battler mechanics as insufficient for sustained PvP.',
        'Nine open-world regions each have unique resources, bosses, events, secrets, and rare egg drops; regions are designed to reward exploration for its own sake, not just for loot.',
        'The pet bond system records every player action and translates it into seven bond tiers from Stranger through Legend Bond, each unlocking skills, evolutions, and rare rewards.',
        'Breeding uses a DNA mixing engine with codominant, dominant, recessive, and averaged inheritance rules — strategic breeding is the primary endgame activity for the Collector persona.',
        'Eight professions (Explorer, Hunter, Guardian, Mage, Warrior, Alchemist, Engineer, Treasure Seeker) provide parallel progression vectors beyond dragon stage.',
        'Floating-island land ownership with eight building types creates a player-driven economy for resources, crafting, and guild infrastructure.',
        'Guild wars use season-based rankings with cross-server matching; guild treasury and guild dragon mechanics deepen the social loop.',
    ]
)

PART_3_BLOCKS = [
    PART_III_EXEC,

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 17 — Battle System Specification
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 17', 'Battle System Specification'),

    ('lead',
     'The battle system in RISE A PI DRAGON is real-time action combat, not turn-based or auto-battler. The studio has made this commitment deliberately and at significant engineering cost because we believe skill expression is the only sustainable basis for a long-lived PvP community. Players directly control their dragon in three-dimensional space: flying, dodging, attacking, chaining skills, and unleashing ultimate attacks. Element counters matter, but they modify damage — they do not determine outcomes. A skilled player on a poorly-matched dragon can still defeat a careless player on a perfectly-matched one.'),

    ('h2', '17.1  Combat Modes'),
    ('p',
     'The battle system supports five combat modes, each with distinct matchmaking, reward structures, and skill requirements. All modes share the same underlying combat engine — the differences are in match structure, not in mechanics.'),
    ('table',
     ['Mode', 'Format', 'Players', 'Match Duration', 'Reward Type'],
     [
        [('Arena PvP', True), '1v1 ranked', '2', '3–6 min', 'Ranked points, seasonal cosmetics'],
        [('Team PvP', True), '3v3 ranked', '6', '5–10 min', 'Ranked points, team cosmetics'],
        [('Raid Boss', True), 'Co-op PvE', '4–10', '8–15 min', 'Rare materials, eggs, gear'],
        [('Guild War', True), 'Guild vs guild', '20–50', '30 min sessions', 'Guild treasury, territory'],
        [('World Boss', True), 'Server-wide PvE', '100+', '20–40 min', 'Server-wide event rewards'],
     ],
     [0.18, 0.20, 0.13, 0.20, 0.29]),

    ('h2', '17.2  Combat Mechanics'),
    ('p',
     'The core combat loop is built on five interlocking mechanics: movement, attack, defense, skill, and ultimate. Each mechanic has a deep skill ceiling that rewards hundreds of hours of practice. The design intent is that a player who has played 1,000 hours of RISE A PI DRAGON should still find new techniques to master.'),

    ('h3', 'Movement'),
    ('p',
     'Dragons move in three-dimensional space with full six-degree-of-freedom flight. Movement is physics-based: acceleration, momentum, and turning radius all matter. A heavy Earth dragon cannot turn as quickly as a Wind dragon and must plan engagements accordingly. The flight model includes a stamina system — sustained flight drains stamina, forcing players to land or glide periodically. Skilled players use terrain and momentum to extend flight time, a technique called "thermal riding" that the studio has deliberately left in the game as a high-skill emergent behavior.'),

    ('h3', 'Attack & Defense'),
    ('p',
     'Attacks are categorized as melee (claws, bites, tail swipes), ranged (breath weapons, projectiles), and area-of-effect. Each attack has startup, active, recovery, and cooldown frames — the same fighting-game framework that has governed competitive combat for thirty years. Defense includes blocking (reduces incoming damage by 60% but drains stamina), parrying (timing-perfect block that staggers the attacker and opens a counter-attack window), and dodging (i-frame burst that avoids damage entirely if timed correctly). Parrying is the highest-skill defensive technique and the primary differentiator between competent and elite players.'),

    ('h3', 'Skills & Combos'),
    ('p',
     'Each dragon has four skill slots, populated from the 300+ skill library (Chapter 16 references the skill taxonomy). Skills are categorized as attack, defense, utility, healing, support, ultimate, passive, legendary, mythic, and cosmic. Skills can be chained into combos — specific sequences that produce bonus damage, bonus effects, or cooldown reduction. The combo system is the primary expression of player skill: a player who memorizes optimal combos for their dragon’s skill loadout will out-damage a player who uses skills randomly by 30–50%.'),

    ('h3', 'Ultimate Attacks'),
    ('p',
     'Each dragon has one ultimate attack — a high-impact, long-cooldown ability that defines the dragon’s combat identity. Ultimates charge over time and through dealing or taking damage; a fully charged ultimate is a combat-defining moment. Ultimate attacks have cinematic camera framing during their 1.5–2.5 second execution, providing both player satisfaction and a brief tactical pause. The opponent can interrupt an ultimate with a perfectly-timed stagger, but the window is tight (200ms) and the reward for interrupting is significant.'),

    ('h2', '17.3  Element Counters in Combat'),
    ('p',
     'Element counters modify damage by 1.5× (vulnerable) or 0.5× (resistant) but do not guarantee victory. A skilled Water dragon player can defeat a Fire dragon player despite the counter disadvantage by outplaying in movement, defense, and combo execution. This is critical to the design: if counters determined outcomes, PvP would devolve into rock-paper-scissors lineup checking. The studio has tuned the counter math so that an equally-skilled player wins 70% of matches when countering, 30% when countered — enough to matter, not enough to decide.'),

    ('h2', '17.4  Matchmaking Algorithm'),
    ('p',
     'Matchmaking uses a modified Elo system with dragon-rarity adjustment. The base Elo measures player skill across all matches; the rarity adjustment ensures that new players with rare dragons are not matched against veteran players with common dragons of equivalent combat power. The system also accounts for element matchups in team modes, attempting to balance team element composition so neither side has a hard counter advantage.'),
    ('table',
     ['Player Skill Tier', 'Elo Range', 'Matchmaking Window', 'Seasonal Reset'],
     [
        [('Bronze', True), '0–999', '±100 Elo', 'Reset to 0'],
        [('Silver', True), '1000–1499', '±100 Elo', 'Reset to 1000'],
        [('Gold', True), '1500–1999', '±75 Elo', 'Reset to 1500'],
        [('Platinum', True), '2000–2499', '±75 Elo', 'Reset to 2000'],
        [('Diamond', True), '2500–2999', '±50 Elo', 'Reset to 2500'],
        [('Mythic', True), '3000–3999', '±50 Elo', 'Reset to 3000'],
        [('Celestial', True), '4000+', '±25 Elo', 'Reset to 4000'],
     ],
     [0.22, 0.18, 0.25, 0.35]),

    ('h2', '17.5  Combat Stats Block'),
    ('p',
     'Every dragon has a base stats block derived from DNA, modified by training, food, mood, bond, and equipment. The full stats block is shown in the dragon detail screen and is the primary reference for competitive players evaluating their roster.'),
    ('table',
     ['Stat', 'Range', 'Affects'],
     [
        [('HP', True), '1,000–100,000', 'Damage sustained before defeat'],
        [('Attack', True), '100–5,000', 'Outgoing damage multiplier'],
        [('Defense', True), '100–5,000', 'Incoming damage reduction'],
        [('Speed', True), '100–1,000', 'Movement and attack speed'],
        [('Crit Chance', True), '5%–50%', 'Probability of critical hit'],
        [('Crit Damage', True), '150%–400%', 'Critical hit damage multiplier'],
        [('Skill Power', True), '100–2,000', 'Skill damage multiplier'],
        [('Cooldown Reduction', True), '0%–40%', 'Skill cooldown reduction'],
        [('Stamina', True), '100–1,000', 'Flight and dodge resource'],
        [('Element Mastery', True), '0–100', 'Element-specific damage bonus'],
     ],
     [0.22, 0.22, 0.56]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 18 — Open World Design
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 18', 'Open World Design'),

    ('lead',
     'The open world of RISE A PI DRAGON consists of nine regions, each with its own visual identity, resource economy, native dragon populations, boss encounters, hidden secrets, and rare egg drops. Regions are designed to be intrinsically rewarding to explore — the act of flying through the Sky Islands at sunset should be enjoyable for its own sake, not just a means to a reward token. This commitment to environmental art is what separates the AAA ambition of RISE A PI DRAGON from the typical Web3 game where the world is a thin menu between battles.'),

    ('h2', '18.1  Region Map'),

    ('table',
     ['#', 'Region', 'Element', 'Danger Level', 'Player Gate', 'Boss'],
     [
        [('1', True), 'Fire Volcano', 'Fire', 'Medium', 'Stage 4+', 'Magma Sovereign Ignis'],
        [('2', True), 'Frozen Kingdom', 'Ice', 'High', 'Stage 5+', 'Frost Empress Helya'],
        [('3', True), 'Sky Islands', 'Wind', 'Low', 'Stage 4+', 'Stormlord Zephyr'],
        [('4', True), 'Ancient Forest', 'Nature', 'Medium', 'Stage 4+', 'Verdant Mother Sylvana'],
        [('5', True), 'Shadow Realm', 'Shadow', 'Very High', 'Stage 6+', 'Voidwalker Nyx'],
        [('6', True), 'Crystal Desert', 'Metal', 'High', 'Stage 5+', 'Adamant King Khrysos'],
        [('7', True), 'Ocean Empire', 'Water', 'High', 'Stage 5+', 'Leviathan Sovereign Maris'],
        [('8', True), 'Void Dimension', 'Void', 'Extreme', 'Stage 7+', 'The Unmaking'],
        [('9', True), 'Cosmic Gate', 'Cosmic', 'Mythic', 'Stage 8+', 'Celestial Warden Aurael'],
     ],
     [0.05, 0.20, 0.10, 0.13, 0.12, 0.40]),

    ('h2', '18.2  Region Content Per Region'),
    ('p',
     'Each region is built from the same content template, ensuring consistent depth across all nine regions. The template includes the content categories below. Total content per region: 40–60 hours of intended gameplay, scaled for the target danger level.'),
    ('bullets', [
        '<b>Main storyline quests.</b> 8–12 narrative quests per region introducing the region’s lore, key NPCs, and major boss.',
        '<b>Side quests.</b> 20–30 optional quests providing lore depth, rare materials, and cosmetic rewards.',
        '<b>Resource nodes.</b> Element-specific gatherable materials used in feeding, crafting, and alchemy.',
        '<b>Native dragon populations.</b> Wild dragons of the region’s element that can be battled, observed, or rarely tamed.',
        '<b>Hidden secrets.</b> 10–15 hidden locations (caves, ruins, shrines) with rare loot or lore revelations.',
        '<b>Rare egg drops.</b> Each region has a 0.1%–1% chance per exploration hour of dropping an egg of the region’s element.',
        '<b>World bosses.</b> One region boss encountered through narrative; respawns weekly for repeat challenges.',
        '<b>Dynamic events.</b> 4–8 rotating events that trigger based on player activity, time of day, or season.',
    ]),

    ('h2', '18.3  Region Spotlight — Fire Volcano'),
    ('p',
     'Fire Volcano is the first region most players explore, gated only at Stage 4 (Baby Dragon). It serves as the tutorial-by-environment for the open-world system. The region consists of a central active volcano surrounded by lava flows, ash plains, obsidian cliffs, and hidden geothermal caves. The color script emphasizes ember orange (#C2410C) and gold (#FBBF24) with low-angle warm lighting from below — the player should feel the heat through the screen. The native dragon population consists of low-level Fire dragons that can be battled for XP but not tamed (taming is a Stage 7+ Ancient Dragon ability).'),
    ('p',
     'The main storyline introduces Ember, a young Fire dragon NPC whose egg was stolen by the Magma Sovereign Ignis (the region boss). The player accompanies Ember through twelve quests culminating in the boss encounter. Defeating Ignis rewards the player with the Phoenix Feather — a single-use evolution catalyst required for the Solar Phoenix Dragon path. This is one of only three sources of Phoenix Feathers in the entire game, making Fire Volcano a strategically important region even for high-stage players.'),

    ('h2', '18.4  Region Spotlight — Cosmic Gate'),
    ('p',
     'Cosmic Gate is the final region, gated at Stage 8 (Legendary Dragon). Only dragons of Legendary stage or higher can enter; lower-stage dragons are physically repelled by the gate. The region exists at the boundary between the material world and the cosmic plane — the visual style abandons earthly references entirely. There is no ground; players walk on platforms of solidified starlight. There is no sky; the player is suspended in a nebula. The lighting is omnidirectional, sourced from stars and nebulae in all directions. The color script is dominated by deep cosmic violet (#0B0420) with gold (#FBBF24) and violet (#8B5CF6) accents.'),
    ('p',
     'The Cosmic Gate is the only source of Cosmic Dust, Quantum Cores, and Galaxy Cores — the rare materials required for mythic-tier mutations and Cosmic Ascension. It is also the only region where Cosmic-element dragons can be encountered in the wild, though they cannot be tamed (Cosmic dragons can only be obtained through breeding or ascension). The region boss, Celestial Warden Aurael, is the most challenging encounter in the base game — defeating her is a precondition for the Celestial Ascension ritual. She respawns monthly, and the server-wide first kill of each month receives a unique cosmetic.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 19 — Pet Bond System
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 19', 'Pet Bond System'),

    ('lead',
     'The pet bond system is the emotional engine of RISE A PI DRAGON. Every interaction between player and dragon is logged and contributes to a permanent bond score that progresses through seven tiers from Stranger to Legend Bond. Bond tier unlocks skills, evolution paths, special animations, and rare reward eligibility. A dragon at Legend Bond is mechanically more capable than the same dragon at Stranger — but more importantly, it is emotionally irreplaceable, which serves both retention and the ownership pillar.'),

    ('h2', '19.1  The Seven Bond Tiers'),
    ('table',
     ['Tier', 'Bond Score', 'Unlocks', 'Time to Reach (typical)'],
     [
        [('Stranger', True), '0–999', 'Basic feeding, basic training, exploration', 'Starting state'],
        [('Friend', True), '1,000–4,999', 'Personality system reveals, first skill slot', '3–7 days'],
        [('Partner', True), '5,000–14,999', 'Combat tutorial, PvP unlocked, second skill slot', '2–3 weeks'],
        [('Trusted', True), '15,000–39,999', 'Breeding eligibility, third skill slot, land expansion', '1–2 months'],
        [('Companion', True), '40,000–99,999', 'Mutation slot activation, fourth skill slot, raids', '3–5 months'],
        [('Soul Bond', True), '100,000–249,999', 'Mythic evolution paths, fifth skill slot, guild leadership', '6–12 months'],
        [('Legend Bond', True), '250,000+', 'Cosmic Ascension eligibility, all slots unlocked, prestige cosmetics', '12+ months'],
     ],
     [0.16, 0.16, 0.48, 0.20]),

    ('h2', '19.2  Bond Score Sources'),
    ('p',
     'Bond score accrues from many player actions, with weightings tuned to reward engaged play without making bond grindable. The system deliberately rewards variety — players who only feed earn less bond than players who feed, train, explore, and battle in balanced proportion. This design prevents the "minimum viable bond grind" pattern that undermines engagement in less carefully-tuned games.'),
    ('table',
     ['Action', 'Bond Gain', 'Daily Cap'],
     [
        [('Feed dragon (any food)', True), '+5 per feed', '5 feeds'],
        [('Feed dragon favorite food', True), '+15 per feed', '2 feeds'],
        [('Complete training session', True), '+20 per session', '3 sessions'],
        [('Win PvP match', True), '+30 per win', '5 matches'],
        [('Lose PvP match', True), '+10 per loss', '5 matches'],
        [('Win raid boss encounter', True), '+50 per kill', '2 kills'],
        [('Explore new region (first time)', True), '+100 per region', 'Once per region'],
        [('Explore any region (subsequent)', True), '+10 per hour', '3 hours'],
        [('Breed successfully', True), '+200 per breeding', '1 per breeding cooldown'],
        [('Complete quest', True), '+15–100 per quest', 'No cap'],
        [('Pet dragon (interaction)', True), '+1 per pet', '10 pets'],
        [('Talk to dragon (interaction)', True), '+2 per conversation', '5 conversations'],
        [('Skip day entirely (no login)', True), '−50 per day', 'No cap (decay)'],
     ],
     [0.42, 0.22, 0.36]),

    ('h2', '19.3  Dragon Memory'),
    ('p',
     'Each dragon maintains a permanent memory log accessible from the dragon detail screen. The log records significant events: when the dragon hatched, every evolution, every boss defeated, every PvP match outcome, every mutation activation, every breeding, every region visited for the first time. The log is also viewable by other players through the marketplace listing — prospective buyers can review a dragon’s history before purchase. This memory permanence is what makes a dragon feel like a real companion with a shared history rather than a disposable stat block.'),

    ('h2', '19.4  Bond Decay and Recovery'),
    ('p',
     'Bond decays at 50 points per day when the player does not log in. After 14 days of no login, decay accelerates to 100 points per day. After 30 days, decay stabilizes at 100 points per day indefinitely. A dragon at Legend Bond (250,000+) would take approximately 7 years of total neglect to fall below Companion tier — the design intent is that even lapsed players do not lose meaningful progress. When a lapsed player returns, bond recovery is accelerated by 3× for the first week, helping them re-establish engagement quickly.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 20 — Dragon Breeding
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 20', 'Dragon Breeding'),

    ('lead',
     'Breeding is the primary endgame activity for the Collector persona and the primary engine of the dragon marketplace economy. Two adult-stage dragons can be bred to produce an egg whose DNA is generated through a deterministic-but-randomized inheritance process. The inheritance rules — dominant, codominant, recessive, averaged, and chance-based — are documented in Chapter 9; this chapter covers the breeding mechanics, cooldowns, generation depth caps, and rare-combination outcomes.'),

    ('h2', '20.1  Breeding Mechanics'),
    ('p',
     'To initiate breeding, the player must own two adult-stage (Stage 6+) dragons of compatible types and pay a breeding fee in Dragon Essence (the secondary currency). The two parents are sent to the Breeding Sanctuary building on the player’s land, where they remain for a 24-hour breeding window. After the window, an egg is produced and added to the player’s inventory. The egg can be incubated normally (per Chapter 8) or sold on the marketplace as an un-incubated egg.'),

    ('table',
     ['Breeding Parameter', 'Value', 'Notes'],
     [
        [('Minimum parent stage', True), 'Stage 6 (Adult)', 'Both parents must be Adult or higher'],
        [('Breeding fee', True), '500 Dragon Essence', 'Per breeding; sinks currency from economy'],
        [('Breeding duration', True), '24 hours', 'Real-time cooldown; cannot be skipped'],
        [('Parent cooldown', True), '7 days per parent', 'Each parent cannot breed again for 7 days'],
        [('Generation depth cap', True), 'Generation 7', 'Offspring of Gen-7 parents cannot breed'],
        [('Egg rarity floor', True), 'Average of parents − 1 tier', 'Egg cannot be more than 1 tier below parent average'],
        [('Egg rarity ceiling', True), 'Average of parents + 2 tiers', 'Egg can be up to 2 tiers above parent average (lucky roll)'],
        [('Mutation inheritance', True), '10% per active mutation slot', 'Per parent; per slot'],
     ],
     [0.32, 0.32, 0.36]),

    ('h2', '20.2  Generation Depth Cap'),
    ('p',
     'The generation depth cap prevents infinite breeding loops that would inflate dragon supply. Each breeding produces offspring one generation deeper than the deeper parent. A dragon bred from a Gen-3 parent and a Gen-5 parent produces Gen-6 offspring. Generation-7 dragons cannot breed — they are "bloodline exhausted" and receive a cosmetic indicator marking their final-generation status. This cap creates a natural sink for older dragons and ensures that the breeding economy requires constant influx of new base-generation dragons from egg hatching.'),

    ('h2', '20.3  Rare Combination Outcomes'),
    ('p',
     'Certain breeding combinations produce special offspring that cannot be obtained through any other means. These rare combinations are documented in the studio breeding wiki; below are four examples that the design team has prioritized for the launch version.'),
    ('table',
     ['Combination', 'Offspring', 'Probability', 'Rarity'],
     [
        [('Cosmic + Cosmic (both Gen-7)', True), 'Celestial Egg', '0.5%', 'Mythic'],
        [('Fire + Water (Gen-5+, bond ≥ Soul Bond)', True), 'Steam Dragon (hybrid)', '15%', 'Epic'],
        [('Shadow + Light (Gen-6+, bond ≥ Companion)', True), 'Eclipse Dragon', '3%', 'Legendary'],
        [('Dual-Head + Galaxy Body (both mutations active)', True), 'Twin Galaxy Dragon', '0.1%', 'Mythic'],
     ],
     [0.34, 0.26, 0.14, 0.26]),

    ('h2', '20.4  Breeding Sanctuary Building'),
    ('p',
     'The Breeding Sanctuary is a land building unlocked at land level 5. Higher-level sanctuaries provide breeding bonuses: reduced breeding fees, reduced parent cooldowns, increased mutation inheritance chance, and access to special breeding modes (e.g., Triple Parent Breeding at level 10, allowing three dragons to contribute DNA to a single offspring with significantly elevated mutation rates).'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 21 — Dragon Professions
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 21', 'Dragon Professions'),

    ('lead',
     'Eight dragon professions provide parallel progression vectors beyond the dragon-stage system. Each profession unlocks dedicated mission trees, profession-specific XP, and profession-exclusive rewards. A dragon can hold one profession at a time; switching professions costs Dragon Essence and resets profession XP. The profession system allows players to specialize their dragons for specific economic roles — a Treasure Seeker dragon generates more marketplace-value per hour than a combat-specialized dragon, but a Warrior dragon is more effective in guild wars.'),

    ('h2', '21.1  The Eight Professions'),
    ('table',
     ['Profession', 'Mission Type', 'Primary Reward', 'Best For'],
     [
        [('Explorer', True), 'Region exploration, mapping', 'Cosmetic gear, rare eggs', 'Discovery-driven players'],
        [('Hunter', True), 'Bounty hunting, creature tracking', 'Meat/protein food, combat XP', 'PvE-focused players'],
        [('Guardian', True), 'Defense missions, escort quests', 'Defensive gear, defense XP', 'Tank-build players'],
        [('Mage', True), 'Spell research, arcane quests', 'Magic catalysts, skill scrolls', 'Magic-build players'],
        [('Warrior', True), 'Combat tournaments, ranked PvP', 'Combat gear, strength XP', 'PvP-focused players'],
        [('Alchemist', True), 'Recipe discovery, material refining', 'Potions, recipes, ingredients', 'Crafting-focused players'],
        [('Engineer', True), 'Building construction, gadget creation', 'Building materials, gadgets', 'Land-focused players'],
        [('Treasure Seeker', True), 'Treasure hunts, rare-item searches', 'Rare items, gold, PI tokens', 'Economy-focused players'],
     ],
     [0.20, 0.30, 0.32, 0.18]),

    ('h2', '21.2  Profession XP and Levels'),
    ('p',
     'Each profession has 50 levels, with each level requiring more XP than the last (1.4× per level). Profession XP is earned by completing profession missions; the more difficult the mission, the more XP earned. Profession level gates access to higher-tier missions and unlocks profession-specific bonuses. For example, a Level 25 Treasure Seeker has +25% rare-item find rate; a Level 50 Treasure Seeker has +50% rare-item find rate plus access to the "Treasure Vault" — a special mission that can yield exceptional rewards once per week.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 22 — Progression System (Master Map)
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 22', 'Progression System — Master Map'),

    ('lead',
     'The progression system in RISE A PI DRAGON is intentionally multi-vector. Rather than a single linear XP bar, players progress simultaneously along dragon-stage, player-account-level, bond-level, profession-level, training-discipline-level, region-completion, and PvP-rank vectors. This multi-vector design ensures that players always have multiple meaningful goals to pursue, preventing the "stuck at level 47" burnout that single-vector progression systems produce.'),

    ('h2', '22.1  Progression Vectors'),
    ('table',
     ['Vector', 'Range', 'Source', 'Reward Type'],
     [
        [('Dragon Stage', True), '1–10', 'Time + bond + care', 'Stat growth, ability unlocks'],
        [('Player Account Level', True), '1–100', 'All activities (slow trickle)', 'Cosmetics, energy capacity, currency bonuses'],
        [('Bond Level', True), '7 tiers', 'Sustained interaction', 'Skill slots, evolution eligibility, mutations'],
        [('Profession Level', True), '1–50', 'Profession missions', 'Profession bonuses, exclusive rewards'],
        [('Training Discipline Level', True), '1–100', 'Training mini-games', 'Stat growth in specific stat'],
        [('Region Completion', True), '0–100% per region', 'Quests, exploration, secrets', 'Region cosmetics, fast travel'],
        [('PvP Rank', True), 'Bronze–Celestial', 'Ranked matches', 'Seasonal cosmetics, leaderboard position'],
        [('Guild Rank', True), 'Recruit–Sovereign', 'Guild contributions', 'Guild treasury access, leadership roles'],
        [('Collection Completion', True), '0–100% Pokédex', 'Unique dragons owned', 'Collection cosmetics, prestige titles'],
     ],
     [0.22, 0.18, 0.30, 0.30]),

    ('h2', '22.2  Parallel Progression Example'),
    ('p',
     'To illustrate how the multi-vector system works in practice, consider a player who has been playing for 90 days. They might have a Stage 6 (Adult) dragon at Companion bond, profession Level 18 Treasure Seeker, training disciplines averaging Level 35, 60% region completion across all nine regions, Gold III PvP rank, Guild Rank Captain, and 12% collection completion. Each of these vectors has independent progress and independent next milestones. The player can choose to focus on PvP rank, profession leveling, region completion, or collection building — whichever feels most engaging that day. The system never forces a single path.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 23 — Land System
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 23', 'Land System'),

    ('lead',
     'Every player owns a floating island — their personal land plot in the sky. The island starts small (50×50 meters) and can be expanded through ten levels up to 500×500 meters. Eight building types can be constructed on the land, each providing unique gameplay functions. Land is itself an NFT, tradeable on the marketplace, and represents one of the most economically significant asset classes in the game.'),

    ('h2', '23.1  The Eight Building Types'),
    ('table',
     ['Building', 'Unlock Level', 'Function', 'Upgrade Path'],
     [
        [('Nest', True), '1', 'Egg incubation, baby-dragon housing', '10 levels (capacity + speed)'],
        [('Training Ground', True), '1', 'All training disciplines', '10 levels (sessions + bonus)'],
        [('Alchemy Lab', True), '3', 'Recipe cooking, material refining', '10 levels (recipes + speed)'],
        [('Dragon Sanctuary', True), '4', 'Adult-dragon housing, mood recovery', '10 levels (capacity + mood)'],
        [('Forge', True), '5', 'Equipment crafting, gear upgrades', '10 levels (gear tier + speed)'],
        [('Guild Hall', True), '6', 'Guild membership, guild activities', '10 levels (guild size + perks)'],
        [('Research Center', True), '7', 'Tech-tree research, passive bonuses', '10 levels (research speed + slots)'],
        [('Portal Tower', True), '8', 'Fast travel to regions, event portals', '10 levels (destinations + cooldown)'],
     ],
     [0.20, 0.12, 0.40, 0.28]),

    ('h2', '23.2  Land Expansion and Customization'),
    ('p',
     'Land expansion uses a "land deed" system. Each deed expands the island by a fixed amount (50×50 meters per deed). Deeds are purchased with Ancient Crystal (the third currency, premium) or earned through specific high-level achievements. Land customization is cosmetic-only and monetized through the cosmetics shop — players can purchase terrain themes (forest, desert, crystal, cosmic, etc.), building skins, weather effects, and ambient creatures. This is a major revenue line documented in Chapter 42.'),

    ('h2', '23.3  Land NFT Model'),
    ('p',
     'Each land plot is minted as an NFT on the Pi Network chain. The NFT metadata includes plot size, building inventory, upgrade level, customization state, and geographic coordinates (which determine region-affinity bonuses — a land plot positioned in the Sky Islands zone receives wind-element bonuses). Land NFTs are tradeable on the marketplace; prices are expected to range from $50 (basic plot, level 1) to $50,000+ (max-level plot in premium location with rare customizations).'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 24 — Guild System
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 24', 'Guild System'),

    ('lead',
     'Guilds are the social backbone of RISE A PI DRAGON. A guild is a player-formed organization of up to 50 members, with shared treasury, shared guild hall, shared guild dragons, and shared seasonal goals. Guilds compete in weekly guild wars, monthly guild tournaments, and seasonal guild leaderboards. The guild system is designed to convert solo players into socially-committed players — a player who joins a guild in their first month retains at 2.5× the rate of a player who remains solo.'),

    ('h2', '24.1  Guild Levels and Ranks'),
    ('table',
     ['Guild Level', 'Members', 'Treasury Cap', 'Perks'],
     [
        [('1 — Founding', True), '10', '10K DE', 'Basic guild hall, guild chat'],
        [('3 — Established', True), '20', '50K DE', 'Guild quests, guild bank'],
        [('5 — Renowned', True), '30', '200K DE', 'Guild raids, guild cosmetics'],
        [('7 — Influential', True), '40', '1M DE', 'Guild wars, territory claims'],
        [('10 — Legendary', True), '50', '5M DE', 'Guild ascension, server-wide buffs'],
     ],
     [0.20, 0.10, 0.18, 0.52]),

    ('h2', '24.2  Guild Dragons'),
    ('p',
     'Each guild can designate up to three "Guild Dragons" — adult-stage dragons contributed by members that become permanent guild assets. Guild dragons cannot be sold or transferred; they live in the guild hall and can be used by any guild member in guild activities. Contributing a dragon to the guild is a significant sacrifice that elevates the contributor to guild-elder status. Guild dragons accumulate their own bond with the guild as a whole, unlocking guild-wide bonuses as bond increases.'),

    ('h2', '24.3  Guild Wars'),
    ('p',
     'Guild wars are weekly events in which two guilds of equivalent level compete across multiple combat formats over 30-minute sessions. Wars use cross-server matchmaking to ensure competitive balance. The winning guild receives treasury deposits, seasonal ranking points, and exclusive cosmetics. The losing guild receives a smaller participation reward. Wars are scheduled by guild leaders and require 10–50 participating members per side.'),

    ('h2', '24.4  Guild Treasury and Diplomacy'),
    ('p',
     'The guild treasury holds shared resources contributed by members: currency, materials, eggs, and gear. Treasury access is governed by member rank: recruits can deposit but not withdraw, members can withdraw limited amounts with officer approval, officers can withdraw standard amounts, and the guild leader has full access. Guilds can also form diplomatic relationships — alliances, non-aggression pacts, or rivalries — with other guilds. Diplomacy affects matchmaking (allied guilds cannot be matched against each other in guild wars) and unlocks special alliance-only events.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 25 — Seasonal Events
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 25', 'Seasonal Events'),

    ('lead',
     'Five flagship seasonal events anchor the live-ops calendar of RISE A PI DRAGON. Each event runs for 2–4 weeks, introduces unique gameplay mechanics, and offers exclusive rewards that cannot be obtained outside the event window. Events are designed to serve all four player personas — there is always a PvP track, a PvE track, a collection track, and a social track within each event.'),

    ('h2', '25.1  The Five Flagship Events'),
    ('table',
     ['Event', 'Schedule', 'Theme', 'Signature Mechanic'],
     [
        [('Dragon Festival', True), 'Quarterly (Mar/Jun/Sep/Dec)', 'Celebration, color, community', 'Multiplayer parade through regions'],
        [('Celestial Eclipse', True), 'Twice yearly (Apr/Oct)', 'Cosmic alignment, mystery', 'Two-element hybrid event eggs'],
        [('Void Invasion', True), 'Yearly (Aug)', 'Defense, urgency, server-wide', 'Server-wide boss defense waves'],
        [('Ancient Awakening', True), 'Yearly (Feb)', 'Lore revelation, ancient dragons', 'Time-limited ancient dragon taming'],
        [('Cosmic Storm', True), 'Yearly (Nov)', 'Chaos, mutation surge, prestige', '10× mutation activation rates'],
     ],
     [0.24, 0.20, 0.30, 0.26]),

    ('h2', '25.2  Event Design Template'),
    ('p',
     'Each event follows the same content template to ensure consistent quality and predictable production effort. The template includes the content categories below. Total event content: 8–15 hours of unique gameplay, plus repeatable activities throughout the event window.'),
    ('bullets', [
        '<b>Event narrative.</b> 5–8 story quests introducing the event premise and concluding with a unique reward.',
        '<b>Event currency.</b> A special token earned through event activities, spent at the event vendor for exclusive items.',
        '<b>Daily event activities.</b> Repeatable activities (15–30 minutes each) that reward event currency and contribute to a personal progression track.',
        '<b>Server-wide goal.</b> A collective progress bar that all server members contribute to; reaching milestones unlocks server-wide rewards.',
        '<b>Event boss.</b> A unique boss encounter available only during the event window, with exclusive loot table.',
        '<b>Event cosmetics.</b> 3–5 cosmetic items (dragon skins, nest themes, etc.) available only during the event.',
        '<b>Event leaderboard.</b> A temporary leaderboard tracking event-specific accomplishments, with top-100 rewards.',
    ]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 26 — Leaderboards
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 26', 'Leaderboards'),

    ('lead',
     'Seven leaderboard categories provide competitive recognition for players across different play styles. Leaderboards reset monthly, with top performers receiving exclusive cosmetics and currency rewards. The leaderboard system is integrated with the in-game social feed, allowing players to follow their friends’ rankings and celebrate milestones.'),

    ('h2', '26.1  The Seven Leaderboards'),
    ('table',
     ['Leaderboard', 'Scoring Formula', 'Reset Cadence', 'Top-100 Reward'],
     [
        [('Top Dragon', True), 'Dragon stage + bond + mutations + PvP rank', 'Monthly', 'Exclusive skin, 5K Ancient Crystal'],
        [('Top Breeder', True), 'Successful breeds + rare offspring + mutation inheritances', 'Monthly', 'Breeding bonuses, 3K Ancient Crystal'],
        [('Top PvP', True), 'Elo rating across Arena and Team PvP', 'Monthly', 'Cosmetic aura, 5K Ancient Crystal'],
        [('Top Guild', True), 'Guild war wins + tournament placements + treasury', 'Monthly', 'Guild cosmetics, 50K DE to treasury'],
        [('Top Explorer', True), 'Region completion + secrets discovered + rare egg finds', 'Monthly', 'Explorer cosmetic set, 3K Ancient Crystal'],
        [('Top Collector', True), 'Unique dragons owned + Pokédex completion %', 'Monthly', 'Collector title, 3K Ancient Crystal'],
        [('Top Wealth', True), 'Marketplace GMV + asset valuation (computed)', 'Monthly', 'Wealth cosmetic, 5K Ancient Crystal'],
     ],
     [0.20, 0.40, 0.16, 0.24]),

    ('h2', '26.2  Scoring Transparency'),
    ('p',
     'All leaderboard scoring formulas are public and visible in the game UI. Players can see exactly how their score is calculated and what actions would increase it. This transparency is critical for competitive integrity — opaque scoring systems breed accusations of favoritism and erode community trust. The studio commits to publishing scoring formula changes 30 days before they take effect, giving players time to adjust strategies.'),
]
