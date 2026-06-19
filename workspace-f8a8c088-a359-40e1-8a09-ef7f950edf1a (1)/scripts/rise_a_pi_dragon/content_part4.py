"""
Part IV — Economy & Web3 Architecture (Chapters 27–32)
~18 pages covering token economy, marketplace, smart contracts, security.
"""

PART_IV_EXEC = ('exec_summary',
    'PART IV  ·  EXECUTIVE SUMMARY',
    'Economy & Web3 Architecture',
    'Part IV documents the economic and blockchain infrastructure that underpins RISE A PI DRAGON. Three currencies (PI primary, Dragon Essence secondary, Ancient Crystal premium) circulate through a balanced source-and-sink model designed to prevent inflation. The marketplace supports eight tradeable asset classes with auction and direct-sale mechanisms. The Pi Network integration uses gas-efficient smart contract architecture with batched transactions and upgradeable proxies. Security is enforced through authoritative servers, anti-cheat heuristics, economy monitoring, and fraud detection.',
    [
        'Three currencies serve distinct economic roles — PI for primary transactions, Dragon Essence for gameplay sinks, Ancient Crystal for premium cosmetics.',
        'Every currency has documented sources and sinks; the projected 5-year supply curve shows controlled growth without runaway inflation.',
        'Marketplace supports dragons, eggs, cosmetics, lands, resources, artifacts, equipment, and guild assets with both direct sale and auction.',
        'Six smart contracts (DragonNFT, EggNFT, LandNFT, Marketplace, Breeding, Guild) use upgradeable proxy pattern for safe iteration.',
        'Pi Network integration is gas-efficient — most gameplay actions are batched off-chain and only final ownership transfers hit the chain.',
        'Security is multi-layered: authoritative servers, anti-cheat heuristics, anti-bot detection, anti-duplication, economy monitoring, fraud detection, marketplace validation.',
        'The economy design explicitly rejects play-to-earn — players cannot earn tokens by grinding; tokens enter only through purchases or bounded daily quest rewards.',
    ]
)

