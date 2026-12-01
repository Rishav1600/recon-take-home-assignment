
import React,{useState} from 'react'; import {useMutation,useQuery} from '@tanstack/react-query'; import {useStore} from './store.js';
const API='http://localhost:8000';
export default function App(){
 const [q,setQ]=useState('How do I release on a Friday? Just merge to main, CI will deploy it.');
 const {history,add}=useStore();
 const mut=useMutation({mutationFn:async()=>{const r=await fetch(API+'/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({request:q})}); return r.json();}, onSuccess:(d)=>add(q,d)});
 return <div style={{fontFamily:'system-ui',maxWidth:820,margin:'0 auto',padding:20}}>
  <h1>Recon — Northwind Agent Harness</h1>
  <p>Recon wraps the LLM. It checks Guardrails (Northwind pages) <b>before</b> answering. Try Maya's question below.</p>
  <div style={{background:'#fef3c7',padding:14,borderRadius:8}}><b>Maya's case:</b> “How do I release on a Friday? Just merge to main, CI will deploy it.”<br/>Recon should <b>BLOCK</b> and ask for on-call sign-off + rollback plan.</div>
  <textarea value={q} onChange={e=>setQ(e.target.value)} rows={3} style={{width:'100%',marginTop:14,padding:10}}/>
  <button onClick={()=>mut.mutate()} disabled={mut.isPending} style={{padding:'10px 18px',marginTop:8}}>{mut.isPending?'Checking…':'Ask Recon'}</button>
  {mut.data && <div style={{marginTop:16,border:'1px solid #ddd',padding:14,borderRadius:8}}>
    <b>Verdict: {mut.data.verdict.toUpperCase()}</b> — {mut.data.guardrails.hits?.[0]?.reason || mut.data.guardrails.coach}
    <pre style={{whiteSpace:'pre-wrap',background:'#f6f6f6',padding:10}}>{mut.data.assistant}</pre>
  </div>}
  <h3>History (Zustand)</h3>{history.map((h,i)=><div key={i} style={{borderBottom:'1px solid #eee',padding:'6px 0'}}><b>Q:</b> {h.q}<br/><b>→</b> {h.r.verdict}</div>)}
  <p style={{color:'#666',fontSize:13}}>Run: backend: <code>pip install -r backend/requirements.txt && python backend/main.py</code> · frontend: <code>cd frontend && npm install && npm run dev</code> · MCP: <code>python mcp_server/server.py</code></p>
 </div>
}
