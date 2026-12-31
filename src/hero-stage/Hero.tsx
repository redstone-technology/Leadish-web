import { Check } from '@phosphor-icons/react/dist/csr/Check'
import { PhoneX } from '@phosphor-icons/react/dist/csr/PhoneX'
import { Count, Fly, Stage, States, Window, type Act, type Rect } from './kit'
import './leadish.css'

// Leadish, variant C. A system story, no cursor (built from the
// `subscriptions` gold). One live leaderboard for the whole challenge; the
// call card beside it is what changes, one rep and one AI customer at a time.
// Only a call's score touches the board: it flies to that rep's place, the
// points roll, and the rep moves up only if the new total passes someone (the
// crown moves only if #1 changes). A hang-up gives nothing here.
//
// Beats: Sara wins her call (+86), passes Noor, the crown moves to her. Maha's
// customer hangs up: no points. Omar wins (+74), passes Noor into 2nd, the
// crown stays. Time's up: "Final standings". The reset has a seen cause: the
// board clears and a fresh challenge starts.
//
// The board is the app's big screen (play.leadish.app/board/<code>), light, as
// it opens by default: the label and the challenge's name, the clock, the join
// code, a podium for the top three and rows under it (src/09d-board.jsx in the
// app). Points add up each call's score out of 100. Players are the app's
// robots, exported by tools/robots.mjs.
//
// Plan
// - Place: the hero of leadish.app under the headline, full width on the
//   brand blue. Desktop 880 x 500 (fills to the column), phone 358 x 592.
// - Focal object: the podium. Satellite: the call card, over the window's
//   left edge, never over a player.

type Name = 'Noor' | 'Sara' | 'Omar' | 'Maha' | 'Yousef'
const NAMES: Name[] = ['Noor', 'Sara', 'Omar', 'Maha', 'Yousef']
const ROBOT: Record<Name, string> = {
  Noor: '/assets/robots/noor.svg',
  Sara: '/assets/robots/sara.svg',
  Omar: '/assets/robots/omar.svg',
  Maha: '/assets/robots/maha.svg',
  Yousef: '/assets/robots/yousef.svg',
}

type Call = {
  rep: Name
  result: 'won' | 'hung'
  // the call's score out of 100: before its last line, and at the end
  before: number
  score: number
  customer: { name: string; business: string; img: string }
  lines: [string, string]
}

const CALLS: Call[] = [
  {
    rep: 'Sara',
    result: 'won',
    before: 38,
    score: 86,
    customer: { name: 'Khalid Aziz', business: 'Restaurant owner', img: '/assets/customer-cap.webp' },
    lines: ['Too expensive. Why should I pay more?', 'Fine. Thursday, after lunch.'],
  },
  {
    rep: 'Maha',
    result: 'hung',
    before: 0,
    score: 0,
    customer: { name: 'Adel Rasheed', business: 'Property buyer', img: '/assets/customer-neutral.webp' },
    lines: ['Why this building and not the one next door?', "It's not for me. Goodbye."],
  },
  {
    rep: 'Omar',
    result: 'won',
    before: 34,
    score: 74,
    customer: { name: 'Mariam Saleh', business: 'Gym owner', img: '/assets/customer-hat.webp' },
    lines: ['We already have a supplier.', "Send me the price. I'll switch."],
  },
]

type Tally = { points: number; won: number; calls: number }
const TALLIES: Record<Name, Tally> = {
  Noor: { points: 172, won: 2, calls: 2 },
  Sara: { points: 148, won: 1, calls: 2 },
  Omar: { points: 121, won: 1, calls: 2 },
  Maha: { points: 64, won: 0, calls: 1 },
  Yousef: { points: 25, won: 0, calls: 1 },
}

type Clock = 't3' | 't2' | 't1' | 'up'
type CallState = 'talk' | 'won' | 'hung'
type S = {
  tallies: Record<Name, Tally>
  order: Name[]
  crown: boolean
  // which call card is showing (-1: none), its line, its status, its budding chip
  card: number
  line: 0 | 1
  call: CallState
  chip: boolean
  clock: Clock
  over: boolean
  clear: boolean
  fly: null | { k: number; from: Rect; to: Rect; go: boolean }
}

type Tallies = Record<Name, Tally>
const byPoints = (t: Tallies) => NAMES.slice().sort((a, b) => t[b].points - t[a].points)
const afterCall = (t: Tallies, c: Call): Tallies => ({
  ...t,
  [c.rep]: { points: t[c.rep].points + c.score, won: t[c.rep].won + (c.result === 'won' ? 1 : 0), calls: t[c.rep].calls + 1 },
})

const START: S = {
  tallies: TALLIES,
  order: byPoints(TALLIES),
  crown: true,
  card: 0,
  line: 0,
  call: 'talk',
  chip: false,
  clock: 't3',
  over: false,
  clear: false,
  fly: null,
}

// The poster: Sara's call has landed, she's on top under the crown
const POSTER_TALLIES = afterCall(TALLIES, CALLS[0])
const POSTER: S = { ...START, tallies: POSTER_TALLIES, order: byPoints(POSTER_TALLIES), line: 1, call: 'won' }

