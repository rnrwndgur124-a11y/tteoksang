// 떡상 레이더 서비스 워커: 홈 화면 앱(설치형)용. 페이지·아이콘만 저장해 두고, YouTube 데이터(/data/)는 저장하지 않는다.
const C='tt-v4';
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(['/hot/','/','/favicon.svg','/icons/icon-192.png'])).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin||u.pathname.startsWith('/data/'))return;
 e.respondWith(fetch(r).then(res=>{if(res.ok&&(r.mode==='navigate'||/\.(png|svg)$/.test(u.pathname))){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res}).catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match('/hot/'))))});
