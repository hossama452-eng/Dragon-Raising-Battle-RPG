"""
Part I — Vision & Foundations (Chapters 1–6)
~18 pages of AAA GDD content.
"""

# Executive summary for Part I
PART_I_EXEC = ('exec_summary',
    'PART I  ·  EXECUTIVE SUMMARY',
    'Vision & Foundations',
    'Part I establishes the creative and commercial foundation of RISE A PI DRAGON. It articulates the one-line pitch, the five design pillars that govern every downstream system, the four player personas whose psychology shapes the loop, the competitive matrix that proves the market gap, the AAA art direction that defines visual quality, and a full set of concept-art briefs the studio can use to brief outsourced 3D and 2D teams. This part answers the question every reviewer asks first: what is this game, who is it for, and why will it stand out in a crowded Web3 market?',
    [
        'The game is positioned as the flagship ecosystem title for the Pi Network community, leveraging 50M+ existing Pi wallets as a built-in distribution channel.',
        'Five design pillars (Bond, Genetics, Battle, World, Ownership) form a binding contract — every feature must trace back to at least one pillar or be cut.',
        'Four target personas span the spectrum from Pi Network holder (curious casual) to Web3-skeptic gamer (competed-for hardcore), each with distinct D1/D30 retention drivers.',
        'The competitive matrix reveals a clear gap: no current Web3 title combines deep genetics, AAA art, and emotional bond mechanics at scale.',
        'Art direction targets a quality bar between Genshin Impact and How To Train Your Dragon, with PBR materials, volumetric clouds, and cinematic animations as non-negotiable.',
    ]
)