// The script keeps its own copy of the board (it is deterministic), so it
// knows before it moves anything whether a win is a pass and a new #1
type Mirror = { tallies: Tallies; order: Name[] }

async function play(a: Act<S>, k: number, m: Mirror) {
  const c = CALLS[k]
  await a.wait(800)
  a.mark(`line-${k}`)
  await a.set({ line: 1 })
  await a.wait(1100)
  if (c.result === 'hung') {
    // No points: the card says it, the row counts the call, and nobody moves
    a.mark(`hung-${k}`)
    m.tallies = afterCall(m.tallies, c)
    await a.set({ call: 'hung', tallies: m.tallies })
    await a.wait(1400)
    return
  }
  // The call ends: the card says it on its own status, and the points bud off it
  a.mark(`won-${k}`)
  await a.set({ call: 'won', chip: true })
  await a.wait(320)
  // Measured where they show: players are placed by a transform (their rank),
  // so a layout rect would aim every flight at first place
  const from = a.rect(`chip-${k}`)
  const to = a.rect(`score-${c.rep}`)
  await a.set({ chip: false, fly: { k, from, to, go: false } })
  await a.wait(60)
  await a.set((s) => ({ fly: { ...s.fly!, go: true } }))
  await a.wait(900)
  // Landed: the points roll
  a.mark(`landed-${k}`)
  m.tallies = afterCall(m.tallies, c)
  await a.set({ fly: null, tallies: m.tallies })
  await a.wait(450)
  // Only a pass moves anyone; only a new #1 moves the crown
  const order = byPoints(m.tallies)
  const moved = order.some((n, i) => n !== m.order[i])
  if (moved) {
    const newLead = order[0] !== m.order[0]
    m.order = order
    if (newLead) {
      await a.set({ crown: false })
      await a.wait(200)
    }
    a.mark(`swap-${k}`)
    await a.set({ order })
    await a.wait(800)
    if (newLead) await a.set({ crown: true })
  }
  await a.wait(1300)
}

// The next rep's card comes in
async function next(a: Act<S>, k: number, clock: Clock) {
  await a.set({ card: -1 })
  await a.wait(380)
  await a.snap({ line: 0, call: 'talk' })
  await a.set({ card: k, clock })
}

async function script(a: Act<S>) {
  const m: Mirror = { tallies: TALLIES, order: byPoints(TALLIES) }
  await play(a, 0, m)
  await next(a, 1, 't2')
  await play(a, 1, m)
  await next(a, 2, 't1')
  await play(a, 2, m)
  // Time's up: the card leaves, the board shows the final standings
  a.mark('over')
  await a.set({ card: -1, clock: 'up', over: true })
  await a.wait(2400)
  // A fresh challenge: the rows clear and reset while clear; they come back
  // with the first card, as the title and the clock turn back
  a.mark('fresh')
  await a.set({ clear: true, over: false, clock: 't3', card: 0, line: 0, call: 'talk' })
  await a.wait(380)
  await a.snap({ tallies: START.tallies, order: START.order, crown: true, chip: false })
  await a.set({ clear: false })
  await a.wait(300)
}

const CLOCK: Record<Clock, string> = { t3: '03:12', t2: '02:05', t1: '00:48', up: '00:00' }
const PODIUM = 3

// The app's crown (src/09d-board.jsx)
function Crown() {
  return (
    <svg width="30" height="23" viewBox="0 0 32 24" aria-hidden>
      <path d="M2 7l7 6 7-11 7 11 7-6-3 15H5z" fill="#F5C542" stroke="#B8860B" strokeWidth="1.5" strokeLinejoin="round" />
      <circle cx="2" cy="7" r="2" fill="#F5C542" />
      <circle cx="16" cy="2" r="2" fill="#F5C542" />
      <circle cx="30" cy="7" r="2" fill="#F5C542" />
    </svg>
  )
}

const Robot = ({ name, className }: { name: Name; className?: string }) => (
  <img className={'ld-robot ' + (className ?? '')} src={ROBOT[name]} alt="" width={56} height={56} />
)

const tallyWords = (t: Tally) => `${t.won} closed · ${t.calls} ${t.calls === 1 ? 'call' : 'calls'}`

