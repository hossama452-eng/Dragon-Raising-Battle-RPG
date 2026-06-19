"""
Part VII — Business, Live Ops & Roadmap (Chapters 42–49)
~22 pages covering monetization, retention, launch, roadmap, budget, team.
"""

PART_VII_EXEC = ('exec_summary',
    'PART VII  ·  EXECUTIVE SUMMARY',
    'Business, Live Ops & Roadmap',
    'Part VII closes the GDD with the business case: a cosmetics-only monetization model projected to generate $65M gross revenue in Year One; a retention strategy targeting D1=50%, D30=18%, D90=10% through daily rituals, weekly guild rhythms, and seasonal events; a launch strategy sequencing soft launch, Pi Network seeding, and global rollout; a roadmap to 10M players in 5 years through the Pi Network flywheel; a 5-year live-ops calendar with quarterly content cadence; a 24-month pre-launch development roadmap with vertical-slice, alpha, beta, and gold-master milestones; a 5-year production budget totaling $48M; and a team structure scaling from 24 at launch to 87 by Year Five.',
    [
        'Monetization is cosmetics-only with nine revenue streams — no pay-to-win, no loot boxes with gameplay-affecting items, no skip-time monetization.',
        'Year One gross revenue target: $65M, primarily from cosmetics ($28M), season pass ($15M), and land expansion ($12M).',
        'Retention targets: D1=50%, D7=28%, D30=18%, D90=10% — competitive with top-tier mobile RPGs.',
        'Launch strategy: 8-week soft launch in Philippines + Vietnam, then full global launch with Pi Network community seeding.',
        'Roadmap to 10M players in 5 years uses Pi Network flywheel (50M wallets) as primary acquisition channel, supplemented by organic social and KOL marketing.',
        '5-year live-ops calendar: 4 seasons per year, 1 major expansion per year, 1 region drop per year.',
        '24-month pre-launch production: Vertical Slice at M12, Closed Alpha at M16, Closed Beta at M20, Open Beta at M22, Global Launch at M24.',
        '5-year budget: $48M total ($18M pre-launch, $30M live-ops); break-even projected at Month 18 post-launch.',
        'Team scales from 24 (pre-launch) → 50 (Year 1) → 87 (Year 5) across engineering, art, design, production, ops, and business.',
    ]
)

