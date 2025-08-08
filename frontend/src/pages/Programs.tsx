import React, {useEffect, useState} from 'react'
import axios from 'axios'
export default function Programs(){
  const [list, setList] = useState([])
  useEffect(()=>{ axios.get('/api/programs').then(r=>setList(r.data)) },[])
  return <div style={{padding:20}}>
    <h2>Programs</h2>
    <ul>{list.map((p:any)=><li key={p.id}>{p.name} — {p.pillar}</li>)}</ul>
  </div>
}
