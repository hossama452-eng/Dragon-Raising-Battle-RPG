"""
Part V — Technical Implementation (Chapters 33–37)
~15 pages covering engine choice, backend, database, multiplayer, scalability.
"""

PART_V_EXEC = ('exec_summary',
    'PART V  ·  EXECUTIVE SUMMARY',
    'Technical Implementation',
    'Part V documents the engineering architecture required to ship and operate RISE A PI DRAGON at scale. The recommended engine is Godot 4.6 for its open-source licensing, mobile-first architecture, and GDScript productivity — with Unreal Engine 5.6 as the fallback if visual quality targets cannot be met. The backend uses Node.js microservices with PostgreSQL primary storage and Redis caching. The database schema covers eleven core domains with sharding strategy for 10M+ users. The multiplayer architecture is authoritative-server with 30Hz tick rate, lag compensation, and regional sharding. The scalability plan projects horizontal scaling to 10M MAU with linear cost-per-MAU.',
    [
        'Godot 4.6 is the recommended engine — open-source, mobile-first, and team-velocity-optimized — with Unreal 5.6 as fallback if visual quality targets cannot be met.',
        'Backend uses Node.js microservices: API gateway, game server cluster, matchmaking, marketplace, wallet-integration, analytics, and chat — each independently scalable.',
        'Database schema covers eleven domains: players, dragons, eggs, dna, inventory, transactions, guilds, battles, marketplace, achievements, and economy_ledger.',
        'PostgreSQL with read replicas and table-level sharding by player_id; Redis for hot path caching and session state.',
        'Authoritative server architecture at 30Hz tick rate with client-side prediction and server reconciliation.',
        'Scalability plan: horizontal scaling for stateless services, read replicas for PostgreSQL, Redis cluster for cache, region-based sharding for game servers.',
        'Cost-per-MAU projected at $0.18 at 1M MAU, declining to $0.09 at 10M MAU through economies of scale.',
    ]
)

