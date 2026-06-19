'use client'

import { useState, useEffect, useRef, useCallback } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Button } from '@/components/ui/button'
import { Card } from '@/components/ui/card'
import { Progress } from '@/components/ui/progress'
import { Badge } from '@/components/ui/badge'
import {
  Sparkles, Flame, Droplet, Zap, Snowflake, Leaf, Moon, Sun,
  Swords, Heart, Coins, Egg, ChevronRight, Volume2, VolumeX,
  Star, Shield, Zap as ZapIcon, Crown, Wallet, Dna, TrendingUp
} from 'lucide-react'

type Stage = 'trailer' | 'wallet' | 'incubator' | 'reveal' | 'habitat' | 'battle' | 'results'
type Element = 'fire' | 'water' | 'lightning' | 'ice' | 'nature' | 'shadow'

interface DragonState {
  name: string
  element: Element
  dna: string
  bond: number
  hp: number
  maxHp: number
  attack: number
  rarity: string
  personality: string
  mutation: string | null
}

const ELEMENT_DATA: Record<Element, { name: string; color: string; glow: string; icon: any; counter: Element }> = {
  fire: { name: 'Fire', color: '#DC2626', glow: 'rgba(220,38,38,0.5)', icon: Flame, counter: 'nature' },
  water: { name: 'Water', color: '#0EA5E9', glow: 'rgba(14,165,233,0.5)', icon: Droplet, counter: 'fire' },
  lightning: { name: 'Lightning', color: '#FBBF24', glow: 'rgba(251,191,36,0.5)', icon: Zap, counter: 'water' },
  ice: { name: 'Ice', color: '#60A5FA', glow: 'rgba(96,165,250,0.5)', icon: Snowflake, counter: 'nature' },
  nature: { name: 'Nature', color: '#16A34A', glow: 'rgba(22,163,74,0.5)', icon: Leaf, counter: 'water' },
  shadow: { name: 'Shadow', color: '#8B5CF6', glow: 'rgba(139,92,246,0.5)', icon: Moon, counter: 'lightning' },
}

const NAMES_BY_ELEMENT: Record<Element, string[]> = {
  fire: ['Ember', 'Blaze', 'Inferna', 'Cinder', 'Pyra'],
  water: ['Tide', 'Maris', 'Rivera', 'Coral', 'Brook'],
  lightning: ['Volt', 'Spark', 'Storm', 'Tesla', 'Bolt'],
  ice: ['Frost', 'Glacia', 'Crystal', 'Winter', 'Snow'],
  nature: ['Verdant', 'Bloom', 'Thorn', 'Petal', 'Sylvan'],
  shadow: ['Shade', 'Umbra', 'Void', 'Night', 'Dusk'],
}

const PERSONALITIES = ['Brave', 'Playful', 'Loyal', 'Curious', 'Wise', 'Aggressive', 'Protective', 'Leader']

function randomElement(): Element {
  const elements: Element[] = ['fire', 'water', 'lightning', 'ice', 'nature', 'shadow']
  return elements[Math.floor(Math.random() * elements.length)]
}

function generateDNA(element: Element): string {
  const code = element.slice(0, 3).toUpperCase()
  const body = ['DRK', 'SRP', 'BPD', 'LVT'][Math.floor(Math.random() * 4)]
  const wing = `WNG${String(Math.floor(Math.random() * 8) + 1).padStart(2, '0')}`
  const horn = `HRN${String(Math.floor(Math.random() * 12) + 1).padStart(2, '0')}`
  const tail = `TAL${String(Math.floor(Math.random() * 9) + 1).padStart(2, '0')}`
  const scale = `SCA${String(Math.floor(Math.random() * 15) + 1).padStart(2, '0')}`
  const growth = `GRW${Math.floor(Math.random() * 10) + 1}`
  const pers = `PRS${Math.floor(Math.random() * 10) + 1}`
  const intel = `INT${Math.floor(Math.random() * 10) + 1}`
  const battle = `BTL${Math.floor(Math.random() * 8) + 1}`
  const mutation = Math.random() < 0.18 ? `MUT${String(Math.floor(Math.random() * 12) + 1).padStart(2, '0')}` : 'MUT00'
  return `${code}-${body}-${wing}-${horn}-${tail}-${scale}-${growth}-${pers}-${intel}-${battle}-${mutation}`
}

function rollRarity(): string {
  const r = Math.random() * 100
  if (r < 60) return 'Common'
  if (r < 85) return 'Rare'
  if (r < 95) return 'Epic'
  if (r < 99) return 'Legendary'
  if (r < 99.9) return 'Mythic'
  return 'Celestial'
}

function rollMutation(rarity: string): string | null {
  if (rarity === 'Common' || rarity === 'Rare') return null
  const mutations = ['Crystal Wings', 'Golden Scales', 'Titan Form', 'Shadow Aura', 'Celestial Halo']
  if (rarity === 'Epic' && Math.random() < 0.3) return mutations[0]
  if (rarity === 'Legendary' && Math.random() < 0.5) return mutations[Math.floor(Math.random() * 3)]
  if (rarity === 'Mythic' && Math.random() < 0.7) return mutations[Math.floor(Math.random() * 4)]
  if (rarity === 'Celestial') return mutations[Math.floor(Math.random() * 5)]
  return null
}

