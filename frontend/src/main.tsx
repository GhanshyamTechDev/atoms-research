import {AnimatePresence, motion, MotionConfig} from 'motion/react'
import {ArrowUpRight, Atom, RotateCcw, BookOpen, LoaderCircle, CircleAlert} from 'lucide-react'
import '@fontsource-variable/manrope/index.css'
import '@fontsource-variable/space-grotesk/index.css'
import {useState} from 'react'
import {createRoot} from 'react-dom/client'
import './style.css'

const api = (import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000').replace(/\/$/, '')
function App() {
  const [query, setQuery] = useState('AI Shorts')
  const [result, setResult] = useState<string[]>([])
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  async function run() {
    setBusy(true)
    setError('')
    setResult([])
    try {
      const res = await fetch(api + '/api/v1/demo', {
        method: 'POST', headers: {'Content-Type':'application/json'},
        body: JSON.stringify({query}), signal: AbortSignal.timeout(90000)
      })
      if (!res.ok) throw Error(String(res.status))
      const data: {lines: string[]} = await res.json()
      setResult(data.lines)
    } catch {
      setError('Could not reach the demo. Check the API address and retry after the server wakes up.')
    } finally {
      setBusy(false)
    }
  }

  return <MotionConfig reducedMotion="user"><main>
    <header className="flex items-center justify-between">
      <div className="flex gap-2 items-center"><Atom size={27}/>Atoms <strong>Research</strong></div>
      <small><i/>Demo workspace</small>
    </header>
    <div className="hero">
      <div className="copy">
        <div className="tag"><BookOpen size={17}/>YouTube topic discovery</div>
        <h1>What should I film next?</h1>
        <p>Explore fictional story picks from a 48-hour window. Priority reflects sample news coverage, not YouTube views.</p>
      </div>
      <svg viewBox="-165 -165 330 330" aria-hidden="true">
        {Array.from({length:44},(_,i)=><ellipse key={i} cx={23} cy="0" rx="124" ry={51} transform={'rotate('+i*4+')'} />)}
      </svg>
    </div>
    <motion.form initial={{opacity:0,y:10}} animate={{opacity:1,y:0}} transition={{duration:.32}}
      onSubmit={e => {e.preventDefault(); void run()}}>
      <div className="flex items-center justify-between">
        <label htmlFor="query">Your niche</label>
        <button type="button" disabled={busy} onClick={()=>{setQuery('');setError('');setResult([])}} aria-label="Clear workspace"><RotateCcw size={17}/></button>
      </div>
      <textarea id="query" placeholder="Type here…" required maxLength={300} disabled={busy}
        value={query} onChange={e=>{setQuery(e.target.value);setResult([]);setError('')}}/>
      <div className="actions flex items-center justify-between gap-4 flex-wrap">
        <div className="flex flex-wrap gap-2">
          {["AI","Robotics","Space"].map(text=><button type="button" className="chip" key={text} disabled={busy}
            onClick={()=>{setQuery(text);setResult([]);setError('')}}>{text}</button>)}
        </div>
        <motion.button className="go" whileTap={{scale:.98}} disabled={busy || !query.trim()}>
          {busy ? <><LoaderCircle size={18} className="motion-safe:animate-spin"/>Running</> : <>Find topics<ArrowUpRight size={18}/></>}
        </motion.button>
      </div>
    </motion.form>
    <section aria-live="polite">
      {busy && <p>Connecting… A sleeping server can take a minute to wake up.</p>}
      {error && <p className="flex gap-3" role="alert"><CircleAlert/>{error}</p>}
      <AnimatePresence>
        {result.map((line,i)=><motion.article key={i+line} initial={{opacity:0,y:6}} animate={{opacity:1,y:0}}
          transition={{delay:i*.055}} exit={{opacity:0}}>{line}</motion.article>)}
      </AnimatePresence>
    </section>
    <footer>Sample data only · No AI calls, saved history or external actions</footer>
  </main></MotionConfig>
}
createRoot(document.getElementById('root')!).render(<App/>)
