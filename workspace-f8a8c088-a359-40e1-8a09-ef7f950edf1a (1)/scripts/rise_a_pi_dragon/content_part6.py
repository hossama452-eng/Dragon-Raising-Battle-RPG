"""
Part VI — UI/UX, Audio & Production Assets (Chapters 38–41)
~12 pages covering UI/UX design, audio direction, asset list, animation list.
"""

PART_VI_EXEC = ('exec_summary',
    'PART VI  ·  EXECUTIVE SUMMARY',
    'UI/UX, Audio & Production Assets',
    'Part VI documents the player-facing experience layer: UI/UX design with information architecture, HUD spec, and accessibility checklist; audio direction with per-region music, dragon vocalization system, SFX taxonomy, and adaptive music layers; the quantified master asset list including 3D models, 2D assets, VFX library, and animation counts; and the animation taxonomy per dragon stage with total animation counts per category. This part answers the question: what does the player see, hear, and feel moment-to-moment?',
    [
        'UI/UX follows a "depth over surface area" principle — fewer screens, each richly populated, rather than many shallow screens.',
        'HUD spec covers combat HUD, exploration HUD, dragon-detail screen, marketplace, and onboarding funnel — each with explicit element placement and accessibility fallbacks.',
        'Audio direction includes per-region music scores, dragon vocalization system (per element + per personality), SFX taxonomy of 800+ effects, and adaptive music layers that respond to combat intensity.',
        'Master asset list: 1,200+ 3D models, 4,500+ 2D assets, 600+ VFX effects, 8,000+ animations across all dragon stages.',
        'Animation list specifies 40-80 animations per dragon stage (idle, feed, train, battle, evolve, bond), combat animation set, NPC animations, and environment animations.',
        'Accessibility checklist includes color-blind modes, subtitle support, motion-reduction mode, and screen-reader compatibility for the marketplace UI.',
    ]
)

