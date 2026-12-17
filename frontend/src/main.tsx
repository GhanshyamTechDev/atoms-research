import {AnimatePresence, motion, MotionConfig} from 'motion/react'
import {ArrowUpRight, Atom, RotateCcw, BookOpen, LoaderCircle, CircleAlert} from 'lucide-react'
import '@fontsource-variable/manrope/index.css'
import '@fontsource-variable/space-grotesk/index.css'
import {useState} from 'react'
import {createRoot} from 'react-dom/client'
import './style.css'

const api = (import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000').replace(/\/$/, '')
const evidenceView = location.pathname.replace(/\/$/, '') === '/demo/evidence'
type Topic = {
  id: string
  title: string
  priority: number
  components: Record<string, number>
  sources: {publisher: string, publishedAt: string, excerpt: string}[]
}
type Evidence = {
  topics: Topic[]
  asOf: string
  chart: {title: string, channel: string, region: string, observedAt: string, views: number | null}[]
  providerStatus: {youtube: 'ok' | 'unavailable', news: 'ok' | 'unavailable'}
}

function App() {
  const [query, setQuery] = useState(evidenceView ? 'AI' : 'AI Shorts')
  const [evidence, setEvidence] = useState<Evidence | null>(null)
  const [result, setResult] = useState<string[]>([])
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  function editQuery(value: string) {
    setQuery(value)
    setResult([])
    setEvidence(null)
    setError('')
  }
  async function run() {
    setBusy(true)
    setError('')
    setResult([])
    setEvidence(null)
    try {
      const res = await fetch(api + (evidenceView ? '/api/v1/demo/discovery' : '/api/v1/demo'), {
        method: 'POST', headers: {'Content-Type':'application/json'},
        body: JSON.stringify(evidenceView ? {niche: query} : {query}), signal: AbortSignal.timeout(90000)
      })
      if (!res.ok) throw Error(String(res.status))
      const data = await res.json()
      if (evidenceView) setEvidence(data)
      else setResult(data.lines)
    } catch {
      setError('Could not reach the demo. Check the API address and retry after the server wakes up.')
    } finally {
      setBusy(false)
    }
  }

  return <MotionConfig reducedMotion="user"><main>
    <header className="flex items-center justify-between">
      <div className="flex gap-2 items-center"><Atom size={27}/>Atoms <strong>Research</strong></div>
      <a className="view-link" href={evidenceView ? '/demo' : '/demo/evidence'}>
        {evidenceView ? 'Topic demo' : 'Evidence demo'}
      </a>
    </header>
    <div className="hero">
      <div className="copy">
        <div className="tag"><BookOpen size={17}/>YouTube topic discovery</div>
        <h1>{evidenceView ? 'Inspect the evidence' : 'What should I film next?'}</h1>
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
        <button type="button" disabled={busy} onClick={()=>editQuery('')} aria-label="Clear workspace"><RotateCcw size={17}/></button>
      </div>
      <textarea id="query" placeholder="Type here…" required maxLength={evidenceView ? 100 : 300} disabled={busy}
        value={query} onChange={e=>editQuery(e.target.value)}/>
      <div className="actions flex items-center justify-between gap-4 flex-wrap">
        <div className="flex flex-wrap gap-2">
          {["AI","Robotics","Space"].map(text=><button type="button" className="chip" key={text} disabled={busy}
            onClick={()=>editQuery(text)}>{text}</button>)}
        </div>
        <motion.button className="go" whileTap={{scale:.98}} disabled={busy || !query.trim()}>
          {busy ? <><LoaderCircle size={18} className="motion-safe:animate-spin"/>Running</> : <>Find topics<ArrowUpRight size={18}/></>}
        </motion.button>
      </div>
    </motion.form>
    <section aria-live="polite">
      {busy && <p>Connecting… A sleeping server can take a minute to wake up.</p>}
      {error && <p className="flex gap-3" role="alert"><CircleAlert/>{error}</p>}
      {evidence && <div className="evidence-results">
        <p>Fictional observations · {new Date(evidence.asOf).toUTCString()}</p>
        <h2>Regional chart · India</h2>
        {evidence.providerStatus.youtube === 'unavailable' && <p>Chart unavailable. Select Find topics to retry.</p>}
        {evidence.chart.map(video => <article key={video.title}><strong>{video.title}</strong>
          <div>{video.channel} · {video.views ?? 'Unknown'} views · {video.region}</div>
          <time dateTime={video.observedAt}>Observed {new Date(video.observedAt).toUTCString()}</time>
        </article>)}
        <h2>Independent coverage · Global</h2>
        {evidence.providerStatus.news === 'unavailable' ? <p>News unavailable. Select Find topics to retry.</p>
          : evidence.topics.length === 0 && <p>No independently confirmed sample stories in this window.</p>}
        {evidence.topics.map(topic => <article key={topic.id}>
          <h2>{topic.title}</h2>
          <strong>Editorial priority {topic.priority}/100</strong>
          <dl>{Object.entries(topic.components).map(([label, score]) =>
            <div key={label}><dt>{label}</dt><dd>{score}</dd></div>)}</dl>
          <details><summary>Inspect {topic.sources.length} fictional sources</summary>
            {topic.sources.map(source => <blockquote key={source.publisher}>
              <strong>{source.publisher}</strong> · <time dateTime={source.publishedAt}>{new Date(source.publishedAt).toUTCString()}</time>
              <div>{source.excerpt}</div>
            </blockquote>)}
          </details>
        </article>)}
      </div>}
      <AnimatePresence>
        {result.map((line,i)=><motion.article key={i+line} initial={{opacity:0,y:6}} animate={{opacity:1,y:0}}
          transition={{delay:i*.055}} exit={{opacity:0}}>{line}</motion.article>)}
      </AnimatePresence>
    </section>
    <footer>Sample data only · No AI calls, saved history or external actions</footer>
  </main></MotionConfig>
}
createRoot(document.getElementById('root')!).render(<App/>)