function Board({ s, compact }: { s: S; compact: boolean }) {
  return (
    <div className="ld-scene">
      <div className="ld-head">
        <div className="ld-title">
          <span className="ld-label">
            <i className="ld-dot" data-off={s.over || undefined} />
            <States value={s.over ? 'over' : 'live'} align="start" states={{ live: 'Live leaderboard', over: 'Final standings' }} />
          </span>
          <b>Full call</b>
        </div>
        <span className="ld-clock">
          <States value={s.clock} states={CLOCK} />
        </span>
        <span className="ld-join">
          {!compact && <span>Join with code</span>}
          <b>482 193</b>
        </span>
      </div>
      <div className="ld-list" role="list" data-clear={s.clear || undefined}>
        <span className="ld-crown" data-on={s.crown || undefined}>
          <Crown />
        </span>
        {/* The steps belong to the places, not the people: the players slide over them */}
        {[1, 2, 3].map((n) => (
          <span key={n} className="ld-step" data-place={n} aria-hidden>
            {n}
          </span>
        ))}
        {NAMES.map((n) => {
          const place = s.order.indexOf(n) + 1
          const t = s.tallies[n]
          const points = (
            <span className="ld-points" data-target={`score-${n}`}>
              <Count value={t.points} duration={800} />
            </span>
          )
          return place <= PODIUM ? (
            <div role="listitem" key={n} className="ld-spot" data-place={place}>
              <Robot name={n} />
              <span className="ld-name">{n}</span>
              {points}
            </div>
          ) : (
            <div role="listitem" key={n} className="ld-row" data-place={place}>
              <span className="ld-pos">{place}</span>
              <Robot name={n} />
              <span className="ld-name">{n}</span>
              <span className="ld-meta">{tallyWords(t)}</span>
              {points}
            </div>
          )
        })}
      </div>
    </div>
  )
}

function CallCard({ k, s }: { k: number; s: S }) {
  const c = CALLS[k]
  const on = s.card === k
  // A card that isn't showing keeps its opening look, so it never enters mid-story
  const line = on ? s.line : 0
  const call: CallState = on ? s.call : 'talk'
  return (
    <section className="ld-call" data-in={on || undefined} aria-hidden={!on || undefined}>
      <div className="ld-call__who">
        <img className="ld-photo" src={c.customer.img} alt="" width={44} height={44} />
        <span className="ld-call__lines">
          <span className="ld-call__name">
            {c.customer.name}
            <span className="ld-ai">AI customer</span>
          </span>
          <span className="ld-call__role">{c.customer.business}</span>
        </span>
      </div>
      <div className="ld-quote">
        {/* Both lines held in one box, crossfaded, so the card never changes size */}
        <States value={line === 0 ? 'a' : 'b'} align="start" states={{ a: '“' + c.lines[0] + '”', b: '“' + c.lines[1] + '”' }} />
      </div>
      <div className="ld-call__foot">
        <Robot name={c.rep} className="ld-robot--s" />
        <span className="ld-call__rep">{c.rep}</span>
        <span className="ld-status" data-state={call}>
          <States
            value={call}
            align="start"
            states={{
              talk: (
                <span className="ld-status__in">
                  <i className="ld-live" />
                  On the call
                </span>
              ),
              won: (
                <span className="ld-status__in">
                  <Check weight="bold" size={12} />
                  Won
                </span>
              ),
              hung: (
                <span className="ld-status__in">
                  <PhoneX weight="fill" size={12} />
                  Hung up
                </span>
              ),
            }}
          />
        </span>
        <span className="ld-call__score">
          <b>
            <Count value={call === 'talk' ? c.before : c.score} duration={500} />
          </b>
          /100
        </span>
        {c.score > 0 && (
          <span className="ld-chip ld-chip--held" data-target={`chip-${k}`} data-on={(on && s.chip) || undefined}>
            +{c.score}
          </span>
        )}
      </div>
    </section>
  )
}

export default function LeadishHero() {
  return (
    <Stage<S>
      width={880}
      height={500}
      compact={{ below: 640, width: 358, height: 592 }}
      theme="light"
      fill
      initial={START}
      poster={POSTER}
      script={script}
      className="ld"
    >
      {(s, _rect, layout) => (
        <>
          <Ribbon compact={layout === 'compact'} />
          <Window url="play.leadish.app/board/482193" className="ld-window">
            <Board s={s} compact={layout === 'compact'} />
          </Window>
          {CALLS.map((_, k) => (
            <CallCard key={k} k={k} s={s} />
          ))}
          {s.fly && (
            <Fly from={s.fly.from} to={s.fly.to} go={s.fly.go} held duration={900}>
              <span className="ld-chip ld-chip--fly">+{CALLS[s.fly.k].score}</span>
            </Fly>
          )}
        </>
      )}
    </Stage>
  )
}

// The page's footer ribbon, the same one: the same wave, the same weight
// (26 in a 400-wide box on the phone card; scaled to the desktop footer's
// thickness here), drawn in from the left on the footer's own curve. Looped:
// it draws in, holds, slides out to the right the same way, and goes again.
const RIBBON = {
  // The phone footer's path (viewBox 0 0 400 200), as is
  compact: { box: '0 0 400 200', w: 26, d: 'M-60 178 C 40 138, 110 204, 200 170 S 330 128, 460 156' },
  // The same wave at 2.2x for the 880-wide stage
  wide: { box: '0 -60 880 500', w: 57, d: 'M-132 392 C 88 304, 242 449, 440 374 S 726 282, 1012 343' },
}

function Ribbon({ compact }: { compact: boolean }) {
  const r = RIBBON[compact ? 'compact' : 'wide']
  return (
    <svg className="ld-ribbon" data-l={compact ? 'c' : 'w'} viewBox={r.box} aria-hidden>
      <path d={r.d} pathLength={1} strokeWidth={r.w} />
    </svg>
  )
}
