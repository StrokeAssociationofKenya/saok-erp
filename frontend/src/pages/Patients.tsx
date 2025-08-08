import React, {useEffect, useState} from 'react'
import axios from 'axios'
export default function Patients(){
  const [list, setList] = useState([])
  useEffect(()=>{ axios.get('/api/patients').then(r=>setList(r.data)) },[])
  return <div style={{padding:20}}>
    <h2>Patients</h2>
    <ul>{list.map((p:any)=><li key={p.id}>{p.first_name} {p.last_name} — {p.county}</li>)}</ul>
  </div>
}
