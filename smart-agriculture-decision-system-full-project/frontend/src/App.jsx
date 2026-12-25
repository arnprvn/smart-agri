import { useEffect, useState } from 'react'
import api from './api'
import { Sprout, CloudSun, FlaskConical, Leaf, Bug, TrendingUp, LayoutDashboard, Menu, X, Activity, Upload, Search, CheckCircle2, AlertCircle } from 'lucide-react'

const modules = [
  ['Crop Recommendation', 'crop', Sprout, 'Recommend crops from soil and climate values.'],
  ['Soil Analysis', 'soil', FlaskConical, 'Review soil nutrient inputs and pH screening.'],
  ['Weather Analysis', 'weather', CloudSun, 'Fetch current conditions for a city.'],
  ['Fertilizer Recommendation', 'fertilizer', Leaf, 'Get preliminary nutrient guidance.'],
  ['Plant Disease Detection', 'disease', Bug, 'Screen a leaf image using a trained model.'],
  ['Market Price Prediction', 'market', TrendingUp, 'Estimate a future price from historical data.'],
]
const initial = { nitrogen: 90, phosphorus: 42, potassium: 43, ph: 6.5, moisture: 40, temperature: 25, humidity: 80, rainfall: 100, crop: 'Rice', city: 'Coimbatore', market: 'Coimbatore', days_ahead: 7 }

function Field({ label, name, value, onChange, type='number', step='any' }) {
  return <label className="field"><span>{label}</span><input type={type} step={step} value={value} onChange={e=>onChange(name, type==='number' ? Number(e.target.value) : e.target.value)} /></label>
}
function Result({ result, error }) {
  if (error) return <div className="result error"><AlertCircle size={18}/><span>{error}</span></div>
  if (!result) return null
  return <div className="result"><CheckCircle2 size={18}/><pre>{JSON.stringify(result, null, 2)}</pre></div>
}