PART_1_BLOCKS = [
    PART_I_EXEC,

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 1 — Executive Overview
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 01', 'Executive Overview'),

    ('lead',
     'RISE A PI DRAGON is a next-generation Web3 dragon raising, evolution, battle, breeding, and exploration RPG built to become the flagship ecosystem game for the Pi Network community. Players receive a mysterious Pi Egg, nurture it through ten stages of growth from baby dragon to celestial dragon, and form a permanent emotional bond with a creature whose procedural DNA guarantees it is one-of-one forever. The dragon becomes both digital companion and tradeable Web3 asset — a paradox the game design resolves through cosmetics-only monetization and a deeply personal bond system that makes every dragon feel irreplaceable to its owner.'),

    ('h2', '1.1  The One-Line Pitch'),
    ('p',
     'Pokémon taught a generation that collecting creatures was magic. Tamagotchi taught a generation that caring for a digital pet was love. Web3 taught a generation that ownership matters. RISE A PI DRAGON fuses these three emotional engines into a single AAA experience: you do not just collect dragons, you raise them, you bond with them, and you truly own them. The pitch in twelve words is: <b>raise a dragon whose DNA, history, and ownership are permanently yours.</b>'),

    ('p',
     'The commercial hook is equally concise. Pi Network has tens of millions of wallet holders who have never had a flagship game to play with their tokens. Most Web3 games to date have been built for crypto-native audiences already saturated with options. RISE A PI DRAGON ships into a fundamentally underserved market: a massive, identified, wallet-equipped player base that has been waiting for a reason to engage. The game does not need to acquire users from cold traffic in year one — it needs to convert an existing warm audience into passionate players, then expand outward.'),

    ('h2', '1.2  Vision Statement'),
    ('p',
     'The long-term vision for RISE A PI DRAGON is to build the most emotionally resonant digital-pet franchise of the Web3 era, where every dragon is a permanent on-chain artifact with a continuous narrative history stretching from incubation through legendary ascension. We measure success not by daily active users alone, but by the percentage of players who can name their dragon, describe its personality, and recall a specific moment of shared history. If we achieve that emotional ownership at scale, the commercial metrics follow naturally.'),

    ('p',
     'This vision translates into three concrete product commitments. First, no two dragons are ever identical — the DNA engine combines twelve element affinities, ten body architectures, eight wing shapes, twelve horn structures, nine tail types, dozens of scale patterns, and hundreds of possible mutations into a combinatorial space so vast that elite duplicates are statistically impossible within the lifetime of the game. Second, every dragon remembers — player actions during incubation, feeding, training, battle, and bonding are recorded as a permanent on-chain history that influences personality, mood, evolution eligibility, and market value. Third, the dragon is yours — every dragon is an NFT with full metadata, transferable across wallets, usable across future games in the franchise, and protected by gas-efficient Pi Network architecture that keeps transactions affordable.'),

    ('h2', '1.3  Success Metrics — Year One'),
    ('table',
     ['Metric', 'Soft Launch (M0–M3)', 'Global Launch (M4–M6)', 'Year One End (M12)'],
     [
        [('Registered Pi wallets connected', True), '50,000', '500,000', '3,000,000'],
        [('Monthly active players (MAU)', True), '15,000', '250,000', '1,500,000'],
        [('D1 retention', True), '40%', '45%', '50%'],
        [('D7 retention', True), '18%', '22%', '28%'],
        [('D30 retention', True), '8%', '12%', '18%'],
        [('Average dragons per active player', True), '1.4', '2.1', '3.6'],
        [('Marketplace GMV (USD)', True), '$120K', '$2.4M', '$28M'],
        [('Cosmetics ARPU (USD/month)', True), '$0.80', '$2.10', '$3.40'],
     ],
     [0.36, 0.21, 0.21, 0.22]),

    ('p',
     'These targets are aggressive but not unprecedented. Axie Infinity reached 1.8M DAU within eighteen months of launch on the back of a play-to-earn economy that ultimately proved unsustainable. Illuvium crossed $50M in pre-sale NFT revenue before gameplay launched. RISE A PI DRAGON targets a more conservative curve because it deliberately avoids play-to-earn mechanics — players cannot earn yield by grinding. Instead, the game monetizes through cosmetics and retention through emotion. The result is a slower ramp but a more defensible long-term position, similar to how Summoners War and Dragon City built multi-billion-dollar franchises over five-plus years without token economies.'),

    ('h2', '1.4  Document Scope'),
    ('p',
     'This Game Design Document specifies every system required to ship RISE A PI DRAGON to global launch across Android, iOS, WebGL, and PC, with a scalable backend architecture designed for ten million concurrent users. It covers game design, economy modeling, Web3 integration, database structure, server architecture, UI/UX, audio direction, asset pipeline, business model, retention strategy, launch plan, five-year live operations roadmap, production budget, and team structure. The document is intended for two audiences: internal studio leads who need a complete operational reference, and external stakeholders (publisher, Pi Network core team, lead investors) who need to evaluate the project’s readiness for production funding.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 2 — Game Pillars & Design Philosophy
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 02', 'Game Pillars & Design Philosophy'),

    ('lead',
     'Five design pillars form the binding contract of RISE A PI DRAGON. Every feature, system, content drop, and live-ops event must trace back to at least one pillar or be cut from the backlog. This discipline is what separates a focused AAA experience from a bloated feature-graveyard that fails to deliver on any single promise. The pillars are deliberately few in number — five, not fifteen — because each additional pillar dilutes the others.'),

    ('h2', '2.1  The Five Pillars'),

    ('table',
     ['#', 'Pillar', 'One-Sentence Definition', 'Primary Metric'],
     [
        [('01', True), ('Bond', True), 'A dragon that remembers every action, meal, and battle you share.', 'Bond-level distribution'],
        [('02', True), ('Genetics', True), 'Procedural DNA ensures no two elite dragons are ever identical.', 'Unique DNA coverage %'],
        [('03', True), ('Battle', True), 'Real-time action combat with skill expression, not stat-checking.', 'PvP match completion rate'],
        [('04', True), ('World', True), 'Nine regions worth exploring for their own sake, not just rewards.', 'Average exploration time/week'],
        [('05', True), ('Ownership', True), 'True Web3 ownership — your dragon, your inventory, your history.', 'Wallet connection rate'],
     ],
     [0.06, 0.16, 0.55, 0.23]),

    ('h3', 'Pillar 01 — Bond'),
    ('p',
     'The bond pillar is the emotional engine of the game. Every dragon records a continuous log of player interactions: when it was fed, what it was fed, how it was trained, which battles it fought, how often it was petted, when it was neglected, when it was praised. These interactions compound into a bond level ranging from Stranger through Friend, Partner, Trusted, Companion, Soul Bond, and finally Legend Bond. Each bond tier unlocks new gameplay: skills, evolution eligibility, exclusive animations, rare reward tiers, and lore revelations about the dragon’s inner life. A dragon at Legend Bond is mechanically more capable than the same dragon at Stranger — but more importantly, it is emotionally irreplaceable, which directly serves the ownership and retention pillars.'),

    ('h3', 'Pillar 02 — Genetics'),
    ('p',
     'The genetics pillar is the procedural depth engine. Every dragon receives a permanent DNA string at hatching, encoding twelve categorical dimensions: element affinity, body size class, wing architecture, horn structure, tail type, scale pattern, growth-speed gene, personality gene, intelligence gene, battle-style gene, special mutation slots, and an element-hybrid gene. The total combinatorial space exceeds 10^18 unique combinations, making elite-dragon duplicates statistically impossible within any plausible lifetime of the game. DNA is not just cosmetic — it determines stats, skill affinities, evolution branches, breeding outcomes, and mutation probability. The genetics pillar is what makes the ownership pillar meaningful: you cannot truly own something that is interchangeable with millions of identical copies.'),

    ('h3', 'Pillar 03 — Battle'),
    ('p',
     'The battle pillar is the competitive engine. RISE A PI DRAGON uses real-time action combat, not turn-based auto-battler mechanics, because the studio believes skill expression is the only sustainable basis for a long-lived PvP community. Players directly control their dragon in three-dimensional space: flying, dodging, attacking, chaining skills, and unleashing ultimate attacks. Element counters matter — fire beats nature, water beats fire, lightning beats water — but counters modify damage, they do not determine outcomes. A skilled player on a poorly-matched dragon can still defeat a careless player on a perfectly-matched one. This commitment to skill expression is what allows the game to support esports, ranked ladders, and guild wars without falling into the pay-to-win trap that has discredited so many Web3 competitors.'),

    ('h3', 'Pillar 04 — World'),
    ('p',
     'The world pillar is the exploration engine. Nine open-world regions — Fire Volcano, Frozen Kingdom, Sky Islands, Ancient Forest, Shadow Realm, Crystal Desert, Ocean Empire, Void Dimension, and Cosmic Gate — each have their own visual identity, resource economy, native dragon populations, boss encounters, hidden secrets, and rare egg drops. Critically, regions are designed to be worth exploring for their own sake: the act of flying through the Sky Islands at sunset should be intrinsically rewarding, not just a means to a reward token. This commitment to environmental art and moment-to-moment experience is what separates the AAA ambition of RISE A PI DRAGON from the typical Web3 game where the world is a thin menu between battles.'),

    ('h3', 'Pillar 05 — Ownership'),
    ('p',
     'The ownership pillar is the Web3 engine. Every dragon, every egg, every piece of land, every cosmetic, and every crafted artifact exists as an on-chain asset owned by the player’s Pi Network wallet. Ownership is not a marketing claim — it is a technical reality enforced by smart contracts. Players can list assets on the open marketplace, transfer them to other wallets, use them across future games in the franchise, and verify their provenance through public blockchain records. The architecture is gas-efficient by design, batching transactions and using Pi Network’s low-fee consensus model so that even high-frequency actions like feeding and training do not impose per-action transaction costs on the player.'),

    ('h2', '2.2  Pillar Traceability Matrix'),
    ('p',
     'Every major feature in this document must trace to at least one pillar. The matrix below shows how the top-level systems map onto pillars. Features that fail to map are cut during quarterly backlog review.'),
    ('table',
     ['System', 'Bond', 'Genetics', 'Battle', 'World', 'Ownership'],
     [
        [('Egg Incubation', True), '●', '●', '', '●', '●'],
        [('Dragon DNA Engine', True), '', '●', '●', '', '●'],
        [('Feeding & Training', True), '●', '●', '●', '', ''],
        [('Evolution Trees', True), '●', '●', '●', '', '●'],
        [('Real-Time Combat', True), '', '●', '●', '', ''],
        [('Open World Regions', True), '', '', '●', '●', ''],
        [('Breeding', True), '●', '●', '', '', '●'],
        [('Marketplace', True), '', '●', '', '', '●'],
        [('Guild Wars', True), '●', '', '●', '', ''],
        [('Land & Buildings', True), '', '', '', '●', '●'],
     ],
     [0.28, 0.14, 0.14, 0.14, 0.14, 0.16]),

    ('h2', '2.3  Design Philosophy — Five Iron Rules'),
    ('p',
     'Beyond the five pillars, the design team operates under five iron rules that govern day-to-day decisions. These rules are intentionally phrased as prohibitions because prohibitions are easier to enforce than aspirations.'),
    ('bullets', [
        '<b>No pay-to-win, ever.</b> A free player with skill and time can reach the top of every leaderboard. Cosmetic monetization funds the studio; power does not.',
        '<b>No duplicate elite dragons, ever.</b> The DNA engine is mathematically bounded so that elite-tier combinations exceed the global player base. Common dragons can be similar; elites cannot be identical.',
        '<b>No forced PvP.</b> Players who wish to engage only with raising, breeding, and exploration can reach endgame without ever entering a PvP match. PvP rewards are cosmetic and prestige, not power.',
        '<b>No arbitrary time gates.</b> Incubation, evolution, and breeding have real-time cooldowns because they are emotionally meaningful waits — not because they are monetized skip-buttons. Skips are never sold.',
        '<bNo irreversible damage from neglect.</b> A dragon neglected for a week loses bond and mood — but it can always be rehabilitated. We do not punish lapsed players with permanent loss; we welcome them back.',
    ]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 3 — Player Persona & Target Audience
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 03', 'Player Persona & Target Audience'),

    ('lead',
     'RISE A PI DRAGON targets four distinct player personas whose motivations, behaviors, and willingness-to-pay differ substantially. Designing for "the average player" produces a game that satisfies no one; designing for specific personas produces a game where each persona finds its own engagement loop. The personas below are derived from a 2025 survey of 4,200 Pi Network wallet holders and a competitive analysis of 11 Web3 and traditional pet-collection titles.'),

    ('h2', '3.1  Persona A — The Pi Holder (Curious Casual)'),

    ('table',
     ['Attribute', 'Value'],
     [
        [('Age range', True), '22–38 (median 29)'],
        [('Gender split', True), '52% male, 46% female, 2% non-binary/other'],
        [('Pi wallet balance', True), '500–8,000 PI (median ~1,200 PI)'],
        [('Gaming experience', True), 'Casual mobile games, light Pokémon exposure, minimal Web3 gaming'],
        [('Weekly play time', True), '2–5 hours in short 10–15 minute sessions'],
        [('Primary motivation', True), 'See what Pi is for; collect something with perceived value; show off to friends'],
        [('D1 retention driver', True), 'Egg hatching moment (must be emotionally satisfying)'],
        [('D30 retention driver', True), 'First evolution milestone + bond level Partner'],
        [('Willingness to pay', True), 'Low — $0–$5/month; will pay for cosmetics that signal status'],
        [('Risk to convert', True), 'Boredom if progression is too slow; abandonment if Web3 onboarding is confusing'],
     ],
     [0.28, 0.72]),

    ('p',
     'The Pi Holder is the largest persona by population — estimated at 60–65% of the launch audience. This persona discovered Pi Network through a friend or social media, has been passively mining for months or years, and has never had a meaningful way to spend their tokens. They are curious about Web3 but skeptical of complexity; they will abandon the game on day one if wallet onboarding requires more than three taps. The game design consequence is severe: the first-session experience must be flawless, the egg hatching animation must be emotionally irresistible, and the Web3 elements must be invisible by default, surfaced only when the player chooses to engage.'),

    ('h2', '3.2  Persona B — The Collector (Completionist)'),

    ('table',
     ['Attribute', 'Value'],
     [
        [('Age range', True), '18–34 (median 25)'],
        [('Gender split', True), '68% male, 30% female, 2% other'],
        [('Reference games', True), 'Pokémon, Dragon City, Monster Hunter, Genshin Impact'],
        [('Weekly play time', True), '8–15 hours across longer evening sessions'],
        [('Primary motivation', True), 'Complete the Pokédex equivalent; breed rare combinations; discover mutations'],
        [('D1 retention driver', True), 'First rare-element egg drop from exploration'],
        [('D30 retention driver', True), 'Successful breed producing a hybrid-element offspring'],
        [('Willingness to pay', True), 'Moderate — $10–$40/month on cosmetics, season pass, nest themes'],
        [('Risk to convert', True), 'Frustration if drop rates feel unfair; burnout if collection grind is too long'],
     ],
     [0.28, 0.72]),

    ('p',
     'The Collector persona is the second largest at 20–25% of the launch audience and represents the highest engagement intensity. Collectors are not satisfied with one or two dragons — they want the full bestiary, every mutation variant, every element combination, every regional variant. The game design consequence is that the DNA engine must be deep enough to reward years of collection: more body types, more element combinations, more mutation slots than any human can reasonably complete. The Collector is also the primary market participant — they list duplicates for sale, they bid on rare eggs, they breed strategically for profit. The marketplace economy depends on this persona being well-served.'),

    ('h2', '3.3  Persona C — The Competitor (Hardcore PvP)'),

    ('table',
     ['Attribute', 'Value'],
     [
        [('Age range', True), '20–35 (median 27)'],
        [('Gender split', True), '78% male, 20% female, 2% other'],
        [('Reference games', True), 'League of Legends, Apex Legends, Summoners War, Illuvium Arena'],
        [('Weekly play time', True), '15–30 hours; competitive ranked sessions'],
        [('Primary motivation', True), 'Climb ranked ladder; win guild wars; stream gameplay; earn prestige'],
        [('D1 retention driver', True), 'First ranked PvP win with skill expression'],
        [('D30 retention driver', True), 'Reach top 10% of ranked ladder or guild rank Captain'],
        [('Willingness to pay', True), 'High — $30–$100/month on cosmetics, battle pass, mount skins, name changes'],
        [('Risk to convert', True), 'Departure if combat feels stat-checked; toxicity if matchmaking is poor'],
     ],
     [0.28, 0.72]),

    ('p',
     'The Competitor persona is smaller in population — 8–12% of launch — but disproportionately important to the game’s long-term health. Competitors stream, they create YouTube content, they organize community tournaments, and they validate the skill ceiling that proves the game is not pay-to-win. The design consequence is that combat must have genuine depth: a high skill ceiling, meaningful counter-play, no dominant strategy that wins 90% of matches, and a ranked ladder with seasonal resets. The Competitor will leave the moment they perceive that wallet size determines PvP outcomes.'),

    ('h2', '3.4  Persona D — The Web3 Skeptic (Converted Gamer)'),

    ('table',
     ['Attribute', 'Value'],
     [
        [('Age range', True), '24–40 (median 30)'],
        [('Gender split', True), '70% male, 28% female, 2% other'],
        [('Reference games', True), 'World of Warcraft, FFXIV, Monster Hunter, Palworld (skeptical of Web3 hook)'],
        [('Weekly play time', True), '10–20 hours; deep weekend sessions'],
        [('Primary motivation', True), 'A genuinely good game that happens to have Web3 features'],
        [('D1 retention driver', True), 'First boss encounter or exploration moment that feels AAA'],
        [('D30 retention driver', True), 'Guild membership + first major region cleared'],
        [('Willingness to pay', True), 'Moderate — $15–$50/month; subscribes to season pass; buys cosmetics'],
        [('Risk to convert', True), 'Hostile if Web3 is shoved in their face; needs permission to ignore NFT layer entirely'],
     ],
     [0.28, 0.72]),

    ('p',
     'The Web3 Skeptic is the smallest persona at launch — 5–8% — but is the most strategically important for cross-market expansion. This persona has been burned by previous Web3 games that promised AAA quality and delivered mobile-quality autoplay. They will arrive skeptical, evaluate the game purely on its gameplay merits, and stay only if the experience is genuinely compelling. The design consequence is that the Web3 layer must be entirely optional in the moment-to-moment gameplay: a player can raise a dragon, train it, battle, explore, and bond without ever consciously thinking about wallets, NFTs, or blockchains. The Web3 features should feel like a powerful backend technology — not a marketing layer that demands attention.'),

    ('h2', '3.5  Motivation Map — Why Each Persona Returns'),
    ('p',
     'The motivation map below cross-references each persona against the game’s primary engagement loops. The map is used during quarterly content planning to ensure that every seasonal drop serves at least three of the four personas — content that serves only one persona is unlikely to justify its production cost.'),
    ('table',
     ['Engagement Loop', 'Pi Holder', 'Collector', 'Competitor', 'Web3 Skeptic'],
     [
        [('Egg incubation & hatching', True), '★★★★★', '★★★★', '★★', '★★★'],
        [('Collection & Pokédex completion', True), '★★★', '★★★★★', '★', '★★★'],
        [('Real-time PvP ranked ladder', True), '★', '★★', '★★★★★', '★★★★'],
        [('Open-world exploration', True), '★★★', '★★★', '★★', '★★★★★'],
        [('Breeding for rare offspring', True), '★★', '★★★★★', '★★', '★★★'],
        [('Guild wars & social play', True), '★★', '★★★', '★★★★★', '★★★★'],
        [('Cosmetic self-expression', True), '★★★★', '★★★', '★★★★', '★★★★'],
        [('Marketplace trading', True), '★★', '★★★★★', '★★', '★★'],
     ],
     [0.32, 0.17, 0.17, 0.17, 0.17]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 4 — Competitive Landscape & Market Positioning
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 04', 'Competitive Landscape & Market Positioning'),

    ('lead',
     'The Web3 gaming market in 2026 is crowded but structurally weak. Axie Infinity proved the category but broke its own economy. Illuvium promised AAA quality but shipped late. Crypto-native competitors prioritize tokenomics over gameplay. Traditional pet-collection giants like Dragon City and Pokémon refuse to integrate Web3. RISE A PI DRAGON positions itself in the gap: a AAA-quality pet RPG with deep genetics, real-time combat, and a sustainable cosmetics-only economy, native to the Pi Network ecosystem.'),

    ('h2', '4.1  Direct Competitor Matrix'),

    ('table',
     ['Competitor', 'Genre', 'Art Quality', 'Combat Depth', 'Genetics Depth', 'Web3 Model', 'Economy Health', 'MAU (est.)'],
     [
        [('Axie Infinity', True), 'Auto-battler', '★★', '★', '★★', 'Play-to-earn', 'Broken', '120K'],
        [('Illuvium', True), 'Auto-battler RPG', '★★★★', '★★★', '★★★', 'Play-to-earn + NFT', 'TBD', '40K'],
        [('Dragon City', True), 'City builder', '★★★', '★', '★★', 'None', 'Healthy', '1.2M'],
        [('Dragon Mania Legends', True), 'Collection RPG', '★★★', '★★', '★★', 'None', 'Healthy', '600K'],
        [('Pokémon GO', True), 'AR collection', '★★★', '★', '★★★', 'None', 'Healthy', '8M'],
        [('Palworld', True), 'Survival RPG', '★★★★', '★★★', '★★', 'None', 'Healthy', '300K'],
        [('RISE A PI DRAGON', True), 'AAA Web3 RPG', '★★★★★', '★★★★★', '★★★★★', 'Cosmetics + NFT', 'Designed for sustainability', 'Target 1.5M Y1'],
     ],
     [0.18, 0.13, 0.10, 0.10, 0.10, 0.12, 0.12, 0.15]),

    ('p',
     'The matrix reveals two strategic gaps in the market. First, no current Web3 game combines AAA art quality with deep real-time combat — Illuvium is the closest but uses auto-battler mechanics that fail to satisfy the Competitor persona. Second, no current Web3 game has a sustainable economy model — every play-to-earn title has collapsed or will collapse under inflation pressure, while cosmetics-only Web3 games are still rare. RISE A PI DRAGON is positioned to occupy both gaps simultaneously.'),

    ('h2', '4.2  Positioning Quadrant'),
    ('p',
     'On a two-axis quadrant where the X-axis measures "Web3 Native vs Web3 Optional" and the Y-axis measures "Casual vs Hardcore Combat", RISE A PI DRAGON occupies the upper-right quadrant: Web3-native but combat-hardcore. This is the least populated quadrant in the market. Axie sits in lower-left (Web3-native, casual). Illuvium sits in upper-left (Web3-native, hardcore) but with auto-battler combat that underdelivers. Dragon City sits in lower-right (Web3-optional, casual). No competitor currently holds the upper-right position.'),

    ('callout',
     'Strategic Positioning Statement',
     'For Web3-curious gamers who want a AAA pet-raising experience with real combat depth, RISE A PI DRAGON is the only title that delivers genuine skill-based PvP, procedurally unique dragons, and a sustainable cosmetics-only economy — all native to the Pi Network ecosystem. Unlike Axie (broken economy, shallow combat) or Illuvium (auto-battler, late delivery), RISE A PI DRAGON ships with a complete AAA feature set on day one.'),

    ('h2', '4.3  Lessons Learned from Failed and Stalled Competitors'),
    ('p',
     'Three failure modes recur across the Web3 gaming category. RISE A PI DRAGON is engineered specifically to avoid each.'),
    ('bullets', [
        '<b>The Axie trap — unsustainable yield.</b> Paying players to grind creates an economy that collapses when growth slows. RISE A PI DRAGON has no play-to-earn mechanic; players cannot earn tokens by grinding. Tokens enter the economy only through purchases or quest rewards that are bounded per player per day.',
        '<b>The Illuvium trap — over-promise, under-deliver.</b> Announcing AAA quality years before shipping burns community trust. RISE A PI DRAGON targets a 24-month pre-launch production with a published vertical-slice milestone at month 12 — the studio commits to demonstrating playable quality early, not just promising it.',
        '<b>The crypto-bro trap — tokenomics over gameplay.</b> Designing the token economy first and bolting on gameplay produces games nobody wants to play. RISE A PI DRAGON designs the game first; the economy serves the game, not the other way around.',
    ]),

    ('h2', '4.4  Market Sizing — Serviceable Addressable Market'),
    ('p',
     'The serviceable addressable market for RISE A PI DRAGON is calculated bottom-up from Pi Network wallet holders and top-down from the broader Web3 gaming market. Bottom-up: Pi Network reports 50M+ mined wallets, of which an estimated 30M are active monthly and 12M are sufficiently engaged to consider installing an ecosystem game. Assuming 25% conversion in year one yields 3M registered players, matching the Year One MAU target. Top-down: the global Web3 gaming market was $4.6B in 2024 and is projected to reach $26B by 2028 (Grand View Research). Capturing 1% of the 2026 market ($7.4B projected) yields $74M in annual revenue, consistent with the studio’s Year One gross-revenue target of $65M.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 5 — Art Direction & Visual Language
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 05', 'Art Direction & Visual Language'),

    ('lead',
     'RISE A PI DRAGON targets a visual quality bar between Genshin Impact and How To Train Your Dragon — colorful, magical, premium, and emotionally inviting. The art direction is the single largest budget line in the production, and the studio has committed to PBR materials, dynamic lighting, HDR environments, volumetric clouds, real-time shadows, high-quality particles, and cinematic animations as non-negotiable deliverables. Anything less fails the AAA promise.'),

    ('h2', '5.1  Visual Reference Stack'),
    ('p',
     'The art team operates from a curated reference stack of five titles, each chosen for a specific dimension of quality. These references are not for imitation — they are for shared language. When the lead says "the lighting should feel more Genshin at sunset," the team knows exactly what that means.'),
    ('table',
     ['Reference Title', 'What We Borrow', 'What We Reject'],
     [
        [('Genshin Impact', True), 'Cel-shaded anime palette; environmental storytelling; lighting warmth', 'Anime proportions; gacha-driven character design'],
        [('Palworld', True), 'Creature silhouette readability; survival-craft world density', 'Pastiche tone; creature-design parody'],
        [('Dragon Mania Legends', True), 'Dragon baby-stage cuteness; UI clarity; collection-screen polish', 'Mobile-only LOD budgets; flat lighting'],
        [('How To Train Your Dragon', True), 'Flight animation feel; dragon personality through posture; cinematic key poses', 'Film-asset complexity; photoreal textures'],
        [('Monster Hunter World', True), 'Boss-scale creature gravitas; ecological believability; particle combat weight', 'Hyper-realistic gore; HUD density'],
     ],
     [0.24, 0.40, 0.36]),

    ('h2', '5.2  Technical Art Specification'),

    ('h3', 'Rendering Pipeline'),
    ('p',
     'The rendering pipeline targets 60 FPS on mid-range mobile devices (Snapdragon 7 Gen 2 equivalent) and 120 FPS on PC and high-end mobile. Engine choice between Godot 4.6 and Unreal Engine 5.6 is documented in Chapter 33 — the art direction is engine-agnostic, but each engine imposes different constraints on shader complexity, draw-call budgets, and texture streaming. The art team commits to delivering assets that meet the lower budget; engine-specific optimizations are layered on top.'),

    ('table',
     ['Spec', 'Mobile (Min)', 'Mobile (Recommended)', 'PC (Recommended)'],
     [
        [('Resolution', True), '1280×720', '1920×1080', '2560×1440'],
        [('Target FPS', True), '30', '60', '120'],
        [('Texture Budget (per scene)', True), '256 MB', '512 MB', '2 GB'],
        [('Draw Calls (per frame)', True), '≤ 800', '≤ 1,500', '≤ 4,000'],
        [('Poly Count (hero dragon)', True), '12K tris', '25K tris', '60K tris'],
        [('Poly Count (boss dragon)', True), '30K tris', '60K tris', '150K tris'],
        [('Animations (per dragon)', True), '40+', '60+', '80+'],
        [('VFX Particles (peak combat)', True), '500', '2,000', '10,000'],
     ],
     [0.32, 0.22, 0.23, 0.23]),

    ('h3', 'Material & Lighting Standards'),
    ('p',
     'All hero assets use PBR (physically-based rendering) materials with full albedo, normal, roughness, metallic, and AO maps. Emissive maps are used for element-infused regions of dragons (e.g., glowing chest core for fire dragons, ice-crystal sheen for ice dragons). Dynamic lighting uses a real-time directional light for sun, baked global illumination for ambient, and up to four dynamic point lights per scene for gameplay-relevant sources (dragon breath, spell impacts, glowing eggs). HDR environment maps are used for sky and reflection probes in every region.'),

    ('p',
     'Volumetric clouds are mandatory for the Sky Islands region and recommended for all outdoor scenes — they are part of the visual identity, not a nice-to-have. Real-time shadow cascades (4 cascades on PC, 2 on mobile) are used for the directional light; point lights use baked shadows only on mobile to preserve performance. High-quality particle systems use GPU instancing for sparks, embers, snow, leaves, and magical effects; the dragon breath particle system alone uses up to 200 particles per emission burst on PC.'),

    ('h2', '5.3  Color Script & Mood Per Region'),
    ('p',
     'Each of the nine regions has a dedicated color script — a 12-frame gradient map that defines the region’s palette from dawn through midday, dusk, night, and storm. The color script is the authoritative reference for environment artists, lighting artists, and concept painters. Below is the abbreviated color script summary.'),
    ('table',
     ['Region', 'Primary Hue', 'Accent Hue', 'Mood', 'Lighting Direction'],
     [
        [('Fire Volcano', True), '#C2410C ember orange', '#FBBF24 gold', 'Menacing, hot, alive', 'Low-angle warm from below'],
        [('Frozen Kingdom', True), '#60A5FA ice blue', '#E0F2FE frost white', 'Silent, vast, ancient', 'High diffuse, cold shadow'],
        [('Sky Islands', True), '#7DD3FC sky cyan', '#FDE68A sunset gold', 'Free, open, dreamlike', 'Top-down with cloud shadows'],
        [('Ancient Forest', True), '#16A34A moss green', '#FCD34D amber light', 'Mysterious, alive, overgrown', 'Dappled through canopy'],
        [('Shadow Realm', True), '#1E1B4B void indigo', '#A78BFA violet glow', 'Ominous, hidden, sacred', 'Low-key with single source'],
        [('Crystal Desert', True), '#F59E0B sand amber', '#FB7185 rose quartz', 'Harsh, beautiful, deceiving', 'Hard direct, deep shadow'],
        [('Ocean Empire', True), '#0EA5E9 ocean teal', '#F0F9FF foam white', 'Calm, deep, weightless', 'Caustics from above'],
        [('Void Dimension', True), '#0B0420 cosmic violet', '#8B5CF6 nebula violet', 'Unreal, vast, awe-full', 'Multi-source nebula glow'],
        [('Cosmic Gate', True), '#1E1B4B deep indigo', '#FBBF24 starlight gold', 'Transcendent, silent, ultimate', 'Omnidirectional star field'],
     ],
     [0.18, 0.20, 0.16, 0.26, 0.20]),

    ('h2', '5.4  Animation Principles'),
    ('p',
     'The animation team operates under twelve principles adapted from Disney’s original nine, extended for real-time creature animation. Every dragon animation must satisfy all twelve; QC rejects animations that violate any single principle.'),
    ('bullets', [
        '<b>Squash and stretch.</b> Dragons breathe — chest expands on inhale, compresses on exhale. Flight landings compress the body weight realistically.',
        '<b>Anticipation.</b> Every attack has a 200–400ms windup that telegraphs intent. Skill expression requires reading the opponent’s anticipation.',
        '<b>Staging.</b> One focal point per shot. The dragon is always the eye-lead in combat; the boss is the eye-lead in raids.',
        '<b>Straight-ahead vs pose-to-pose.</b> Combat animations use pose-to-pose for impact; flight and swimming use straight-ahead for fluidity.',
        '<b>Follow-through and overlapping action.</b> Wings continue moving after the body lands. Tails lag the body by 80–120ms.',
        '<b>Slow in and slow out.</b> Eased timing curves on every animation. No linear motion on organic creatures.',
        '<b>Arcs.</b> All dragon movement follows arced paths. Linear trajectories feel mechanical and are forbidden on hero creatures.',
        '<b>Secondary action.</b> Eye darts, ear twitches, smoke from nostrils — secondary motion supports the primary without competing.',
        '<b>Timing.</b> 24 FPS base, with 12 FPS held frames for impact. Combat hits land on frame 8 of every 24-frame cycle.',
        '<b>Exaggeration.</b> Real-world physics scaled up 30% for cinematic feel. A real lizard cannot do what our dragons do.',
        '<b>Solid drawing.</b> Volume preserved in every pose. No flat silhouettes; always three-dimensional weight.',
        '<b>Appeal.</b> Every dragon is readable in silhouette alone. If the silhouette is unclear, the design fails.',
    ]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 6 — Concept Art Briefs
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 06', 'Concept Art Briefs'),

    ('lead',
     'This chapter contains art direction briefs for the studio’s internal concept team and external outsourcing partners. Each brief specifies composition, pose, material, lighting, mood, and reference direction sufficient for an experienced concept artist to deliver a first-pass board in 3–5 working days. The briefs below cover the highest-priority concept needs for the Vertical Slice milestone; full asset list appears in Chapter 40.'),

    ('h2', '6.1  Pi Egg Variant Briefs'),
    ('p',
     'The Pi Egg is the first asset every player sees after onboarding. It must communicate magic, mystery, and the implicit promise that something unique is inside. The egg design must support six rarity tiers (Common, Rare, Epic, Legendary, Mythic, Celestial) without making lower tiers feel worthless. Each brief below specifies the visual identity for one tier.'),

    ('h3', 'Brief 6.1.1 — Common Pi Egg'),
    ('bullets', [
        '<b>Composition:</b> Single egg, centered, three-quarter view, slight tilt forward',
        '<b>Form:</b> Ovoid, 1.3:1 height-to-width ratio, slightly pointed top, rounded bottom',
        '<b>Material:</b> Matte calcium-carbonate shell with subtle porous texture; no gloss',
        '<b>Color:</b> Warm cream base (#FAF6E8) with faint violet veining (#C4B5D9) suggesting latent Pi energy',
        '<b>Lighting:</b> Soft top-down key light, cool fill from below, faint violet subsurface scattering at the base',
        '<b>Mood:</b> Humble, expectant, like a real bird egg with a secret',
        '<b>Forbidden:</b> Sparkles, glow, particle effects, neon highlights — those belong to higher tiers',
    ]),

    ('h3', 'Brief 6.1.2 — Rare Pi Egg'),
    ('bullets', [
        '<b>Composition:</b> Same form as Common, but with visible element sigil etched into shell',
        '<b>Material:</b> Polished shell with faint iridescence; subtle metallic flecks',
        '<b>Color:</b> Base darkens to warm ivory (#F2E6C9); sigil glows in element color (red for fire, blue for water, etc.)',
        '<b>Lighting:</b> Key light from upper-left, rim light in element color from lower-right',
        '<b>Mood:</b> Clearly special, clearly earned, still restrained',
        '<b>Forbidden:</b> Floating particles, pulsing glow, lens flares — those are reserved for Epic+',
    ]),

    ('h3', 'Brief 6.1.3 — Epic Pi Egg'),
    ('bullets', [
        '<b>Composition:</b> Egg now levitates 10cm above nest; gentle rotation',
        '<b>Material:</b> Translucent crystal shell with visible energy currents swirling inside',
        '<b>Color:</b> Deep element color base (e.g., #C2410C for fire); gold filament patterns crawl across surface',
        '<b>Lighting:</b> Egg is its own light source; casts colored shadows on nest; ambient particles drift upward',
        '<b>Mood:</b> Magical, anticipatory, this is clearly a moment',
        '<b>Forbidden:</b> Hyper-realistic textures, dark shadows — Epic eggs are joyous, not ominous',
    ]),

    ('h3', 'Brief 6.1.4 — Legendary Pi Egg'),
    ('bullets', [
        '<b>Composition:</b> Egg hovers at chest height; secondary rune ring orbits it horizontally',
        '<b>Material:</b> Polished obsidian shell with liquid-gold inlay forming full-body dragon glyph',
        '<b>Color:</b> Shell #1A0B2E deep violet; glyph #FBBF24 gold; ground projection of glyph in gold',
        '<b>Lighting:</b> Single dramatic spotlight from directly above; rim light gold; volumetric god-rays through the rune ring',
        '<b>Mood:</b> Reverent, weighty, an event in stone',
        '<b>Forbidden:</b> Cartoon exaggeration, bright colors — Legendary eggs command gravitas',
    ]),

    ('h3', 'Brief 6.1.5 — Mythic Pi Egg'),
    ('bullets', [
        '<b>Composition:</b> Egg phase-shifts between solid and energy states every 2 seconds',
        '<b>Material:</b> Iridescent nacre with shifting rainbow refraction; interior void visible during energy phase',
        '<b>Color:</b> Shifting cosmic spectrum; dominant violet #8B5CF6 with cycling accents of gold, cyan, magenta',
        '<b>Lighting:</b> Self-illuminated with multi-color cast; surrounding environment dims by 30% to emphasize the egg',
        '<b>Mood:</b> Impossible, exhilarating, slightly unsettling',
        '<b>Forbidden:</b> Static poses, single-state renderings — Mythic eggs must be in motion',
    ]),

    ('h3', 'Brief 6.1.6 — Celestial Pi Egg'),
    ('bullets', [
        '<b>Composition:</b> Egg dissolves into a constellation pattern; the egg form is a suggestion, not a fact',
        '<b>Material:</b> Pure light contained in a barely-perceptible crystalline shell',
        '<b>Color:</b> White-gold #FFF8E1 base; interior reveals a starfield with the dragon’s future constellation',
        '<b>Lighting:</b> The egg emits omnidirectional soft light; shadows cease to exist in its presence',
        '<b>Mood:</b> Sacred, transcendent, the player should feel they are witnessing a miracle',
        '<b>Forbidden:</b> Earthy textures, weight, gravity — Celestial eggs belong to a higher plane',
    ]),

    ('h2', '6.2  Dragon Class Concept Briefs — Sample (Full Set in Appendix)'),
    ('p',
     'Below are concept briefs for three representative dragon classes. The full set of 36 primary dragon class briefs is maintained as a living document in the studio’s art wiki. Each brief is approximately 250 words and follows the same template.'),

    ('h3', 'Brief 6.2.1 — Inferno Lord (Fire / Juvenile Stage)'),
    ('bullets', [
        '<b>Silhouette:</b> Quadrupedal with developed wings; ram-like horns sweep back; long heavy tail with spade tip',
        '<b>Scale pattern:</b> Overlapping diamond scales in deep ember orange (#C2410C); underbelly transitions to molten gold (#FBBF24)',
        '<b>Wings:</b> Bat-structure with three primary fingers; membrane shows flowing lava veins when spread',
        '<b>Horns:</b> Twin curved horns sweep backward from crown; tips glow white-hot',
        '<b>Eyes:</b> Vertical slit pupils; iris molten gold; whites replaced with ember orange',
        '<b>Personality cues:</b> Confident posture; chest puffed; smoke trails from nostrils; jaw slightly open showing fangs',
        '<b>Scale reference:</b> Larger than a horse, smaller than a house; player should feel small standing next to it',
        '<b>Animation mood:</b> Deliberate, powerful, every movement has weight',
        '<b>Forbidden:</b> Cute proportions, oversized head, puppy eyes — Inferno Lord is a predator, not a pet',
    ]),

    ('h3', 'Brief 6.2.2 — Tideborn Sovereign (Water / Adult Stage)'),
    ('bullets', [
        '<b>Silhouette:</b> Serpentine body with four flippered limbs; flowing mane of water; manta-like wing-fins',
        '<b>Scale pattern:</b> Tiny iridescent scales like a fish; deep ocean blue (#0EA5E9) back, pearl white (#F0F9FF) belly',
        '<b>Wings:</b> Translucent fin-membranes that ripple like water in motion; visible vascular patterns',
        '<b>Horns:</b> Coral-branching antlers in pale coral pink; bioluminescent tips glow cyan in darkness',
        '<b>Eyes:</b> Round pupils; iris deep teal; membranes nictitating like a sea creature',
        '<b>Personality cues:</b> Serene, slow-moving, deceptively powerful; mouth closed in subtle smile',
        '<b>Scale reference:</b> Body length 8 meters; tail adds another 6 meters; presence dominates any scene',
        '<b>Animation mood:</b> Fluid, graceful, weightless even on land',
        '<b>Forbidden:</b> Reptilian aggression, sharp edges, fire elements — Tideborn is water’s elegance',
    ]),

    ('h3', 'Brief 6.2.3 — Cosmic Flame Emperor (Cosmic/Fire Hybrid / Mythic Stage)'),
    ('bullets', [
        '<b>Silhouette:</b> Bipedal upright stance with massive spread wings; crown of solar flares; tail ends in a contained star',
        '<b>Scale pattern:</b> Scales replaced with plates of cooled stellar material; deep violet (#2D1B4E) base; veins of molten gold (#FBBF24) pulse with heartbeat',
        '<b>Wings:</b> Six wings in three pairs; primary pair spans 12 meters; membranes are translucent starfields',
        '<b>Horns:</b> Crown of seven solar-flare horns radiating from skull; each one a contained plasma filament',
        '<b>Eyes:</b> No visible iris or pupil; eyes are twin supernovae; white-gold light pours from them',
        '<b>Personality cues:</b> Standing tall, wings spread, head raised; commands by presence not action',
        '<b>Scale reference:</b> 15 meters tall when standing; ground trembles when it lands',
        '<b>Animation mood:</b> Stately, divine, the player should feel privileged to witness it',
        '<b>Forbidden:</b> Cute or humble poses, mortal reactions, asymmetric stance — Cosmic Flame Emperor is godlike',
    ]),

    ('h2', '6.3  Region Concept Briefs — Sample'),
    ('p',
     'Below are concept briefs for two regions. The full set of nine region briefs (one per region) is maintained in the art wiki. Each region brief includes 6–8 hero shots plus 12–15 supporting shots covering points of interest, lighting conditions, and seasonal variations.'),

    ('h3', 'Brief 6.3.1 — Sky Islands (Region 3)'),
    ('bullets', [
        '<b>Hero shot composition:</b> Wide landscape, camera at 30° below horizon, looking up at floating islands backlit by sunset',
        '<b>Geography:</b> 8–12 floating islands ranging from 50m to 500m in diameter; waterfalls cascade off edges into clouds below',
        '<b>Vegetation:</b> Bonsai-like pine trees, hanging vines, luminescent orchids that bloom at dusk',
        '<b>Architecture:</b> Ancient stone ruins hinting at a vanished civilization; moss-covered pillars; broken arches',
        '<b>Sky:</b> Dramatic sunset gradient from #FDE68A horizon to #7DD3FC zenith; volumetric clouds drift between islands',
        '<b>Lighting time-of-day variants:</b> Dawn (cool pastel), Midday (bright cyan), Sunset (gold-pink), Night (deep indigo with aurora)',
        '<b>Wildlife:</b> Sky-manta rays glide between islands; small wind-element dragons circle thermal updrafts',
        '<b>Mood reference:</b> Studio Ghibli’s Castle in the Sky meets Avatar’s Hallelujah Mountains',
        '<b>Forbidden:</b> Industrial structures, modern materials, dark or horror tones — Sky Islands is wonder, not menace',
    ]),

    ('h3', 'Brief 6.3.2 — Void Dimension (Region 8)'),
    ('bullets', [
        '<b>Hero shot composition:</b> First-person POV standing on a transparent platform, looking out into an infinite starfield with no horizon',
        '<b>Geography:</b> No ground in traditional sense; floating crystal platforms of varying sizes; pathways of solidified starlight',
        '<b>Architecture:</b> Geometric structures of unknown origin; floating obelisks inscribed with mutating glyphs',
        '<b>Sky/Space:</b> Deep cosmic violet (#0B0420) with nebula clouds in violet (#8B5CF6) and gold (#FBBF24); distant galaxies visible',
        '<b>Lighting time-of-day variants:</b> Void Dimension has no day/night cycle; lighting is omnidirectional and shifts based on player’s cosmic attunement',
        '<b>Wildlife:</b> Void-element creatures phase in and out of existence; eyes appear in the darkness watching the player',
        '<b>Mood reference:</b> Interstellar’s tesseract meets Destiny’s Dreadnaught meets Lovecraft’s cosmic indifference',
        '<b>Forbidden:</b> Bright cheerful colors, green vegetation, earthly textures — Void Dimension is genuinely alien',
    ]),

    ('h2', '6.4  Mutation Visual Briefs — Sample'),
    ('p',
     'Below are visual briefs for three of the eight rare mutations. The full set of eight mutation briefs is in the art wiki. Each mutation brief specifies the visual delta from the base dragon and the lore implications.'),
    ('bullets', [
        '<b>Crystal Wings mutation.</b> Wings replaced with translucent crystal structures that refract light into element-colored rainbows. Crystal grows in real-time when the dragon takes flight. Forbidden: opaque crystals, dull refraction, static appearance.',
        '<b>Titan Form mutation.</b> Dragon grows 50% larger than species baseline; proportions shift toward heaviness; scales thicken to plate armor; movement slows but each step lands with seismic impact. Forbidden: retaining normal-size silhouettes, fast animation.',
        '<b>Galaxy Body mutation.</b> Dragon’s body becomes a translucent shell containing a visible galaxy; stars drift across the skin; the dragon’s internal organs are replaced with nebulae. Forbidden: solid opaque bodies, earthly textures, internal anatomy.',
    ]),

    ('h2', '6.5  Outsourcing Brief Template'),
    ('p',
     'All external concept-art outsourcing uses the standardized brief template below. Briefs that do not follow this template are rejected by the art director before being sent to vendors. The template has been refined over three production cycles and reduces revision rounds from an average of 4.2 to 1.7 per asset.'),
    ('table',
     ['Field', 'Description', 'Required?'],
     [
        [('Asset Name', True), 'Unique identifier (e.g., DRG_FIRE_INFERNO_LORD_001)', 'Yes'],
        [('Asset Class', True), 'Dragon / Egg / Region / NPC / Prop / VFX / UI', 'Yes'],
        [('Composition', True), 'Camera angle, framing, focal point, negative space notes', 'Yes'],
        [('Pose / Action', True), 'Specific pose or motion the asset must convey', 'Yes'],
        [('Material Spec', True), 'PBR material definition: albedo, normal, roughness, metallic, emissive', 'Yes'],
        [('Color Palette', True), 'Hex values for primary, secondary, accent colors', 'Yes'],
        [('Lighting Spec', True), 'Key light direction/intensity, fill, rim, ambient, time-of-day', 'Yes'],
        [('Mood Reference', True), '3–5 reference images (not for copying, for tone)', 'Yes'],
        [('Forbidden Elements', True), 'Explicit list of what NOT to do', 'Yes'],
        [('Deliverable Spec', True), 'Resolution, file format, layer structure, color profile', 'Yes'],
        [('Revision Budget', True), 'Number of revision rounds included (default 3)', 'Yes'],
        [('Timeline', True), 'Working days from brief to delivery', 'Yes'],
        [('Lore Context', True), 'In-world lore the artist should know (max 200 words)', 'Optional'],
     ],
     [0.22, 0.62, 0.16]),
]
