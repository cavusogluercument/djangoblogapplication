import {useState} from 'react';
import type {FormEvent} from 'react';

export default function AuthorPanel({onPublished}:{onPublished:()=>void}){
 const [token,setToken]=useState(''),[username,setUsername]=useState(''),[password,setPassword]=useState(''),[title,setTitle]=useState(''),[content,setContent]=useState(''),[status,setStatus]=useState('d'),[message,setMessage]=useState(''),[busy,setBusy]=useState(false);
 async function submit(e:FormEvent){e.preventDefault();setBusy(true);setMessage('');
 try{
 if(!token){
 const r=await fetch('/user/auth/login/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({username,password})});
 if(!r.ok)throw Error('Sign-in failed. Check your credentials.');
 const data=await r.json();if(!data.key)throw Error('No authentication token received.');
 setToken(data.key);setPassword('');setMessage('Signed in.');
 }else{
 const r=await fetch('/blog/blogCreateCV/',{method:'POST',headers:{'Content-Type':'application/json',Authorization:'Token '+token},body:JSON.stringify({title,content,status})});
 if(!r.ok)throw Error('Could not save article. Check the title and permissions.');
 setTitle('');setContent('');setMessage(status==='p'?'Article published.':'Draft saved.');onPublished();
 }
 }catch(e){setMessage(e instanceof Error?e.message:'Request failed.');}finally{setBusy(false);}
 }
 async function logout(){setBusy(true);try{const r=await fetch('/user/auth/logout/',{method:'POST',headers:{Authorization:'Token '+token}});setMessage(r.ok?'Signed out.':'Local session cleared; server logout failed.');}catch{setMessage('Local session cleared; server logout failed.');}finally{setToken('');setPassword('');setTitle('');setContent('');setBusy(false);}}
 return <section className="author"><h2>{token?'Author workspace':'Author sign in'}</h2><form onSubmit={submit}>{!token?<><label>Username<input autoComplete="username" required value={username} onChange={e=>setUsername(e.target.value)}/></label><label>Password<input type="password" autoComplete="current-password" required value={password} onChange={e=>setPassword(e.target.value)}/></label></>:<><label>Article title<input required maxLength={300} value={title} onChange={e=>setTitle(e.target.value)}/></label><label>Article content<textarea required rows={8} value={content} onChange={e=>setContent(e.target.value)}/></label><label>Visibility<select value={status} onChange={e=>setStatus(e.target.value)}><option value="d">Draft</option><option value="p">Published</option></select></label></>}<button disabled={busy}>{busy?'Working…':token?'Save article':'Sign in'}</button>{token&&<button type="button" disabled={busy} onClick={logout}>Sign out</button>}</form><p role="status">{message}</p></section>
}
