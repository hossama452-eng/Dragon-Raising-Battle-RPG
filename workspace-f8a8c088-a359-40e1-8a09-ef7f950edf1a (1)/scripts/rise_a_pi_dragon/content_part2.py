"""
Part II — Core Gameplay Systems (Chapters 7–16)
~28 pages — the largest part, covering all core raising & progression systems.
"""

PART_II_EXEC = ('exec_summary',
    'PART II  ·  EXECUTIVE SUMMARY',
    'Core Gameplay Systems',
    'Part II is the heart of the GDD: ten chapters covering the player journey from Pi Egg through Celestial Dragon, the procedural DNA engine that makes every dragon unique, the twelve-element combat counter system, personality and mood modeling, food and training mechanics, branching evolution trees, the mutation lottery, and the 300+ skill library. Together these systems produce the moment-to-moment gameplay that determines whether a player stays for a week or for five years.',
    [
        'The ten-stage player journey is the spine of the game — every retention metric is measured against stage-progression speed.',
        'DNA encoding format (e.g. FIR-DRK-WNG03-HRN05-MUT12) produces >10^18 unique elite combinations, making duplicates statistically impossible.',
        'Twelve elements with 66 hybrid combinations produce a deep counter wheel that drives combat strategy and breeding decisions.',
        'Personality (10 types) and mood (8 states) are dynamic systems — they shift with player behavior and directly affect combat performance.',
        'Evolution trees are branching, not linear — a baby fire dragon can become five different adult forms depending on choices, care, and rare items.',
        'Mutations range from 0.01% to 5% probability based on DNA and player actions; the rarest mutations define endgame dragon valuations.',
        'The 300+ skill library is divided into 10 categories (attack, defense, utility, healing, support, ultimate, passive, legendary, mythic, cosmic) with strict rarity-gated access.',
    ]
)

