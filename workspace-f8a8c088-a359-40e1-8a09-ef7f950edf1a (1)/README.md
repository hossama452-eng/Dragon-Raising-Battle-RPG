# 🐉 RISE A π DRAGON

> **AAA Web3 Dragon Raising & Battle RPG — Pi Network Flagship**
>
> *Every dragon is genetically unique, permanently owned, and bonded for life.*

[![Demo Status](https://img.shields.io/badge/Demo-Playable-success)](https://github.com/)
[![GDD](https://img.shields.io/badge/GDD-103%20pages-blue)](./RISE_A_PI_DRAGON_GDD.pdf)
[![Pi Network](https://img.shields.io/badge/Pi%20Network-Native-8B5CF6)](https://pinetwork.com)

---

## 🎮 What Is This?

**RISE A π DRAGON** is a next-generation Web3 dragon raising, evolution, battle, breeding, and exploration game built native for the Pi Network community. Players receive a mysterious Pi Egg, nurture it through ten stages of evolution, and form a permanent emotional bond with a dragon whose procedural DNA makes it one-of-one forever.

This repository contains:
1. **Playable demo** — Next.js 16 web app showing the core game loop
2. **Full Game Design Document** — 103-page AAA GDD PDF
3. **Deployment configs** — Vercel-ready, ready to publish

---

## 🚀 Quick Start (Local Development)

```bash
# Install dependencies
bun install

# Start dev server
bun run dev

# Open in browser
open http://localhost:3000
```

### Demo Flow (5-7 minutes)
1. **Trailer** — Cinematic intro with dragon animation
2. **Connect Pi Wallet** — Simulated Pi SDK onboarding
3. **Incubator** — Care for your Pi Egg (energy, temperature, cleanliness)
4. **Hatching** — Reveal your procedurally-generated dragon
5. **Habitat** — Bond with your dragon through interactions
6. **Battle Arena** — Real-time PvP with element counters
7. **Victory/Defeat** — Rewards and replay

---

## 🌐 Deploy to Vercel (Recommended)

### Option A: One-Click Deploy
1. Fork this repo to your GitHub
2. Go to [vercel.com/new](https://vercel.com/new)
3. Import your forked repo
4. Click **Deploy** — done in 60 seconds
5. Get URL like `rise-a-pi-dragon.vercel.app`

### Option B: Vercel CLI
```bash
npm i -g vercel
vercel login
vercel --prod
```

### Option C: Drag-and-Drop
1. Zip the project folder
2. Go to [vercel.com/drag-and-drop](https://vercel.com/drag-and-drop)
3. Drop the zip — instant deployment

---

## 📋 Project Structure

```
rise-a-pi-dragon/
├── src/
│   └── app/
│       ├── page.tsx        # Main demo (7 stages)
│       ├── layout.tsx      # Cinzel + Playfair fonts
│       └── globals.css
├── public/
│   └── RISE_A_PI_DRAGON_GDD.pdf  # 103-page design document
├── package.json
├── vercel.json             # Deployment config
├── .env.example            # Environment template
└── README.md
```

---

## 🎨 Tech Stack

| Layer | Technology |
|---|---|
| Framework | Next.js 16 (App Router) |
| Language | TypeScript 5 |
| Styling | Tailwind CSS 4 |
| UI Components | shadcn/ui (New York) |
| Animation | Framer Motion |
| Fonts | Cinzel, Playfair Display, JetBrains Mono |
| Backend (production) | Node.js + PostgreSQL + Redis |
| Blockchain | Pi Network SDK |

---

## 🐉 Game Features (Demo)

### Procedural DNA Engine
- **12 elements** with 66 hybrid combinations
- **12 categorical DNA dimensions** per dragon
- **10^18 unique elite combinations** — no two elite dragons ever identical
- Example: `FIR-DRK-WNG03-HRN05-TAL02-SCA08-GRW04-PRS07-INT09-BTL03-MUT00`

### Rarity System
| Rarity | Drop Rate | Market Value |
|---|---|---|
| Common | 60% | 1× |
| Rare | 25% | 4× |
| Epic | 10% | 15× |
| Legendary | 4% | 80× |
| Mythic | 0.9% | 500× |
| Celestial | 0.1% | 5,000× |

### Battle System
- Real-time action combat (not auto-battler)
- Element counter wheel (+50% damage / -50% damage)
- Three attack types: Basic / Skill / Ultimate
- Skill-based, not stat-checked

---

## 📄 Game Design Document

The full 103-page GDD covers:
- **Part I** — Vision, Pillars, Personas, Competitive Matrix, Art Direction, Concept Art Briefs
- **Part II** — Player Journey, Egg Incubation, DNA Architecture, Elements, Personality/Mood, Feeding, Training, Evolution, Mutations
- **Part III** — Combat, 9 Regions, Pet Bond, Breeding, Professions, Progression, Land, Guilds, Events, Leaderboards
- **Part IV** — 3-Currency Economy, Source-Sink Ledgers, Marketplace, Pi Network Web3 Architecture, Smart Contracts, Security
- **Part V** — Godot vs Unreal, Backend Microservices, PostgreSQL Schema, Multiplayer, 10M-User Scalability
- **Part VI** — UI/UX, Audio Direction, Asset List (1,377 models, 8,800 animations)
- **Part VII** — Monetization, Retention, Launch, 5-Year Roadmap, $48M Budget, Team Structure

[📥 Download GDD PDF](./RISE_A_PI_DRAGON_GDD.pdf)

---

## 🔌 Production Roadmap

### Pre-Launch (24 months)
- Month 12: Vertical Slice
- Month 16: Closed Alpha
- Month 20: Closed Beta
- Month 22: Soft Launch (Philippines + Vietnam)
- Month 24: Global Launch

### Year 1 Targets
- 3M registered players
- 1.5M MAU
- $65M gross revenue
- D30 retention: 18%

### 5-Year Vision
- 10M MAU
- Franchise expansion
- Console launch (PlayStation, Xbox)

---

## 🤝 Pi Network Integration

This game is built **native to Pi Network**:
- ✅ Pi Wallet authentication (via Pi SDK)
- ✅ On-chain NFTs for all dragons, eggs, lands
- ✅ Gas-efficient architecture (batched commits)
- ✅ PI as primary transactional currency
- ✅ Pi Network community as primary audience (50M+ wallets)

### Pi SDK Integration (Production)
```typescript
import { PiNetwork } from '@pi-network/pi-sdk'

const pi = new PiNetwork({
  apiKey: process.env.PI_API_KEY,
  walletAddress: userWallet,
})

// Mint dragon NFT on Pi chain
await pi.mintNFT({
  dna: dragon.dna,
  rarity: dragon.rarity,
  owner: userWallet,
})
```

---

## 📧 Contact & Community

| Channel | Link |
|---|---|
| 🌐 Demo | _Add your Vercel URL here_ |
| 📧 Email | _Add your email_ |
| 💬 Discord | _Add your Discord_ |
| 🐦 Twitter | _Add your Twitter_ |
| 📱 Pi Network | _Add your Pi handle_ |

---

## 📜 License

© 2026 Studio Null. All rights reserved.

This is a game design document and playable demo. The full production game requires:
- 24-month development cycle
- Team of 24-87 developers
- $18M pre-launch budget
- Pi Network Core Team approval for Ecosystem Apps listing

---

## 🙏 Acknowledgments

Inspired by:
- **Pokémon** — Collection mechanics
- **Tamagotchi** — Pet bonding
- **Dragon City** — Progression depth
- **Spore** — Genetics system
- **Genshin Impact** — Art quality bar
- **How To Train Your Dragon** — Dragon personality

> *Forged in the Void · Born to Rise*