export default function App() {
  const [active, setActive] = useState('Overview')
  const [form, setForm] = useState(initial)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const [apiStatus, setApiStatus] = useState('Checking API')
  const [mobileOpen, setMobileOpen] = useState(false)
  const [file, setFile] = useState(null)

  useEffect(() => { api.get('/health').then(()=>setApiStatus('API connected')).catch(()=>setApiStatus('API offline')) }, [])
  const update = (name, value) => setForm(old=>({...old,[name]:value}))
  const run = async (path, payload, multipart=false) => {
    setBusy(true); setResult(null); setError('')
    try {
      const response = await api.post(path, payload, multipart ? {headers:{'Content-Type':'multipart/form-data'}} : {})
      setResult(response.data)
    } catch (e) { setError(e.response?.data?.detail || 'Request failed. Check that the backend is running.') }
    finally { setBusy(false) }
  }
  const soilFields = <>
    <Field label="Nitrogen (N)" name="nitrogen" value={form.nitrogen} onChange={update}/>
    <Field label="Phosphorus (P)" name="phosphorus" value={form.phosphorus} onChange={update}/>
    <Field label="Potassium (K)" name="potassium" value={form.potassium} onChange={update}/>
    <Field label="Soil pH" name="ph" value={form.ph} onChange={update}/>
    <Field label="Moisture (%)" name="moisture" value={form.moisture} onChange={update}/>
  </>
  const renderTool = () => {
    if (active === 'Overview') return <div className="overview-grid">
      <section className="hero"><div className="hero-kicker">SMART AGRICULTURE DECISION SUPPORT</div><h1>Grow smarter.<br/><em>Farm better.</em></h1><p>One workspace for soil insights, crop planning, plant health and agricultural market intelligence.</p><button onClick={()=>setActive('Crop Recommendation')}>Start a recommendation <Search size={16}/></button><div className="hero-art"><div className="sun"/><div className="field-hill one"/><div className="field-hill two"/></div></section>
      <div className="stats"><div className="stat"><span>Modules</span><b>06</b><small>Connected workflows</small></div><div className="stat"><span>Backend</span><b className="small-stat">{apiStatus}</b><small>FastAPI status</small></div><div className="stat"><span>Prediction models</span><b>3</b><small>Require local training data</small></div></div>
      <div className="module-cards">{modules.map(([name,,Icon,desc])=><button className="module-card" key={name} onClick={()=>{setActive(name);setResult(null);setError('')}}><span className="module-icon"><Icon size={21}/></span><b>{name}</b><p>{desc}</p><small>Open module →</small></button>)}</div>
    </div>
    if (active === 'Soil Analysis') return <><p className="intro">Enter values from a soil test report. Units and lab methods can vary.</p><div className="form-grid">{soilFields}</div><button className="action" disabled={busy} onClick={()=>run('/soil/analyze', {nitrogen:form.nitrogen,phosphorus:form.phosphorus,potassium:form.potassium,ph:form.ph,moisture:form.moisture})}>{busy?'Analyzing…':'Analyze soil'}</button></>
    if (active === 'Crop Recommendation') return <><p className="intro">Enter soil and climate measurements. A trained crop model is required.</p><div className="form-grid">{soilFields}<Field label="Temperature (°C)" name="temperature" value={form.temperature} onChange={update}/><Field label="Humidity (%)" name="humidity" value={form.humidity} onChange={update}/><Field label="Rainfall (mm)" name="rainfall" value={form.rainfall} onChange={update}/></div><button className="action" disabled={busy} onClick={()=>run('/crop/recommend', {nitrogen:form.nitrogen,phosphorus:form.phosphorus,potassium:form.potassium,ph:form.ph,moisture:form.moisture,temperature:form.temperature,humidity:form.humidity,rainfall:form.rainfall})}>{busy?'Predicting…':'Recommend crop'}</button></>
    if (active === 'Fertilizer Recommendation') return <><p className="intro">Preliminary nutrient screening only; fertilizer dose is not prescribed.</p><div className="form-grid"><Field label="Crop" name="crop" type="text" value={form.crop} onChange={update}/>{soilFields}</div><button className="action" disabled={busy} onClick={()=>run('/fertilizer/recommend', {crop:form.crop,nitrogen:form.nitrogen,phosphorus:form.phosphorus,potassium:form.potassium,ph:form.ph,moisture:form.moisture})}>{busy?'Checking…':'Get guidance'}</button></>
    if (active === 'Weather Analysis') return <><p className="intro">Current weather fetched using Open-Meteo. Internet access is required.</p><div className="form-grid"><Field label="City" name="city" type="text" value={form.city} onChange={update}/></div><button className="action" disabled={busy} onClick={async()=>{setBusy(true);setResult(null);setError('');try{const r=await api.get('/weather/current',{params:{city:form.city}});setResult(r.data)}catch(e){setError(e.response?.data?.detail||'Weather request failed')}finally{setBusy(false)}}}>{busy?'Fetching…':'Get current weather'}</button></>
    if (active === 'Plant Disease Detection') return <><p className="intro">Upload a clear leaf photo. A trained image classifier is required for prediction.</p><label className="upload"><Upload/><span>{file?.name || 'Choose leaf image (JPG, PNG, WEBP)'}</span><input type="file" accept="image/png,image/jpeg,image/webp" onChange={e=>setFile(e.target.files?.[0]||null)}/></label><button className="action" disabled={busy||!file} onClick={()=>{const fd=new FormData();fd.append('file',file);run('/disease/predict',fd,true)}}>{busy?'Checking…':'Detect disease'}</button></>
    if (active === 'Market Price Prediction') return <><p className="intro">Forecasts require historical, crop- and market-specific price data.</p><div className="form-grid"><Field label="Crop" name="crop" type="text" value={form.crop} onChange={update}/><Field label="Market" name="market" type="text" value={form.market} onChange={update}/><Field label="Days ahead (1–30)" name="days_ahead" value={form.days_ahead} onChange={update}/></div><button className="action" disabled={busy} onClick={()=>run('/market/predict',{crop:form.crop,market:form.market,days_ahead:form.days_ahead})}>{busy?'Forecasting…':'Estimate market price'}</button></>
  }
  return <div className="layout">
    <aside className={`sidebar ${mobileOpen?'open':''}`}><div className="brand"><span><Sprout/></span>Agri<span>Sense</span></div><div className="nav-caption">WORKSPACE</div><button className={`nav ${active==='Overview'?'selected':''}`} onClick={()=>{setActive('Overview');setMobileOpen(false)}}><LayoutDashboard/>Overview</button><div className="nav-caption">AGRICULTURE TOOLS</div>{modules.map(([name,,Icon])=><button key={name} className={`nav ${active===name?'selected':''}`} onClick={()=>{setActive(name);setResult(null);setError('');setMobileOpen(false)}}><Icon/>{name}</button>)}<div className="side-foot">SMART FARMING<br/><small>Data-informed decisions</small></div></aside>
    <main className="main"><header className="topbar"><button className="menu" onClick={()=>setMobileOpen(!mobileOpen)}>{mobileOpen?<X/>:<Menu/>}</button><div><small>AGRICULTURE INTELLIGENCE PLATFORM</small><h2>{active}</h2></div><div className="api-pill"><i className={apiStatus==='API connected'?'online':''}/>{apiStatus}</div></header>
      {active==='Overview'?renderTool():<section className="tool-panel"><div className="panel-title"><div><small>AGRI SENSE / WORKSPACE</small><h1>{active}</h1></div><span className="live-tag"><Activity size={14}/> API WORKFLOW</span></div>{renderTool()}<Result result={result} error={error}/></section>}
      {active==='Overview'&&<div className="footnote">Phase 1–10 full-stack source package · Model training requires validated datasets.</div>}
    </main>
  </div>
}