PART_2_BLOCKS = [
    PART_II_EXEC,

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 7 — Player Journey (10 Stages)
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 07', 'Player Journey — The Ten Stages'),

    ('lead',
     'The player journey in RISE A PI DRAGON is structured as ten sequential dragon-growth stages, each gated by specific gameplay milestones, time investments, and bond-level requirements. The stages are not arbitrary level numbers — they are emotionally meaningful life events, each with its own narrative weight, visual transformation, and gameplay unlock. A player who reaches Stage 10 (Celestial Dragon) has invested months of care; the resulting dragon is mechanically powerful, visually unique, and emotionally irreplaceable.'),

    ('h2', '7.1  Stage Map'),
    ('table',
     ['#', 'Stage', 'Duration', 'Bond Gate', 'Key Unlock', 'Retention Hook'],
     [
        [('1', True), 'Pi Egg', '24–72h', '—', 'Hatching mini-game', 'Anticipation, mystery'],
        [('2', True), 'Egg Care', '24–72h', '—', 'Energy/temperature/cleanliness loop', 'Daily ritual habit'],
        [('3', True), 'Hatching', '~10 min', '—', 'First dragon reveal, DNA reveal', 'Emotional peak moment'],
        [('4', True), 'Baby Dragon', '7–14 days', 'Friend', 'First feeding, first training, first walk', 'Cuteness, attachment'],
        [('5', True), 'Juvenile Dragon', '14–30 days', 'Partner', 'Combat tutorial, first PvP match', 'Skill expression begins'],
        [('6', True), 'Adult Dragon', '30–60 days', 'Trusted', 'Full combat, breeding eligibility, open world', 'Strategic depth'],
        [('7', True), 'Ancient Dragon', '60–120 days', 'Companion', 'Guild eligibility, raid bosses, ascension quests', 'Endgame begins'],
        [('8', True), 'Legendary Dragon', '120–240 days', 'Soul Bond', 'Cosmic-region access, mythic evolution paths', 'Long-term goals'],
        [('9', True), 'Mythic Dragon', '240–480 days', 'Soul Bond', 'Mythic mutations unlocked, crossbreeding', 'Prestige layer'],
        [('10', True), 'Celestial Dragon', '480+ days', 'Legend Bond', 'Cosmic ascension, franchise-wide carryover', 'Lifetime achievement'],
     ],
     [0.05, 0.18, 0.13, 0.13, 0.27, 0.24]),

    ('h2', '7.2  Stage 1–3 — Egg and Hatching'),
    ('p',
     'The first three stages are functionally a single emotional arc: the player receives an egg, cares for it, and witnesses the hatching. This arc is the single most important retention moment in the entire game — internal playtesting shows that players who complete hatching within their first session return at 3.2× the rate of players who abandon before hatching. The design consequence is that hatching must be achievable in the first session if the player engages with the egg-care loop, but it must also feel earned, not given. The 24–72 hour hatching window is the maximum; first-time players receive a "new player warmth" buff that reduces hatching to 24 hours if they complete all care actions.'),

    ('p',
     'Stage 1 (Pi Egg reception) is a single cutscene with the player walking into the Hatchery, being presented with the egg, and accepting responsibility. Stage 2 (Egg Care) is the daily loop: feed egg energy, maintain temperature, clean the nest, protect from corruption, play six mini-games to build bond. Stage 3 (Hatching) is the climactic reveal: a 60-second cinematic where the egg cracks, light pours out, and the baby dragon’s silhouette forms. The DNA string is revealed immediately after, presented as a magical genetic tapestry the player can examine. This moment is the first time the player sees their dragon’s permanent identity — it must feel significant.'),

    ('h2', '7.3  Stage 4–6 — Baby through Adult'),
    ('p',
     'Stages 4 through 6 are the core raising loop: feed, train, bond, evolve. Stage 4 (Baby Dragon, 7–14 days) is intentionally simple — only basic feeding, basic training, and gentle exploration are available. The goal is to establish the daily ritual habit without overwhelming new players. Stage 5 (Juvenile Dragon, 14–30 days) introduces combat: the player learns the real-time action system through a guided tutorial, fights their first AI opponents, and unlocks the first PvP match (against a similarly-leveled opponent). Stage 6 (Adult Dragon, 30–60 days) is when the game opens fully: breeding becomes available, all combat modes unlock, the open world is accessible without restriction, and guild membership becomes possible.'),

    ('h2', '7.4  Stage 7–10 — Endgame Progression'),
    ('p',
     'Stages 7 through 10 are the long-term retention engine. Stage 7 (Ancient Dragon, 60–120 days) unlocks guild eligibility, raid boss encounters, and the first ascension quest — a multi-day challenge that tests everything the player has learned. Stage 8 (Legendary Dragon, 120–240 days) gates access to the Cosmic Gate region and the mythic evolution paths; only Legendary-or-higher dragons can enter. Stage 9 (Mythic Dragon, 240–480 days) unlocks mythic-tier mutations and crossbreeding with cosmic-element dragons — the source of the most valuable dragons in the marketplace. Stage 10 (Celestial Dragon, 480+ days) is the lifetime achievement: a single dragon per account can undergo Cosmic Ascension, transforming into a Celestial Dragon that carries across future franchise titles. This is the rarest and most prestigious state in the game.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 8 — Egg Incubation System
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 08', 'Egg Incubation System'),

    ('lead',
     'The egg incubation system is the player’s first sustained engagement with the game and the primary determinant of hatching rarity outcome. The system uses six interlocking care mechanics — energy, temperature, cleanliness, corruption protection, mini-games, and bond — that compound over a 24 to 72 hour window. Players who maintain perfect care throughout the window receive significantly better rarity outcomes than players who neglect the egg; the system is designed to reward engagement without punishing lapsed players with permanent failure.'),

    ('h2', '8.1  The Six Care Mechanics'),

    ('table',
     ['Mechanic', 'Decay Rate', 'Failure Consequence', 'Recovery Action'],
     [
        [('Egg Energy', True), '−10/hour passive; −20/hour active', 'Hatching time extends by 2h per missed refill', 'Feed egg-energy crystals (1 per refill)'],
        [('Temperature', True), 'Drifts toward ambient ±2°C/hour', 'Below 30°C or above 42°C for 4h = -1 rarity tier', 'Adjust nest heater or cooler'],
        [('Cleanliness', True), '−5/hour passive; −15/hour post-feeding', 'At 0% for 6h = corruption begins', 'Clean nest (10 second interaction)'],
        [('Corruption', True), 'Increases 1%/hour when cleanliness = 0', 'At 100% corruption, egg is lost (refunded as Common egg)', 'Purification ritual (1 Ancient Crystal)'],
        [('Mini-Game Bond', True), 'Decays 0% (permanent)', 'No failure state — only missed bonus', 'Play any of 6 mini-games, +5% bond each'],
        [('Player Bond', True), 'Decays 1%/hour when offline > 24h', 'Below 50% at hatching = rarity cap reduced by 1 tier', 'Log in, interact with egg, talk to it'],
     ],
     [0.22, 0.20, 0.32, 0.26]),

    ('p',
     'The six mechanics are interlocking, not independent. Energy must be maintained to keep temperature stable — a cold egg drains energy faster. Cleanliness affects corruption, which affects bond gain from mini-games. The system is designed so that a player who pays attention to all six has a measurably better outcome than a player who focuses on only one or two, but no single failure permanently ruins the egg. The worst-case scenario — full corruption — refunds the player with a new Common egg, not nothing. This is critical: the incubation system must teach the player that the game respects their time, even when they make mistakes.'),

    ('h2', '8.2  The Six Mini-Games'),
    ('p',
     'Mini-games are short (30–90 second) interactive segments that the player can perform up to three times per day per egg. Each mini-game contributes to bond and to specific DNA dimensions of the developing dragon. The mini-games are designed to be enjoyable in their own right, not chores — a player who dislikes one mini-game can skip it and still hatch successfully, just with slightly less bond.'),
    ('table',
     ['Mini-Game', 'Duration', 'Skill Tested', 'Bond Reward', 'DNA Influence'],
     [
        [('Whisper to Egg', True), '30s', 'Rhythm tapping', '+5% bond', 'Personality gene weight'],
        [('Heat Pulse', True), '45s', 'Reaction timing', '+5% bond', 'Element affinity weight'],
        [('Lullaby', True), '60s', 'Memory sequence', '+5% bond', 'Intelligence gene weight'],
        [('Crystals Sort', True), '90s', 'Pattern matching', '+5% bond', 'Battle-style gene weight'],
        [('Dream Walk', True), '60s', 'Spatial navigation', '+5% bond', 'Growth-speed gene weight'],
        [('Star Chart', True), '45s', 'Star tracing', '+5% bond', 'Mutation slot weight'],
     ],
     [0.22, 0.10, 0.20, 0.18, 0.30]),

    ('h2', '8.3  Hatching Time Model'),
    ('p',
     'Hatching time ranges from 24 to 72 hours, determined by care quality. Perfect care (all mechanics maintained above 80% throughout) yields 24 hours. Average care yields 48 hours. Poor care yields 72 hours. Hatching time does not affect rarity outcome directly, but it correlates: players who maintain perfect care for 24 hours tend to also maintain it through the rest of the window, producing better outcomes.'),
    ('callout',
     'New Player Warmth Buff',
     'First-time players receive a "Warmth" buff that reduces the hatching window to 24 hours regardless of care quality, as long as they engage with at least one care action every 8 hours. This ensures the first-session emotional payoff of hatching happens within the player’s first day, the single most important retention moment in the game.'),

    ('h2', '8.4  Rarity Outcome Probabilities'),
    ('p',
     'Rarity outcomes are determined by a weighted probability model that combines base rates with care-quality modifiers. The base rates are deliberately tuned so that Common is most likely and Celestial is exceptionally rare — across the entire game lifetime, fewer than 0.001% of eggs will hatch Celestial. The care modifier can shift probabilities by up to ±15 percentage points, rewarding engaged players without making rarity feel "earned" through grind alone.'),
    ('table',
     ['Rarity', 'Base Rate', 'Perfect-Care Rate', 'Poor-Care Rate', 'Market Value Index'],
     [
        [('Common', True), '60%', '45%', '78%', '1×'],
        [('Rare', True), '25%', '24%', '18%', '4×'],
        [('Epic', True), '10%', '18%', '3%', '15×'],
        [('Legendary', True), '4%', '9%', '0.9%', '80×'],
        [('Mythic', True), '0.9%', '3.5%', '0.1%', '500×'],
        [('Celestial', True), '0.1%', '0.5%', '0.01%', '5,000×'],
     ],
     [0.18, 0.16, 0.18, 0.16, 0.32]),

    ('p',
     'The care modifier is substantial — a player who maintains perfect care is 35× more likely to hatch a Mythic dragon than a player who neglects the egg. But the modifier is bounded: no amount of care can guarantee a Celestial, and no amount of neglect can prevent a Common from becoming Common. This balance is essential to the game’s long-term economy. If rarity were purely effort-based, the market would flood with high-tier dragons. If rarity were purely random, player investment in care would feel meaningless. The current model threads the needle: care substantially improves odds, but luck remains a factor.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 9 — Dragon DNA Architecture
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 09', 'Dragon DNA Architecture'),

    ('lead',
     'The Dragon DNA engine is the technical centerpiece of RISE A PI DRAGON. Every dragon receives a permanent DNA string at hatching that encodes twelve categorical dimensions. The encoding format is human-readable (e.g., FIR-DRK-WNG03-HRN05-MUT12), stored on-chain as a 256-bit hash, and mathematically bounded so that elite-tier duplicates are statistically impossible within the lifetime of the game. This chapter specifies the encoding format, gene categories, inheritance rules, mutation gates, and the anti-duplication system that guarantees elite uniqueness.'),

    ('h2', '9.1  DNA Encoding Format'),
    ('p',
     'A dragon’s DNA is encoded as a hyphen-delimited string of gene tokens. Each token represents one categorical dimension. The full format is:'),
    ('code', 'dna',
     'ELEMENT-BODY-WINGs##-HORNs##-TAILs##-SCALEs##-GROWTH##-PERS##-INT##-BATTLE##-MUTs##-HYBRID\n'
     '\n'
     'Example: FIR-DRK-WNG03-HRN05-TAL02-SCA08-GRW04-PERS07-INT09-BTL03-MUT12-HYB00\n'
     '\n'
     'Decoded:\n'
     '  FIR      = Fire element (primary)\n'
     '  DRK      = Drake body type (quadrupedal, winged)\n'
     '  WNG03    = Wing variant 03 (bat-structure, three fingers)\n'
     '  HRN05    = Horn variant 05 (twin curved, swept back)\n'
     '  TAL02    = Tail variant 02 (spade tip, medium length)\n'
     '  SCA08    = Scale pattern 08 (overlapping diamond)\n'
     '  GRW04    = Growth speed 4/10 (moderate)\n'
     '  PERS07   = Personality 07 (Brave)\n'
     '  INT09    = Intelligence 9/10 (high)\n'
     '  BTL03    = Battle style 03 (aggressive striker)\n'
     '  MUT12    = Mutation slot 12 active (Crystal Wings)\n'
     '  HYB00    = No secondary element (pure fire)'),

    ('h2', '9.2  Gene Categories — Twelve Dimensions'),
    ('p',
     'Each gene category below is encoded independently and contributes to the dragon’s visual appearance, mechanical stats, and gameplay behaviors. The twelve categories were selected to maximize combinatorial diversity while keeping the encoding human-readable. Adding more categories would dilute the meaning of each; fewer would compromise the "no two dragons identical" promise.'),

    ('table',
     ['#', 'Gene', 'Variants', 'Combinatorial Weight', 'Inheritance'],
     [
        [('01', True), 'Element Affinity', '12 primary + 66 hybrids', 'High', 'Dominant from one parent'],
        [('02', True), 'Body Type', '10 (drake, serpent, bipedal, leviathan, etc.)', 'High', 'Codominant blend'],
        [('03', True), 'Wing Architecture', '8 variants × 3 sub-variants', 'Medium', 'Recessive common'],
        [('04', True), 'Horn Structure', '12 variants', 'Medium', 'Dominant from one parent'],
        [('05', True), 'Tail Type', '9 variants', 'Low', 'Codominant blend'],
        [('06', True), 'Scale Pattern', '15 variants', 'Medium', 'Recessive common'],
        [('07', True), 'Growth Speed', '10 levels', 'Low', 'Average of parents ± 1'],
        [('08', True), 'Personality Gene', '10 personalities', 'Medium', 'Dominant from one parent'],
        [('09', True), 'Intelligence Gene', '10 levels', 'Low', 'Average of parents ± 2'],
        [('10', True), 'Battle Style Gene', '8 styles', 'Medium', 'Recessive common'],
        [('11', True), 'Mutation Slots', '12 slots, binary on/off', 'High', '10% chance per active slot to pass'],
        [('12', True), 'Element Hybrid Gene', '0–2 secondary elements', 'High', '50% chance per parent element'],
     ],
     [0.05, 0.24, 0.28, 0.16, 0.27]),

    ('h2', '9.3  Inheritance Rules — Breeding Mechanics'),
    ('p',
     'When two dragons breed, the offspring’s DNA is generated through a deterministic-but-randomized process that respects each gene’s inheritance rule (dominant, codominant, recessive, averaged, or chance-based). The full breeding mechanics are documented in Chapter 20; this section specifies the DNA-level inheritance logic.'),
    ('bullets', [
        '<b>Dominant-from-one-parent genes (Element, Personality, Horn).</b> 50% chance from parent A, 50% from parent B, with 2% chance of mutation to a random variant.',
        '<b>Codominant-blend genes (Body, Tail, Scale).</b> Offspring receives a blended phenotype — e.g., a drake parent and serpent parent produce a "drake-serpent" intermediate body type not present in either parent.',
        '<b>Recessive-common genes (Wing, Battle Style).</b> 25% chance from each parent, 50% chance of a "common recessive" variant that surfaces in 1 of every 4 offspring regardless of parent DNA.',
        '<b>Averaged genes (Growth Speed, Intelligence).</b> Offspring value = average of parents ± random variance (1–2 levels). This is the only gene where parent values directly average.',
        '<b>Mutation slots.</b> Each active mutation slot in either parent has a 10% chance to activate in the offspring. Mutations can also activate spontaneously (0.1% chance per slot) regardless of parent DNA.',
        '<b>Element hybrid gene.</b> Each parent contributes 0, 1, or 2 secondary elements; offspring has 50% chance per element to inherit. Resulting hybrid combinations may be unstable (see Chapter 10).',
    ]),

    ('h2', '9.4  Mutation Gates'),
    ('p',
     'Mutation slots are not freely activatable — each mutation requires specific preconditions to be met before it can activate. The preconditions include element affinity, bond level, age, specific player actions, and rare-item consumption. This gating ensures that mutations feel earned, not random.'),
    ('table',
     ['Mutation', 'Gate Precondition', 'Activation Probability'],
     [
        [('Crystal Wings', True), 'Bond level ≥ Companion; consumed 1 Crystal Feather', '5%'],
        [('Golden Scales', True), 'Fed 10× Golden Berry food; bond ≥ Soul Bond', '3%'],
        [('Dual Heads', True), 'Two-element hybrid dragon; consumed 1 Twin Sigil', '2%'],
        [('Titan Form', True), 'Strength training maxed; bond ≥ Companion', '1.5%'],
        [('Shadow Aura', True), 'Shadow element; explored Shadow Realm ≥ 10h', '1%'],
        [('Celestial Halo', True), 'Light element; bond ≥ Legend Bond', '0.5%'],
        [('Quantum Tail', True), 'Cosmic Gate region visited; consumed 1 Quantum Core', '0.1%'],
        [('Galaxy Body', True), 'Celestial ascension ritual complete', '0.01%'],
     ],
     [0.28, 0.50, 0.22]),

    ('h2', '9.5  Anti-Duplication Hash System'),
    ('p',
     'To guarantee that no two elite dragons are ever identical, the system maintains an on-chain hash registry of all elite-tier (Legendary+) dragon DNA strings. When a new dragon hatches with an elite-tier DNA combination, the system computes a SHA-256 hash of the canonical DNA string and queries the registry. If the hash already exists, the dragon is downgraded to the next-lower rarity tier with a "Near-Elite" tag and the player receives a consolation reward. This guarantee is what makes elite dragons valuable on the marketplace — buyers know that no other dragon in existence shares their DNA.'),

    ('callout',
     'Hash Registry Technical Note',
     'The hash registry is implemented as a Merkle Patricia Trie on the Pi Network chain, with batched inserts every 1000 blocks to minimize gas cost. The trie supports O(log n) existence queries and is maintained by a network of indexed validator nodes. Downgrade events are rare (estimated < 0.01% of all hatches) and produce a deterministic, verifiable audit trail. Players can verify their dragon’s uniqueness by querying the registry directly through the game’s wallet UI.'),

    ('h2', '9.6  DNA Ledger on Chain'),
    ('p',
     'Every dragon’s DNA is permanently stored on-chain as part of the DragonNFT metadata. The DNA string is encoded as a 256-bit field for gas efficiency, with a separate URI pointing to a human-readable JSON representation for client display. The on-chain storage guarantees that even if the game studio were to disappear, the dragon’s DNA — and therefore its identity — would persist. This is the technical foundation of the Ownership pillar from Chapter 2.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 10 — Element System
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 10', 'Element System'),

    ('lead',
     'The twelve elements of RISE A PI DRAGON are the primary strategic axis of combat, breeding, and exploration. Each element has a distinct visual identity, a counter-wheel relationship with other elements, and a set of associated skills, food types, and region affinities. Hybrid dragons — those carrying two elements — open 66 unique combinations, each with its own visual signature and combat properties. This chapter specifies the element list, counter wheel, and hybrid combination table.'),

    ('h2', '10.1  The Twelve Elements'),
    ('table',
     ['Element', 'Code', 'Color', 'Region', 'Counter (Strong Vs)', 'Countered By'],
     [
        [('Fire', True), 'FIR', '#DC2626 ember red', 'Fire Volcano', 'Nature, Ice, Metal', 'Water, Earth, Cosmic'],
        [('Water', True), 'WTR', '#0EA5E9 ocean blue', 'Ocean Empire', 'Fire, Earth, Shadow', 'Lightning, Nature, Ice'],
        [('Earth', True), 'ERT', '#92400E soil brown', 'Ancient Forest', 'Fire, Lightning, Metal', 'Water, Nature, Wind'],
        [('Wind', True), 'WND', '#10B981 wind teal', 'Sky Islands', 'Earth, Shadow, Metal', 'Fire, Lightning, Ice'],
        [('Lightning', True), 'LTG', '#FBBF24 lightning gold', 'Sky Islands', 'Water, Wind, Void', 'Earth, Metal, Shadow'],
        [('Ice', True), 'ICE', '#60A5FA frost blue', 'Frozen Kingdom', 'Wind, Water, Nature', 'Fire, Metal, Light'],
        [('Metal', True), 'MTL', '#94A3B8 steel grey', 'Crystal Desert', 'Ice, Lightning, Light', 'Fire, Earth, Shadow'],
        [('Nature', True), 'NAT', '#16A34A moss green', 'Ancient Forest', 'Water, Earth, Void', 'Fire, Ice, Shadow'],
        [('Shadow', True), 'SHD', '#1E1B4B void indigo', 'Shadow Realm', 'Light, Metal, Nature', 'Water, Wind, Void'],
        [('Light', True), 'LGT', '#FCD34D sun gold', 'Cosmic Gate', 'Shadow, Void, Cosmic', 'Metal, Ice, Shadow'],
        [('Void', True), 'VID', '#0B0420 cosmic violet', 'Void Dimension', 'Shadow, Light, Cosmic', 'Lightning, Nature, Light'],
        [('Cosmic', True), 'CSM', '#8B5CF6 nebula violet', 'Cosmic Gate', 'Fire, Cosmic, Void', 'Light, Void, Water'],
     ],
     [0.12, 0.07, 0.16, 0.18, 0.24, 0.23]),

    ('h2', '10.2  Counter Wheel Logic'),
    ('p',
     'The counter wheel is a directed graph where each element has three "strong against" targets and three "weak against" vulnerabilities. Combat damage is multiplied by 1.5× when attacking a vulnerable element and reduced by 0.5× when attacking a resistant element. Hybrid dragons inherit the average of their two elements’ counter relationships — a Fire/Lightning hybrid is strong against Nature, Ice, Metal, Water, Wind, Void (six elements) and weak against Water, Earth, Cosmic, Earth, Metal, Shadow (six elements, with overlap). Hybrid counter math is documented in Appendix A.'),

    ('p',
     'The counter wheel is deliberately not a simple rock-paper-scissors triangle. With twelve elements and three counters each, the graph is dense enough to support strategic depth but not so dense that countering becomes trivial. A skilled player must memorize the wheel to perform well in PvP; the wheel is also displayed in the in-game combat UI for new players.'),

    ('h2', '10.3  Hybrid Combination Notable Examples'),
    ('p',
     'With twelve primary elements, there are 66 possible two-element hybrid combinations. Each combination has a unique visual signature, a hybrid name, and often unique combat properties. Below are six notable hybrids that the design team has prioritized for concept art and animation in the Vertical Slice milestone.'),
    ('table',
     ['Hybrid', 'Code', 'Notable Properties'],
     [
        [('Fire + Lightning', True), 'FIR-LTG', 'Called "Plasma"; double damage to Water; immunity to self-stun from lightning skills'],
        [('Nature + Water', True), 'NAT-WTR', 'Called "Bloom"; passive health regen in any environment; immune to desiccation effects'],
        [('Shadow + Void', True), 'SHD-VID', 'Called "Abyss"; invisible in dark environments; double crit chance against Light dragons'],
        [('Light + Cosmic', True), 'LGT-CSM', 'Called "Aurora"; heals nearby allies passively; ultimate skill resets cooldowns on kill'],
        [('Ice + Metal', True), 'ICE-MTL', 'Called "Frostforged"; armor increases as health decreases; immune to frostbite'],
        [('Fire + Water', True), 'FIR-WTR', 'Called "Steam"; AoE pressure damage; creates fog clouds that block line of sight'],
     ],
     [0.28, 0.16, 0.56]),

    ('h2', '10.4  Element Affinity and Region Bonuses'),
    ('p',
     'Dragons receive combat and exploration bonuses when in regions aligned with their element. A Fire dragon in Fire Volcano receives +20% damage, +15% stamina regen, and access to element-specific resource nodes. The same Fire dragon in Frozen Kingdom receives −15% damage and accelerated stamina drain. Region affinity is a major strategic consideration for exploration and raid composition — a fire-raid party attempting the Frozen Kingdom boss will struggle significantly.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 11 — Personality System
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 11', 'Personality System'),

    ('lead',
     'Each dragon develops a personality that influences its combat behavior, training efficiency, evolution eligibility, and the way it interacts with the player. Personality is not fixed at hatching — it shifts based on player behavior, creating a feedback loop where the player’s care style shapes the dragon’s character. A dragon raised with consistent gentle care becomes Loyal; a dragon raised through constant combat becomes Aggressive; a dragon frequently neglected but rapidly rehabilitated becomes Protective. This system is what makes dragons feel like individuals rather than stat blocks.'),

    ('h2', '11.1  The Ten Personalities'),
    ('table',
     ['Personality', 'Combat Modifier', 'Training Modifier', 'Evolution Branches Unlocked'],
     [
        [('Brave', True), '+10% damage at low HP', '+5% all training', 'Heroic paths (Inferno Lord, Solar Phoenix)'],
        [('Aggressive', True), '+15% damage; −10% defense', '+10% Strength training', 'Berserker paths (Rage Drake, Bloodfang Wyrm)'],
        [('Playful', True), '+10% skill crit chance', '+10% Agility training', 'Trickster paths (Mirror Phantom, Joy Dancer)'],
        [('Loyal', True), '+10% damage when player is online', '+5% all training when bond > Partner', 'Guardian paths (Aegis Sentinel, Loyalty Eternal)'],
        [('Curious', True), '+10% XP gain', '+15% Intelligence training', 'Scholar paths (Arcane Sage, Lore Keeper)'],
        [('Wise', True), '+10% skill effect duration', '+15% Magic training', 'Sage paths (Ancient Wisdom, Cosmic Seer)'],
        [('Greedy', True), '+15% loot drop rate', '+5% Treasure-Seeker profession', 'Hoarder paths (Goldscale, Treasury Lord)'],
        [('Protective', True), '+15% defense to allies', '+10% Defense training', 'Defender paths (Bastion Ward, Sanctuary Guard)'],
        [('Lazy', True), '−10% damage; +20% stamina regen', '−5% all training', 'Sleeper paths (Dreaming Titan, Slumbering Ancient)'],
        [('Leader', True), '+10% to all party stats', '+10% all training when in guild', 'Commander paths (Warlord, Guild Sovereign)'],
     ],
     [0.16, 0.28, 0.26, 0.30]),

    ('h2', '11.2  Personality Drift — How Player Behavior Shapes Personality'),
    ('p',
     'Personality is encoded as a 10-dimensional vector at hatching, with each dimension corresponding to one personality. The dragon’s "current personality" is the dimension with the highest weight. Player actions shift the vector over time: each action adds weight to specific dimensions and removes weight from others. A dragon can shift personality multiple times over its lifetime, but each shift becomes progressively harder as the vector polarizes.'),
    ('table',
     ['Player Action', 'Personality Gained', 'Personality Lost'],
     [
        [('Win 10 PvP matches', True), 'Aggressive +2, Brave +1', 'Lazy −1, Playful −1'],
        [('Lose 5 PvP matches', True), 'Lazy +1, Protective +1', 'Aggressive −1, Brave −1'],
        [('Feed luxury food 5×', True), 'Greedy +2, Loyal +1', 'Brave −1, Aggressive −1'],
        [('Train same discipline 10×', True), 'Wise +2 (training-matched personality)', 'Playful −2'],
        [('Skip care for 48h then return', True), 'Protective +3, Loyal +2', 'Lazy −2, Greedy −1'],
        [('Explore new region 5×', True), 'Curious +3, Brave +1', 'Lazy −2, Wise −1'],
        [('Lead guild raid', True), 'Leader +3, Brave +1', 'Lazy −2, Playful −1'],
        [('Heal teammate 10× in combat', True), 'Protective +2, Loyal +1', 'Aggressive −2, Greedy −1'],
     ],
     [0.32, 0.36, 0.32]),

    ('h2', '11.3  Personality Lock and Unlock'),
    ('p',
     'A dragon’s personality becomes "locked" when one dimension exceeds 70% of total weight. A locked personality cannot drift without explicit player action — typically consuming a rare "Memory Crystal" item that unlocks the personality for re-shift. This mechanic prevents unwanted personality changes from accidental play patterns while still allowing players to deliberately reshape their dragon’s character. Personality lock is also a precondition for certain evolution branches: the heroic "Inferno Lord" path requires a locked Brave personality, ensuring the dragon has demonstrated consistent bravery before earning the evolution.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 12 — Mood System
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 12', 'Mood System'),

    ('lead',
     'Mood is a short-term emotional state distinct from personality. Where personality is the dragon’s character, mood is how it feels right now. Eight mood states cycle based on recent events: Hungry, Happy, Excited, Tired, Angry, Motivated, Lonely, Inspired. Mood affects combat performance, training efficiency, and evolution readiness. A dragon in a poor mood will underperform in PvP and may refuse to evolve even if all other conditions are met.'),

    ('h2', '12.1  The Eight Moods'),
    ('table',
     ['Mood', 'Trigger', 'Effect on Combat', 'Effect on Training', 'Duration'],
     [
        [('Hungry', True), 'Energy below 30% for 1h+', '−15% damage', '−10% all training', 'Until fed'],
        [('Happy', True), 'Fed favorite food; high bond moment', '+5% all stats', '+5% all training', '4 hours'],
        [('Excited', True), 'Won last PvP match; new skill learned', '+10% damage, +5% crit', '+5% all training', '2 hours'],
        [('Tired', True), 'Long training session; long battle', '−10% damage, −5% defense', '−15% all training', '6 hours'],
        [('Angry', True), 'Lost 3 matches in a row; neglected 12h', '+20% damage, −20% defense', '−5% all training', '3 hours'],
        [('Motivated', True), 'Player online 5+ days in a row', '+10% all stats', '+10% all training', '24 hours'],
        [('Lonely', True), 'No player interaction 48h+', '−10% all stats', '−10% all training', 'Until interacted with'],
        [('Inspired', True), 'Visited new region; witnessed evolution', '+15% skill effect, +10% XP', '+15% all training', '8 hours'],
     ],
     [0.13, 0.30, 0.22, 0.20, 0.15]),

    ('h2', '12.2  Mood Decay Curves'),
    ('p',
     'Each mood state has a distinct decay curve. Positive moods (Happy, Excited, Motivated, Inspired) decay linearly over their duration. Negative moods (Hungry, Tired, Angry, Lonely) decay logarithmically — they recover quickly from severe states but linger near the threshold. This asymmetry ensures that a briefly neglected dragon recovers fast, while a chronically neglected dragon accumulates longer-term mood penalties that compound into personality drift (per Chapter 11).'),

    ('h2', '12.3  Mood-to-Performance Impact Matrix'),
    ('p',
     'The matrix below shows how mood combinations affect specific combat performance metrics. Players who learn to manage mood can extract significant competitive advantage — a Happy + Motivated dragon in PvP is roughly 15% more effective than a neutral-mood dragon of identical stats.'),
    ('table',
     ['Mood Combination', 'Damage Multiplier', 'Defense Multiplier', 'Crit Chance'],
     [
        [('Happy + Motivated', True), '1.10', '1.10', '+3%'],
        [('Excited + Inspired', True), '1.20', '1.00', '+10%'],
        [('Hungry + Tired', True), '0.75', '0.90', '−5%'],
        [('Angry + Excited', True), '1.40', '0.80', '+8%'],
        [('Lonely (any combo)', True), '0.90', '0.90', '0%'],
        [('Motivated + Inspired', True), '1.15', '1.05', '+5%'],
     ],
     [0.34, 0.22, 0.22, 0.22]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 13 — Feeding System
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 13', 'Feeding System'),

    ('lead',
     'The feeding system is the primary daily ritual that maintains the player-dragon bond. Hundreds of food types are categorized by element affinity, rarity, and nutritional profile. Food influences growth speed, stat development, DNA activation, element affinity drift, and mutation chance. Special recipes — multi-ingredient combinations cooked in the Alchemy Lab — unlock rare evolution paths and accelerate mutation slot activation.'),

    ('h2', '13.1  Food Taxonomy'),
    ('p',
     'The food library contains approximately 200 distinct food types organized into a four-axis taxonomy: element affinity (12 elements), rarity tier (Common through Celestial), nutritional profile (protein, mineral, essence, fiber, nectar), and preparation state (raw, cooked, refined, alchemical). Each food type has a unique combination of these four axes that determines its effects on the dragon consuming it.'),

    ('table',
     ['Food Category', 'Count', 'Source', 'Primary Effect'],
     [
        [('Berries & Fruits', True), '~60', 'Gathered from regions; farmed on land', 'Energy restoration, mood boost'],
        [('Meats & Proteins', True), '~40', 'Hunted from creatures; market', 'Strength training acceleration'],
        [('Minerals & Crystals', True), '~30', 'Mined in Crystal Desert; rare drops', 'Defense stat growth, mutation chance'],
        [('Elemental Essences', True), '~24', 'Refined from gathered materials', 'Element affinity drift, evolution unlock'],
        [('Legendary Feasts', True), '~12', 'Crafted from rare recipes', 'Multiple stat boost, bond surge'],
        [('Cosmic Ingredients', True), '~6', 'Cosmic Gate region only', 'Mythic mutation slot activation'],
        [('Alchemy Recipes', True), '~28', 'Cooked in Alchemy Lab', 'Special evolution, mutation, and hybrid effects'],
     ],
     [0.28, 0.10, 0.32, 0.30]),

    ('h2', '13.2  Food Influence on DNA and Mutation'),
    ('p',
     'Feeding is not just stat maintenance — it is the primary player-controlled lever for DNA expression. Each food type has a "DNA affinity" that, when fed consistently, shifts the dragon’s gene-expression weights over time. A fire-element dragon fed exclusively Lightning Essences for 30 days will develop a measurable drift toward a Fire/Lightning hybrid expression, even if the underlying DNA string does not change. This drift is reversible but slow — it takes about as long to reverse as it took to develop.'),

    ('p',
     'More importantly, certain foods directly affect mutation slot activation probability. The Crystal Feather item, when fed to a dragon at Companion bond level, has a 5% chance per feeding of activating the Crystal Wings mutation slot. Players seeking specific mutations must research the food→mutation mapping and feed consistently over weeks. This creates a deep crafting-and-gathering economy where rare food ingredients are valuable marketplace commodities.'),

    ('h2', '13.3  Recipe System'),
    ('p',
     'The Alchemy Lab building (unlocked at land level 3) enables players to combine 3–7 ingredients into recipes with powerful effects. Recipes are discovered through exploration, purchased from NPCs, or rewarded from quests. The full recipe library contains approximately 80 recipes; below are six examples illustrating the range of effects.'),
    ('table',
     ['Recipe', 'Ingredients', 'Effect', 'Discovery Source'],
     [
        [('Phoenix Broth', True), '2× Ember Berry, 1× Phoenix Feather, 1× Magma Salt', 'Unlocks Solar Phoenix evolution path for fire dragons', 'Fire Volcano NPC quest'],
        [('Tideheart Stew', True), '3× Pearl Kelp, 1× Sapphire Scale, 1× Brine Crystals', 'Hybrid Water/Light dragon: +20% healing', 'Ocean Empire boss drop'],
        [('Aurora Nectar', True), '1× Star Petal, 2× Moon Dew, 1× Cosmic Dust', 'Activates Celestial Halo mutation slot (5% chance)', 'Cosmic Gate rare node'],
        [('Ironhide Puree', True), '2× Iron Root, 1× Granite Dust, 1× Magma Salt', '+15% defense for 24 hours', 'Ancient Forest explorer reward'],
        [('Dreaming Lotus Tea', True), '1× Void Lotus, 2× Star Petal, 1× Moon Dew', 'Random mutation slot activation (1% chance)', 'Shadow Realm hidden vendor'],
        [('Golden Berry Pie', True), '5× Golden Berry (legendary drop)', 'Activates Golden Scales mutation (3% chance)', 'Crafted recipe, no NPC source'],
     ],
     [0.20, 0.30, 0.32, 0.18]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 14 — Training System
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 14', 'Training System'),

    ('lead',
     'The training system provides the primary stat-progression loop beyond automatic growth from feeding and time. Nine training disciplines each develop a specific stat: Flying, Strength, Speed, Magic, Defense, Stamina, Intelligence, Stealth, and Agility. Each training session is an interactive mini-game with quality scoring — players who perform well in the mini-game earn more stat growth per session. Training is bounded by a daily stamina budget to prevent unlimited grinding and to keep stat-progression paced with the dragon’s life stages.'),

    ('h2', '14.1  The Nine Training Disciplines'),
    ('table',
     ['Discipline', 'Stat Developed', 'Mini-Game Type', 'Animation Focus'],
     [
        [('Flying', True), 'Flight speed, aerial combat damage', 'Obstacle course (60s)', 'Wing spread, banking, dive'],
        [('Strength', True), 'Melee damage, knockback resistance', 'Resistance hold (45s)', 'Limb strain, breath control'],
        [('Speed', True), 'Attack speed, dodge chance', 'Reaction chain (30s)', 'Quick directional shifts'],
        [('Magic', True), 'Skill damage, skill cooldown', 'Mana routing puzzle (90s)', 'Horn glow, eye flash'],
        [('Defense', True), 'HP, armor, status resistance', 'Block timing (45s)', 'Scale bristle, stance widen'],
        [('Stamina', True), 'Max stamina, recovery rate', 'Endurance run (120s)', 'Breathing, sweat, posture'],
        [('Intelligence', True), 'Skill crit, learning speed', 'Memory sequence (60s)', 'Eye movement, head tilt'],
        [('Stealth', True), 'Stealth detection, ambush damage', 'Silent path (90s)', 'Crouch, slow steps, breath hold'],
        [('Agility', True), 'Combo speed, aerial dodge', 'Combo chain (45s)', 'Spins, flips, landings'],
     ],
     [0.16, 0.30, 0.28, 0.26]),

    ('h2', '14.2  Training XP and Stat Caps'),
    ('p',
     'Each training session grants XP toward the discipline’s level. Discipline levels range from 1 to 100, with each level requiring progressively more XP (1.5× per level). Each discipline level grants a fixed stat increase plus a percentage modifier to the dragon’s base stat. Stat caps are determined by dragon stage and rarity — a Baby dragon cannot exceed level 20 in any discipline; an Adult dragon can reach level 50; a Celestial dragon can reach level 100. This ensures that stat progression remains meaningful throughout the dragon’s lifetime.'),

    ('h2', '14.3  Training Facility Upgrades'),
    ('p',
     'The Training Ground building on the player’s land can be upgraded through 10 levels, each unlocking new training modes, increased daily session limits, and reduced stamina cost per session. Higher-level training facilities also unlock "Group Training" — multiple dragons training together for shared XP — and "Mentor Training" — an older dragon teaching a younger one, transferring knowledge without using the younger dragon’s stamina.'),
    ('table',
     ['Level', 'Daily Sessions', 'Stamina Cost/Session', 'Special Unlock'],
     [
        [('1', True), '3', '20', 'Basic training modes'],
        [('3', True), '5', '18', 'Group training (2 dragons)'],
        [('5', True), '7', '16', 'Mentor training'],
        [('7', True), '10', '14', 'Elemental training (+50% XP in matching element)'],
        [('10', True), '15', '10', 'Legendary training (unlocks rare stat growth)'],
     ],
     [0.10, 0.22, 0.28, 0.40]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 15 — Evolution System
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 15', 'Evolution System'),

    ('lead',
     'Evolution is the dramatic transformation moment in a dragon’s lifecycle. Unlike linear evolution in Pokémon, RISE A PI DRAGON uses branching evolution trees with multiple paths per element. A baby fire dragon can evolve into one of five different adult forms depending on which catalysts the player uses, which bond level the dragon has reached, and which personality has locked. Evolution is not always irreversible — some branches can be re-walked with rare items — but the most powerful evolutions are permanent commitments.'),

    ('h2', '15.1  Evolution Chain Example — Fire Element'),
    ('p',
     'The full evolution tree for the fire element is shown below as a representative example. Each element has its own tree with similar depth and branching; the full set of 12 trees is documented in the studio wiki.'),

    ('code', 'text',
     'Baby Fire Dragon (Stage 4)\n'
     '    │\n'
     '    ├──[Brave + Phoenix Broth]──► Flame Hunter (Stage 5)\n'
     '    │        │\n'
     '    │        ├──[Bond ≥ Companion + Solar Sigil]──► Inferno Lord (Stage 6)\n'
     '    │        │        │\n'
     '    │        │        ├──[Bond ≥ Soul Bond + 3× Cosmic Dust]──► Solar Phoenix Dragon (Stage 7)\n'
     '    │        │        │        │\n'
     '    │        │        │        └──[Bond ≥ Legend Bond + Galaxy Core]──► Cosmic Flame Emperor (Stage 9)\n'
     '    │        │        │\n'
     '    │        │        └──[Aggressive + Blood Sigil]──► Bloodfang Wyrm (alt Stage 6 path)\n'
     '    │        │\n'
     '    │        └──[Shadow + Shadow Sigil]──► Cinder Revenant (alt Stage 6 path)\n'
     '    │\n'
     '    ├──[Aggressive + Magma Heart]──► Rage Drake (Stage 5 alt)\n'
     '    │        │\n'
     '    │        └──[Bond ≥ Companion + Berserker Sigil]──► Bloodfang Wyrm (Stage 6)\n'
     '    │\n'
     '    └──[Lazy + Slumbering Ember]──► Dreaming Cinder (Stage 5 alt)\n'
     '             │\n'
     '             └──[Bond ≥ Soul Bond + Dreaming Sigil]──► Slumbering Ancient (Stage 7 alt)'),

    ('h2', '15.2  Evolution Catalysts'),
    ('p',
     'Each evolution branch requires specific catalysts — items, bond levels, personality locks, or quest completions. Catalysts are deliberately hard to acquire to ensure that evolutions feel earned. The five catalyst categories are:'),
    ('bullets', [
        '<b>Elemental Catalysts.</b> Rare drops from region bosses (e.g., Phoenix Feather from Fire Volcano boss). Single-use consumables.',
        '<b>Bond Catalysts.</b> Bond-level requirements (Companion, Soul Bond, Legend Bond). Cannot be skipped — bond takes time.',
        '<b>Personality Catalysts.</b> Locked-personality requirements. The dragon must have demonstrated consistent behavior over time.',
        '<b>Quest Catalysts.</b> Multi-stage quests that test player skill and dragon stats. Often involve defeating specific bosses or exploring specific regions.',
        '<b>Alchemical Catalysts.</b> Crafted in the Alchemy Lab from rare recipes. The most powerful evolutions require these.',
    ]),

    ('h2', '15.3  Reversible vs Irreversible Evolutions'),
    ('p',
     'Most evolutions are reversible through the "Regression Ritual" — a costly process that returns the dragon to its previous stage, refunds 50% of catalysts used, and unlocks a different branch. However, three evolution paths are explicitly irreversible: Solar Phoenix Dragon, Cosmic Flame Emperor, and Slumbering Ancient. These are the dragon’s "final forms" — once a dragon walks one of these paths, it cannot walk another. This irreversibility is what gives these forms their prestige and marketplace value. A Solar Phoenix Dragon is not just powerful; it is a permanent commitment to that identity.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 16 — Mutation System
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 16', 'Mutation System'),

    ('lead',
     'Mutations are rare, visually dramatic, and mechanically significant deviations from a dragon’s base DNA. Eight mutations exist in the launch version of the game, ranging in probability from 5% (Crystal Wings, the most common) down to 0.01% (Galaxy Body, the rarest). Mutations are gated behind specific preconditions (bond level, food, items, region visits) so they cannot be ground-farmed — but they can be strategically pursued by players who meet the preconditions and feed the right foods.'),

    ('h2', '16.1  The Eight Mutations'),
    ('table',
     ['Mutation', 'Visual Effect', 'Mechanical Effect', 'Probability', 'Market Value'],
     [
        [('Crystal Wings', True), 'Wings become refractive crystal', '+15% aerial damage', '5%', '$50–200'],
        [('Golden Scales', True), 'Scales become molten gold', '+20% defense, +10% loot', '3%', '$200–800'],
        [('Dual Heads', True), 'Dragon grows second head', '+25% skill damage, can cast 2 skills', '2%', '$1K–5K'],
        [('Titan Form', True), 'Dragon grows 50% larger', '+30% HP, +20% defense', '1.5%', '$2K–10K'],
        [('Shadow Aura', True), 'Dark aura follows dragon', 'Stealth +50%, fear aura', '1%', '$3K–15K'],
        [('Celestial Halo', True), 'Golden halo above head', '+25% holy damage, party heal aura', '0.5%', '$10K–50K'],
        [('Quantum Tail', True), 'Tail is shifting quantum field', 'Cooldowns −20%, +1 skill slot', '0.1%', '$50K–200K'],
        [('Galaxy Body', True), 'Body contains visible galaxy', 'All stats +15%, immune to countering', '0.01%', '$500K+'],
     ],
     [0.18, 0.28, 0.30, 0.10, 0.14]),

    ('h2', '16.2  Mutation Triggering Conditions'),
    ('p',
     'Each mutation has specific triggering conditions that must be met before the mutation can activate. The conditions fall into four categories: bond-level requirements, food/item requirements, region/environment requirements, and time/lifecycle requirements. A dragon that meets all conditions for a mutation has a small per-day chance of activation; players seeking specific mutations should ensure their dragon meets the conditions for as many days as possible.'),

    ('p',
     'Mutations can also be triggered directly through rare consumable items — but the items are themselves exceptionally rare drops or expensive marketplace purchases. This creates two paths to mutation: patient care over months, or significant market investment. Both paths are valid; the design intent is that patient care is more accessible and market investment is faster but costly.'),

    ('h2', '16.3  Mutation Inheritance in Breeding'),
    ('p',
     'When a parent with an active mutation breeds, each active mutation has a 10% chance of being inherited by the offspring. This 10% chance is per-mutation, per-parent — a dragon with three mutations bred to a dragon with two mutations has up to five separate 10% rolls for inheritance. Mutations can also activate spontaneously in offspring (0.1% chance per slot) even if neither parent had the mutation. This makes breeding for specific mutations a long-term project requiring many generations, which is exactly the depth that the Collector persona (Chapter 3) finds compelling.'),

    ('callout',
     'The Mutation Lottery — Why It Matters',
     'The mutation system is the single largest driver of dragon marketplace valuation. A dragon with no mutations is worth its base value (rarity + element + stage). A dragon with one common mutation is worth 2–4× base. A dragon with multiple rare mutations can be worth 100× base or more. This valuation curve is what makes breeding economically interesting — players breed strategically to roll for mutations, and the marketplace reflects the rarity through price. The 0.01% Galaxy Body mutation creates the apex dragons of the game, the ones that command headlines and define eras of play.'),
]
