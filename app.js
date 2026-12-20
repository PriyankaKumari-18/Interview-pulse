"use strict";
const $ = s => document.querySelector(s);
const icon = name => '<svg aria-hidden="true"><use href="#i-'+name+'"/></svg>';
const esc = s => String(s ?? "").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const types = [{kind:"Technical",icon:"code",color:"blue",desc:"Role-specific concepts and problem-solving"},{kind:"HR",icon:"message",color:"pink",desc:"Communication and behavioral questions"},{kind:"Mixed",icon:"sparkle",color:"purple",desc:"A balanced technical and HR round"}];
let history=[], status={}, chosen="Technical", current=null, feedbackIndex=null, currentView="dashboard", speech=null, busy=false, toastTimer;
const toast = msg => {$("#toast").textContent=msg;$("#toast").classList.add("show");clearTimeout(toastTimer);toastTimer=setTimeout(()=>$("#toast").classList.remove("show"),3800)};
async function api(path,body) {
  const r=await fetch("/api"+path,body===undefined?{}:{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
  let result;try{result=await r.json()}catch{throw new Error("Server is unavailable. Please try again.")}
  if(!r.ok)throw new Error(result.error||"Something went wrong.");return result;
}
function theme(value){if(!["midnight","ocean","light"].includes(value))value="midnight";document.documentElement.dataset.theme=value;localStorage.setItem("pulse-theme",value);$("#theme-toggle").innerHTML=icon(value==="light"?"moon":"sun");renderThemes()}
function renderThemes(){const target=$("#themes");if(!target)return;target.innerHTML=[["midnight","Midnight violet"],["ocean","Ocean teal"],["light","Light mode"]].map(([v,n])=>'<button class="theme-card '+(document.documentElement.dataset.theme===v?'selected':'')+'" data-theme-choice="'+v+'"><span class="theme-preview '+v+'"><i></i><b></b></span>'+n+'</button>').join("");}
function show(view) {
  if(speech){speech.stop();speech=null}
  if(!$("#view-"+view))view="dashboard";
  currentView=view;
  document.querySelectorAll(".view").forEach(el=>el.classList.toggle("active",el.id==="view-"+view));
  document.querySelectorAll(".nav-btn").forEach(el=>el.classList.toggle("active",el.dataset.view===(view==="interview"?"practice":view)));
  $("#breadcrumb").textContent=({dashboard:"Dashboard",practice:"Practice",history:"Interview history",settings:"Settings",interview:"Interview"})[view];
  if(view==="dashboard")renderDashboard();
  if(view==="practice")renderTypes();
  if(view==="history")renderHistory();
  if(view==="settings")renderThemes();
  window.scrollTo({top:0,behavior:"instant"});
}
function chooseType(kind){chosen=kind;renderTypes()}
function renderTypes() {$("#type-options").innerHTML=types.map(t=>'<button type="button" class="type-card '+(chosen===t.kind?'selected':'')+'" aria-pressed="'+(chosen===t.kind)+'" data-type="'+t.kind+'"><span class="practice-icon '+t.color+'">'+icon(t.icon)+'</span><strong>'+t.kind+'</strong><small>'+t.desc+'</small></button>').join("")}
function formatDate(date){return new Date(date).toLocaleDateString(undefined,{month:"short",day:"numeric",year:"numeric"})}
const mean = arr => arr.length?Math.round(arr.reduce((a,b)=>a+b,0)/arr.length):null;
function rows(items){
  if(!items.length)return '<div class="empty"><span class="practice-icon">'+icon("history")+'</span><div><strong>No interviews yet</strong><p>Complete a practice session to see it here.</p></div><button class="text-link" data-view="practice">Start practice '+icon("arrow")+'</button></div>';
  return items.map(i=>{const t=types.find(x=>x.kind===i.kind)||types[0];return '<div class="history-row"><div class="history-title"><span class="practice-icon '+t.color+'">'+icon(t.icon)+'</span><div><strong>'+esc(i.kind)+' interview</strong><small>'+esc(i.role)+' · '+esc(i.difficulty)+'</small></div></div><span class="history-date muted">'+formatDate(i.created_at)+'</span><span class="status '+(i.completed_at?'done':'')+'">'+(i.completed_at?'Completed':i.answered_count+'/'+i.question_count+' answered')+'</span><span class="score">'+(i.completed_at?i.score+'%':'—')+'</span><button class="text-link" data-open="'+esc(i.id)+'">'+(i.completed_at?'Review':'Resume')+icon("chevron")+'</button></div>'}).join("");
}
function renderDashboard(){
  const complete=history.filter(x=>x.completed_at), answers=history.reduce((a,b)=>a+b.answered_count,0), average=mean(complete.map(x=>x.score)), best=complete.length?Math.max(...complete.map(x=>x.score)):null;
  $("#stats").innerHTML=[["Sessions",history.length,"Interviews started","history","purple"],["Average score",average===null?"—":average+"%","Completed sessions","chart","green"],["Best score",best===null?"—":best+"%","Personal best","target","pink"],["Answers submitted",answers,"Including skipped questions","message","blue"]].map(([label,val,sub,i,c])=>'<div class="stat"><div class="stat-top"><span class="stat-icon '+c+'">'+icon(i)+'</span>'+label+'</div><strong>'+val+'</strong><small>'+sub+'</small></div>').join("");
  $("#mini-practice").innerHTML=types.map(t=>'<button class="mini-card" data-practice="'+t.kind+'"><span class="practice-icon '+t.color+'">'+icon(t.icon)+'</span><div><strong>'+t.kind+' interview</strong><small>'+t.desc+'</small></div>'+icon("chevron")+'</button>').join("");
  $("#recent").innerHTML=rows(history.slice(0,3));
  let trend=complete.slice().sort((a,b)=>new Date(b.completed_at)-new Date(a.completed_at)).slice(0,7).reverse();
  $("#trend").innerHTML=trend.length?'<div class="chart-grid">'+[100,75,50,25].map(n=>'<div><span>'+n+'%</span></div>').join("")+'</div><div class="bars">'+trend.map((i,k)=>'<div class="bar-slot"><div class="bar-track"><div class="bar" style="height:'+Math.max(2,i.score)+'%" title="'+i.score+'%"><span>'+i.score+'%</span></div></div><small>'+new Date(i.completed_at).toLocaleDateString(undefined,{month:"short",day:"numeric"})+'</small></div>').join("")+'</div>':'<div class="trend-empty">'+icon("chart")+'<strong>Your progress starts here</strong><span>Finish your first interview to unlock your trend.</span></div>';
}
function renderHistory(){let filter=$("#history-filter").value;let items=history.filter(x=>filter==="all"||((filter==="completed")===Boolean(x.completed_at)));$("#history-count").textContent=items.length+" session"+(items.length===1?"":"s");$("#history-list").innerHTML=rows(items)}
async function refresh(){try{history=(await api("/interviews")).interviews;renderDashboard();renderHistory()}catch(e){toast(e.message)}}
function ring(score){return '<div class="score-ring" style="--score:'+score+'%"><div><strong>'+score+'%</strong><small>Score</small></div></div>'}
function metrics(results){return '<div class="metric-list">'+Object.entries(results).map(([k,v])=>'<div><div class="metric-label"><span>'+esc(k)+'</span><strong>'+v+'%</strong></div><div class="metric-bar"><i style="width:'+v+'%"></i></div></div>').join("")+'</div>'}
function feedbackMarkup(r){return '<div class="feedback-head">'+ring(r.score)+'<div><h3>'+ (r.skipped?'Question skipped':r.score>=75?'Strong practice answer!':r.score>=45?'Good start. Keep improving.':'Let’s strengthen your answer.')+'</h3><p>'+esc(r.mode)+' · '+esc(r.summary)+'</p></div></div>'+metrics(r.metrics)+'<div class="feedback-block"><h3>Your answer</h3><p class="answer-text">'+esc(r.answer||"Skipped")+'</p></div><div class="feedback-block"><h3>What you did well</h3><ul>'+r.strengths.map(s=>'<li>'+esc(s)+'</li>').join("")+'</ul></div><div class="feedback-block"><h3>How to improve</h3><ul>'+r.improvements.map(s=>'<li>'+esc(s)+'</li>').join("")+'</ul></div><div class="feedback-block"><h3>Example answer</h3><p>'+esc(r.example)+'</p></div>'}
function renderInterview(){
  if(!current){show("practice");return}
  const total=current.questions.length, answered=current.results.length;
  const container=$("#interview-content");
  show("interview");
  if(current.completed_at&&feedbackIndex===null){
    const avg={};for(const k of ["relevance","clarity","depth","structure"])avg[k]=mean(current.results.map(r=>r.metrics[k]));
    container.innerHTML='<div class="heading"><div><p class="kicker"><span></span> SESSION COMPLETE</p><h1>You did it<span class="accent">!</span></h1><p>'+esc(current.kind)+' interview · '+esc(current.role)+' · '+total+' questions</p></div><button class="primary" data-view="practice">Practice again '+icon("arrow")+'</button></div><div class="panel"><div class="feedback-head">'+ring(current.score)+'<div><h2>Overall performance</h2><p>Average of your '+total+' question scores. Review your feedback below.</p></div></div>'+metrics(avg)+'<button class="secondary" data-view="history">'+icon("history")+' Back to history</button></div><div class="section-title"><h2>Question-by-question feedback</h2></div><div class="result-details">'+current.results.map((r,i)=>'<details><summary><span>'+ (i+1)+'. '+esc(r.question)+'</span><span class="score">'+r.score+'%</span></summary><div>'+feedbackMarkup(r)+'</div></details>').join("")+'</div>';
    return;
  }
  const progress=answered/total*100;
  const header='<div class="interview-head"><div><p class="kicker"><span></span> '+esc(current.kind.toUpperCase())+' INTERVIEW</p><h2>'+esc(current.role)+'</h2><p class="muted">'+esc(current.difficulty)+' · '+esc(current.source)+'</p></div><button class="secondary" data-view="history">'+icon("close")+' Exit session</button></div><div class="metric-label"><span>'+answered+' of '+total+' answered</span><strong>'+Math.round(progress)+'%</strong></div><div class="progress-line"><i style="width:'+progress+'%"></i></div>';
  const coach='<aside class="panel coach-card"><span class="practice-icon">'+icon("sparkle")+'</span><h3>Interview coach</h3><p>Take your time. Think through the question, then answer in your own words.</p><div class="coach-tip"><strong>Quick tip</strong><p>For technical answers, define the concept, explain why it matters, and give an example. For behavioral answers, try the STAR method.</p></div></aside>';
  if(feedbackIndex!==null){const r=current.results[feedbackIndex];container.innerHTML=header+'<div class="interview-grid"><div class="panel question-card"><span class="question-cat">Question '+(feedbackIndex+1)+' feedback</span><h2>'+esc(r.question)+'</h2>'+feedbackMarkup(r)+'<button class="primary wide" id="next-btn">'+(answered===total?'View final results':'Next question')+icon("arrow")+'</button></div>'+coach+'</div>';return}
  const q=current.questions[answered];
  container.innerHTML=header+'<div class="interview-grid"><div class="panel question-card"><span class="question-cat">'+icon(q.category==="HR"?"message":"code")+' '+esc(q.category)+' · Question '+(answered+1)+'/'+total+'</span><h2>'+esc(q.prompt)+'</h2><div class="answer-label"><label for="answer">Your answer</label><span id="word-count">0 words</span></div><textarea id="answer" maxlength="6000" placeholder="Type a clear, thoughtful answer here…" aria-describedby="word-count"></textarea><div class="answer-actions"><button class="secondary" id="mic-btn">'+icon("mic")+' Voice input</button><div style="display:flex;gap:10px;align-items:center"><button class="text-link" id="skip-btn">Skip</button><button class="primary" id="submit-btn">Submit answer '+icon("arrow")+'</button></div></div><p class="notice" id="answer-status" aria-live="polite"></p></div>'+coach+'</div>';
  const storageKey="pulse-draft-"+current.id+"-"+answered;$("#answer").value=localStorage.getItem(storageKey)||"";
  const countWords=()=>{$("#word-count").textContent=($("#answer").value.trim().match(/\S+/g)||[]).length+" words";localStorage.setItem(storageKey,$("#answer").value)};
  $("#answer").addEventListener("input",countWords);countWords();
}
async function startInterview(){
  if(busy)return;busy=true;const btn=$("#start-btn"), old=btn.innerHTML;btn.disabled=true;btn.innerHTML='<span class="spinner"></span> Preparing questions…';$("#setup-status").textContent="Creating your personalized session…";
  try{current=await api("/interviews",{kind:chosen,role:$("#role").value,difficulty:$("#difficulty").value,count:Number($("#count").value)});feedbackIndex=null;renderInterview();refresh()}
  catch(e){$("#setup-status").textContent=e.message;toast(e.message)}
  finally{busy=false;btn.disabled=false;btn.innerHTML=old;$("#setup-status").textContent=""}
}
async function submit(skip){
  if(busy||!current)return;
  const answer=$("#answer").value.trim();if(!skip&&!answer){toast("Please write an answer first.");$("#answer").focus();return}
  if(speech){speech.stop();speech=null}
  busy=true;const index=current.results.length;const btn=$("#submit-btn");btn.disabled=true;$("#skip-btn").disabled=true;btn.innerHTML='<span class="spinner"></span> Evaluating…';$("#answer-status").textContent="Reviewing your answer…";
  try{current=await api("/interviews/"+current.id+"/answer",{index,answer,skip});localStorage.removeItem("pulse-draft-"+current.id+"-"+index);feedbackIndex=index; if(currentView==="interview")renderInterview();refresh()}
  catch(e){$("#answer-status")&&($("#answer-status").textContent=e.message);toast(e.message);btn.disabled=false;btn.innerHTML="Submit answer "+icon("arrow");if($("#skip-btn"))$("#skip-btn").disabled=false}
  finally{busy=false}
}
async function openInterview(id){if(busy){toast("Please wait for the current request.");return}try{current=await api("/interviews/"+id);feedbackIndex=null;renderInterview()}catch(e){toast(e.message)}}
function voice(){
  const Recognition=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(!Recognition){toast("Voice input is unavailable in this browser. You can type your answer instead.");return}
  if(speech){speech.stop();speech=null;return}
  try{const recognition=new Recognition(),input=$("#answer");speech=recognition;recognition.lang="en-IN";recognition.interimResults=false;recognition.continuous=true;
    recognition.onstart=()=>{if($("#mic-btn")){$("#mic-btn").classList.add("recording");$("#mic-btn").innerHTML=icon("mic")+" Stop recording"}};
    recognition.onresult=e=>{let transcript="";for(let i=e.resultIndex;i<e.results.length;i++)transcript+=e.results[i][0].transcript+" ";input.value=(input.value+" "+transcript).trim().slice(0,6000);input.dispatchEvent(new Event("input"))};
    recognition.onerror=()=>toast("Voice input failed. Check microphone permission or type your answer.");
    recognition.onend=()=>{speech=null;if($("#mic-btn")){$("#mic-btn").classList.remove("recording");$("#mic-btn").innerHTML=icon("mic")+" Voice input"}};
    recognition.start();
  }catch{speech=null;toast("Voice input is unavailable. Please type your answer.")}
}
document.addEventListener("click",e=>{
  const el=e.target.closest("button,a[data-view]");if(!el)return;
  if(el.dataset.view){e.preventDefault();if(busy){toast("Please wait for the current request.");return}show(el.dataset.view);return}
  if(el.dataset.practice){chooseType(el.dataset.practice);show("practice");return}
  if(el.dataset.type){chooseType(el.dataset.type);return}
  if(el.dataset.open){openInterview(el.dataset.open);return}
  if(el.dataset.themeChoice){theme(el.dataset.themeChoice);return}
  if(el.id==="theme-toggle"){theme(document.documentElement.dataset.theme==="light"?"midnight":"light");return}
  if(el.id==="submit-btn"){submit(false);return}if(el.id==="skip-btn"){submit(true);return}
  if(el.id==="next-btn"){feedbackIndex=null;renderInterview();return}if(el.id==="mic-btn"){voice();return}
});
$("#setup-form").addEventListener("submit",e=>{e.preventDefault();startInterview()});$("#history-filter").addEventListener("change",renderHistory);
theme(localStorage.getItem("pulse-theme")||"midnight");
renderDashboard();renderTypes();refresh();
api("/status").then(s=>{status=s;$("#mode-pill").innerHTML="<i></i>"+(s.ai_configured?"AI API configured":"Offline practice");$("#system-info").textContent="Evaluation: "+(s.ai_configured?"AI API configured (offline fallback available)":"Offline NLP heuristic")+" · Database: "+(s.database==="mysql"?"MySQL":"SQLite")}).catch(()=>{$("#mode-pill").textContent="Server unavailable"});