// Dragon SVG renderer — procedural dragon based on element
function DragonSVG({ element, size = 280, animated = true, expression = 'idle' }: {
  element: Element; size?: number; animated?: boolean; expression?: 'idle' | 'happy' | 'angry' | 'battle'
}) {
  const data = ELEMENT_DATA[element]
  const Icon = data.icon

  return (
    <motion.div
      animate={animated ? (expression === 'battle' ? { x: [0, -10, 10, 0], rotate: [0, -2, 2, 0] } : { y: [0, -8, 0] }) : {}}
      transition={{ duration: expression === 'battle' ? 0.3 : 3, repeat: Infinity, ease: 'easeInOut' }}
      style={{ width: size, height: size, position: 'relative' }}
    >
      <svg viewBox="0 0 200 200" width={size} height={size} style={{ filter: `drop-shadow(0 0 30px ${data.glow})` }}>
        <defs>
          <radialGradient id={`grad-${element}`} cx="50%" cy="40%">
            <stop offset="0%" stopColor={data.color} stopOpacity={0.95} />
            <stop offset="100%" stopColor={data.color} stopOpacity={0.4} />
          </radialGradient>
          <radialGradient id={`grad-belly-${element}`} cx="50%" cy="60%">
            <stop offset="0%" stopColor="#FBBF24" stopOpacity={0.6} />
            <stop offset="100%" stopColor={data.color} stopOpacity={0.2} />
          </radialGradient>
        </defs>

        {/* Wings */}
        <motion.g
          animate={animated ? { rotate: [0, -3, 0, 3, 0] } : {}}
          transition={{ duration: 4, repeat: Infinity, ease: 'easeInOut' }}
          style={{ transformOrigin: '100px 80px' }}
        >
          <path d="M 80 75 Q 30 40 15 90 Q 35 95 80 90 Z" fill={data.color} opacity={0.7} stroke={data.color} strokeWidth={1} />
          <path d="M 120 75 Q 170 40 185 90 Q 165 95 120 90 Z" fill={data.color} opacity={0.7} stroke={data.color} strokeWidth={1} />
        </motion.g>

        {/* Body */}
        <ellipse cx="100" cy="120" rx="38" ry="45" fill={`url(#grad-${element})`} />
        <ellipse cx="100" cy="125" rx="22" ry="30" fill={`url(#grad-belly-${element})`} />

        {/* Head */}
        <ellipse cx="100" cy="70" rx="30" ry="28" fill={`url(#grad-${element})`} />

        {/* Horns */}
        <path d="M 85 50 Q 78 35 72 25 L 82 45" fill="#FBBF24" />
        <path d="M 115 50 Q 122 35 128 25 L 118 45" fill="#FBBF24" />

        {/* Eyes */}
        <circle cx="90" cy="68" r="4" fill="#FBBF24" />
        <circle cx="110" cy="68" r="4" fill="#FBBF24" />
        <circle cx="90" cy="68" r="2" fill="#0B0420" />
        <circle cx="110" cy="68" r="2" fill="#0B0420" />
        {expression === 'angry' || expression === 'battle' ? (
          <path d="M 85 62 L 95 65 M 105 65 L 115 62" stroke="#0B0420" strokeWidth="1.5" fill="none" />
        ) : null}

        {/* Nostrils */}
        <circle cx="95" cy="80" r="1.5" fill="#0B0420" />
        <circle cx="105" cy="80" r="1.5" fill="#0B0420" />

        {/* Spikes along back */}
        {[100, 110, 120, 130, 140].map((y, i) => (
          <path key={i} d={`M ${100 - 25} ${y} L ${100 - 32} ${y - 5} L ${100 - 22} ${y + 2} Z`} fill="#FBBF24" opacity={0.8} />
        ))}

        {/* Tail */}
        <motion.path
          d="M 100 160 Q 130 170 145 145 Q 155 130 140 125"
          stroke={data.color}
          strokeWidth="10"
          fill="none"
          strokeLinecap="round"
          animate={animated ? { d: ['M 100 160 Q 130 170 145 145 Q 155 130 140 125', 'M 100 160 Q 135 165 150 140 Q 160 125 145 130', 'M 100 160 Q 130 170 145 145 Q 155 130 140 125'] } : {}}
          transition={{ duration: 3, repeat: Infinity, ease: 'easeInOut' }}
        />
        <path d="M 135 120 L 145 115 L 155 125 L 145 130 L 140 125 Z" fill="#FBBF24" />

        {/* Legs */}
        <ellipse cx="82" cy="155" rx="8" ry="6" fill={data.color} />
        <ellipse cx="118" cy="155" rx="8" ry="6" fill={data.color} />

        {/* Breath effect for battle */}
        {expression === 'battle' && (
          <motion.g
            initial={{ opacity: 0, scale: 0.5 }}
            animate={{ opacity: [0, 1, 0], scale: [0.5, 1.5, 2], x: [0, 40, 80] }}
            transition={{ duration: 1, repeat: Infinity, ease: 'easeOut' }}
          >
            <circle cx="100" cy="82" r="6" fill={data.color} opacity={0.8} />
            <circle cx="105" cy="80" r="4" fill="#FBBF24" opacity={0.9} />
          </motion.g>
        )}
      </svg>
    </motion.div>
  )
}

// Egg SVG
function EggSVG({ size = 200, crackLevel = 0, color = '#FBBF24' }: { size?: number; crackLevel?: number; color?: string }) {
  return (
    <motion.div
      animate={crackLevel > 0 ? { rotate: [0, -2, 2, -1, 1, 0] } : { y: [0, -4, 0] }}
      transition={{ duration: crackLevel > 0 ? 0.3 : 3, repeat: Infinity, ease: 'easeInOut' }}
      style={{ width: size, height: size }}
    >
      <svg viewBox="0 0 200 240" width={size} height={size} style={{ filter: `drop-shadow(0 0 30px ${color}88)` }}>
        <defs>
          <radialGradient id="egg-grad" cx="50%" cy="35%">
            <stop offset="0%" stopColor="#FAF6E8" />
            <stop offset="60%" stopColor="#F2E6C9" />
            <stop offset="100%" stopColor={color} stopOpacity={0.6} />
          </radialGradient>
        </defs>
        <ellipse cx="100" cy="120" rx="65" ry="85" fill="url(#egg-grad)" stroke={color} strokeWidth={2} opacity={0.95} />
        {/* Element sigil */}
        <circle cx="100" cy="130" r="22" fill="none" stroke={color} strokeWidth={2} opacity={0.6} />
        <circle cx="100" cy="130" r="14" fill="none" stroke={color} strokeWidth={1} opacity={0.4} />
        {/* Cracks */}
        {crackLevel >= 1 && (
          <path d="M 80 80 L 95 110 L 80 130" stroke="#1A0B2E" strokeWidth="1.5" fill="none" />
        )}
        {crackLevel >= 2 && (
          <path d="M 130 70 L 115 105 L 135 130" stroke="#1A0B2E" strokeWidth="1.5" fill="none" />
        )}
        {crackLevel >= 3 && (
          <path d="M 50 130 L 80 140 L 70 170" stroke="#1A0B2E" strokeWidth="2" fill="none" />
        )}
        {/* Sparkles */}
        {[0, 1, 2, 3].map(i => (
          <motion.circle
            key={i}
            cx={100 + Math.cos(i * Math.PI / 2) * 50}
            cy={120 + Math.sin(i * Math.PI / 2) * 60}
            r={2}
            fill="#FBBF24"
            animate={{ opacity: [0, 1, 0], scale: [0, 1.5, 0] }}
            transition={{ duration: 2, repeat: Infinity, delay: i * 0.3 }}
          />
        ))}
      </svg>
    </motion.div>
  )
}