PART_5_BLOCKS = [
    PART_V_EXEC,

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 33 — Engine Choice
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 33', 'Engine Choice — Godot 4.6 vs Unreal 5.6'),

    ('lead',
     'The engine choice for RISE A PI DRAGON is between Godot 4.6 and Unreal Engine 5.6. Both engines can technically deliver the visual quality and gameplay scope specified in this document, but they impose different constraints on team velocity, licensing costs, mobile performance, and tooling ecosystem. The studio recommends Godot 4.6 as the primary engine with Unreal 5.6 as a documented fallback if vertical-slice milestone proves Godot insufficient for the visual target.'),

    ('h2', '33.1  Decision Matrix'),
    ('table',
     ['Criterion', 'Godot 4.6', 'Unreal 5.6', 'Weight', 'Recommendation'],
     [
        [('Open-source licensing', True), 'Yes — MIT', 'No — 5% royalty after $1M', 'High', 'Godot'],
        [('Mobile performance', True), 'Excellent — purpose-built', 'Good — requires optimization', 'High', 'Godot'],
        [('Visual quality ceiling', True), 'High (SDF, volumetric)', 'Maximum (Nanite, Lumen)', 'High', 'Unreal'],
        [('Team velocity (GDScript vs C++)', True), 'GDScript is fast', 'C++ or Blueprints', 'Medium', 'Godot'],
        [('WebGL export', True), 'Native, lightweight', 'Heavy, requires optimization', 'Medium', 'Godot'],
        [('Asset pipeline maturity', True), 'Good, growing', 'Industry-leading', 'Medium', 'Unreal'],
        [('Multiplayer networking', True), 'Built-in, basic', 'Built-in, advanced (replication)', 'Medium', 'Unreal'],
        [('Web3 SDK availability', True), 'GDScript wrappers', 'C++ plugins available', 'Low', 'Tie'],
        [('Total cost over 5 years', True), '~$0 license', '~$2M royalty (est.)', 'High', 'Godot'],
     ],
     [0.30, 0.20, 0.20, 0.13, 0.17]),

    ('h2', '33.2  Recommendation — Godot 4.6 as Primary'),
    ('p',
     'The studio recommends Godot 4.6 as the primary engine for RISE A PI DRAGON. The decision rests on four factors. First, the royalty savings over five years are substantial — Unreal’s 5% royalty after $1M revenue would cost the studio an estimated $2M over the projected revenue window. Second, Godot’s mobile-first architecture delivers better performance on mid-range Android devices, which is the primary platform for the Pi Network audience. Third, GDScript’s productivity advantage allows a smaller team to ship more content per quarter. Fourth, Godot’s WebGL export is lighter and faster, supporting the web-client strategy.'),

    ('p',
     'The recommendation is conditional on the Vertical Slice milestone (Month 12) demonstrating that Godot can meet the visual quality bar specified in Chapter 5. If the Vertical Slice review concludes that Godot cannot deliver the PBR materials, volumetric clouds, and particle quality required, the studio commits to migrating to Unreal 5.6 by Month 15, with the migration cost estimated at $400K and three months of schedule slippage. This fallback is documented and budgeted; it is not a project-ending risk.'),

    ('h2', '33.3  Rendering Pipeline Comparison'),
    ('table',
     ['Feature', 'Godot 4.6', 'Unreal 5.6'],
     [
        [('PBR Materials', True), 'Forward+ and Mobile renderers', 'Lumen GI, Nanite virtualized geometry'],
        [('Volumetric Clouds', True), 'Built-in volumetric fog and clouds', 'Niagara cloud system, more advanced'],
        [('HDR Environment', True), 'Supported, with environment probes', 'Supported, with Lumen reflections'],
        [('Real-time Shadows', True), 'Up to 4 cascades, PCSS soft shadows', 'Hardware ray-traced shadows on PC'],
        [('Particle Systems', True), 'GPU particles with attractors', 'Niagara — industry standard'],
        [('Mobile Performance', True), 'Excellent — Vulkan-targeted', 'Good — requires careful LOD setup'],
        [('WebGL', True), 'Native, ~30MB initial download', 'Possible but heavy (~80MB+)'],
     ],
     [0.30, 0.35, 0.35]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 34 — Backend Architecture
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 34', 'Backend Architecture'),

    ('lead',
     'The backend of RISE A PI DRAGON is a microservices architecture deployed on AWS, with each service independently scalable. The architecture prioritizes operational simplicity — fewer services, each well-bounded — over the "microservices-everywhere" anti-pattern that produces dozens of tiny services with unclear boundaries. Seven primary services handle the entire backend.'),

    ('h2', '34.1  Service Inventory'),
    ('table',
     ['Service', 'Technology', 'Responsibility', 'Scaling'],
     [
        [('API Gateway', True), 'Node.js + Express', 'Authentication, request routing, rate limiting', 'Horizontal — auto-scaling'],
        [('Game Server Cluster', True), 'Node.js + WebSocket', 'Real-time combat, exploration, raid instances', 'Horizontal — instance-based'],
        [('Matchmaking', True), 'Node.js + Redis', 'PvP matchmaking, guild war pairing', 'Vertical — single instance'],
        [('Marketplace', True), 'Node.js + PostgreSQL', 'Listing, bidding, settlement, history', 'Horizontal — read replicas'],
        [('Wallet Integration', True), 'Node.js + Pi SDK', 'Wallet connection, transaction signing, on-chain sync', 'Horizontal — sharded by wallet hash'],
        [('Analytics', True), 'Node.js + ClickHouse', 'Event ingestion, aggregation, dashboarding', 'Horizontal — partition by date'],
        [('Chat & Social', True), 'Node.js + WebSocket + Redis', 'Player chat, guild chat, friend lists', 'Horizontal — sharded by channel'],
     ],
     [0.22, 0.22, 0.36, 0.20]),

    ('h2', '34.2  API Gateway Design'),
    ('p',
     'The API Gateway is the single entry point for all client requests. It handles authentication (JWT validation), rate limiting (per-IP and per-user), request routing to downstream services, and response caching for read-heavy endpoints. The gateway uses Redis for distributed rate-limit state, allowing horizontal scaling of gateway instances without losing rate-limit accuracy. The gateway also handles request logging — every request is logged to ClickHouse for analytics and audit purposes.'),

    ('h2', '34.3  Game Server Cluster Design'),
    ('p',
     'The Game Server Cluster handles all real-time gameplay: combat instances, raid encounters, open-world exploration. Each game server instance hosts up to 100 concurrent players in a single region shard. When a player enters a region, the matchmaking service assigns them to the least-loaded game server with capacity for that region. Players in the same region but on different servers see each other through a cross-server visibility layer backed by Redis pub/sub. This design allows horizontal scaling of the game-server fleet without splitting the player experience.'),

    ('h2', '34.4  Caching Strategy'),
    ('p',
     'Redis is used as a multi-tier cache. Tier 1 (per-instance) caches frequently accessed player state for the duration of a session — dragon stats, inventory, current location. Tier 2 (per-cluster) caches global state that is read-heavy but updated infrequently — marketplace listings, leaderboards, guild data. Tier 3 (cross-cluster) caches static game data — skill definitions, item properties, region maps. Cache invalidation follows a strict policy: writes invalidate the relevant cache entry, then update the database, then refresh the cache. Read-after-write consistency is enforced at the application layer.'),

    ('h2', '34.5  AWS Region Layout'),
    ('p',
     'The game is deployed across four AWS regions at launch, expanding to eight by Year 2. Each region hosts a complete stack of services (gateway, game servers, marketplace, etc.) and a regional PostgreSQL primary with read replicas. Cross-region data replication handles player accounts (which are global) and marketplace transactions (which are also global); region-specific data (gameplay state, chat) stays in-region. The four launch regions are: us-east-1 (North America), eu-west-1 (Europe), ap-southeast-1 (Southeast Asia), ap-northeast-1 (Japan/Korea).'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 35 — Database Structure
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 35', 'Database Structure'),

    ('lead',
     'The database layer uses PostgreSQL as the primary transactional store with Redis for caching and ClickHouse for analytics. The PostgreSQL schema covers eleven core domains: players, dragons, eggs, dna, inventory, transactions, guilds, battles, marketplace, achievements, and economy_ledger. This chapter documents the entity-relationship structure and provides DDL snippets for the most critical tables.'),

    ('h2', '35.1  Entity-Relationship Overview'),
    ('p',
     'The eleven domains are connected through the player_id foreign key — every entity in the game ultimately belongs to a player. Dragons reference their DNA through a dna_id foreign key; eggs reference their future dragon DNA through the same table. Inventory items reference their item definition through a separate item_definitions table that is shared across all players. Transactions are append-only and reference buyer, seller, and asset. Guilds have many-to-many membership with players through the guild_members join table.'),

    ('h2', '35.2  Critical Table DDL — dragons'),
    ('code', 'sql',
     'CREATE TABLE dragons (\n'
     '  id              BIGSERIAL PRIMARY KEY,\n'
     '  nft_token_id    BIGINT UNIQUE NOT NULL,    -- on-chain token ID\n'
     '  owner_player_id BIGINT NOT NULL REFERENCES players(id),\n'
     '  dna_id          BIGINT NOT NULL REFERENCES dna(id),\n'
     '  name            VARCHAR(64),\n'
     '  stage           SMALLINT NOT NULL DEFAULT 1,  -- 1-10\n'
     '  rarity          SMALLINT NOT NULL,            -- 1-6\n'
     '  generation      SMALLINT NOT NULL DEFAULT 0,  -- 0=base, 1-7=bred\n'
     '  hatched_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),\n'
     '  bond_score      BIGINT NOT NULL DEFAULT 0,\n'
     '  bond_tier       SMALLINT NOT NULL DEFAULT 0,  -- 0-6 (Stranger..Legend)\n'
     '  personality     SMALLINT NOT NULL DEFAULT 0,  -- 0-9\n'
     '  personality_locked BOOLEAN NOT NULL DEFAULT FALSE,\n'
     '  mood_state      SMALLINT NOT NULL DEFAULT 1,  -- 0-7\n'
     '  mood_expires_at TIMESTAMPTZ,\n'
     '  last_bred_at    TIMESTAMPTZ,\n'
     '  profession      SMALLINT DEFAULT NULL,        -- 0-7 or NULL\n'
     '  profession_xp   INTEGER NOT NULL DEFAULT 0,\n'
     '  is_listed       BOOLEAN NOT NULL DEFAULT FALSE,\n'
     '  is_frozen       BOOLEAN NOT NULL DEFAULT FALSE,\n'
     '  created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),\n'
     '  updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()\n'
     ');\n'
     '\n'
     'CREATE INDEX idx_dragons_owner ON dragons(owner_player_id) WHERE is_frozen = FALSE;\n'
     'CREATE INDEX idx_dragons_stage ON dragons(stage);\n'
     'CREATE INDEX idx_dragons_rarity ON dragons(rarity);\n'
     'CREATE INDEX idx_dragons_listed ON dragons(is_listed, rarity) WHERE is_listed = TRUE;\n'
     'CREATE INDEX idx_dragons_nft ON dragons(nft_token_id);'),

    ('h2', '35.3  Critical Table DDL — dna'),
    ('code', 'sql',
     'CREATE TABLE dna (\n'
     '  id              BIGSERIAL PRIMARY KEY,\n'
     '  dna_hash        BYTEA UNIQUE NOT NULL,       -- SHA-256 of canonical DNA string\n'
     '  element_primary SMALLINT NOT NULL,            -- 0-11\n'
     '  element_secondary SMALLINT DEFAULT NULL,      -- 0-11 or NULL\n'
     '  body_type       SMALLINT NOT NULL,            -- 0-9\n'
     '  wing_variant    SMALLINT NOT NULL,            -- 0-23 (8×3)\n'
     '  horn_variant    SMALLINT NOT NULL,            -- 0-11\n'
     '  tail_variant    SMALLINT NOT NULL,            -- 0-8\n'
     '  scale_pattern   SMALLINT NOT NULL,            -- 0-14\n'
     '  growth_speed    SMALLINT NOT NULL,            -- 1-10\n'
     '  personality_gene SMALLINT NOT NULL,           -- 0-9\n'
     '  intelligence    SMALLINT NOT NULL,            -- 1-10\n'
     '  battle_style    SMALLINT NOT NULL,            -- 0-7\n'
     '  mutation_flags  SMALLINT NOT NULL DEFAULT 0,  -- bitmask, 12 slots\n'
     '  created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()\n'
     ');\n'
     '\n'
     'CREATE INDEX idx_dna_hash ON dna(dna_hash);\n'
     'CREATE INDEX idx_dna_element ON dna(element_primary, element_secondary);'),

    ('h2', '35.4  Critical Table DDL — marketplace_listings'),
    ('code', 'sql',
     'CREATE TABLE marketplace_listings (\n'
     '  id              BIGSERIAL PRIMARY KEY,\n'
     '  seller_player_id BIGINT NOT NULL REFERENCES players(id),\n'
     '  asset_type      SMALLINT NOT NULL,            -- 0=dragon, 1=egg, 2=land, ...\n'
     '  asset_id        BIGINT NOT NULL,              -- references asset table by type\n'
     '  listing_type    SMALLINT NOT NULL,            -- 0=fixed, 1=auction\n'
     '  price_currency  SMALLINT NOT NULL,            -- 0=PI, 1=DE, 2=AC\n'
     '  price_amount    BIGINT NOT NULL,\n'
     '  buyout_price    BIGINT DEFAULT NULL,           -- for auctions\n'
     '  listed_at       TIMESTAMPTZ NOT NULL DEFAULT NOW(),\n'
     '  expires_at      TIMESTAMPTZ NOT NULL,\n'
     '  status          SMALLINT NOT NULL DEFAULT 0,  -- 0=active, 1=sold, 2=cancelled, 3=expired\n'
     '  highest_bidder_player_id BIGINT DEFAULT NULL,\n'
     '  highest_bid_amount BIGINT DEFAULT NULL,\n'
     '  sold_at         TIMESTAMPTZ,\n'
     '  sold_to_player_id BIGINT DEFAULT NULL\n'
     ');\n'
     '\n'
     'CREATE INDEX idx_listings_active ON marketplace_listings(asset_type, status, listed_at)\n'
     '  WHERE status = 0;\n'
     'CREATE INDEX idx_listings_seller ON marketplace_listings(seller_player_id, status);\n'
     'CREATE INDEX idx_listings_expires ON marketplace_listings(expires_at) WHERE status = 0;'),

    ('h2', '35.5  Sharding Strategy'),
    ('p',
     'Sharding is implemented at the table level using hash-based partitioning on player_id for player-owned data (dragons, inventory, transactions, achievements) and on id for global data (marketplace, guilds). The sharding strategy uses PostgreSQL’s native declarative partitioning with 16 shards per logical table. Cross-shard queries (e.g., "find all dragons of element X") are handled by a coordinator service that fans out to all shards and aggregates results. For known hot paths (e.g., "show my dragons"), the player_id is hashed to a specific shard and the query is single-shard.'),

    ('h2', '35.6  Indexing Strategy'),
    ('p',
     'Indexing follows three principles. First, every foreign key gets an index — joins are common and unindexed FKs are the most common PostgreSQL performance problem. Second, every filterable column in the UI gets a partial index — for example, dragons table gets a partial index on (is_listed, rarity) WHERE is_listed = TRUE because marketplace filtering is a hot query. Third, hot-path queries are reviewed quarterly through EXPLAIN ANALYZE and re-indexed as needed. The studio maintains an index audit script that flags unused indexes for removal.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 36 — Multiplayer / Server Architecture
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 36', 'Multiplayer / Server Architecture'),

    ('lead',
     'The multiplayer architecture of RISE A PI DRAGON is authoritative-server: all gameplay state is owned by the server, and clients send action intents rather than state updates. The server runs at 30Hz tick rate for combat (sufficient for skill-based gameplay) and 10Hz for exploration. Client-side prediction smooths movement; server reconciliation corrects prediction errors. Lag compensation uses server-side rewind for hit detection, ensuring fair combat across latency differences.'),

    ('h2', '36.1  Authoritative Server Model'),
    ('p',
     'The authoritative server model means the server is the source of truth for all gameplay state: dragon positions, health, stamina, cooldowns, damage events. The client sends action intents ("dragon attempts to use skill 2 at target T") and the server validates the intent, applies the result, and broadcasts the new state to all relevant clients. The client never has authority over combat outcomes, stat changes, or item creation. This model prevents client-side memory editing, packet injection, and most forms of traditional game hacking.'),

    ('h2', '36.2  Tick Rate and Lag Compensation'),
    ('table',
     ['Activity', 'Tick Rate', 'Lag Compensation', 'Notes'],
     [
        [('Combat (PvP, raid)', True), '30 Hz', 'Server-side rewind (200ms window)', 'Standard for action combat'],
        [('Combat (PvE)', True), '20 Hz', 'Server-side rewind (200ms window)', 'Less strict than PvP'],
        [('Open-world exploration', True), '10 Hz', 'None — pure client prediction', 'Movement is non-competitive'],
        [('Social hub', True), '5 Hz', 'None', 'Cosmetic-only sync'],
        [('Auction bidding', True), 'Event-driven', 'Atomic operation', 'No tick — bid events trigger updates'],
     ],
     [0.30, 0.16, 0.30, 0.24]),

    ('h2', '36.3  Client-Side Prediction and Reconciliation'),
    ('p',
     'Client-side prediction allows the client to render movement locally without waiting for server confirmation — this is what makes the game feel responsive at 100ms+ latency. When the server confirms or corrects the prediction, the client reconciles: if the prediction was correct, no visible change; if incorrect, the client snaps the dragon to the server-confirmed position and replays any local input that occurred since the confirmed state. For combat, prediction is more conservative — the client predicts movement but waits for server confirmation of damage events. This means at high latency, hits may feel slightly delayed, but they will always be fair.'),

    ('h2', '36.4  Region Sharding'),
    ('p',
     'Each of the nine game regions is sharded: a single region can host up to 1,000 concurrent players per shard, with new shards spun up automatically as population grows. Players in the same region but different shards cannot see each other directly, but they share the regional economy (resource nodes respawn on a region-wide timer, not per-shard). Shard assignment is based on player party (grouped players are always on the same shard) and latency (players are preferentially assigned to the shard with the lowest-latency server for them).'),

    ('h2', '36.5  Guild War Server Allocation'),
    ('p',
     'Guild wars require dedicated server instances — a 30-minute war with 50 players per side needs a server instance that can sustain 100 concurrent players in a single shard without interruption. The matchmaking service allocates a dedicated game server instance for each scheduled war, pre-warming the instance 5 minutes before the war starts. Wars are scheduled in 30-minute windows; the matchmaking system uses a scheduling algorithm that minimizes idle server time while ensuring every scheduled war has a dedicated instance.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 37 — Scalability to 10M Users
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 37', 'Scalability to 10 Million Users'),

    ('lead',
     'The architecture of RISE A PI DRAGON is designed to scale from launch (50K MAU) to 10M MAU over five years without re-architecture. The scalability plan uses horizontal scaling for stateless services, read-replica scaling for PostgreSQL, Redis cluster scaling for cache, and region-based sharding for game servers. Cost-per-MAU is projected to decline from $0.18 at 1M MAU to $0.09 at 10M MAU through economies of scale.'),

    ('h2', '37.1  Capacity Planning'),
    ('table',
     ['MAU', 'Concurrent Peak', 'Game Servers', 'PostgreSQL', 'Redis', 'Monthly Infra Cost'],
     [
        [('50K', True), '5K', '5', '1 primary + 2 replicas', 'Single node', '$8K'],
        [('500K', True), '50K', '50', '1 primary + 4 replicas', '3-node cluster', '$50K'],
        [('1M', True), '100K', '100', '1 primary + 6 replicas', '5-node cluster', '$180K'],
        [('5M', True), '500K', '500', 'Sharded 4× primary + 16 replicas', '10-node cluster', '$650K'],
        [('10M', True), '1M', '1,000', 'Sharded 8× primary + 32 replicas', '20-node cluster', '$900K'],
     ],
     [0.10, 0.16, 0.16, 0.24, 0.18, 0.16]),

    ('h2', '37.2  Horizontal Scaling Plan'),
    ('p',
     'Stateless services (API Gateway, Matchmaking, Marketplace, Wallet Integration, Chat) scale horizontally through AWS auto-scaling groups. Each service has a target CPU utilization (typically 60%) that triggers auto-scaling; scale-down is conservative (30% utilization for 30 minutes) to avoid flapping. The stateless design allows zero-downtime deployments: new instances are brought up, health-checked, added to the load balancer, and old instances are drained.'),

    ('h2', '37.3  Database Sharding Strategy'),
    ('p',
     'PostgreSQL scales through read replicas for read-heavy workloads and sharding for write-heavy workloads. At 1M MAU, a single primary handles all writes; read replicas absorb the read load. At 5M MAU, the database is sharded into 4 primaries by player_id hash, each with its own replicas. At 10M MAU, 8 shards. Cross-shard queries are minimized through careful schema design — most queries are single-shard because they filter by player_id. The few cross-shard queries (global leaderboards, marketplace search) are served by ClickHouse denormalized views rather than PostgreSQL.'),

    ('h2', '37.4  Cost-Per-MAU Projection'),
    ('p',
     'Cost-per-MAU declines with scale due to fixed-cost dilution (the team operating the infrastructure doesn’t grow linearly with users) and volume discounts (AWS reserved instances, committed-use discounts). The projection below assumes 65% of infrastructure cost is variable (compute, storage, bandwidth) and 35% is fixed (operations team, monitoring tools, security audits).'),
    ('table',
     ['MAU', 'Monthly Cost', 'Cost/MAU', 'Year-over-Year Trend'],
     [
        [('1M', True), '$180K', '$0.18', 'Baseline'],
        [('2M', True), '$300K', '$0.15', '−17% per MAU'],
        [('5M', True), '$650K', '$0.13', '−13% per MAU'],
        [('10M', True), '$900K', '$0.09', '−31% per MAU'],
     ],
     [0.12, 0.22, 0.18, 0.48]),

    ('h2', '37.5  Disaster Recovery and Business Continuity'),
    ('p',
     'The architecture is designed for 99.9% uptime SLA (8.76 hours downtime per year maximum). Disaster recovery uses multi-region deployment with synchronous replication for critical data (player accounts, ownership) and asynchronous replication for non-critical data (chat history, analytics). Recovery point objective (RPO) is 5 minutes for critical data, 1 hour for non-critical. Recovery time objective (RTO) is 30 minutes for full service restoration. The studio conducts quarterly disaster-recovery drills to validate the runbook.'),

    ('h2', '37.6  Monitoring and Alerting'),
    ('p',
     'The infrastructure is monitored by Prometheus + Grafana for metrics, ELK stack for logs, and Sentry for application errors. Alerts are configured for: server CPU > 80% for 5 minutes, error rate > 1% for 2 minutes, latency p95 > 500ms for 5 minutes, marketplace transaction failure rate > 0.5%, wallet-connection failure rate > 2%. On-call rotation is 24/7 with two engineers on-call at all times. Critical alerts page the on-call within 60 seconds; non-critical alerts batch into daily reports.'),
]
