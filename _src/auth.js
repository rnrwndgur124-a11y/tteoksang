/* 떡상 레이더 로그인(구글) + 보관함·관심 채널 동기화
   - 로그인하면 이 브라우저의 보관함·관심 채널·폴더를 계정(Firebase)에 저장하고, 다른 기기에서 합쳐서 불러온다.
   - 저장 위치: tt/acc/<uid> (본인만 읽기·쓰기), 관심 채널 id는 tt/wc (매일 구독자 기록용, 공개 채널 id만) */
(()=>{
const CFG={apiKey:"AIzaSyCMKWVGmU4JDZ55aJ0ZAQmSihq6ZtZG9Gw",authDomain:"tuzaworld-f5ebf.firebaseapp.com",databaseURL:"https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app",projectId:"tuzaworld-f5ebf",appId:"1:813245243832:web:2a6054b1af922d847e6f4d"};
const V='10.14.1',G='https://www.gstatic.com/firebasejs/'+V+'/firebase-';
const KEYS=['tr_saved','tr_watch','tr_fold','tr_hidev','tr_hidec'];
const L=localStorage,btn=document.getElementById('lgn');if(!btn)return;
const rd=k=>{try{return JSON.parse(L.getItem(k)||'null')}catch(e){return null}};
const ld=src=>new Promise((ok,no)=>{const s=document.createElement('script');s.src=src;s.onload=ok;s.onerror=no;document.head.appendChild(s)});
let fb=null,user=null,pushT=0,muted=false;
async function boot(){if(fb)return fb;await ld(G+'app-compat.js');await Promise.all([ld(G+'auth-compat.js'),ld(G+'database-compat.js')]);firebase.initializeApp(CFG);fb=firebase;
 fb.auth().onAuthStateChanged(u=>{user=u;paint();if(u){L.setItem('tr_login','1');pull()}else L.removeItem('tr_login')});return fb}
function paint(){if(user){const p=user.photoURL;btn.innerHTML=(p?'<img src="'+p+'" alt="" referrerpolicy="no-referrer">':'<b>'+((user.displayName||'나')[0])+'</b>');btn.title=(user.displayName||'')+' · 눌러서 로그아웃';btn.classList.add('in')}else{btn.textContent='로그인';btn.title='구글로 로그인하면 보관함·관심 채널이 계정에 저장됩니다';btn.classList.remove('in')}}
const byId=a=>{const m=new Map();(a||[]).forEach(x=>{const id=typeof x==='string'?x:x&&x.id;if(id&&!m.has(id))m.set(id,x)});return [...m.values()]};
function merge(k,a,b){if(k==='tr_fold')return Object.assign({},b||{},a||{});if(k==='tr_saved'||k==='tr_watch')return byId([...(a||[]),...(b||[])]);return [...new Set([...(a||[]),...(b||[])])]}
async function pull(){try{const s=await fb.database().ref('tt/acc/'+user.uid).get();let cloud={};if(s.exists()){try{cloud=JSON.parse(s.val().d||'{}')}catch(e){}}
 let changed=false;muted=true;KEYS.forEach(k=>{const loc=rd(k),m=merge(k,loc,cloud[k]);if(JSON.stringify(m)!==JSON.stringify(loc||(k==='tr_fold'?{}:[]))&&(cloud[k]!=null)){L.setItem(k,JSON.stringify(m));changed=true}});muted=false;
 await push();if(changed&&!sessionStorage.getItem('tr_synced')){sessionStorage.setItem('tr_synced','1');location.reload()}}catch(e){console.warn('sync',e)}}
async function push(){if(!user)return;const d={};KEYS.forEach(k=>{const v=rd(k);if(v!=null)d[k]=v});const j=JSON.stringify(d);if(j.length>190000)return;
 await fb.database().ref('tt/acc/'+user.uid).set({d:j,t:Date.now()});
 (d.tr_watch||[]).forEach(w=>{const id=typeof w==='string'?w:w&&w.id;if(/^UC[\w-]{22}$/.test(id||''))fb.database().ref('tt/wc/'+id).set(true).catch(()=>{})})}
const _set=L.setItem.bind(L);Storage.prototype.setItem=function(k,v){_set.call(this,k,v);if(this===L&&!muted&&user&&KEYS.includes(k)){clearTimeout(pushT);pushT=setTimeout(()=>push().catch(()=>{}),1500)}};
btn.addEventListener('click',async()=>{btn.disabled=true;try{await boot();
 if(user){if(confirmOut())await fb.auth().signOut()}else{const pv=new fb.auth.GoogleAuthProvider();try{await fb.auth().signInWithPopup(pv)}catch(e){if(/popup-blocked|operation-not-supported/.test(e.code||'')){L.setItem('tr_login','1');await fb.auth().signInWithRedirect(pv)}else if(!/popup-closed|cancelled-popup/.test(e.code||''))tip('로그인하지 못했습니다: '+(e.code||e.message))}}}catch(e){tip('로그인 기능을 불러오지 못했습니다. 잠시 뒤 다시 시도해 주세요.')}btn.disabled=false});
function confirmOut(){const m=document.getElementById('lgm');if(m){m.remove();return false}const d=document.createElement('div');d.id='lgm';d.innerHTML='<p><b>'+(user.displayName||'')+'</b><br><small>'+(user.email||'')+'</small></p><p class="s">보관함·관심 채널이 이 계정에 저장되고 있습니다.</p><button id="lgo">로그아웃</button>';document.body.appendChild(d);
 d.querySelector('#lgo').onclick=async()=>{d.remove();await fb.auth().signOut();tip('로그아웃했습니다. 이 브라우저의 보관함은 그대로 남아 있습니다.')};setTimeout(()=>document.addEventListener('click',function c(e){if(!d.contains(e.target)&&e.target!==btn){d.remove();document.removeEventListener('click',c)}}),0);return false}
function tip(t){const d=document.createElement('div');d.className='lgt';d.textContent=t;document.body.appendChild(d);setTimeout(()=>d.remove(),3500)}
paint();if(L.getItem('tr_login'))boot().catch(()=>{});
})();