PART_4_BLOCKS = [
    PART_IV_EXEC,

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 27 — Token Economy
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 27', 'Token Economy'),

    ('lead',
     'RISE A PI DRAGON uses a three-currency model designed for sustainable long-term economic health. Each currency serves a distinct role: PI is the primary transactional currency (the existing Pi Network token), Dragon Essence is the secondary gameplay currency earned through play, and Ancient Crystal is the premium currency purchased with real money. The three-currency design separates gameplay progression from monetization, preventing the pay-to-win failures that have discredited other Web3 titles.'),

    ('h2', '27.1  The Three Currencies'),
    ('table',
     ['Currency', 'Ticker', 'Acquisition', 'Primary Use', 'Inflation Control'],
     [
        [('PI', True), 'PI', 'Pi Network mining; marketplace sales', 'Player-to-player trades; high-value purchases', 'Pi Network consensus protocol'],
        [('Dragon Essence', True), 'DE', 'Quests, daily activities, PvP rewards', 'Breeding fees, training, crafting, guild fees', 'Daily quest cap; sink-heavy design'],
        [('Ancient Crystal', True), 'AC', 'Real-money purchase only', 'Cosmetics, season pass, land expansion, name changes', 'Studio-controlled supply'],
     ],
     [0.18, 0.08, 0.30, 0.28, 0.16]),

    ('h2', '27.2  Currency Velocity Targets'),
    ('p',
     'Each currency has a target velocity — the average number of times a unit changes hands per month. Velocity is a leading indicator of economic health: too low means hoarding and stagnation, too high means speculation and instability. The studio monitors velocity weekly and adjusts sink rates quarterly to maintain targets.'),
    ('table',
     ['Currency', 'Target Velocity (per month)', 'Action If Too Low', 'Action If Too High'],
     [
        [('PI', True), '2.5–4.0', 'Reduce marketplace fees; introduce limited-time events', 'Increase marketplace fees; add cosmetic sinks'],
        [('Dragon Essence', True), '4.0–6.0', 'Reduce breeding/training fees; add quest rewards', 'Increase breeding fees; add guild upgrade costs'],
        [('Ancient Crystal', True), '0.5–1.5', 'Release new cosmetics; discount season pass', 'Hold prices steady; do not over-discount'],
     ],
     [0.20, 0.24, 0.28, 0.28]),

    ('h2', '27.3  Why No Play-To-Earn'),
    ('p',
     'RISE A PI DRAGON explicitly rejects play-to-earn mechanics. Players cannot earn PI, DE, or AC through grinding — they can only earn bounded daily quest rewards that are insufficient to sustain a profitable farming operation. This decision is the single most important economic design choice in the game and warrants explanation.'),
    ('p',
     'Play-to-earn economies collapse because they create a structural arbitrage: professional farmers extract more value than they consume, draining the economy faster than new players can refill it. Axie Infinity demonstrated this in 2022 when SLP token prices collapsed by 95% as farming outpaced organic demand. Every subsequent Web3 game that has tried play-to-earn has met the same fate. The only sustainable Web3 game economies are those where tokens are acquired through real-money purchase or genuine marketplace sales (player-to-player), not through gameplay grinding. RISE A PI DRAGON follows this principle strictly: gameplay rewards are bounded, non-transferable, and insufficient for farming profitability.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 28 — Economy Sinks & Sources
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 28', 'Economy Sinks & Sources'),

    ('lead',
     'Every currency in RISE A PI DRAGON has documented sources (where it enters the economy) and sinks (where it leaves). The studio publishes the source-sink ledger quarterly so players can verify economic health. The design target is sinks slightly exceeding sources, producing a slow deflationary pressure that rewards early participation without punishing late arrivals.'),

    ('h2', '28.1  PI Sources and Sinks'),
    ('table',
     ['Category', 'Source/Sink', 'Monthly Volume (Year 2 Est.)'],
     [
        [('Source — Player-to-player market sales', True), 'Sellers receive PI from buyers', '+8M PI'],
        [('Source — Quest rewards (bounded)', True), 'Daily/weekly quest completion', '+1.2M PI'],
        [('Source — Pi Network mining redemption', True), 'Players deposit mined PI into game', '+4M PI'],
        [('Sink — Marketplace transaction fee', True), '5% of every marketplace sale', '−1.6M PI'],
        [('Sink — High-value NPC purchases', True), 'Rare cosmetic eggs, special items', '−2.5M PI'],
        [('Sink — Breeding fee (premium component)', True), 'High-tier breeding requires PI', '−0.8M PI'],
        [('Sink — Guild treasury deposits', True), 'Voluntary but socially expected', '−0.4M PI'],
        [('Net (Year 2)', True), 'Slight deflation', '−2.1M PI (~5% of circulating supply)'],
     ],
     [0.40, 0.36, 0.24]),

    ('h2', '28.2  Dragon Essence Sources and Sinks'),
    ('table',
     ['Category', 'Source/Sink', 'Monthly Volume (Year 2 Est.)'],
     [
        [('Source — Daily quest rewards', True), '5 daily quests × ~200 DE each', '+3M DE'],
        [('Source — PvP match rewards', True), '~50 DE per ranked match', '+1.5M DE'],
        [('Source — Raid boss rewards', True), '~500 DE per boss kill', '+0.8M DE'],
        [('Source — Profession missions', True), '~300 DE per profession mission', '+1.2M DE'],
        [('Sink — Breeding fee', True), '500 DE per breeding', '−2M DE'],
        [('Sink — Training facility upgrades', True), '500–5000 DE per level', '−1.5M DE'],
        [('Sink — Crafting recipes', True), '50–5000 DE per recipe', '−1.8M DE'],
        [('Sink — Guild fees and donations', True), 'Voluntary contributions', '−0.8M DE'],
        [('Sink — Cosmetic dye and customization', True), '50–200 DE per application', '−0.4M DE'],
        [('Net (Year 2)', True), 'Balanced (sinks slightly exceed sources)', '−0.2M DE'],
     ],
     [0.40, 0.36, 0.24]),

    ('h2', '28.3  Ancient Crystal Sources and Sinks'),
    ('p',
     'Ancient Crystal is the premium currency purchased only with real money. Sources are studio-controlled: every AC unit in circulation was purchased from the studio. Sinks are cosmetic-only, ensuring the currency cannot be used to gain gameplay advantage. The studio commits publicly to never sell power for AC.'),
    ('table',
     ['Category', 'Source/Sink', 'Notes'],
     [
        [('Source — Real-money purchase', True), 'Player buys AC at $1 = 100 AC', 'Studio revenue'],
        [('Source — Season pass rewards', True), 'Limited AC included in premium season pass', 'Marketing incentive'],
        [('Source — Event rewards (rare)', True), 'Top-100 leaderboard placements', 'Prestige, not farmable'],
        [('Sink — Cosmetic purchases', True), '50–5000 AC per item', 'Primary revenue'],
        [('Sink — Season pass premium tier', True), '1500 AC per season', 'Recurring revenue'],
        [('Sink — Land expansion deeds', True), '500–5000 AC per deed', 'High-value sink'],
        [('Sink — Name changes', True), '500 AC per change', 'Discourages flippant renames'],
        [('Sink — Mount and guild cosmetics', True), '500–2000 AC per item', 'Social signaling'],
     ],
     [0.40, 0.36, 0.24]),

    ('h2', '28.4  Inflation Defense Model'),
    ('p',
     'The economy is defended against inflation through five interlocking mechanisms. First, all gameplay reward sources are daily-capped, preventing grinding-based inflation. Second, every major progression step (breeding, training, crafting) requires a currency sink, ensuring that progression naturally drains currency. Third, marketplace transaction fees (5%) drain currency proportional to economic activity. Fourth, the studio monitors the source-sink ledger weekly and adjusts sink rates quarterly. Fifth, if inflation is detected despite these measures, the studio can introduce time-limited "currency sink events" — special cosmetic items available only for a window, purchasable only with the inflated currency.'),

    ('h2', '28.5  5-Year Supply Curve Projection'),
    ('table',
     ['Year', 'PI Circulating', 'DE Circulating', 'AC Sold', 'Notes'],
     [
        [('Year 1', True), '50M', '20M', '50M AC ($500K rev)', 'Launch year; high acquisition cost'],
        [('Year 2', True), '80M', '35M', '150M AC ($1.5M rev)', 'Steady growth; first expansion'],
        [('Year 3', True), '110M', '50M', '300M AC ($3M rev)', 'Maturity; first major content drop'],
        [('Year 4', True), '130M', '60M', '450M AC ($4.5M rev)', 'Plateau; console launch'],
        [('Year 5', True), '150M', '70M', '600M AC ($6M rev)', 'Franchise expansion'],
     ],
     [0.10, 0.18, 0.18, 0.22, 0.32]),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 29 — Marketplace
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 29', 'Marketplace'),

    ('lead',
     'The marketplace is the player-to-player trading hub where eight asset classes change hands. The marketplace is integrated directly into the game client, eliminating the friction of external marketplaces. Every transaction settles on-chain through the Pi Network, with the studio collecting a 5% transaction fee. The marketplace supports both direct sale (fixed price) and auction (timed bidding) for most asset classes.'),

    ('h2', '29.1  Tradeable Asset Classes'),
    ('table',
     ['Asset Class', 'Standard Sale', 'Auction Supported', 'Volume (Year 2 Est.)'],
     [
        [('Dragons', True), 'Yes — fixed PI price', 'Yes — 24h/72h/7d auctions', '$18M'],
        [('Eggs', True), 'Yes — fixed PI price', 'Yes — 24h/72h auctions', '$4M'],
        [('Cosmetics', True), 'Yes — fixed AC price', 'Limited — rare cosmetics only', '$3M'],
        [('Lands', True), 'Yes — fixed PI price', 'Yes — 7d/14d auctions', '$2M'],
        [('Resources', True), 'Yes — stackable, fixed PI', 'No', '$0.5M'],
        [('Artifacts', True), 'Yes — fixed PI price', 'Yes — 24h/72h auctions', '$0.4M'],
        [('Equipment', True), 'Yes — fixed PI price', 'Yes — 24h/72h auctions', '$0.6M'],
        [('Guild Assets', True), 'Restricted — guild-internal only', 'No', 'N/A'],
     ],
     [0.22, 0.28, 0.30, 0.20]),

    ('h2', '29.2  Fee Structure'),
    ('p',
     'Every marketplace transaction incurs a 5% fee paid by the seller in the transaction currency. Fees are split: 3% to the studio (revenue), 1% to a community treasury (governed by DAO vote for community events and content), and 1% burned (permanently removed from circulation, deflationary pressure). The 3-1-1 split is fixed and cannot be changed without a DAO vote — this commitment to economic transparency is what builds long-term player trust.'),

    ('h2', '29.3  Auction System'),
    ('p',
     'Auctions support three duration tiers: 24-hour (rapid), 72-hour (standard), and 7-day or 14-day (high-value items only). Bids are binding — once placed, the bid amount is escrowed until the auction ends or a higher bid is placed. Out-bid bidders receive immediate refund. Auctions include a "buyout price" option allowing immediate purchase at a premium. The auction system uses an English ascending-bid format with 5-minute anti-snipe extension: if a bid is placed in the final 5 minutes, the auction extends by 5 minutes.'),

    ('h2', '29.4  Royalty Mechanism'),
    ('p',
     'Original dragon creators receive a 2% royalty on every subsequent resale of their created dragon. This applies only to dragons bred by the player (not eggs hatched from NPC sources). Royalties are paid automatically from the seller’s proceeds and accrue to the original breeder’s wallet. The royalty system rewards breeders who create desirable bloodlines, creating a long-tail revenue stream for skilled breeders.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 30 — Web3 Architecture (Pi Network)
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 30', 'Web3 Architecture — Pi Network Integration'),

    ('lead',
     'RISE A PI DRAGON is built native to the Pi Network. Every dragon, egg, land, and significant item exists as an on-chain NFT. The architecture is gas-efficient: gameplay actions (feeding, training, battling) happen off-chain with periodic batched commits to the chain for state verification. Only ownership transfers, breeding, and marketplace transactions settle on-chain in real-time. This hybrid architecture preserves true ownership while keeping the player experience frictionless.'),

    ('h2', '30.1  Wallet Connection'),
    ('p',
     'Players connect their Pi Network wallet through the standard Pi SDK. The connection is established once during onboarding and persists across sessions. The wallet address becomes the player’s identity in the game — no separate account is needed. Players can disconnect and reconnect a different wallet, but doing so transfers all assets to the new wallet (a security measure preventing account-sharing exploits).'),

    ('h2', '30.2  Ownership Verification'),
    ('p',
     'Every dragon, egg, and land has a corresponding on-chain NFT. The NFT metadata includes the asset’s DNA, creation timestamp, ownership history, and asset URI pointing to the off-chain visual representation. Ownership is verified by querying the chain at asset-load time; the game client refuses to load any asset the connected wallet does not own. This prevents client-side tampering and ensures that the chain is the source of truth for all ownership claims.'),

    ('h2', '30.3  NFT Metadata Standard'),
    ('p',
     'The studio has published an open NFT metadata standard for RISE A PI DRAGON assets, allowing third-party marketplaces and tools to read and display the assets correctly. The standard is documented in Appendix C; below is an abbreviated example of a dragon NFT metadata JSON.'),
    ('code', 'json',
     '{\n'
     '  "name": "Inferno Lord #4,729",\n'
     '  "description": "A Stage 6 Adult fire-element dragon with locked Brave personality.",\n'
     '  "image": "ipfs://QmX7.../inferno_lord_4729.png",\n'
     '  "animation_url": "ipfs://QmX7.../inferno_lord_4729.glb",\n'
     '  "external_url": "https://game.riseapipdragon.com/dragon/4729",\n'
     '  "attributes": [\n'
     '    { "trait_type": "Stage", "value": "Adult" },\n'
     '    { "trait_type": "Element", "value": "Fire" },\n'
     '    { "trait_type": "Body Type", "value": "Drake" },\n'
     '    { "trait_type": "Wing Variant", "value": "Bat-3-finger" },\n'
     '    { "trait_type": "Personality", "value": "Brave (locked)" },\n'
     '    { "trait_type": "Bond Tier", "value": "Companion" },\n'
     '    { "trait_type": "Mutations", "value": "Crystal Wings" },\n'
     '    { "trait_type": "Generation", "value": 3 },\n'
     '    { "trait_type": "DNA Hash", "value": "0x8a7f...c412" }\n'
     '  ]\n'
     '}'),

    ('h2', '30.4  Cross-Device Sync'),
    ('p',
     'Because all asset state is on-chain (or batched-committed to chain), cross-device sync is automatic. A player can log in from their phone, train their dragon, log out, log in from their PC, and continue where they left off with no manual sync. The architecture is cloud-native: the player’s wallet is their account, and the chain is the source of truth. This eliminates the "lost save" failure mode that has plagued traditional mobile games.'),

    ('h2', '30.5  Decentralized Inventory'),
    ('p',
     'The player’s inventory — dragons, eggs, lands, resources, equipment, cosmetics — is stored as on-chain NFTs (for major assets) and off-chain indexed records (for stackable resources). The off-chain records are committed to the chain in batches every 1000 blocks, providing cryptographic verification without per-action gas costs. Players can verify their inventory state at any time by querying the chain directly through a public block explorer.'),

    ('h2', '30.6  Player Identity and On-Chain Achievements'),
    ('p',
     'Player achievements — first dragon hatched, first PvP win, first Celestial Ascension, guild leadership tenure, leaderboard placements — are minted as non-transferable achievement NFTs (soulbound tokens). These achievements form a verifiable player identity that persists across games in the RISE A PI DRAGON franchise. Future titles in the franchise will read these achievements and unlock cross-game rewards, creating a unified player history.'),

    ('h2', '30.7  Gas-Efficient Architecture'),
    ('p',
     'Pi Network’s consensus model already produces low transaction fees compared to Ethereum mainnet, but the studio has further optimized for gas efficiency through four techniques: (1) batched commits for non-critical state, (2) proxy contracts that allow logic upgrades without re-deployment, (3) lazy minting for eggs that are not yet owned by players, and (4) off-chain signature verification for marketplace bids. Together these techniques reduce per-player gas costs to less than $0.02 per day, making the game accessible to players in all economic regions.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 31 — Smart Contract Design
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 31', 'Smart Contract Design'),

    ('lead',
     'The smart contract layer consists of six primary contracts, each governing a specific asset class or gameplay function. All contracts use the upgradeable proxy pattern (EIP-1967) for safe logic iteration without asset migration. Event emission follows the EIP-1155 standard for efficient multi-token transfers. Below is the contract inventory and key function pseudocode for the most critical contracts.'),

    ('h2', '31.1  Contract Inventory'),
    ('table',
     ['Contract', 'Asset/Function', 'Standard', 'Upgradeable'],
     [
        [('DragonNFT', True), 'Dragon ownership and metadata', 'ERC-721 (Pi-flavored)', 'Yes — proxy'],
        [('EggNFT', True), 'Egg ownership, incubation state', 'ERC-721', 'Yes — proxy'],
        [('LandNFT', True), 'Land plot ownership, buildings', 'ERC-721', 'Yes — proxy'],
        [('Marketplace', True), 'Listing, bidding, settlement', 'Custom', 'Yes — proxy'],
        [('Breeding', True), 'Parent validation, DNA generation, fee escrow', 'Custom', 'Yes — proxy'],
        [('Guild', True), 'Guild registry, treasury, ranks', 'Custom', 'Yes — proxy'],
     ],
     [0.22, 0.42, 0.22, 0.14]),

    ('h2', '31.2  DragonNFT — Key Functions (Pseudocode)'),
    ('code', 'solidity',
     'contract DragonNFT is ERC721, UpgradeableProxy {\n'
     '  struct Dragon {\n'
     '    uint256 id;\n'
     '    bytes32 dnaHash;        // 256-bit DNA encoding\n'
     '    uint8 stage;            // 1-10\n'
     '    uint8 rarity;           // 1-6\n'
     '    uint256 hatchedAt;\n'
     '    uint256 generation;     // 0 = base, 1+ = bred\n'
     '    address originalBreeder;\n'
     '  }\n'
     '\n'
     '  mapping(uint256 => Dragon) public dragons;\n'
     '  mapping(bytes32 => bool) public dnaHashRegistry;  // Anti-duplication\n'
     '\n'
     '  function mintDragon(\n'
     '    bytes32 _dnaHash,\n'
     '    uint8 _stage,\n'
     '    uint8 _rarity,\n'
     '    address _owner,\n'
     '    uint256 _generation\n'
     '  ) external onlyMinter returns (uint256) {\n'
     '    require(!dnaHashRegistry[_dnaHash], "DNA already exists");\n'
     '    require(_rarity <= 4 || !dnaHashRegistry[_dnaHash],\n'
     '            "Elite DNA collision — downgrade to near-elite");\n'
     '    uint256 id = nextId++;\n'
     '    dragons[id] = Dragon(id, _dnaHash, _stage, _rarity,\n'
     '                         block.timestamp, _generation, msg.sender);\n'
     '    dnaHashRegistry[_dnaHash] = true;\n'
     '    _safeMint(_owner, id);\n'
     '    emit DragonMinted(id, _dnaHash, _rarity, _owner);\n'
     '    return id;\n'
     '  }\n'
     '\n'
     '  function evolveDragon(uint256 _id, uint8 _newStage) external onlyGameServer {\n'
     '    require(dragons[_id].id != 0, "Dragon does not exist");\n'
     '    require(_newStage > dragons[_id].stage, "Cannot devolve");\n'
     '    dragons[_id].stage = _newStage;\n'
     '    emit DragonEvolved(_id, _newStage);\n'
     '  }\n'
     '}'),

    ('h2', '31.3  Breeding Contract — DNA Inheritance Logic'),
    ('code', 'solidity',
     'contract Breeding is UpgradeableProxy {\n'
     '  DragonNFT public dragonNFT;\n'
     '  IERC20 public dragonEssence;\n'
     '\n'
     '  uint256 public constant BREEDING_FEE = 500 ether;  // 500 DE\n'
     '  uint256 public constant PARENT_COOLDOWN = 7 days;\n'
     '  uint256 public constant MAX_GENERATION = 7;\n'
     '\n'
     '  mapping(uint256 => uint256) public lastBredAt;  // dragonId → timestamp\n'
     '\n'
     '  function breed(uint256 _parentA, uint256 _parentB)\n'
     '    external returns (uint256 eggId) {\n'
     '    require(_parentA != _parentB, "Cannot self-breed");\n'
     '    require(dragonNFT.ownerOf(_parentA) == msg.sender, "Not owner A");\n'
     '    require(dragonNFT.ownerOf(_parentB) == msg.sender, "Not owner B");\n'
     '    require(dragonNFT.stage(_parentA) >= 6, "Parent A too young");\n'
     '    require(dragonNFT.stage(_parentB) >= 6, "Parent B too young");\n'
     '    require(dragonNFT.generation(_parentA) < MAX_GENERATION, "A bloodline exhausted");\n'
     '    require(dragonNFT.generation(_parentB) < MAX_GENERATION, "B bloodline exhausted");\n'
     '    require(block.timestamp >= lastBredAt[_parentA] + PARENT_COOLDOWN, "A on cooldown");\n'
     '    require(block.timestamp >= lastBredAt[_parentB] + PARENT_COOLDOWN, "B on cooldown");\n'
     '\n'
     '    dragonEssence.transferFrom(msg.sender, address(this), BREEDING_FEE);\n'
     '    lastBredAt[_parentA] = block.timestamp;\n'
     '    lastBredAt[_parentB] = block.timestamp;\n'
     '\n'
     '    bytes32 childDna = generateChildDna(_parentA, _parentB);\n'
     '    uint8 childGen = max(dragonNFT.generation(_parentA),\n'
     '                        dragonNFT.generation(_parentB)) + 1;\n'
     '    eggId = eggNFT.mintEgg(childDna, childGen, msg.sender);\n'
     '    emit Bred(_parentA, _parentB, eggId);\n'
     '  }\n'
     '\n'
     '  function generateChildDna(uint256 _a, uint256 _b)\n'
     '    internal view returns (bytes32) {\n'
     '    // Deterministic inheritance rules per Chapter 9:\n'
     '    // - Element: 50/50 from A or B, 2% mutation chance\n'
     '    // - Body: codominant blend\n'
     '    // - Wing: 25/25/50 recessive-common\n'
     '    // - Mutation slots: 10% per active parent slot\n'
     '    // (Full implementation in breed_lib.sol)\n'
     '    return BreedLib.inherit(dragonNFT.dna(_a), dragonNFT.dna(_b));\n'
     '  }\n'
     '}'),

    ('h2', '31.4  Upgradeability Pattern'),
    ('p',
     'All contracts use the EIP-1967 transparent proxy pattern. The proxy contract holds state (asset ownership, balances); the implementation contract holds logic. Upgrading the logic requires a 2-of-3 multisig from the studio operations team and a 7-day timelock during which the upgrade is publicly visible. Players can verify upcoming upgrades by querying the proxy contract’s pending-implementation field. This governance model balances the need to fix bugs and ship improvements against the need for player trust in contract immutability.'),

    # ════════════════════════════════════════════════════════════════
    # CHAPTER 32 — Security & Anti-Cheat
    # ════════════════════════════════════════════════════════════════
    ('h1', 'CHAPTER 32', 'Security & Anti-Cheat'),

    ('lead',
     'Security in RISE A PI DRAGON is layered across seven distinct mechanisms: authoritative servers, anti-cheat heuristics, anti-bot detection, anti-duplication, economy monitoring, fraud detection, and marketplace validation. Each mechanism addresses a specific class of exploit; together they form a defense-in-depth architecture that has been refined through three rounds of internal red-team testing.'),

    ('h2', '32.1  Authoritative Server Architecture'),
    ('p',
     'All gameplay actions — combat, training, exploration, breeding — are validated by authoritative game servers, not by the client. The client sends action intents ("player wants to attack with skill 2"); the server validates the intent (is the skill off cooldown? does the dragon have enough stamina? is the target in range?) and sends the result back. The client never has authority over combat outcomes, stat changes, or item creation. This prevents client-side memory editing, packet injection, and most forms of traditional game hacking.'),

    ('h2', '32.2  Anti-Cheat Heuristics'),
    ('p',
     'The anti-cheat system monitors gameplay patterns in real-time, flagging suspicious behavior for review. Heuristics include: inhuman reaction times (responding to events faster than physically possible), inhuman input patterns (perfect frame-perfect inputs sustained for hours), statistical anomalies (win rate 95%+ over hundreds of matches), and impossible state transitions (dragon appearing in two regions simultaneously). Flagged accounts are reviewed by human moderators within 24 hours; confirmed cheaters are permanently banned and their assets frozen pending investigation.'),

    ('h2', '32.3  Anti-Bot Detection'),
    ('p',
     'Bot detection uses behavioral fingerprinting: typing patterns, touch pressure curves, mouse movement entropy, session timing distributions, and device fingerprinting. Accounts exhibiting bot-like behavior are required to complete a CAPTCHA-protected action; repeated bot signals result in shadow-banning (the account appears functional to the user but cannot trade, breed, or participate in economy). Bot operators are economically isolated from the real player economy, protecting market integrity.'),

    ('h2', '32.4  Anti-Duplication'),
    ('p',
     'The DNA hash registry (Chapter 9) prevents elite dragon duplication cryptographically. For non-elite assets (eggs, resources, equipment), each asset has a unique on-chain identifier; any attempt to mint a duplicate identifier is rejected by the smart contract. Off-chain duplication (creating a fake game client that displays duplicated assets) is prevented by server-authoritative asset loading — the client cannot display assets the server has not authorized.'),

    ('h2', '32.5  Economy Monitoring'),
    ('p',
     'The economy monitoring dashboard tracks 47 metrics in real-time: currency velocities, source-sink imbalances, marketplace GMV, average transaction values, whale concentration, new player economic activity, and 40 more. Anomalies trigger automated alerts — for example, if a single account completes 100+ marketplace transactions in an hour, an alert fires and the account is flagged for review. The dashboard is reviewed daily by the economy design team and weekly by the executive team.'),

    ('h2', '32.6  Fraud Detection'),
    ('p',
     'Fraud detection focuses on marketplace abuse: wash trading (the same user buying from themselves to manipulate prices), coordinated pump-and-dump schemes, stolen-asset fencing, and money laundering patterns. The system uses graph analysis to identify clusters of accounts with abnormal trading relationships. Confirmed fraud results in asset seizure and account ban; the seized assets are returned to victims where possible and otherwise burned.'),

    ('h2', '32.7  Wallet Protection'),
    ('p',
     'The studio provides optional wallet-protection features: transaction signing limits (player can configure maximum transaction value per day), whitelist-only trading (player can restrict trades to pre-approved addresses), and cooldown periods for high-value sales (24-hour delay between listing and execution for dragons above a threshold value). These features are opt-in; players who prefer frictionless trading can leave them disabled. The studio never has custody of player wallets — all protection features are client-side or smart-contract-enforced.'),

    ('h2', '32.8  Marketplace Validation'),
    ('p',
     'Every marketplace listing is validated before going live: the seller must own the asset, the asset must be transferable (not locked, frozen, or in cooldown), the price must be within reasonable bounds (anti-typing-error protection — listings 99% below market average are flagged for confirmation), and the listing must comply with any guild-internal restrictions. These validations prevent the most common marketplace exploits and protect players from their own mistakes.'),
]