PART_6_BLOCKS = [
    PART_VI_EXEC,

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 38 — UI/UX Design
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 38', 'UI/UX Design'),

    ('lead',
     'The UI/UX design of RISE A PI DRAGON follows a "depth over surface area" principle — fewer screens, each richly populated, rather than many shallow screens. The player spends most of their time in three primary screens: the dragon habitat (their land), the dragon detail screen, and the open world. All other UI is contextual to these three. This focus on depth produces a more immersive experience and reduces cognitive load, especially important for the casual Pi Holder persona who may be new to AAA RPG conventions.'),

    ('h2', '38.1  Information Architecture'),
    ('p',
     'The game’s UI is organized into five top-level navigation destinations accessible from any screen: Habitat (home), World (region map), Battle (PvP and raids), Market (marketplace and breeding), and Social (guild, friends, chat). Each destination has a primary screen and 3–5 secondary screens. The information architecture is deliberately shallow — players can reach any feature within 3 taps from any other feature.'),

    ('h2', '38.2  HUD Specification — Combat'),
    ('p',
     'The combat HUD displays: dragon health bar (top-left), dragon stamina bar (below health), skill icons (bottom-center, 4 slots + ultimate), opponent health bar (top-right), match timer (top-center), cooldown indicators on each skill icon, element matchup indicator (small icon pair showing current vs opponent element with arrow for counter direction), and combo counter (top-center, animates on chain). The HUD auto-hides after 5 seconds of no input for cinematic moments; tapping anywhere brings it back.'),

    ('table',
     ['HUD Element', 'Position', 'Size (Mobile)', 'Visibility'],
     [
        [('Player Health Bar', True), 'Top-left, 20px margin', '200×12px', 'Always'],
        [('Player Stamina Bar', True), 'Below health, 4px gap', '200×6px', 'Always'],
        [('Skill Icons', True), 'Bottom-center, 16px margin', '64×64px each, 8px gap', 'Always in combat'],
        [('Ultimate Icon', True), 'Right of skill icons, 16px gap', '80×80px', 'Always in combat'],
        [('Opponent Health Bar', True), 'Top-right, 20px margin', '200×12px', 'Always'],
        [('Match Timer', True), 'Top-center', '80×24px', 'PvP only'],
        [('Element Counter Indicator', True), 'Below timer', '48×24px', 'Always in combat'],
        [('Combo Counter', True), 'Top-center, below timer', 'Variable', 'Animates on combo'],
     ],
     [0.30, 0.22, 0.24, 0.24]),

    ('h2', '38.3  Dragon Detail Screen'),
    ('p',
     'The dragon detail screen is the most-visited screen in the game — players open it dozens of times per session to check stats, feed, train, and bond. The screen is organized into five tabs: Overview (visual + stats + bond), DNA (full DNA string with each gene explained), Skills (equipped skills + library), History (memory log), and Lineage (breeding history + offspring). The 3D dragon model is always visible at the top of the screen, rotating slowly; the player can manually rotate it by dragging.'),

    ('h2', '38.4  Onboarding Funnel'),
    ('p',
     'The onboarding funnel is the single most-tested UX flow in the game. It must convert a brand-new Pi Network user into an engaged dragon owner in under 10 minutes. The funnel has six steps, each with explicit success metrics.'),
    ('table',
     ['Step', 'Duration', 'Action', 'Success Metric'],
     [
        [('1. Wallet connect', True), '30s', 'Tap "Connect Pi Wallet", approve in Pi app', '95% completion'],
        [('2. Egg reception', True), '60s', 'Cinematic, walk into hatchery, accept egg', '92% completion'],
        [('3. First care action', True), '45s', 'Feed egg energy, adjust temperature', '88% completion'],
        [('4. First mini-game', True), '60s', 'Whisper to Egg rhythm mini-game', '85% completion'],
        [('5. Hatching (with Warmth buff)', True), '90s', 'Cinematic hatching, DNA reveal', '80% completion'],
        [('6. First feeding', True), '30s', 'Feed baby dragon, see mood response', '78% completion'],
     ],
     [0.24, 0.10, 0.40, 0.26]),

    ('h2', '38.5  Accessibility Checklist'),
    ('p',
     'Accessibility is a launch requirement, not a post-launch improvement. The studio commits to WCAG 2.1 AA compliance for all UI elements, with the following specific accommodations:'),
    ('bullets', [
        '<b>Color-blind modes.</b> Three color-blind palettes (protanopia, deuteranopia, tritanopia) replace element-color-coded information with shape-coded information.',
        '<b>Subtitle support.</b> All cinematics and voice lines have subtitles; subtitle size is adjustable.',
        '<b>Motion-reduction mode.</b> Disables screen-shake, parallax, and excessive particle effects; useful for vestibular sensitivity.',
        '<b>Text size adjustment.</b> Body text can be scaled 100%–150% without breaking layout.',
        '<b>Screen-reader compatibility.</b> Marketplace UI is fully screen-reader compatible for visually-impaired players.',
        '<b>Controller support.</b> All gameplay is playable with a Bluetooth controller, not just touch.',
        '<b>Haptic feedback.</b> Combat events produce haptic feedback on mobile; haptic intensity is adjustable.',
    ]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 39 — Audio & Sound Design
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 39', 'Audio & Sound Design'),

    ('lead',
     'The audio direction for RISE A PI DRAGON is built on three pillars: region-defining music scores, a dragon vocalization system that gives every dragon a unique voice, and an 800+ sound effect library covering every gameplay event. Music is adaptive — it shifts intensity based on combat state, time of day, and emotional context. The audio mix is mixed in 5.1 surround on PC and stereo on mobile, with adaptive compression for mobile speakers.'),

    ('h2', '39.1  Music Direction Per Region'),
    ('p',
     'Each of the nine regions has a dedicated musical theme composed by the studio’s lead composer, with arrangements for exploration, combat, boss encounter, and ambient (idle) states. The musical palette draws from region-appropriate instrumentation: Fire Volcano uses taiko drums and brass; Frozen Kingdom uses celesta and strings; Sky Islands uses woodwinds and harp; Ancient Forest uses pan flutes and acoustic guitar; Shadow Realm uses low strings and choral pads; Crystal Desert uses santur and frame drums; Ocean Empire uses cello and ambient pads; Void Dimension uses experimental synthesis and processed vocals; Cosmic Gate uses full orchestra with ethereal choir.'),

    ('table',
     ['Region', 'Primary Instrumentation', 'Tempo Range', 'Mood'],
     [
        [('Fire Volcano', True), 'Taiko, brass, shawm', '90–140 BPM', 'Driving, intense'],
        [('Frozen Kingdom', True), 'Celesta, strings, choir', '60–80 BPM', 'Vast, serene'],
        [('Sky Islands', True), 'Woodwinds, harp, bells', '80–110 BPM', 'Free, dreamlike'],
        [('Ancient Forest', True), 'Pan flute, guitar, strings', '70–100 BPM', 'Mysterious, alive'],
        [('Shadow Realm', True), 'Low strings, choir, dark pads', '50–70 BPM', 'Ominous, sacred'],
        [('Crystal Desert', True), 'Santur, frame drums, ney', '80–120 BPM', 'Harsh, beautiful'],
        [('Ocean Empire', True), 'Cello, ambient pads, harp', '60–90 BPM', 'Calm, deep'],
        [('Void Dimension', True), 'Synthesis, processed vocals', '60–80 BPM', 'Alien, awe-full'],
        [('Cosmic Gate', True), 'Full orchestra, ethereal choir', '70–100 BPM', 'Transcendent'],
     ],
     [0.20, 0.36, 0.18, 0.26]),

    ('h2', '39.2  Dragon Vocalization System'),
    ('p',
     'Each dragon has a unique vocal signature derived from its element and personality. The vocalization system combines element-specific base timbres (fire dragons are raspy and guttural; water dragons are melodic and tonal; shadow dragons are whispery and resonant) with personality-specific inflection patterns (Brave dragons vocalize assertively; Curious dragons vocalize with rising inflection; Lazy dragons vocalize with low energy). The combinations produce 12 elements × 10 personalities = 120 distinct vocal signatures, ensuring every dragon sounds different.'),

    ('p',
     'Vocalizations cover six categories: idle (low-frequency, infrequent), happy (rising pitch, repetitive), angry (harsh, guttural), pained (sharp, brief), combat (aggressive, rhythmic), and bonding (soft, melodic). Each category has 4–8 variations per vocal signature, totaling approximately 5,760 individual vocalization audio files in the launch library. The system uses layered synthesis to combine base timbres with inflection patterns at runtime, reducing file size while preserving uniqueness.'),

    ('h2', '39.3  SFX Taxonomy'),
    ('table',
     ['Category', 'Count', 'Examples'],
     [
        [('Egg & Hatching', True), '~40', 'Egg crack, shell break, light burst, first cry'],
        [('UI & Menu', True), '~120', 'Button tap, menu open, tab switch, error beep'],
        [('Combat — Melee', True), '~150', 'Claw swipe, bite, tail whip, block, parry, hit'],
        [('Combat — Skills', True), '~300', 'Fire breath, ice shard, lightning bolt, healing pulse'],
        [('Combat — Ultimate', True), '~80', 'Cosmic flame, void rift, celestial light'],
        [('Training', True), '~60', 'Flight loop, weight lift, mana channel, block practice'],
        [('Environment', True), '~200', 'Wind, water, fire crackle, crystal chime, void hum'],
        [('Footsteps', True), '~50', 'Walk, run, fly, land — per surface type'],
        [('Total SFX', True), '~1,000', 'Comprehensive coverage of all gameplay events'],
     ],
     [0.28, 0.12, 0.60]),

    ('h2', '39.4  Adaptive Music Layers'),
    ('p',
     'Music is implemented as layered stems that adapt to gameplay state. Each region has four layers: ambient (low intensity, exploration), active (medium intensity, combat), peak (high intensity, boss encounter), and resolution (post-combat cooldown). Layers crossfade smoothly based on game state — when combat begins, the active layer fades in over 2 seconds while the ambient layer fades out. The adaptive system is built on Wwise (or FMOD if Godot integration issues arise) and supports per-layer parameter control for fine-tuned emotional response.'),

    ('h2', '39.5  Mix Bus Structure'),
    ('p',
     'The audio mix uses a six-bus structure: Music, SFX, Voice, UI, Ambient, and Master. Each bus has independent volume control accessible in player settings. The Music bus ducks 6dB when Voice or important SFX play, ensuring dialogue and combat cues remain audible. Mobile builds use additional dynamic range compression to accommodate earbuds and phone speakers. PC builds support 5.1 surround with music on the front channels, SFX distributed across all channels, and ambient on the rear channels for immersion.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 40 — Asset List
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 40', 'Asset List'),

    ('lead',
     'This chapter quantifies the master asset list for RISE A PI DRAGON. The numbers below are the production budget for the launch version (Year 1); subsequent live-ops content drops add 10–15% per quarter. The asset list is the primary input to the production budget (Chapter 48) and team structure (Chapter 49).'),

    ('h2', '40.1  3D Model Asset Counts'),
    ('table',
     ['Asset Category', 'Count', 'Poly Budget (Avg)', 'Notes'],
     [
        [('Dragons — Per rarity × stage', True), '6 rarities × 10 stages × 12 elements = 720 base models', '12K–60K tris', 'Reuses rigging across stages'],
        [('Dragons — Mutation variants', True), '8 mutations × 4 visual variants = 32', '20K–80K tris', 'Overlay on base model'],
        [('Eggs', True), '6 rarities × 1 model = 6', '2K tris', 'Single model with material swap'],
        [('Region — Boss models', True), '9 regions × 1 boss = 9', '60K–150K tris', 'Hero boss models'],
        [('Region — Creature models', True), '9 regions × 8 creatures = 72', '4K–15K tris', 'NPCs and ambient creatures'],
        [('Region — Architecture', True), '9 regions × 12 buildings = 108', '5K–30K tris', 'Ruins, structures, points of interest'],
        [('Region — Props', True), '9 regions × 30 props = 270', '500–5K tris', 'Rocks, plants, debris, decorations'],
        [('Land — Buildings', True), '8 building types × 10 levels = 80', '10K–40K tris', 'Player-owned structures'],
        [('Land — Customization', True), '20 terrain themes × 4 variations = 80', '500–3K tris', 'Cosmetic variations'],
        [('Player Cosmetics', True), '200+ dragon skins, 50+ mount cosmetics', '5K–20K tris', 'Monetization assets'],
        [('Total 3D Models', True), '~1,377', '—', 'Launch version complete library'],
     ],
     [0.30, 0.28, 0.18, 0.24]),

    ('h2', '40.2  2D Asset Counts'),
    ('table',
     ['Asset Category', 'Count', 'Resolution', 'Notes'],
     [
        [('UI — Icons', True), '~3,000', '64×64 to 256×256', 'Skills, items, eggs, dragons'],
        [('UI — Frames & Backgrounds', True), '~200', '1920×1080', 'Screen backgrounds, frames'],
        [('Concept Art — Dragons', True), '~600', '2048×2048', 'Per rarity × stage × element'],
        [('Concept Art — Regions', True), '~120', '3840×2160', '12+ hero shots per region'],
        [('Concept Art — NPCs', True), '~80', '1024×1024', 'Key NPC portraits'],
        [('Loading Screen Art', True), '~40', '1920×1080', 'Per region + per major event'],
        [('Marketing Art', True), '~50', 'Various', 'Key art for press, store, social'],
        [('Total 2D Assets', True), '~4,090', '—', 'Launch version 2D library'],
     ],
     [0.32, 0.14, 0.22, 0.32]),

    ('h2', '40.3  VFX Library'),
    ('table',
     ['VFX Category', 'Count', 'Particle Budget', 'Notes'],
     [
        [('Combat — Skill impacts', True), '~200', '200–2,000 particles', 'Per element × skill type'],
        [('Combat — Ultimate cinematics', True), '~80', '1,000–10,000 particles', 'Per dragon class'],
        [('Environment — Ambient', True), '~120', '100–500 particles', 'Snow, rain, embers, leaves'],
        [('Environment — Weather', True), '~40', '500–2,000 particles', 'Storms, fog, aurora'],
        [('Egg & Evolution', True), '~60', '500–5,000 particles', 'Hatching, evolving moments'],
        [('UI VFX', True), '~100', '50–200 particles', 'Button feedback, transitions'],
        [('Total VFX', True), '~600', '—', 'Launch version VFX library'],
     ],
     [0.32, 0.10, 0.22, 0.36]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 41 — Animation List
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 41', 'Animation List'),

    ('lead',
     'Animation is the largest single asset category by count. Each dragon stage requires 40–80 unique animations covering idle, feeding, training, combat, evolution, and bonding. The full animation library for the launch version exceeds 8,000 individual animation clips. This chapter provides the animation taxonomy and per-stage count breakdown.'),

    ('h2', '41.1  Animation Taxonomy Per Stage'),
    ('table',
     ['Stage', 'Idle', 'Feed/Train', 'Combat', 'Evolution', 'Bond', 'Total Per Stage'],
     [
        [('Stage 1 — Egg', True), '3 (rocking)', '6 (mini-game)', '—', '1 (hatching)', '—', '10'],
        [('Stage 4 — Baby', True), '8', '15', '20', '3', '8', '54'],
        [('Stage 5 — Juvenile', True), '10', '20', '30', '4', '10', '74'],
        [('Stage 6 — Adult', True), '12', '25', '40', '5', '12', '94'],
        [('Stage 7 — Ancient', True), '14', '25', '45', '6', '14', '104'],
        [('Stage 8 — Legendary', True), '15', '25', '50', '7', '15', '112'],
        [('Stage 9 — Mythic', True), '16', '25', '55', '8', '16', '120'],
        [('Stage 10 — Celestial', True), '18', '25', '60', '9', '18', '130'],
     ],
     [0.18, 0.10, 0.14, 0.12, 0.14, 0.10, 0.22]),

    ('h2', '41.2  Combat Animation Set'),
    ('p',
     'Combat animations are the highest-skill-cap element of the animation library. Each combat animation has startup frames (telegraphing intent), active frames (impact), recovery frames (commitment), and cooldown (resource gating). The total combat animation count is approximately 4,000 — covering melee attacks, ranged attacks, skills, ultimates, blocks, dodges, staggers, knockdowns, and victory/defeat poses. Each animation must satisfy the twelve animation principles documented in Chapter 5; QC rejects any animation that violates any principle.'),

    ('h2', '41.3  NPC Animations'),
    ('p',
     'NPCs require a smaller animation library per character (approximately 20 animations each — idle, walk, run, talk, gesture, emote). With approximately 80 NPCs in the launch version, the NPC animation library totals approximately 1,600 clips. NPCs use a shared "generic humanoid" rig where possible, reducing the unique-animation count by 60%.'),

    ('h2', '41.4  Environment Animations'),
    ('p',
     'Environment animations cover water flow, foliage sway, weather effects, mechanical structures (portals, doors, elevators), and ambient creature movement. Total environment animation count is approximately 400 clips, distributed across all nine regions. Environment animations are typically looping and use minimal keyframes with procedural noise for natural variation.'),

    ('h2', '41.5  Animation Production Pipeline'),
    ('p',
     'Animations are produced through a four-stage pipeline: (1) reference video capture of real-world animal motion (lizards, birds, bats) for biological plausibility; (2) keyframe animation by senior animators for hero animations (ultimates, evolution cinematics); (3) motion capture cleanup for humanoid NPC animations; (4) procedural animation for secondary motion (cloth, hair, tail lag) using physics simulation. The pipeline produces approximately 200 animations per month at full production tempo, requiring 40 months to produce the 8,000-animation launch library — hence the 24-month pre-launch production timeline requires parallel team scaling.'),

    ('h2', '41.6  Animation Total Summary'),
    ('table',
     ['Category', 'Animation Count'],
     [
        [('Dragon per-stage (sum across 8 stages × 12 elements)', True), '~5,200'],
        [('Mutation overlay animations', True), '~200'],
        [('Combat — Shared across dragons', True), '~1,200'],
        [('NPC animations', True), '~1,600'],
        [('Environment animations', True), '~400'],
        [('UI animations (transitions, feedback)', True), '~200'],
        [('Total Launch Library', True), '~8,800'],
     ],
     [0.62, 0.38]),
]