// Main component
export default function Home() {
  const [stage, setStage] = useState<Stage>('trailer')
  const [soundOn, setSoundOn] = useState(false)
  const [dragon, setDragon] = useState<DragonState | null>(null)
  const [walletConnected, setWalletConnected] = useState(false)
  const [piBalance, setPiBalance] = useState(1247.83)

  // Incubator state
  const [incubationProgress, setIncubationProgress] = useState(0)
  const [temperature, setTemperature] = useState(36)
  const [energy, setEnergy] = useState(80)
  const [cleanliness, setCleanliness] = useState(95)
  const [crackLevel, setCrackLevel] = useState(0)
  const [eggElement, setEggElement] = useState<Element>('fire')

  // Battle state
  const [playerHp, setPlayerHp] = useState(100)
  const [enemyHp, setEnemyHp] = useState(100)
  const [enemyElement, setEnemyElement] = useState<Element>('water')
  const [battleLog, setBattleLog] = useState<string[]>(['A wild enemy dragon appears!'])
  const [battleTurn, setBattleTurn] = useState<'player' | 'enemy' | 'done'>('player')

  // Auto-decay for incubator
  useEffect(() => {
    if (stage !== 'incubator') return
    const interval = setInterval(() => {
      setEnergy(e => Math.max(0, e - 0.4))
      setCleanliness(c => Math.max(0, c - 0.2))
      setTemperature(t => t + (Math.random() - 0.45) * 0.3)
    }, 1000)
    return () => clearInterval(interval)
  }, [stage])

  // Crack progression
  useEffect(() => {
    if (stage !== 'incubator') return
    if (incubationProgress >= 25 && crackLevel < 1) setCrackLevel(1)
    if (incubationProgress >= 55 && crackLevel < 2) setCrackLevel(2)
    if (incubationProgress >= 85 && crackLevel < 3) setCrackLevel(3)
  }, [incubationProgress, crackLevel, stage])

  // Battle enemy turn
  useEffect(() => {
    if (battleTurn !== 'enemy') return
    const timer = setTimeout(() => {
      const damage = 8 + Math.floor(Math.random() * 12)
      setPlayerHp(hp => Math.max(0, hp - damage))
      setBattleLog(log => [...log, `Enemy attacks for ${damage} damage!`])
      setBattleTurn('player')
    }, 1200)
    return () => clearTimeout(timer)
  }, [battleTurn])

  // Check battle end
  useEffect(() => {
    if (stage !== 'battle') return
    if (playerHp <= 0) {
      setBattleTurn('done')
      setTimeout(() => setStage('results'), 1500)
    } else if (enemyHp <= 0) {
      setBattleTurn('done')
      setTimeout(() => setStage('results'), 1500)
    }
  }, [playerHp, enemyHp, stage])

  const handleHatch = useCallback(() => {
    const element = eggElement
    const rarity = rollRarity()
    const mutation = rollMutation(rarity)
    const names = NAMES_BY_ELEMENT[element]
    const name = names[Math.floor(Math.random() * names.length)]
    const personality = PERSONALITIES[Math.floor(Math.random() * PERSONALITIES.length)]
    const dna = generateDNA(element)

    const baseHp = rarity === 'Celestial' ? 120 : rarity === 'Mythic' ? 110 : rarity === 'Legendary' ? 100 : rarity === 'Epic' ? 90 : 75
    const baseAttack = rarity === 'Celestial' ? 28 : rarity === 'Mythic' ? 25 : rarity === 'Legendary' ? 22 : rarity === 'Epic' ? 19 : 15

    setDragon({
      name,
      element,
      dna,
      bond: 15,
      hp: baseHp,
      maxHp: baseHp,
      attack: baseAttack,
      rarity,
      personality,
      mutation,
    })
    setPlayerHp(baseHp)
    setStage('reveal')
  }, [eggElement])

  const startBattle = () => {
    const counters: Record<Element, Element> = { fire: 'nature', water: 'fire', lightning: 'water', ice: 'nature', nature: 'water', shadow: 'lightning' }
    // Pick an enemy that the dragon counters, 50% of the time, to show counter mechanic
    const pickFrom: Element[] = ['fire', 'water', 'lightning', 'ice', 'nature', 'shadow']
    const enemy = Math.random() < 0.5 ? counters[dragon!.element] : pickFrom[Math.floor(Math.random() * pickFrom.length)]
    setEnemyElement(enemy)
    setEnemyHp(80 + Math.floor(Math.random() * 40))
    setPlayerHp(dragon!.maxHp)
    setBattleLog(['A wild enemy dragon appears!', `Your ${ELEMENT_DATA[dragon!.element].name} dragon vs enemy ${ELEMENT_DATA[enemy].name} dragon!`])
    setBattleTurn('player')
    setStage('battle')
  }

  const attack = (type: 'basic' | 'skill' | 'ultimate') => {
    if (battleTurn !== 'player' || !dragon) return
    const isCounter = ELEMENT_DATA[dragon.element].counter === enemyElement
    let baseDamage = dragon.attack
    let label = 'Basic attack'

    if (type === 'skill') {
      baseDamage = dragon.attack * 1.6
      label = `${ELEMENT_DATA[dragon.element].name} Skill`
    } else if (type === 'ultimate') {
      baseDamage = dragon.attack * 3.2
      label = 'ULTIMATE!'
    }

    let damage = Math.floor(baseDamage + Math.random() * 8)
    if (isCounter) damage = Math.floor(damage * 1.5)

    setEnemyHp(hp => Math.max(0, hp - damage))
    setBattleLog(log => [...log, `${dragon.name} uses ${label} — ${damage} damage${isCounter ? ' (COUNTER!)' : ''}`])
    setBattleTurn('enemy')
  }

  return (
    <div className="min-h-screen flex flex-col" style={{ background: 'radial-gradient(ellipse at top, #1A0B2E 0%, #0B0420 70%)', color: '#F5F1E8' }}>
      {/* Star field background */}
      <div style={{
        position: 'fixed', inset: 0, zIndex: 0, pointerEvents: 'none',
        backgroundImage: Array.from({ length: 50 }).map(() => {
          const x = Math.random() * 100, y = Math.random() * 100, op = Math.random() * 0.7 + 0.3
          return `radial-gradient(1px 1px at ${x}% ${y}%, rgba(245,241,232,${op}), transparent)`
        }).join(', '),
      }} />

      {/* Top nav */}
      <header className="relative z-10 px-6 py-4 flex items-center justify-between border-b border-yellow-500/20">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-full flex items-center justify-center" style={{ background: 'linear-gradient(135deg, #8B5CF6, #FBBF24)' }}>
            <span className="text-xl font-bold text-white">π</span>
          </div>
          <div>
            <h1 className="text-lg font-bold tracking-wider" style={{ fontFamily: 'Cinzel, serif', color: '#FBBF24' }}>RISE A π DRAGON</h1>
            <p className="text-xs opacity-60">Playable Demo · Pi Network Edition</p>
          </div>
        </div>
        <div className="flex items-center gap-2">
          <Button
            variant="ghost"
            size="icon"
            onClick={() => setSoundOn(!soundOn)}
            className="text-yellow-400 hover:text-yellow-300"
          >
            {soundOn ? <Volume2 className="w-4 h-4" /> : <VolumeX className="w-4 h-4" />}
          </Button>
          {walletConnected && (
            <Badge variant="outline" className="border-yellow-500/40 text-yellow-400">
              <Wallet className="w-3 h-3 mr-1" />
              {piBalance.toFixed(2)} π
            </Badge>
          )}
        </div>
      </header>

      {/* Main content */}
      <main className="relative z-10 flex-1 flex items-center justify-center px-4 py-8">
        <AnimatePresence mode="wait">
          {/* === TRAILER === */}
          {stage === 'trailer' && (
            <motion.div
              key="trailer"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="max-w-4xl text-center"
            >
              <motion.div
                initial={{ scale: 0.8, opacity: 0 }}
                animate={{ scale: 1, opacity: 1 }}
                transition={{ delay: 0.2 }}
                className="mb-8"
              >
                <motion.div
                  animate={{ y: [0, -20, 0], rotate: [0, 5, -5, 0] }}
                  transition={{ duration: 6, repeat: Infinity, ease: 'easeInOut' }}
                  className="inline-block"
                >
                  <DragonSVG element="fire" size={240} expression="idle" />
                </motion.div>
              </motion.div>

              <motion.div
                initial={{ y: 30, opacity: 0 }}
                animate={{ y: 0, opacity: 1 }}
                transition={{ delay: 0.6 }}
              >
                <p className="text-xs tracking-[0.4em] text-yellow-400 mb-3 uppercase">AAA Web3 RPG · Pi Network Flagship</p>
                <h1 className="text-5xl md:text-7xl font-black mb-4" style={{ fontFamily: 'Cinzel, serif', background: 'linear-gradient(135deg, #FBBF24, #8B5CF6)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
                  RISE A π<br/>DRAGON
                </h1>
                <p className="text-lg md:text-xl italic mb-2 opacity-80" style={{ fontFamily: 'Playfair Display, serif' }}>
                  Every dragon is genetically unique, permanently owned, and bonded for life.
                </p>
                <p className="text-sm opacity-60 mb-10 max-w-xl mx-auto">
                  A complete AAA game design — 10 stages of evolution · 12 elements · procedural DNA · real-time combat · breeding · guild wars · 9 regions. Built native for Pi Network.
                </p>

                <div className="flex flex-col sm:flex-row gap-3 justify-center items-center">
                  <Button
                    size="lg"
                    onClick={() => setStage('wallet')}
                    className="bg-gradient-to-r from-yellow-500 to-yellow-600 text-violet-950 hover:from-yellow-400 hover:to-yellow-500 font-bold px-8"
                  >
                    <Sparkles className="w-4 h-4 mr-2" />
                    Begin Your Journey
                  </Button>
                  <Button
                    variant="outline"
                    size="lg"
                    onClick={() => window.open('/RISE_A_PI_DRAGON_GDD.pdf', '_blank')}
                    className="border-yellow-500/40 text-yellow-400 hover:bg-yellow-500/10"
                  >
                    <ChevronRight className="w-4 h-4 mr-2" />
                    View Full GDD (103 pages)
                  </Button>
                </div>

                <div className="grid grid-cols-3 gap-4 mt-12 max-w-2xl mx-auto">
                  {[
                    { icon: Dna, label: '10¹⁸ DNA Combos', desc: 'No two elite dragons alike' },
                    { icon: Swords, label: 'Real-Time Combat', desc: 'Skill-based, not stat-checked' },
                    { icon: Wallet, label: 'Pi Native', desc: 'True Web3 ownership' },
                  ].map((f, i) => (
                    <motion.div
                      key={i}
                      initial={{ y: 20, opacity: 0 }}
                      animate={{ y: 0, opacity: 1 }}
                      transition={{ delay: 1 + i * 0.15 }}
                      className="p-4 rounded-lg border border-yellow-500/20 bg-violet-950/30"
                    >
                      <f.icon className="w-6 h-6 mx-auto mb-2 text-yellow-400" />
                      <p className="text-sm font-bold text-yellow-300">{f.label}</p>
                      <p className="text-xs opacity-60">{f.desc}</p>
                    </motion.div>
                  ))}
                </div>
              </motion.div>
            </motion.div>
          )}

          {/* === WALLET CONNECT === */}
          {stage === 'wallet' && (
            <motion.div
              key="wallet"
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0, scale: 0.9 }}
              className="max-w-md w-full"
            >
              <Card className="p-8 bg-violet-950/60 border-yellow-500/30 backdrop-blur-sm">
                <div className="text-center mb-6">
                  <div className="w-16 h-16 mx-auto mb-4 rounded-full flex items-center justify-center" style={{ background: 'linear-gradient(135deg, #8B5CF6, #FBBF24)' }}>
                    <Wallet className="w-8 h-8 text-white" />
                  </div>
                  <h2 className="text-2xl font-bold mb-2" style={{ fontFamily: 'Cinzel, serif', color: '#FBBF24' }}>Connect Pi Wallet</h2>
                  <p className="text-sm opacity-70">Your dragons, eggs, and lands live on the Pi Network chain. Connect your wallet to begin.</p>
                </div>

                <div className="space-y-3 mb-6">
                  <div className="flex items-center gap-3 p-3 rounded-lg bg-violet-900/40 border border-yellow-500/20">
                    <div className="w-8 h-8 rounded-full bg-yellow-500/20 flex items-center justify-center text-yellow-400 font-bold">1</div>
                    <div className="text-sm">
                      <p className="font-semibold">Authentication</p>
                      <p className="opacity-60 text-xs">Verify your Pi Network identity</p>
                    </div>
                  </div>
                  <div className="flex items-center gap-3 p-3 rounded-lg bg-violet-900/40 border border-yellow-500/20">
                    <div className="w-8 h-8 rounded-full bg-yellow-500/20 flex items-center justify-center text-yellow-400 font-bold">2</div>
                    <div className="text-sm">
                      <p className="font-semibold">Asset Sync</p>
                      <p className="opacity-60 text-xs">Load your dragon NFT inventory</p>
                    </div>
                  </div>
                  <div className="flex items-center gap-3 p-3 rounded-lg bg-violet-900/40 border border-yellow-500/20">
                    <div className="w-8 h-8 rounded-full bg-yellow-500/20 flex items-center justify-center text-yellow-400 font-bold">3</div>
                    <div className="text-sm">
                      <p className="font-semibold">Receive Pi Egg</p>
                      <p className="opacity-60 text-xs">Your first dragon awaits</p>
                    </div>
                  </div>
                </div>

                <Button
                  className="w-full bg-gradient-to-r from-yellow-500 to-yellow-600 text-violet-950 hover:from-yellow-400 hover:to-yellow-500 font-bold"
                  onClick={() => {
                    setWalletConnected(true)
                    setStage('incubator')
                    setEggElement(randomElement())
                  }}
                >
                  <Wallet className="w-4 h-4 mr-2" />
                  Connect & Receive Egg
                </Button>
                <p className="text-xs text-center mt-3 opacity-50">
                  Demo mode — no real Pi transaction. In production, this connects via Pi SDK.
                </p>
              </Card>
            </motion.div>
          )}

          {/* === INCUBATOR === */}
          {stage === 'incubator' && (
            <motion.div
              key="incubator"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="max-w-3xl w-full"
            >
              <div className="text-center mb-6">
                <Badge variant="outline" className="border-yellow-500/40 text-yellow-400 mb-3">
                  <Egg className="w-3 h-3 mr-1" />
                  Stage 1 · Incubation
                </Badge>
                <h2 className="text-3xl font-bold mb-2" style={{ fontFamily: 'Cinzel, serif', color: '#FBBF24' }}>
                  The Mysterious Pi Egg
                </h2>
                <p className="text-sm opacity-70 max-w-md mx-auto">
                  Nurture your egg by maintaining temperature, energy, and cleanliness. Care quality determines hatching rarity.
                </p>
              </div>

              <div className="grid md:grid-cols-2 gap-6 items-center">
                <Card className="p-6 bg-violet-950/60 border-yellow-500/30 backdrop-blur-sm text-center">
                  <div className="relative inline-block">
                    <EggSVG size={200} crackLevel={crackLevel} color={ELEMENT_DATA[eggElement].color} />
                    {incubationProgress >= 100 && (
                      <motion.div
                        initial={{ scale: 0, opacity: 0 }}
                        animate={{ scale: 1, opacity: 1 }}
                        className="absolute inset-0 flex items-center justify-center"
                      >
                        <div className="absolute inset-0 rounded-full" style={{ background: `radial-gradient(circle, ${ELEMENT_DATA[eggElement].color}88 0%, transparent 70%)` }} />
                      </motion.div>
                    )}
                  </div>
                  <p className="text-xs opacity-60 mt-4 font-mono">
                    Egg Element: <span className="text-yellow-400">{ELEMENT_DATA[eggElement].name}</span>
                  </p>
                </Card>

                <div className="space-y-4">
                  <div>
                    <div className="flex justify-between text-xs mb-1">
                      <span className="opacity-80">Hatching Progress</span>
                      <span className="text-yellow-400 font-mono">{Math.floor(incubationProgress)}%</span>
                    </div>
                    <Progress value={incubationProgress} className="h-2 bg-violet-900" style={{ accentColor: '#FBBF24' }} />
                  </div>

                  <div className="space-y-3">
                    <CareBar label="Energy" value={energy} color="#FBBF24" onAction={() => setEnergy(e => Math.min(100, e + 20))} actionLabel="Feed" actionIcon="🍖" />
                    <CareBar label="Cleanliness" value={cleanliness} color="#60A5FA" onAction={() => setCleanliness(c => Math.min(100, c + 25))} actionLabel="Clean" actionIcon="🧹" />
                    <div>
                      <div className="flex justify-between text-xs mb-1">
                        <span className="opacity-80">Temperature</span>
                        <span className="font-mono" style={{ color: temperature < 30 ? '#60A5FA' : temperature > 42 ? '#DC2626' : '#16A34A' }}>
                          {temperature.toFixed(1)}°C
                        </span>
                      </div>
                      <div className="flex gap-2">
                        <Button size="sm" variant="outline" className="border-yellow-500/30 text-yellow-400 flex-1" onClick={() => setTemperature(t => t - 2)}>− Cooler</Button>
                        <Button size="sm" variant="outline" className="border-yellow-500/30 text-yellow-400 flex-1" onClick={() => setTemperature(t => t + 2)}>Warmer +</Button>
                      </div>
                    </div>
                  </div>

                  <div className="grid grid-cols-3 gap-2 text-center text-xs">
                    <button onClick={() => { setIncubationProgress(p => Math.min(100, p + 8)); setEnergy(e => Math.max(0, e - 5)) }} className="p-2 rounded-lg bg-violet-900/40 hover:bg-violet-800/60 border border-yellow-500/20 transition">
                      <p className="text-lg">🎵</p>
                      <p className="opacity-70">Whisper</p>
                    </button>
                    <button onClick={() => { setIncubationProgress(p => Math.min(100, p + 8)); setEnergy(e => Math.max(0, e - 5)) }} className="p-2 rounded-lg bg-violet-900/40 hover:bg-violet-800/60 border border-yellow-500/20 transition">
                      <p className="text-lg">❤️</p>
                      <p className="opacity-70">Pet</p>
                    </button>
                    <button onClick={() => { setIncubationProgress(p => Math.min(100, p + 12)); setEnergy(e => Math.max(0, e - 8)) }} className="p-2 rounded-lg bg-violet-900/40 hover:bg-violet-800/60 border border-yellow-500/20 transition">
                      <p className="text-lg">⭐</p>
                      <p className="opacity-70">Bond</p>
                    </button>
                  </div>

                  <Button
                    className="w-full bg-gradient-to-r from-yellow-500 to-yellow-600 text-violet-950 font-bold disabled:opacity-50"
                    disabled={incubationProgress < 100}
                    onClick={handleHatch}
                  >
                    {incubationProgress < 100 ? `Hatching in ${Math.ceil((100 - incubationProgress) / 10)} interactions` : '✨ HATCH NOW ✨'}
                  </Button>
                  <Button variant="ghost" className="w-full text-yellow-400/70" size="sm" onClick={() => setIncubationProgress(100)}>
                    Skip to hatching (demo) →
                  </Button>
                </div>
              </div>
            </motion.div>
          )}

          {/* === REVEAL === */}
          {stage === 'reveal' && dragon && (
            <motion.div
              key="reveal"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="max-w-2xl w-full text-center"
            >
              <motion.div
                initial={{ scale: 0, opacity: 0 }}
                animate={{ scale: [0, 1.2, 1], opacity: 1 }}
                transition={{ duration: 1.2, ease: 'easeOut' }}
                className="relative inline-block mb-6"
              >
                <div className="absolute inset-0 rounded-full" style={{ background: `radial-gradient(circle, ${ELEMENT_DATA[dragon.element].color}55 0%, transparent 70%)`, filter: 'blur(40px)' }} />
                <DragonSVG element={dragon.element} size={300} expression="happy" />
              </motion.div>

              <motion.div
                initial={{ y: 30, opacity: 0 }}
                animate={{ y: 0, opacity: 1 }}
                transition={{ delay: 0.8 }}
              >
                <p className="text-xs tracking-[0.4em] text-yellow-400 mb-2 uppercase">Your Dragon Has Hatched</p>
                <h2 className="text-4xl font-bold mb-2" style={{ fontFamily: 'Cinzel, serif', color: '#FBBF24' }}>
                  {dragon.name}
                </h2>
                <div className="flex justify-center gap-2 mb-4">
                  <Badge variant="outline" className="border-yellow-500/40 text-yellow-400" style={{ color: ELEMENT_DATA[dragon.element].color, borderColor: ELEMENT_DATA[dragon.element].color }}>
                    {ELEMENT_DATA[dragon.element].name} Element
                  </Badge>
                  <Badge variant="outline" className="border-yellow-500/40 text-yellow-400">{dragon.rarity}</Badge>
                  <Badge variant="outline" className="border-yellow-500/40 text-yellow-400">{dragon.personality}</Badge>
                  {dragon.mutation && (
                    <Badge variant="outline" className="border-purple-400 text-purple-300 animate-pulse">
                      ✨ {dragon.mutation}
                    </Badge>
                  )}
                </div>

                <Card className="p-4 bg-violet-950/60 border-yellow-500/30 backdrop-blur-sm mb-6 text-left">
                  <div className="flex items-center gap-2 mb-2">
                    <Dna className="w-4 h-4 text-yellow-400" />
                    <p className="text-xs font-bold text-yellow-400 uppercase tracking-wider">Dragon DNA</p>
                  </div>
                  <p className="font-mono text-xs break-all" style={{ color: '#E3C66F' }}>{dragon.dna}</p>
                  <p className="text-xs opacity-50 mt-2">
                    Permanently recorded on Pi Network chain. No other dragon shares this DNA.
                  </p>
                </Card>

                <div className="grid grid-cols-3 gap-3 mb-6">
                  <StatBlock icon={Heart} label="HP" value={dragon.maxHp} />
                  <StatBlock icon={Swords} label="Attack" value={dragon.attack} />
                  <StatBlock icon={Heart} label="Bond" value={dragon.bond} suffix="%" />
                </div>

                <Button
                  size="lg"
                  className="bg-gradient-to-r from-yellow-500 to-yellow-600 text-violet-950 font-bold px-8"
                  onClick={() => setStage('habitat')}
                >
                  Enter Your Habitat
                  <ChevronRight className="w-4 h-4 ml-2" />
                </Button>
              </motion.div>
            </motion.div>
          )}

          {/* === HABITAT === */}
          {stage === 'habitat' && dragon && (
            <motion.div
              key="habitat"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="max-w-3xl w-full"
            >
              <div className="text-center mb-6">
                <Badge variant="outline" className="border-yellow-500/40 text-yellow-400 mb-2">
                  Stage 4 · Baby Dragon
                </Badge>
                <h2 className="text-3xl font-bold" style={{ fontFamily: 'Cinzel, serif', color: '#FBBF24' }}>
                  {dragon.name}'s Habitat
                </h2>
              </div>

              <Card className="p-6 bg-violet-950/60 border-yellow-500/30 backdrop-blur-sm">
                <div className="grid md:grid-cols-2 gap-6 items-center">
                  <div className="text-center">
                    <DragonSVG element={dragon.element} size={260} expression="idle" />
                    <p className="text-sm mt-3 opacity-70 italic">
                      {dragon.name} looks at you with curiosity.
                    </p>
                  </div>

                  <div className="space-y-4">
                    <div>
                      <p className="text-xs opacity-60 mb-1">Bond Level</p>
                      <Progress value={dragon.bond} className="h-2" style={{ accentColor: '#FBBF24' }} />
                      <p className="text-xs mt-1 text-yellow-400">Friend (next: Partner at 50%)</p>
                    </div>

                    <div className="grid grid-cols-2 gap-2">
                      <Button
                        variant="outline"
                        className="border-yellow-500/30 text-yellow-400"
                        onClick={() => {
                          setDragon({ ...dragon, bond: Math.min(100, dragon.bond + 5) })
                          setPiBalance(b => b + 0.1)
                        }}
                      >
                        <Heart className="w-4 h-4 mr-2" /> Pet
                      </Button>
                      <Button
                        variant="outline"
                        className="border-yellow-500/30 text-yellow-400"
                        onClick={() => {
                          setDragon({ ...dragon, bond: Math.min(100, dragon.bond + 8), attack: dragon.attack + 1 })
                          setPiBalance(b => b + 0.2)
                        }}
                      >
                        <ZapIcon className="w-4 h-4 mr-2" /> Train
                      </Button>
                      <Button
                        variant="outline"
                        className="border-yellow-500/30 text-yellow-400"
                        onClick={() => setDragon({ ...dragon, bond: Math.min(100, dragon.bond + 3) })}
                      >
                        <Sparkles className="w-4 h-4 mr-2" /> Play
                      </Button>
                      <Button
                        variant="outline"
                        className="border-yellow-500/30 text-yellow-400"
                        onClick={() => setDragon({ ...dragon, hp: dragon.maxHp })}
                      >
                        <Leaf className="w-4 h-4 mr-2" /> Rest
                      </Button>
                    </div>

                    <div className="p-3 rounded-lg bg-violet-900/40 border border-yellow-500/20">
                      <p className="text-xs opacity-70 mb-2">Quick Actions</p>
                      <div className="space-y-2">
                        <Button
                          variant="ghost"
                          className="w-full justify-start text-yellow-400 hover:bg-yellow-500/10"
                          onClick={startBattle}
                        >
                          <Swords className="w-4 h-4 mr-2" /> Enter PvP Arena
                        </Button>
                        <Button
                          variant="ghost"
                          className="w-full justify-start text-yellow-400 hover:bg-yellow-500/10"
                          onClick={() => alert('Breeding unlocks at Stage 6 (Adult Dragon). Play more to evolve!')}
                        >
                          <Dna className="w-4 h-4 mr-2" /> Breeding Center (Locked)
                        </Button>
                        <Button
                          variant="ghost"
                          className="w-full justify-start text-yellow-400 hover:bg-yellow-500/10"
                          onClick={() => alert('Marketplace launches with global release. Stay tuned!')}
                        >
                          <TrendingUp className="w-4 h-4 mr-2" /> Marketplace (Coming Soon)
                        </Button>
                      </div>
                    </div>
                  </div>
                </div>
              </Card>
            </motion.div>
          )}

          {/* === BATTLE === */}
          {stage === 'battle' && dragon && (
            <motion.div
              key="battle"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="max-w-4xl w-full"
            >
              <div className="text-center mb-4">
                <Badge variant="outline" className="border-red-500/40 text-red-400">
                  <Swords className="w-3 h-3 mr-1" /> Arena PvP · Ranked Match
                </Badge>
              </div>

              <div className="grid grid-cols-2 gap-8 mb-6">
                {/* Player side */}
                <div className="text-center">
                  <div className="flex justify-center items-center gap-2 mb-2">
                    <span className="text-sm font-bold" style={{ color: ELEMENT_DATA[dragon.element].color }}>{dragon.name}</span>
                  </div>
                  <DragonSVG element={dragon.element} size={180} expression="battle" />
                  <div className="mt-3 max-w-[200px] mx-auto">
                    <div className="flex justify-between text-xs mb-1">
                      <span className="opacity-70">HP</span>
                      <span className="font-mono">{playerHp}/{dragon.maxHp}</span>
                    </div>
                    <div className="h-2 bg-violet-900 rounded-full overflow-hidden">
                      <motion.div
                        className="h-full"
                        style={{ background: 'linear-gradient(90deg, #DC2626, #FBBF24)' }}
                        animate={{ width: `${(playerHp / dragon.maxHp) * 100}%` }}
                      />
                    </div>
                  </div>
                </div>

                {/* Enemy side */}
                <div className="text-center">
                  <div className="flex justify-center items-center gap-2 mb-2">
                    <span className="text-sm font-bold" style={{ color: ELEMENT_DATA[enemyElement].color }}>Wild Foe</span>
                  </div>
                  <DragonSVG element={enemyElement} size={180} expression="battle" animated={true} />
                  <div className="mt-3 max-w-[200px] mx-auto">
                    <div className="flex justify-between text-xs mb-1">
                      <span className="opacity-70">HP</span>
                      <span className="font-mono">{enemyHp}</span>
                    </div>
                    <div className="h-2 bg-violet-900 rounded-full overflow-hidden">
                      <motion.div
                        className="h-full"
                        style={{ background: 'linear-gradient(90deg, #DC2626, #FBBF24)' }}
                        animate={{ width: `${(enemyHp / 100) * 100}%` }}
                      />
                    </div>
                  </div>
                </div>
              </div>

              {/* Counter indicator */}
              <div className="text-center mb-4">
                {ELEMENT_DATA[dragon.element].counter === enemyElement ? (
                  <Badge className="bg-green-600/20 text-green-400 border-green-500/40 animate-pulse">
                    ⚡ ELEMENT COUNTER — +50% damage!
                  </Badge>
                ) : ELEMENT_DATA[enemyElement].counter === dragon.element ? (
                  <Badge className="bg-red-600/20 text-red-400 border-red-500/40">
                    ⚠ Countered by enemy — −50% damage
                  </Badge>
                ) : (
                  <Badge variant="outline" className="border-yellow-500/30 text-yellow-400/70">
                    Neutral matchup
                  </Badge>
                )}
              </div>

              {/* Battle log */}
              <Card className="p-3 bg-violet-950/60 border-yellow-500/20 mb-4 max-h-24 overflow-y-auto">
                {battleLog.slice(-3).map((entry, i) => (
                  <p key={i} className="text-xs opacity-80 font-mono">› {entry}</p>
                ))}
              </Card>

              {/* Actions */}
              <div className="grid grid-cols-3 gap-3">
                <Button
                  variant="outline"
                  className="border-yellow-500/40 text-yellow-400 hover:bg-yellow-500/10 disabled:opacity-30"
                  disabled={battleTurn !== 'player'}
                  onClick={() => attack('basic')}
                >
                  <Swords className="w-4 h-4 mr-1" /> Attack
                </Button>
                <Button
                  variant="outline"
                  className="border-purple-500/40 text-purple-400 hover:bg-purple-500/10 disabled:opacity-30"
                  disabled={battleTurn !== 'player'}
                  onClick={() => attack('skill')}
                >
                  <Sparkles className="w-4 h-4 mr-1" /> Skill
                </Button>
                <Button
                  className="bg-gradient-to-r from-yellow-500 to-yellow-600 text-violet-950 font-bold disabled:opacity-30"
                  disabled={battleTurn !== 'player'}
                  onClick={() => attack('ultimate')}
                >
                  <Crown className="w-4 h-4 mr-1" /> ULT
                </Button>
              </div>
              <p className="text-center text-xs mt-2 opacity-60">
                {battleTurn === 'player' ? 'Your turn — choose an action' : battleTurn === 'enemy' ? 'Enemy is attacking...' : 'Battle ending...'}
              </p>
            </motion.div>
          )}

          {/* === RESULTS === */}
          {stage === 'results' && dragon && (
            <motion.div
              key="results"
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0 }}
              className="max-w-md w-full text-center"
            >
              {playerHp > 0 ? (
                <>
                  <motion.div initial={{ scale: 0 }} animate={{ scale: 1 }} transition={{ delay: 0.2, type: 'spring' }}>
                    <Crown className="w-20 h-20 mx-auto mb-4 text-yellow-400" />
                  </motion.div>
                  <h2 className="text-4xl font-bold mb-2" style={{ fontFamily: 'Cinzel, serif', color: '#FBBF24' }}>VICTORY!</h2>
                  <p className="opacity-80 mb-6">{dragon.name} triumphed in the arena.</p>
                  <Card className="p-4 bg-violet-950/60 border-yellow-500/30 mb-6">
                    <p className="text-xs opacity-60 mb-2">REWARDS EARNED</p>
                    <div className="space-y-2">
                      <div className="flex justify-between text-sm">
                        <span className="opacity-80">Bond increased</span>
                        <span className="text-yellow-400">+10%</span>
                      </div>
                      <div className="flex justify-between text-sm">
                        <span className="opacity-80">Pi Network rewards</span>
                        <span className="text-yellow-400">+0.5 π</span>
                      </div>
                      <div className="flex justify-between text-sm">
                        <span className="opacity-80">Dragon Essence</span>
                        <span className="text-yellow-400">+50 DE</span>
                      </div>
                      <div className="flex justify-between text-sm">
                        <span className="opacity-80">PvP Rank points</span>
                        <span className="text-yellow-400">+25</span>
                      </div>
                    </div>
                  </Card>
                </>
              ) : (
                <>
                  <motion.div initial={{ scale: 0 }} animate={{ scale: 1 }} transition={{ delay: 0.2 }}>
                    <Shield className="w-20 h-20 mx-auto mb-4 opacity-60" />
                  </motion.div>
                  <h2 className="text-4xl font-bold mb-2 opacity-80">DEFEATED</h2>
                  <p className="opacity-60 mb-6">{dragon.name} fought bravely but fell.</p>
                  <Card className="p-4 bg-violet-950/60 border-yellow-500/30 mb-6">
                    <p className="text-xs opacity-60">No rewards lost — try again, trainer!</p>
                  </Card>
                </>
              )}

              <div className="space-y-2">
                <Button
                  className="w-full bg-gradient-to-r from-yellow-500 to-yellow-600 text-violet-950 font-bold"
                  onClick={() => setStage('habitat')}
                >
                  Return to Habitat
                </Button>
                <Button
                  variant="outline"
                  className="w-full border-yellow-500/30 text-yellow-400"
                  onClick={startBattle}
                >
                  Battle Again
                </Button>
                <Button
                  variant="ghost"
                  className="w-full text-yellow-400/60"
                  onClick={() => {
                    setStage('trailer')
                    setDragon(null)
                    setWalletConnected(false)
                    setIncubationProgress(0)
                  }}
                >
                  Restart Demo
                </Button>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </main>

      {/* Footer */}
      <footer className="relative z-10 px-6 py-4 border-t border-yellow-500/20 text-center text-xs opacity-50">
        <p>
          <span style={{ fontFamily: 'Cinzel, serif' }}>RISE A π DRAGON</span> · Playable Demo · Built for Pi Network
        </p>
        <p className="mt-1">Forged in the Void · Born to Rise · © 2026 Studio Null</p>
      </footer>
    </div>
  )
}