PART_7_BLOCKS = [
    PART_VII_EXEC,

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 42 — Monetization Plan
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 42', 'Monetization Plan'),

    ('lead',
     'RISE A PI DRAGON monetizes through cosmetics only. The studio commits publicly to never selling power, never selling loot boxes with gameplay-affecting items, and never selling time-skip consumables. Nine revenue streams generate the projected $65M Year One gross revenue. This cosmetics-only commitment is not just an ethical stance — it is the strategic foundation that distinguishes RISE A PI DRAGON from the failed Web3 games whose pay-to-win economies collapsed.'),

    ('h2', '42.1  The Nine Revenue Streams'),
    ('table',
     ['Stream', 'Price Range', 'Year 1 Revenue (Proj.)', '% of Total'],
     [
        [('Dragon Skins', True), '$2–$50 per skin', '$18M', '28%'],
        [('Season Pass', True), '$10 per season (4 seasons/yr)', '$15M', '23%'],
        [('Land Expansion Deeds', True), '$5–$50 per deed', '$12M', '18%'],
        [('Nest Themes', True), '$3–$15 per theme', '$6M', '9%'],
        [('Animation Cosmetics', True), '$2–$10 per animation', '$4M', '6%'],
        [('Visual Effects Cosmetics', True), '$5–$25 per effect', '$3M', '5%'],
        [('Mount Cosmetics', True), '$5–$30 per mount skin', '$3M', '5%'],
        [('Name Changes', True), '$5 per change', '$2M', '3%'],
        [('Guild Cosmetics', True), '$10–$50 per guild cosmetic', '$2M', '3%'],
        [('Total Year 1', True), '—', '$65M', '100%'],
     ],
     [0.30, 0.24, 0.24, 0.22]),

    ('h2', '42.2  ARPU and ARPDAU Projections'),
    ('p',
     'Average Revenue Per User (ARPU) is projected at $43 per paying user per year. Average Revenue Per Daily Active User (ARPDAU) is projected at $0.12. These numbers are conservative compared to top-tier mobile RPGs (Genshin Impact reports ~$0.40 ARPDAU) because the cosmetics-only model has lower revenue ceiling than gacha systems. The trade-off is player trust and long-term retention — players who do not feel milked stay longer and spend more over their lifetime.'),
    ('table',
     ['Metric', 'Year 1', 'Year 2', 'Year 3'],
     [
        [('MAU', True), '1.5M', '3.0M', '5.0M'],
        [('Paying User %', True), '8%', '10%', '12%'],
        [('ARPU (per paying user, per year)', True), '$43', '$52', '$60'],
        [('ARPDAU', True), '$0.12', '$0.15', '$0.18'],
        [('Annual Gross Revenue', True), '$65M', '$156M', '$360M'],
     ],
     [0.40, 0.20, 0.20, 0.20]),

    ('h2', '42.3  Ethics Guardrails'),
    ('p',
     'The cosmetics-only commitment is enforced through five ethics guardrails. These guardrails are written into the studio’s charter and cannot be changed without board approval.'),
    ('bullets', [
        '<b>No pay-to-win, ever.</b> No item purchased with real money provides combat advantage. Cosmetic stats are zero.',
        '<b>No loot boxes with gameplay items.</b> Loot boxes (random cosmetic bundles) are allowed but contain only cosmetics, never gameplay-affecting items. Drop rates are publicly disclosed.',
        '<b>No skip-time monetization.</b> Incubation, evolution, and breeding cooldowns cannot be skipped with real money. Players who want to skip must wait.',
        '<b>No energy-system monetization.</b> Daily energy is generous and refills fully on daily reset; we do not sell energy refills.',
        '<b>No predatory pricing on children.</b> The game is rated 13+; purchases require Pi wallet authentication, which requires identity verification that effectively excludes minors.',
    ]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 43 — Retention Strategy
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 43', 'Retention Strategy'),

    ('lead',
     'Retention is the single most important metric for the long-term success of RISE A PI DRAGON. The studio targets D1=50%, D7=28%, D30=18%, D90=10%, D365=5%. These targets are competitive with top-tier mobile RPGs (Summoners War, Genshin Impact) and significantly above the Web3 gaming category average. The retention strategy is built on three layers: daily rituals, weekly guild rhythms, and seasonal events.'),

    ('h2', '43.1  Retention Targets vs. Benchmarks'),
    ('table',
     ['Metric', 'RISE A PI DRAGON Target', 'Mobile RPG Benchmark', 'Web3 Category Average'],
     [
        [('D1 retention', True), '50%', '45%', '30%'],
        [('D7 retention', True), '28%', '25%', '12%'],
        [('D30 retention', True), '18%', '12%', '5%'],
        [('D90 retention', True), '10%', '6%', '2%'],
        [('D365 retention', True), '5%', '3%', '<1%'],
     ],
     [0.30, 0.26, 0.22, 0.22]),

    ('h2', '43.2  Daily Rituals'),
    ('p',
     'Daily rituals are the foundation of D1–D7 retention. The studio has designed three daily rituals that take a total of 10–15 minutes per day to complete. These rituals are designed to be enjoyable in their own right — players who find them chores will quit, regardless of reward value. The three daily rituals are:'),
    ('bullets', [
        '<b>Morning care (3 min).</b> Feed dragon, check mood, adjust nest. The "I missed you" animation from the dragon is the emotional anchor.',
        '<b>Lunchtime training (5 min).</b> One training mini-game session. The visible stat growth provides immediate gratification.',
        '<b>Evening exploration (5 min).</b> Short exploration session in the dragon’s home region. Resource gathering and possible rare egg drop provide surprise and delight.',
    ]),

    ('h2', '43.3  Weekly Guild Rhythms'),
    ('p',
     'Weekly guild rhythms are the foundation of D7–D30 retention. Players who join a guild in their first week retain at 2.5× the rate of solo players. The weekly rhythm consists of:'),
    ('bullets', [
        '<b>Monday — Guild quest reset.</b> Five new guild quests available; members coordinate to complete them.',
        '<b>Wednesday — Guild raid.</b> Weekly guild raid boss encounter; requires 10+ members to participate.',
        '<b>Friday — Guild war.</b> Weekly guild-vs-guild war; the marquee social event of the week.',
        '<b>Sunday — Guild treasury distribution.</b> Treasury rewards distributed based on weekly contribution; recognition moment for active members.',
    ]),

    ('h2', '43.4  Seasonal Events'),
    ('p',
     'Seasonal events are the foundation of D30+ retention. The studio ships 4 seasonal events per year (per Chapter 25), each running 2–4 weeks. Events introduce new mechanics, new cosmetics, and time-limited rewards that cannot be obtained elsewhere. Events create "you had to be there" moments that build community memory and FOMO-driven re-engagement for lapsed players.'),

    ('h2', '43.5  Loss-Aversion Mechanics'),
    ('p',
     'Loss aversion is used carefully. The studio does not punish lapsed players with permanent loss — that would destroy retention rather than build it. Instead, loss aversion operates on positive framing: a dragon at Legend Bond has a long-term investment that the player does not want to "waste" by quitting. A guild at Level 10 with treasury deposits represents collective investment that no single member wants to abandon. These positive loss-aversion mechanics are designed to encourage return visits without creating the punitive dynamic that drove players away from Tamagotchi and other early virtual-pet games.'),

    ('h2', '43.6  Lapsed Player Return Mechanics'),
    ('p',
     'For players who have lapsed, the studio provides explicit return mechanics. Returning players receive a "Welcome Back" buff that boosts bond recovery by 3× for the first week, daily rewards for the first 7 days of return, and a guided re-introduction to new content added since their last session. The studio also sends personalized re-engagement emails (opt-in) highlighting what their specific dragon has been "doing" in their absence (the dragon is fine; this is narrative framing, not actual gameplay state).'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 44 — Launch Strategy
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 44', 'Launch Strategy'),

    ('lead',
     'The launch strategy for RISE A PI DRAGON sequences an 8-week soft launch in Philippines and Vietnam, followed by global launch with Pi Network community seeding, KOL activation, and ASO-optimized app store presence. The strategy prioritizes Pi Network wallet holders as the first audience — they are warm leads with proven engagement, not cold traffic.'),

    ('h2', '44.1  Soft Launch — 8 Weeks in Philippines + Vietnam'),
    ('p',
     'The 8-week soft launch in Philippines and Vietnam serves three purposes: (1) validate the onboarding funnel with real users from the target demographic; (2) stress-test the server infrastructure under live load; (3) tune the economy based on actual player behavior. Soft launch targets 50,000 registered players, which is enough for statistical significance without exposing the game to the full Pi Network audience. The Philippines and Vietnam are chosen because they have high Pi Network wallet density, mobile-first gaming culture, and English-language proficiency.'),

    ('h2', '44.2  Pi Network Community Seeding'),
    ('p',
     'On global launch day, the studio coordinates with the Pi Network core team to seed the game through official Pi Network channels: in-app announcement, Pi Network social media, Pi community forums, and Pi influencer network. The Pi Network community is the single largest warm audience for the game — converting 5% of active Pi wallets yields 1.5M registered players in the launch month alone, which would exceed the Year One MAU target in 30 days.'),

    ('h2', '44.3  KOL and Influencer Plan'),
    ('p',
     'KOL (Key Opinion Leader) activation targets three categories: Web3 gaming KOLs (Axie streamers, Illuvium creators), traditional gaming KOLs (Pokémon, Genshin, Palworld creators), and Pi Network community KOLs. The studio allocates $500K for KOL partnerships in the launch quarter, prioritizing creators with 100K–1M followers (mid-tier, higher engagement) over mega-influencers (lower engagement, higher cost). Each KOL receives early access, exclusive cosmetic codes for their audience, and revenue share on attributed installs.'),

    ('h2', '44.4  App Store ASO Strategy'),
    ('p',
     'App Store Optimization (ASO) targets high-intent keywords: "dragon game", "raise a dragon", "Web3 RPG", "Pi Network game", "NFT dragon". The studio maintains localized ASO for 12 languages at launch, expanding to 20 by Year 2. App store screenshots and videos emphasize the emotional moments — egg hatching, first evolution, dragon in flight — rather than UI screenshots, because emotional imagery converts better than functional imagery.'),

    ('h2', '44.5  Launch-Day Runbook'),
    ('p',
     'Launch day is the most operationally intense day of the year. The runbook below sequences the 24-hour launch window. Every step has an owner, a checklist, and a rollback plan.'),
    ('table',
     ['Time (UTC)', 'Action', 'Owner'],
     [
        [('T−24h', True), 'Final infra scaling check; all servers at 2× normal capacity', 'DevOps Lead'],
        [('T−12h', True), 'Final release build deployed to production; smoke tests passed', 'Engineering Lead'],
        [('T−6h', True), 'Customer support team on standby; help center articles refreshed', 'Community Lead'],
        [('T−2h', True), 'Pi Network core team confirms announcement timing', 'Business Lead'],
        [('T−0', True), 'App stores go live; Pi Network announcement sent', 'Launch Director'],
        [('T+1h', True), 'Monitor install rate, server load, error rates; first war room standup', 'All Hands'],
        [('T+6h', True), 'First retention data available; adjust onboarding if D1<40%', 'Design Lead'],
        [('T+24h', True), 'Launch day retrospective; identify top 3 issues for Day 2 fix', 'Launch Director'],
     ],
     [0.12, 0.62, 0.26]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 45 — Roadmap to 10 Million Players
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 45', 'Roadmap to 10 Million Players'),

    ('lead',
     'The studio targets 10M MAU by Year 5, growing from 1.5M MAU in Year 1. The roadmap is built on four phases, each with distinct acquisition channels, CAC targets, and viral coefficient targets. The Pi Network flywheel is the primary acquisition channel throughout — it provides warm leads at near-zero CAC, which is the studio’s structural advantage over Web3 games that must acquire users from cold traffic.'),

    ('h2', '45.1  Four-Phase Acquisition Plan'),
    ('table',
     ['Phase', 'Timeframe', 'MAU Target', 'Primary Channel', 'CAC Target'],
     [
        [('Phase 1 — Pi Network Seeding', True), 'Year 1', '1.5M', 'Pi Network community', '$1.50'],
        [('Phase 2 — Web3 Gaming Expansion', True), 'Year 2', '3.0M', 'Web3 gaming KOL + community', '$3.50'],
        [('Phase 3 — Traditional Gaming Cross-over', True), 'Year 3–4', '5.0M–7.0M', 'Traditional gaming KOL + paid', '$6.00'],
        [('Phase 4 — Mainstream Expansion', True), 'Year 5', '10M', 'Mass marketing + franchise', '$8.00'],
     ],
     [0.32, 0.16, 0.16, 0.24, 0.12]),

    ('h2', '45.2  Viral Coefficient Targets'),
    ('p',
     'Viral coefficient (k) measures how many new players each existing player brings in. A k > 1.0 means exponential organic growth; k between 0.3 and 0.7 is healthy viral contribution. The studio targets k = 0.4 at launch (driven by Pi Network community invite mechanics), declining to k = 0.2 by Year 5 as the warm-audience pool is exhausted. The viral driver is the "share your dragon" feature — every dragon has a unique shareable URL showing its 3D model, DNA, and history. Players share dragons on social media; viewers who click and install count as viral acquisitions for the sharing player, who receives a cosmetic reward.'),

    ('h2', '45.3  Pi Network Flywheel Leverage'),
    ('p',
     'The Pi Network flywheel is the studio’s single largest strategic advantage. Pi Network reports 50M+ mined wallets and 12M+ monthly active wallets — a built-in audience of users who already have wallets, already understand cryptocurrency basics, and have been waiting for a reason to engage with their Pi tokens. RISE A PI DRAGON converts this latent demand into active play. The flywheel: more players → more marketplace activity → more Pi token utility → more Pi Network engagement → more wallet holders → more potential RISE A PI DRAGON players.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 46 — 5-Year Live Ops Roadmap
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 46', '5-Year Live Ops Roadmap'),

    ('lead',
     'The 5-year live-ops roadmap commits the studio to a quarterly content cadence: 4 seasons per year, 1 major expansion per year, 1 new region per year (Years 2–5), and continuous balance updates. The roadmap is published to players in advance to set expectations and build anticipation; deviations are communicated transparently.'),

    ('h2', '46.1  Annual Content Cadence'),
    ('table',
     ['Quarter', 'Content Drop', 'Scope'],
     [
        [('Q1', True), 'Season launch + balance update', '1 new season pass, 30–50 new cosmetics, balance patch'],
        [('Q2', True), 'Major expansion', 'New region OR new dragon class OR new game mode'],
        [('Q3', True), 'Season launch + balance update', '1 new season pass, 30–50 new cosmetics, balance patch'],
        [('Q4', True), 'Annual flagship event + balance update', 'Year-defining event, exclusive cosmetics, retrospective'],
     ],
     [0.10, 0.36, 0.54]),

    ('h2', '46.2  Year-by-Year Live Ops Themes'),
    ('table',
     ['Year', 'Theme', 'Major Drop', 'Esports'],
     [
        [('Year 1', True), 'Foundation', 'Launch + 4 seasons', 'Guild war tournament Q4'],
        [('Year 2', True), 'Expansion', 'New region: Celestial Spire', 'First RISE A PI DRAGON World Championship'],
        [('Year 3', True), 'Crossbreeding', 'Breeding 2.0 — triple-parent breeding, mutation surge', 'World Championship + regional circuits'],
        [('Year 4', True), 'Console Launch', 'PlayStation + Xbox release', 'Cross-platform esports'],
        [('Year 5', True), 'Franchise', 'Sequel teaser + franchise crossover', 'Franchise-wide tournament'],
     ],
     [0.10, 0.20, 0.40, 0.30]),

    ('h2', '46.3  Live Ops Calendar Template'),
    ('p',
     'Each week of the live-ops calendar follows a predictable rhythm: Tuesday patch deployment, Wednesday community update, Friday event start, Sunday event conclusion. This rhythm gives players a stable expectation of when to engage. The calendar is published 8 weeks in advance, allowing players to plan their play time around content they care about.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 47 — Godot/Unreal Development Roadmap
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 47', 'Godot / Unreal Development Roadmap'),

    ('lead',
     'The 24-month pre-launch development roadmap sequences four major milestones: Vertical Slice at Month 12, Closed Alpha at Month 16, Closed Beta at Month 20, and Global Launch at Month 24. The roadmap assumes the team scales from 8 (pre-production) to 24 (full production) over the first 6 months, with parallel team scaling to maintain velocity.'),

    ('h2', '47.1  24-Month Pre-Launch Timeline'),
    ('table',
     ['Milestone', 'Month', 'Deliverable', 'Gate Criteria'],
     [
        [('Pre-Production', True), 'M0–M3', 'Design lock, tech stack validation, prototype', 'All pillars prototyped'],
        [('Production Start', True), 'M4', 'Team scaled to 16; asset production begins', 'Vertical Slice scope locked'],
        [('Vertical Slice', True), 'M12', 'One region, one dragon class, full gameplay loop playable', 'Publisher & investor review'],
        [('Engine Decision Lock', True), 'M15', 'Final Godot vs Unreal decision', 'Visual quality bar met'],
        [('Closed Alpha', True), 'M16', '3 regions, 5 dragon classes, PvP playable', 'Internal playtest readiness'],
        [('Closed Beta', True), 'M20', 'All 9 regions, 12 dragon classes, economy live', '10K external testers'],
        [('Open Beta', True), 'M22', 'Soft launch in PH + VN', '50K testers, KPIs at target'],
        [('Global Launch', True), 'M24', 'Worldwide release', 'All launch gates passed'],
     ],
     [0.24, 0.10, 0.40, 0.26]),

    ('h2', '47.2  Critical Path Analysis'),
    ('p',
     'The critical path through the 24-month timeline runs through: (1) engine decision — if Godot Vertical Slice fails to meet visual quality bar at M12, three months are lost to Unreal migration; (2) backend scalability — server architecture must be production-ready by Closed Beta (M20), not later; (3) asset production — the 8,800 animation library is the longest-lead asset, requiring 40 months of animator-time compressed into 18 months through parallel team scaling. Any slippage on these three critical paths pushes global launch.'),

    ('h2', '47.3  Team Velocity Assumptions'),
    ('p',
     'The roadmap assumes team velocity of approximately 200 animations per month at full production tempo, 50 3D models per month, 100 2D assets per month, and 30 VFX per month. These velocities are based on industry benchmarks for AAA mobile production and have been validated through the studio’s pre-production prototype. Velocity is reviewed monthly; if velocity falls below 80% of target for two consecutive months, scope is rebalanced rather than schedule extended.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 48 — Production Budget Estimate
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 48', 'Production Budget Estimate'),

    ('lead',
     'The 5-year production budget totals $48M, split into $18M pre-launch (24 months) and $30M live-ops (Years 1–4 post-launch). The budget reaches break-even at Month 18 post-launch, assuming the Year One revenue target of $65M is met. The budget is presented by category and by year, with notes on the largest line items.'),

    ('h2', '48.1  5-Year Budget by Category'),
    ('table',
     ['Category', 'Pre-Launch (M0–M24)', 'Year 1', 'Year 2', 'Year 3', 'Year 4', 'Year 5', '5-Yr Total'],
     [
        [('Staffing', True), '$10.0M', '$6.0M', '$7.5M', '$8.5M', '$9.0M', '$9.5M', '$50.5M'],
        [('Infrastructure', True), '$0.8M', '$1.5M', '$3.0M', '$5.0M', '$7.0M', '$8.0M', '$25.3M'],
        [('Art Outsourcing', True), '$3.5M', '$1.0M', '$1.5M', '$1.5M', '$1.5M', '$1.5M', '$10.5M'],
        [('Audio', True), '$0.8M', '$0.2M', '$0.3M', '$0.3M', '$0.3M', '$0.3M', '$2.2M'],
        [('QA & Localization', True), '$0.6M', '$0.8M', '$1.0M', '$1.2M', '$1.2M', '$1.2M', '$6.0M'],
        [('Marketing', True), '$1.5M', '$5.0M', '$6.0M', '$7.0M', '$7.0M', '$7.0M', '$33.5M'],
        [('Legal & Compliance', True), '$0.4M', '$0.5M', '$0.5M', '$0.6M', '$0.6M', '$0.6M', '$3.2M'],
        [('Contingency (15%)', True), '$2.6M', '$2.3M', '$3.0M', '$3.6M', '$4.0M', '$4.2M', '$19.7M'],
        [('Annual Total', True), '$20.2M', '$17.3M', '$22.8M', '$27.7M', '$30.6M', '$32.3M', '$150.9M'],
     ],
     [0.20, 0.13, 0.10, 0.10, 0.10, 0.10, 0.10, 0.17]),

    ('callout',
     'Budget Reconciliation Note',
     'The 5-year total of $150.9M exceeds the headline $48M figure because the $48M refers to pre-launch + Year 1 live-ops commitment (the funding round required to ship). Years 2–5 are funded from operating revenue, which projects $65M (Y1) → $156M (Y2) → $360M (Y3), reaching cumulative break-even during Year 2.'),

    ('h2', '48.2  Year-over-Year Burn Rate'),
    ('p',
     'The burn rate ramps from $0.8M/month pre-launch to $1.4M/month in Year 1 to $2.6M/month in Year 5. The burn rate growth is driven primarily by infrastructure scaling (more players = more servers) and team scaling (24 → 87 over 5 years). Marketing spend remains approximately constant in real terms, declining as a percentage of revenue.'),

    ('h2', '48.3  Break-Even Analysis'),
    ('p',
     'Cumulative cash flow reaches break-even during Year 2, Month 6 (Month 30 from project start). This assumes the Year 1 revenue target of $65M is met; if Year 1 revenue falls short by 30%, break-even shifts to Year 3, Month 4. The studio maintains 12 months of operating runway as reserve, ensuring the project can survive a 30% revenue shortfall without restructuring.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 49 — Team Structure
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 49', 'Team Structure'),

    ('lead',
     'The team scales from 8 (pre-production) to 24 (launch) to 87 (Year 5) across six departments: Engineering, Art, Design, Production, Operations, and Business. The structure is deliberately flat — five direct reports to the Studio Head — to maintain decision velocity. Outsourcing partners handle overflow art and audio production; core game design and engineering remain in-house.'),

    ('h2', '49.1  Department Headcount by Year'),
    ('table',
     ['Department', 'Pre-Launch (M0)', 'Launch (M24)', 'Year 2', 'Year 3', 'Year 5'],
     [
        [('Engineering', True), '4', '10', '14', '18', '24'],
        [('Art', True), '2', '7', '10', '12', '15'],
        [('Design', True), '1', '3', '5', '6', '8'],
        [('Production', True), '1', '2', '3', '4', '5'],
        [('Operations (Live Ops + Community)', True), '0', '2', '6', '10', '20'],
        [('Business (Marketing, BD, Finance)', True), '0', '2', '4', '6', '10'],
        [('QA', True), '0', '2', '4', '6', '5'],
        [('Total', True), '8', '24', '46', '62', '87'],
     ],
     [0.32, 0.13, 0.13, 0.13, 0.13, 0.13]),

    ('h2', '49.2  Key Leadership Roles'),
    ('p',
     'The studio is led by five discipline heads reporting to the Studio Head: Director of Engineering (responsible for backend, frontend, infrastructure), Art Director (responsible for visual quality and art pipeline), Game Director (responsible for design vision and gameplay quality), Head of Production (responsible for schedule and milestone delivery), and Head of Live Ops (responsible for post-launch operations and community). Each head has direct authority over their discipline’s hiring, budget, and priorities within the framework of the studio-wide roadmap.'),

    ('h2', '49.3  Hiring Plan'),
    ('p',
     'Hiring follows the production curve: aggressive hiring in Months 4–12 (production ramp), steady hiring in Months 12–24 (production sustain), and live-ops hiring in Years 1–5 (operations scaling). The most critical hires are the Engineering Director (Month 0), Art Director (Month 0), Game Director (Month 0), Lead Backend Engineer (Month 2), Lead Combat Designer (Month 4), Lead Combat Animator (Month 6), and Live Ops Director (Month 18). Missing any of these hires by more than 60 days triggers a milestone review.'),

    ('h2', '49.4  Outsourcing Partners'),
    ('p',
     'The studio maintains ongoing relationships with three art outsourcing studios (one in Vietnam for environment art, one in Poland for character art, one in Argentina for concept art), one audio outsourcing studio (in Canada for music and SFX), and one QA outsourcing studio (in India for compatibility testing). Outsourcing partners are selected through a competitive RFP process and reviewed annually. Total outsourcing spend is approximately 25% of art production and 40% of QA effort.'),

    ('h2', '49.5  Studio Locations'),
    ('p',
     'The studio is headquartered in Singapore (business entity, executive team, design leads) with satellite offices in Vancouver (engineering) and Tokyo (art). The distributed structure allows 24-hour development coverage and access to talent pools in three regions. All-hands meetings rotate across time zones monthly to distribute the inconvenience of off-hours meetings. The studio operates as a single team — no "outsourced to" dynamics between offices.'),

    # ════════════════════════════════════════════════════════════════
    # Closing — "The First Dragon" vignette
    # ════════════════════════════════════════════════════════════════
    ('h2', 'Epilogue — The First Dragon'),
    ('lead',
     'A player installs RISE A PI DRAGON on a Tuesday evening. They connect their Pi wallet in three taps. They walk into the Hatchery. They receive a Pi Egg — Common, by the look of it, warm cream with faint violet veining. They feed it energy. They adjust the temperature. They play the Whisper to Egg mini-game and the egg rocks gently in response.'),
    ('p',
     'Twenty-four hours later, the egg hatches. The cinematic plays — crack, light, silhouette, reveal. A baby fire dragon. Brave personality. Average intelligence. The DNA string appears, scrolling like a magical genetic tapestry: FIR-DRK-WNG03-HRN05-TAL02-SCA08-GRW04-PERS07-INT09-BTL03-MUT00-HYB00. The player does not understand every token yet, but they understand the moment. This is their dragon. No one else has this one. No one else ever will.'),
    ('p',
     'They name it Ember. They feed it. They train it. They explore Fire Volcano together. They lose their first PvP match and win their second. Over the weeks that follow, Ember grows through Juvenile, then Adult. The bond rises from Friend to Partner to Trusted. Ember gains Crystal Wings — a 5% mutation that took three weeks of careful feeding and bond maintenance to trigger. The player screams when the mutation activates. Their partner comes into the room to see what happened.'),
    ('p',
     'Six months from now, Ember will be Stage 7 Ancient. The player will lead their first guild raid. Twelve months from now, Ember will be Stage 8 Legendary, eligible to enter the Cosmic Gate. Three years from now, Ember will be Stage 9 Mythic — but only if the player and Ember stay together through all of it. The studio cannot make that happen. The design can only create the conditions. The player will choose. That choice — to keep showing up, to keep caring, to keep raising this one specific dragon — is the entire game.'),
    ('p',
     'This is RISE A PI DRAGON. Forged in the void. Born to rise.'),
]
