let DATA=[];
const $=s=>document.querySelector(s);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function writeupHref(path){
  if(location.hostname.endsWith('.github.io')){
    const owner=location.hostname.split('.')[0];
    const parts=location.pathname.split('/').filter(Boolean);
    const repo=parts[0]||`${owner}.github.io`;
    return `https://github.com/${owner}/${repo}/blob/main/${path}`;
  }
  return `../${path}`;
}
function render(){
  const q=$('#q').value.trim().toLowerCase(), diff=$('#difficulty').value, type=$('#type').value;
  let rows=DATA.filter(x=>(!diff||x.difficulty===diff)&&(!type||x.type===type));
  if(q) rows=rows.filter(x=>[x.room_code,x.room_title,x.task_title,x.question,x.answer,x.hint].join(' ').toLowerCase().includes(q));
  $('#count').textContent=`${rows.length.toLocaleString()} matching entries`;
  const out=rows.slice(0,200).map(x=>`<article class="result"><div class="top"><span class="room">${esc(x.room_title)}</span><span class="pill">${esc(x.room_code)}</span><span class="pill">${esc(x.difficulty)}</span><span class="pill">${esc(x.type)}</span></div><div class="q"><b>Task ${esc(x.task_no)} · Q${esc(x.question_no)}</b> — ${esc(x.question)}</div><div class="answer">${x.no_answer_needed?'<em>No answer needed</em>':esc(x.answer||'[historical submission unavailable]')}</div>${x.hint?`<div class="hint"><b>Hint:</b> ${esc(x.hint)}</div>`:''}<div class="links"><a href="${esc(writeupHref(x.writeup))}">Open writeup</a><a href="${esc(x.room_url)}" target="_blank" rel="noopener">TryHackMe room</a></div></article>`).join('');
  $('#results').innerHTML=out||'<div class="empty">No matches.</div>';
  $('#limited').textContent=rows.length>200?'Showing first 200 results. Narrow your search for more.':'';
}
Promise.all([fetch('./search-index.json').then(r=>r.json()),fetch('./stats.json').then(r=>r.json())]).then(([data,stats])=>{
 DATA=data;
 $('#rooms').textContent=Number(stats.completed_rooms).toLocaleString();
 $('#answers').textContent=Number(stats.submitted_answers).toLocaleString();
 $('#questions').textContent=Number(stats.questions).toLocaleString();
 $('#coverage').textContent=Number(stats.recovery_rate_of_available_required_questions).toFixed(2)+'%';
 [...new Set(DATA.map(x=>x.type))].sort().forEach(v=>$('#type').insertAdjacentHTML('beforeend',`<option value="${esc(v)}">${esc(v)}</option>`));
 render();
}).catch(e=>{$('#results').innerHTML=`<div class="empty">Could not load archive: ${esc(e.message)}</div>`});
['q','difficulty','type'].forEach(id=>$('#'+id).addEventListener(id==='q'?'input':'change',render));