// Helper components
function CareBar({ label, value, color, onAction, actionLabel, actionIcon }: {
  label: string; value: number; color: string; onAction: () => void; actionLabel: string; actionIcon: string
}) {
  return (
    <div>
      <div className="flex justify-between text-xs mb-1">
        <span className="opacity-80">{label}</span>
        <span className="font-mono" style={{ color }}>{Math.floor(value)}%</span>
      </div>
      <div className="flex gap-2">
        <div className="flex-1 h-2 bg-violet-900 rounded-full overflow-hidden">
          <motion.div
            className="h-full"
            style={{ background: color }}
            animate={{ width: `${value}%` }}
          />
        </div>
        <Button size="sm" variant="outline" className="border-yellow-500/30 text-yellow-400 px-2" onClick={onAction}>
          {actionIcon} {actionLabel}
        </Button>
      </div>
    </div>
  )
}

function StatBlock({ icon: Icon, label, value, suffix = '' }: { icon: any; label: string; value: number; suffix?: string }) {
  return (
    <div className="p-3 rounded-lg bg-violet-900/40 border border-yellow-500/20 text-center">
      <Icon className="w-5 h-5 mx-auto mb-1 text-yellow-400" />
      <p className="text-xs opacity-60">{label}</p>
      <p className="text-lg font-bold text-yellow-300">{value}{suffix}</p>
    </div>
  )
}
