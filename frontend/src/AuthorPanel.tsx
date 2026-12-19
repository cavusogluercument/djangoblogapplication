import {useState,useEffect} from 'react';
import type {FormEvent} from 'react';

type Article={id:number;title:string;content:string|null;status:string};
export default function AuthorPanel({onPublished,token,setToken}:{onPublished:()=>void;token:string;setToken:(value:string)=>void}){
 const [register,setRegister]=useState(false),[email,setEmail]=useState(''),[confirmation,setConfirmation]=useState('');
 const [username,setUsername]=useState(''),[password,setPassword]=useState(''),[title,setTitle]=useState(''),[content,setContent]=useState(''),[status,setStatus]=useState('d'),[message,setMessage]=useState(''),[busy,setBusy]=useState(false);
 const [articles,setArticles]=useState<Article[]>([]),[editing,setEditing]=useState<number|null>(null),[revision,setRevision]=useState(0);
 useEffect(()=>{if(!token){setArticles([]);return;}const c=new AbortController();fetch('/blog/blogListCV/?mine=1',{headers:{Authorization:'Token '+token},signal:c.signal}).then(r=>{if(!r.ok)throw Error('Could not load your articles');return r.json()}).then(d=>setArticles(Array.isArray(d)?d:d.results??[])).catch(e=>{if(!c.signal.aborted)setMessage(e.message)});return()=>c.abort();},[token,revision]);
 function resetEditor(){setEditing(null);setTitle('');setContent('');setStatus('d');}
 async function remove(id:number){if(!window.confirm('Delete this article permanently?'))return;setBusy(true);try{const r=await fetch('/blog/blogDeleteCV/'+id+'/',{method:'DELETE',headers:{Authorization:'Token '+token}});if(!r.ok)throw Error('Delete failed');if(editing===id)resetEditor();setRevision(v=>v+1);onPublished();setMessage('Article deleted.');}catch(e){setMessage(e instanceof Error?e.message:'Delete failed');}finally{setBusy(false);}}
 async function submit(e:FormEvent){e.preventDefault();setBusy(true);setMessage('');
 try{
 if(!token){
 if(register){const response=await fetch('/user/register/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({username,email,password,password2:confirmation})});if(!response.ok)throw Error('Registration failed. Check username, email and password requirements.');setRegister(false);setPassword('');setConfirmation('');setMessage('Account created. Please sign in.');return;}
 const r=await fetch('/user/auth/login/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({username,password})});
 if(!r.ok)throw Error('Sign-in failed. Check your credentials.');
 const data=await r.json();if(!data.key)throw Error('No authentication token received.');
 setToken(data.key);setPassword('');setMessage('Signed in.');
 }else{
 const r=await fetch(editing===null?'/blog/blogCreateCV/':'/blog/blogUpdateCV/'+editing+'/',{method:editing===null?'POST':'PATCH',headers:{'Content-Type':'application/json',Authorization:'Token '+token},body:JSON.stringify({title,content,status})});
 if(!r.ok)throw Error('Could not save article. Check the title and permissions.');
 resetEditor();setRevision(v=>v+1);setMessage(status==='p'?'Article published.':'Draft saved.');onPublished();
 }
 }catch(e){setMessage(e instanceof Error?e.message:'Request failed.');}finally{setBusy(false);}
 }
 async function logout(){setBusy(true);try{const r=await fetch('/user/auth/logout/',{method:'POST',headers:{Authorization:'Token '+token}});setMessage(r.ok?'Signed out.':'Local session cleared; server logout failed.');}catch{setMessage('Local session cleared; server logout failed.');}finally{setToken('');setPassword('');resetEditor();setBusy(false);}}
 return <section className="author"><h2>{token?'Author workspace':register?'Create account':'Author sign in'}</h2><form onSubmit={submit}>{!token?<><label>Username<input autoComplete="username" required value={username} onChange={e=>setUsername(e.target.value)}/></label><label>Password<input type="password" autoComplete="current-password" required value={password} onChange={e=>setPassword(e.target.value)}/></label>{register&&<><label>Email<input type="email" required value={email} onChange={e=>setEmail(e.target.value)}/></label><label>Confirm password<input type="password" required value={confirmation} onChange={e=>setConfirmation(e.target.value)}/></label></>}</>:<><label>Article title<input required maxLength={300} value={title} onChange={e=>setTitle(e.target.value)}/></label><label>Article content<textarea required rows={8} value={content} onChange={e=>setContent(e.target.value)}/></label><label>Visibility<select value={status} onChange={e=>setStatus(e.target.value)}><option value="d">Draft</option><option value="p">Published</option></select></label></>}<button disabled={busy}>{busy?'Working…':token?(editing===null?'Save article':'Update article'):register?'Create account':'Sign in'}</button>{!token&&<button type="button" onClick={()=>{setRegister(!register);setMessage('');setPassword('');setConfirmation('');}}>{register?'Back to sign in':'Create an account'}</button>}{token&&<button type="button" disabled={busy} onClick={logout}>Sign out</button>}</form>{token&&<div className="my-articles"><h3>My articles ({articles.length})</h3><p>Published: {articles.filter(a=>a.status==='p').length} · Drafts: {articles.filter(a=>a.status==='d').length}</p><button onClick={resetEditor}>New article</button>{articles.map(a=><div className="article-row" key={a.id}><span>{a.title} · {a.status==='p'?'Published':'Draft'}</span><button disabled={busy} onClick={()=>{setEditing(a.id);setTitle(a.title);setContent(a.content??'');setStatus(a.status);}}>Edit</button><button disabled={busy} onClick={()=>remove(a.id)}>Delete</button></div>)}</div>}<p role="status">{message}</p></section>
}
