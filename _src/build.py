# 떡상 레이더 사이트 생성기 (유튜브 스타일): python3 build.py [API키] [도메인]
import sys, os, json
K = sys.argv[1] if len(sys.argv) > 1 else '__YT_API_KEY__'
DOM = sys.argv[2] if len(sys.argv) > 2 else 'tteoksang.com'
PFX = sys.argv[3] if len(sys.argv) > 3 else ''  # 임시 github.io 하위 경로 예: /tteoksang
U = 'https://' + DOM + '/'
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from articles import ARTICLES
OUT = H + '/build'
BASE = r"""
:root{color-scheme:dark;--bg:#0f0f0f;--ink:#f1f1f1;--sub:#aaaaaa;--mut:#717171;--line:#303030;--chip:#272727;--chiph:#3f3f3f;--hov:#1a1a1a;--self:#2a1215;--link:#ff4e45;--red:#ff0033;--pri:#ff0033;--prih:#d9002b}
[hidden]{display:none!important}*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.5 Roboto,"Noto Sans KR",Pretendard,-apple-system,"Malgun Gothic",sans-serif;overflow-x:clip}
a{color:inherit;text-decoration:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
.mh{position:fixed;top:0;left:0;right:0;height:56px;z-index:40;background:var(--bg);display:flex;align-items:center;gap:16px;padding:0 16px}
.hb{width:40px;height:40px;border:0;background:none;border-radius:50%;cursor:pointer;color:var(--ink);display:flex;align-items:center;justify-content:center;flex:none}.hb:hover{background:var(--chip)}.hb svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.8}
.logo{display:flex;align-items:center;gap:6px;font-weight:700;font-size:19px;letter-spacing:-.6px;flex:none}.logo svg{width:30px;height:30px}.logo sup{font-size:10px;color:var(--sub);font-weight:400;margin-left:2px;letter-spacing:0}
.sf{flex:1;display:flex;justify-content:center;max-width:732px;margin:0 auto}.sf form{display:flex;width:100%;height:40px}
.sf input{flex:1;border:1px solid var(--line);border-right:0;border-radius:40px 0 0 40px;padding:0 4px 0 16px;font:inherit;font-size:16px;background:var(--bg);color:var(--ink);outline:0}.sf input:focus{border-color:var(--link);box-shadow:inset 0 1px 2px rgba(0,0,0,.1)}
.sf button{width:64px;border:1px solid var(--line);background:var(--chip);border-radius:0 40px 40px 0;cursor:pointer;color:var(--ink);display:flex;align-items:center;justify-content:center}.sf button:hover{background:var(--chiph)}.sf svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8}
.lgn{flex:none;font:inherit;font-size:13px;font-weight:700;color:#fff;background:var(--pri);border:0;border-radius:18px;padding:7px 14px;cursor:pointer;margin-left:8px}.lgn.in{padding:0;width:34px;height:34px;border-radius:50%;overflow:hidden;background:#333}.lgn.in img{width:100%;height:100%;object-fit:cover;display:block}.lgn:disabled{opacity:.6}
#lgm{position:fixed;top:60px;right:12px;z-index:60;background:#212121;border:1px solid #3a3a3a;border-radius:12px;padding:14px 16px;min-width:220px;box-shadow:0 8px 30px rgba(0,0,0,.5)}#lgm p{margin:0 0 8px}#lgm small{color:#aaa}#lgm .s{font-size:12px;color:#aaa}#lgm button{width:100%;height:34px;border:0;border-radius:8px;background:#3a3a3a;color:#fff;font:inherit;cursor:pointer}
.lgt{position:fixed;left:50%;bottom:80px;transform:translateX(-50%);background:#333;color:#fff;padding:10px 16px;border-radius:10px;z-index:70;font-size:13px;max-width:90vw}
.beta{flex:none;font-size:13px;font-weight:600;color:#fff;background:var(--pri);border:1px solid var(--pri);border-radius:18px;padding:7px 14px}.beta.own{background:#f1f1f1;color:#0f0f0f;cursor:pointer}
.side{position:fixed;top:56px;left:0;bottom:0;width:240px;padding:12px;overflow-y:auto;background:var(--bg);z-index:30}
.side a{display:flex;align-items:center;gap:24px;height:40px;padding:0 12px;border-radius:10px;font-size:14px;color:var(--ink)}.side a:hover{background:var(--chip)}.side a.on{background:var(--chip);font-weight:600}.side a.on svg{color:var(--pri)}
.totop{position:fixed;right:16px;bottom:24px;z-index:44;width:44px;height:44px;border-radius:50%;border:1px solid var(--line);background:#272727;color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 6px 18px rgba(0,0,0,.5)}.totop[hidden]{display:none}.totop svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2.2}@media(max-width:800px){.totop{bottom:calc(80px + env(safe-area-inset-bottom));right:12px}}.btab{display:none}@media(max-width:800px){.btab{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:45;background:rgba(15,15,15,.97);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-top:1px solid var(--line);padding:5px 2px calc(5px + env(safe-area-inset-bottom))}.btab a{flex:1;min-width:0;display:flex;flex-direction:column;align-items:center;gap:3px;padding:4px 0;font-size:11px;color:#aaa;text-decoration:none;-webkit-tap-highlight-color:transparent}.btab a span{white-space:nowrap}.btab svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.8}.btab a.on{color:#fff;font-weight:600}.btab a.on svg{fill:currentColor}.btab svg.bfl{fill:url(#bfg)!important;stroke:none!important;filter:drop-shadow(0 0 4px rgba(255,100,0,.8))}.main{padding-bottom:calc(76px + env(safe-area-inset-bottom))!important}.toast{bottom:calc(78px + env(safe-area-inset-bottom))!important}.instb{bottom:calc(72px + env(safe-area-inset-bottom))!important}}.side svg{width:24px;height:24px;flex:none;fill:none;stroke:currentColor;stroke-width:1.7}.side a.on svg{fill:currentColor}.side svg.nfl{fill:url(#nfg)!important;stroke:none!important;transform-origin:50% 100%;animation:flk .9s ease-in-out infinite;filter:drop-shadow(0 0 4px rgba(255,100,0,.85))}.side a[data-nav=hot]{position:relative}.side a .ld{position:absolute;top:16px;right:14px;width:7px;height:7px;border-radius:50%;background:#ff2a00;box-shadow:0 0 6px #ff2a00;animation:blink 1s infinite}@keyframes flk{0%,100%{transform:scale(1,1) skewX(0)}25%{transform:scale(1.06,.92) skewX(4deg)}50%{transform:scale(.94,1.1) skewX(-4deg)}75%{transform:scale(1.03,.95) skewX(2deg)}}@keyframes blink{50%{opacity:.15}}.side hr{border:0;border-top:1px solid var(--line);margin:12px 0}.side .sh{font-size:16px;font-weight:600;padding:6px 12px}
.side .fine{font-size:12px;color:var(--mut);padding:8px 12px;line-height:1.7}.side .fine a{display:inline;height:auto;padding:0;margin-right:8px;font-size:12px;color:var(--sub)}.side .fine a:hover{background:none;color:var(--ink)}
.main{margin-left:240px;padding:56px 24px 40px}
body.mini .side{width:72px;padding:4px}body.mini .side a{flex-direction:column;gap:6px;height:74px;justify-content:center;padding:0;font-size:10px}body.mini .side hr,body.mini .side .fine,body.mini .side .sh,body.mini .side .x2{display:none}body.mini .main{margin-left:72px}
.doc{max-width:860px;padding:24px 0;font-size:15px;line-height:1.75}.doc h1{font-size:28px;margin:8px 0 10px}.doc h2{font-size:19px;margin:28px 0 8px}
.doc table{width:100%;border-collapse:collapse;margin:8px 0}.doc td,.doc th{border-bottom:1px solid var(--line);padding:9px 8px;text-align:left;vertical-align:top}.doc th{color:var(--sub);font-weight:500}.doc a{color:var(--link)}.doc .mut{color:var(--mut)}
@media(max-width:1312px){body:not(.full) .side{width:72px;padding:4px}body:not(.full) .side a{flex-direction:column;gap:6px;height:74px;justify-content:center;padding:0;font-size:10px}body:not(.full) .side hr,body:not(.full) .side .fine,body:not(.full) .side .sh,body:not(.full) .side .x2{display:none}body:not(.full) .main{margin-left:72px}}
@media(max-width:800px){.side{display:none}body.open .side{display:block;width:240px!important;padding:12px!important;box-shadow:0 0 0 100vmax rgba(0,0,0,.4)}body.open .side a{flex-direction:row!important;height:40px!important;font-size:14px!important;justify-content:flex-start!important;padding:0 12px!important}.main,body .main{margin-left:0!important;padding:56px 12px 40px}.beta,.logo sup{display:none}.mh{gap:8px;padding:0 8px}.logo span{display:none}.sf button{width:48px}}
"""
LOGO = '<svg viewBox="0 0 32 32"><circle cx="16" cy="16" r="14" fill="#ff0033"/><circle cx="16" cy="16" r="9" fill="none" stroke="#fff" stroke-width="1.4" opacity=".35"/><circle cx="16" cy="16" r="4.5" fill="none" stroke="#fff" stroke-width="1.4" opacity=".6"/><path d="M16 16 24.5 8.5" stroke="#fff" stroke-width="2" stroke-linecap="round"/><circle cx="22" cy="11" r="2.4" fill="#ffd400"/></svg>'
NAV = """<a href="/" data-nav="home"><svg viewBox="0 0 24 24"><path d="M3 11.5 12 4l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg><span>오늘의 떡상</span></a><a href="/hot/" data-nav="hot"><svg class="nfl" viewBox="0 0 64 80"><defs><linearGradient id="nfg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff1e00"/><stop offset=".6" stop-color="#ff8a00"/><stop offset="1" stop-color="#ffd84d"/></linearGradient></defs><path d="M32 2C36 18 56 28 56 50a24 24 0 0 1-48 0c0-11 5-18 11-22-1 8 2 13 7 15-2-14 3-27 6-41z"/></svg><span>지금 뜨는 영상</span><i class="ld"></i></a><a href="/search/" data-nav="find"><svg viewBox="0 0 24 24"><path d="M4 4h16v16H4z" fill="none"/><path d="m10 8.5 5.5 3.5-5.5 3.5z"/></svg><span>동영상 찾기</span></a><a href="/channels/" data-nav="channels"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6.5 8-6.5s8 2.5 8 6.5"/></svg><span>채널 찾기</span></a><a href="/channel/" data-nav="channel"><svg viewBox="0 0 24 24"><path d="M4 20V11M10 20V5M16 20v-6M21 20H3"/></svg><span>채널 분석</span></a><a href="/trending/" data-nav="trending"><svg viewBox="0 0 24 24"><path d="M12 3c1 4 5 5.5 5 10a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5 0 2 1 3 2 3 0-3-1-5.5 1-8.5z"/></svg><span>인기 동영상</span></a><a href="/library/" data-nav="library"><svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4-6 4z"/></svg><span>보관함</span></a>"""
BTAB = """<nav class="btab" aria-label="빠른 메뉴"><a href="/" data-nav="home"><svg viewBox="0 0 24 24"><path d="M3 11.5 12 4l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg><span>오늘의 떡상</span></a><a href="/hot/" data-nav="hot"><svg class="bfl" viewBox="0 0 64 80"><defs><linearGradient id="bfg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff1e00"/><stop offset=".6" stop-color="#ff8a00"/><stop offset="1" stop-color="#ffd84d"/></linearGradient></defs><path d="M32 2C36 18 56 28 56 50a24 24 0 0 1-48 0c0-11 5-18 11-22-1 8 2 13 7 15-2-14 3-27 6-41z"/></svg><span>지금 뜨는</span></a><a href="/search/" data-nav="find"><svg viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg><span>찾기</span></a><a href="/channel/" data-nav="channel"><svg viewBox="0 0 24 24"><path d="M4 20V11M10 20V5M16 20v-6M21 20H3"/></svg><span>채널 분석</span></a><a href="/library/" data-nav="library"><svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4-6 4z"/></svg><span>보관함</span></a></nav>"""
NAV2 = """<a href="/guide/" data-nav="guide"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 16.5v-5M12 7.5h.01"/></svg><span>가이드</span></a><a href="/about/" data-nav="about"><svg viewBox="0 0 24 24"><path d="M4 6h16M4 12h16M4 18h10"/></svg><span>서비스 소개</span></a>"""
FONTS = '<link rel="preconnect" href="https://i.ytimg.com"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Roboto:wght@400;500;700&display=swap">'

# ---- 방문자 수 세기 (쿠키 없음, 무작위 방문자 번호만, 운영자 방문은 제외)
AUTH = "<script>" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "auth.js"), encoding="utf-8").read() + "</script>"
CNT = """<script>(()=>{try{const DB='https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/tt/';const L=localStorage;const own=L.getItem('own');if(own&&own.length>12)return;
let u=L.getItem('tt_uid');if(!u){u='u'+Math.random().toString(36).slice(2,12)+Date.now().toString(36);L.setItem('tt_uid',u)}
const put=(k,v)=>fetch(DB+k+'.json',{method:'PUT',body:JSON.stringify(v),keepalive:true}).catch(()=>{});
const day=new Date(Date.now()+9*3600e3).toISOString().slice(0,10);
if(L.getItem('tt_vd')!==day){L.setItem('tt_vd',day);put('v/'+day+'/'+u,true)}
if(!L.getItem('tt_u')){L.setItem('tt_u','1');put('u/'+u,true)}
if(!sessionStorage.getItem('tt_rf')){sessionStorage.setItem('tt_rf','1');let h='';try{h=new URL(document.referrer).hostname}catch(e){}const us=new URLSearchParams(location.search).get('utm_source')||'';
if(h!==location.hostname||us){const sr=/^(youtube|yt)/i.test(us)?'youtube':!h?'direct':/naver\\./.test(h)?'naver':/(^|\\.)google\\./.test(h)?'google':/(daum\\.net|kakao)/.test(h)?'daum':/bing\\.com$/.test(h)?'bing':/(youtube\\.com|youtu\\.be)$/.test(h)?'youtube':/(chatgpt\\.com|openai\\.com|perplexity\\.ai|claude\\.ai|gemini\\.google|copilot\\.microsoft)/.test(h)?'ai':/(facebook|instagram|threads|x\\.com|t\\.co|twitter|dcinside|clien|tistory|blog|cafe)/.test(h)?'social':'other';put('r/'+day+'/'+sr+'/'+u,true)}}
const on=()=>{if(document.visibilityState==='visible')put('o/'+u,{t:{'.sv':'timestamp'}})};on();setInterval(on,30000)}catch(e){}})()</script>"""

def page(path, title, desc, body, extra_head='', view='', css=''):
    canon = U + path
    h = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="떡상 레이더"><meta property="og:image" content="{U}icons/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{U}icons/og.jpg">
<meta name="naver-site-verification" content="434cbbf3b2f42a342dcf0327e07fa67908d1ddbf"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#0f0f0f"><link rel="apple-touch-icon" href="/icons/apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="떡상알림기"><meta name="apple-mobile-web-app-status-bar-style" content="black">{FONTS}
<style>{BASE}{css}</style>{extra_head}</head><body data-view="{view}">
<header class="mh"><button class="hb" id="menu" aria-label="메뉴"><svg viewBox="0 0 24 24"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button><a class="logo" href="/">{LOGO}<span>떡상레이더</span><sup>KR</sup></a>
<div class="sf"><form id="f-q" action="/search/" role="search"><input id="q" name="q" type="search" placeholder="검색" autocomplete="off"><button type="submit" aria-label="검색"><svg viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m20 20-4.8-4.8"/></svg></button></form></div><button class="lgn" id="lgn" type="button">로그인</button></header>
<nav class="side">{NAV}<hr><div class="sh x2">도움말</div>{NAV2}<hr><div class="fine"><a href="/privacy/">개인정보처리방침</a><a href="/terms/">이용약관</a><a href="https://aimanleb.com/" target="_blank" rel="noopener">AI만렙</a><br>YouTube API 서비스를 사용하며 YouTube·Google과 제휴하지 않은 독립 서비스입니다. <a href="https://www.youtube.com/t/terms" target="_blank" rel="noopener">YouTube 약관</a><br>© 2026 떡상 레이더<br>문의 rnrwndgur124@naver.com</div></nav>
<main class="main">{body}</main>{BTAB}<button class="totop" id="totop" aria-label="맨 위로" hidden><svg viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button><script>(()=>{{const t=document.getElementById("totop");let on=false;addEventListener("scroll",()=>{{const s=scrollY>1200;if(s!==on){{on=s;t.hidden=!s}}}},{{passive:true}});t.onclick=()=>scrollTo({{top:0,behavior:"smooth"}})}})()</script>
<script>{{const v=document.body.dataset.view;document.querySelectorAll('[data-nav]').forEach(a=>{{if(a.dataset.nav===v)a.classList.add('on')}});
const f=document.getElementById('f-q');if(!['find','channels','channel'].includes(v))f.onsubmit=e=>{{e.preventDefault();location.href='/search/?q='+encodeURIComponent(document.getElementById('q').value)}};
document.getElementById('menu').onclick=()=>{{const b=document.body;if(innerWidth<=800)b.classList.toggle('open');else if(innerWidth<=1312)b.classList.toggle('full');else b.classList.toggle('mini')}};
document.addEventListener('click',e=>{{if(document.body.classList.contains('open')&&!e.target.closest('.side,#menu'))document.body.classList.remove('open')}})}}</script>{CNT}{AUTH}</body></html>"""
    d = OUT + '/' + path
    os.makedirs(d, exist_ok=True)
    open(d + 'index.html', 'w').write(h)

css = open(H + '/app.css').read()
app = open(H + '/app.html').read().replace('__YT_API_KEY__', K)
T = '떡상 레이더 - 유튜브 동영상 성과 분석·채널 분석 무료 도구'
D = '채널 평균과 구독자 수 대비 성과가 높은 유튜브 동영상을 찾고, 채널의 평소 조회수·업로드 주기·최근 추세를 분석하는 무료 도구. 로그인 없이 사용.'
ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": "떡상 레이더", "url": U, "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "inLanguage": "ko", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"}, "description": D}
page('', T, D, app, '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', 'home', css)
page('search/', '동영상 찾기 | 떡상 레이더', '키워드로 최근 유튜브 동영상을 모아 채널 대비·구독자 대비 성과로 정렬합니다.', app, '', 'find', css)
page('channels/', '채널 찾기 | 떡상 레이더', '키워드로 유튜브 채널을 찾아 구독자, 동영상 수, 동영상당 평균 조회수를 비교합니다.', app, '', 'channels', css)
page('channel/', '채널 분석 | 떡상 레이더', '유튜브 채널의 최근 동영상 200개를 평소 조회수와 비교해 채널 대비 성과, 업로드 주기, 최근 추세를 분석합니다.', app, '', 'channel', css)
page('hot/', '지금 뜨는 영상 - 실시간 유튜브 급상승 | 떡상 레이더', '지난 1시간 동안 조회수가 가장 빨리 오른 한국 유튜브 영상을 매시간 갱신합니다. 분야별·작은 채널·쇼츠로 나눠 볼 수 있습니다.', app, '', 'hot', css)
page('trending/', '인기 동영상 | 떡상 레이더', '한국·미국·일본 유튜브 인기 동영상을 채널 대비·구독자 대비 성과와 함께 봅니다.', app, '', 'trending', css)
page('library/', '보관함 | 떡상 레이더', '떡상 레이더 보관함', app, '<meta name="robots" content="noindex">', 'library', css)

page('guide/', '가이드 - 채널 대비·구독자 대비 계산 기준 | 떡상 레이더', '떡상 레이더의 채널 대비, 구독자 대비, 등급, 일평균, 급상승 표시가 어떻게 계산되는지 설명합니다.', """<div class="doc"><h1>가이드</h1><p>떡상 레이더의 지표가 무엇을 뜻하는지, 어떻게 계산하는지 설명합니다.</p>""" + '<h2>유튜브 노하우</h2><ul class="alist">' + ''.join(f'<li><a href="/guide/{a[0]}/">{a[1]}</a></li>' for a in ARTICLES) + '</ul>' + """
<h2>채널 대비와 구독자 대비</h2><table><tr><th>지표</th><th>계산</th><th>읽는 법</th></tr>
<tr><td>채널 대비</td><td>영상 조회수 ÷ 채널 평균 조회수. 동영상 찾기에서는 채널 전체 조회수 ÷ 영상 수, 채널 분석에서는 최근 영상 조회수의 중앙값(4분 이상·미만 따로)을 평균으로 씁니다.</td><td>그 채널 안에서 이 영상이 얼마나 잘 됐는지</td></tr>
<tr><td>구독자 대비</td><td>영상 조회수 ÷ 구독자 수(100명 미만은 100명)</td><td>채널 규모에 비해 얼마나 멀리 퍼졌는지</td></tr></table>
<h2>배수 표시</h2><table><tr><th>표시</th><th>배수</th></tr><tr><td>빨간색</td><td>5배 이상</td></tr><tr><td>진한 글씨 + 파란 막대</td><td>1.5배 이상</td></tr><tr><td>보통 글씨</td><td>0.5배 이상</td></tr><tr><td>흐린 글씨</td><td>0.5배 미만</td></tr></table><p>배수 아래 막대는 로그 눈금이라 10배와 100배를 한 화면에서 비교할 수 있습니다.</p>
<h2>떡상 지수 (0~100)</h2><p>영상이 <b>지금 크게 터지고 있는지</b>를 한 숫자로 보여 주는 떡상 레이더 자체 점수입니다. 채널 평균 대비 배수(50%), 구독자 대비 배수(30%), 게시 후 지난 날짜(20%)를 합쳐 계산합니다. 배수는 로그 눈금으로 바꿔 쓰고(채널 평균의 20배, 구독자 수의 50배 근처면 만점에 가깝습니다), 게시 3일 이내 100%, 7일 이내 80%, 30일 이내 50%, 90일 이내 25%, 그 뒤 10%를 최근성 점수로 줍니다.</p><table><tr><th>점수</th><th>읽는 법</th></tr><tr><td><b style="color:#ff0033">70 이상</b></td><td>지금 크게 터지는 중일 가능성이 높음</td></tr><tr><td><b style="color:#ffb74d">45~69</b></td><td>평소보다 잘 되는 중</td></tr><tr><td>44 이하</td><td>평소 수준이거나 오래된 영상</td></tr></table>
<h2>동영상 상세 보기</h2><p>목록에서 영상 제목을 누르면 상세 창이 열립니다. 조회수·좋아요·댓글(YouTube 공개 수치)과 떡상 지수, 채널 평균 대비, 구독자 대비, 시간당 조회수, 하루 평균 조회수, 좋아요율, 댓글률(떡상 레이더 계산), 영상 태그를 한 번에 볼 수 있습니다. 태그를 누르면 그 말로 검색합니다.</p>
<h2>추천 키워드</h2><p>검색 결과 영상들의 제목과 태그에서 자주 나온 말을 뽑아, 떡상 지수가 높은 영상에 나온 말일수록 앞에 보여 줍니다. 누르면 「원래 검색어 + 키워드」로 다시 검색해 주제를 넓혀 갈 수 있습니다.</p>
<h2>채널 찾기 · 하루 평균 구독자</h2><p>채널 찾기에서는 구독자 수 ÷ 채널 개설 후 지난 날 수로 <b>하루 평균 구독자</b>를 계산합니다. 같은 구독자 수라도 최근에 만든 채널일수록 값이 커서, 빠르게 크는 채널을 찾을 때 씁니다.</p>
<h2>관심 채널</h2><p>채널 분석이나 채널 찾기에서 [☆ 관심 채널 등록]을 누르면, 채널 분석 첫 화면에 등록한 채널의 최근 영상 5개와 구독자·영상 수 변화가 모입니다. 변화는 이 브라우저에서 처음 본 날(최대 30일 전)과 비교하며, 기록은 30일이 지나면 자동으로 지워집니다. 무료로 3개까지 등록할 수 있습니다.</p>
<h2>조회수 변화 기록</h2><p>보관함에 담은 영상은 보관함을 열 때마다(3시간 간격) 조회수를 이 브라우저에 기록합니다. 영상 상세 창에서 담은 뒤의 실제 조회수 변화 그래프와 시간당 증가량을 볼 수 있습니다. 기록은 30일이 지나면 자동으로 지워집니다.</p>
<h2>이 채널에서 통하는 것</h2><p>채널 분석 화면에서 올린 지 3일이 지난 영상들을 요일·시간대(한국 시간)·영상 길이·제목에 나온 말로 나누고, 각 묶음이 같은 길이 영상의 평소 조회수보다 몇 배 잘 됐는지(중앙값)를 보여 줍니다. 영상이 2개 미만인 묶음은 값을 표시하지 않습니다. 떡상 레이더가 계산한 참고 값이며, 영상 수가 적으면 우연의 영향이 큽니다.</p>
<h2>휴대폰 앱 「떡상 알림기」로 설치하기</h2><p>떡상 레이더는 휴대폰 홈 화면에 앱 「떡상 알림기」로 설치할 수 있습니다. 안드로이드(크롬)는 화면 아래 [설치] 버튼이나 메뉴의 '홈 화면에 추가'를, 아이폰(사파리)은 공유 버튼을 누른 뒤 '홈 화면에 추가'를 고르세요. 설치한 아이콘을 누르면 「지금 뜨는 영상」이 바로 열립니다.</p>
<h2>휴대폰에서 편하게 쓰기</h2><p>휴대폰에서는 화면 아래 메뉴로 오늘의 떡상·지금 뜨는·찾기·채널 분석·보관함을 바로 오갈 수 있습니다. 영상을 누르면 상세 창이 열리고, [제목 복사]로 제목을 복사하거나 [공유]로 카카오톡 등에 바로 보낼 수 있습니다. 상세 창은 휴대폰의 뒤로 가기 버튼으로도 닫힙니다. 고른 분야·롱폼/쇼츠·나라 탭은 다음에 들어와도 그대로 기억하고, 「지금 뜨는 영상」은 화면을 켜 두면 새 순위가 나올 때 알아서 바뀝니다. 관심 채널을 등록하면 첫 화면 위쪽에서 바로 들어갈 수 있습니다.</p>
<h2>지금 뜨는 영상</h2><p>한국·미국·일본 탭으로 나라별로 볼 수 있습니다. 떡상 레이더가 매시간 나라별 유튜브 인기 차트(전체·분야별)와 최근 6시간 안에 올라온 조회수 높은 영상을 모아, 지난번에 받은 조회수와 비교합니다. 늘어난 조회수를 걸린 시간으로 나눈 값(지난 1시간 조회수)이 큰 순서로 줄을 세웁니다. 이번에 처음 잡힌 영상은 게시 후 평균 속도로 표시하고, 순위 옆 ▲▼는 지난번 순위와의 차이, NEW는 새로 들어온 영상입니다. 게시 3일 이내 한국어 영상만, 한 채널당 2개까지 보여 줍니다. 불꽃 3개는 시간당 10만 회 이상, 2개는 1만 회 이상입니다.</p>
<h2>예상 수익</h2><p>YouTube는 채널·영상의 실제 수익을 공개하지 않습니다. 떡상 레이더는 조회수에 한국 평균 1,000회당 수익(RPM)을 곱해 범위로 추정합니다. 롱폼은 1,000회당 약 700~4,000원, 쇼츠(3분 이하)는 약 50~200원을 씁니다. 채널 분석에서는 최근 30일에 올린 영상의 예상 수익, 개설 후 월평균, 전체 조회수 기준 누적 예상 수익을 보여 줍니다. 수익 창출(파트너 프로그램) 여부, 분야, 시청자 나라, 광고가 붙은 비율에 따라 실제 수익은 몇 배씩 다를 수 있으니 참고용으로만 보세요.</p>
<h2>시청자 반응(댓글)</h2><p>영상 상세 창에서 [댓글 반응 보기]를 누르면 관련성 높은 공개 댓글 20개를 YouTube에서 불러와, 댓글에 자주 나온 말·질문 댓글 수·좋아요 많은 댓글 5개를 보여 줍니다. 시청자가 궁금해하는 것을 다음 영상 주제로 삼을 때 참고하세요. 댓글은 저장하지 않습니다.</p>
<h2>채널 비교</h2><p>채널 분석 화면에서 [다른 채널과 비교]를 누르고 비교할 채널의 @핸들이나 주소를 넣으면, 두 채널의 구독자, 하루 평균 구독자, 평소 조회수, 구독자 대비 평소 조회, 업로드 주기, 최근 30일 업로드, 평소의 3배 이상 터진 영상 수, 쇼츠 비율, 떡상 지수 상위 영상을 나란히 보여 줍니다. 더 나은 쪽은 초록색으로 표시합니다. 채널 분석 1회로 셉니다.</p>
<h2>검색 결과 더 보기</h2><p>동영상 찾기는 한 번에 조회수 높은 순으로 50개를 가져옵니다. 목록 맨 아래 [결과 50개 더 불러오기]를 누르면 다음 50개를 이어서 붙입니다(검색 1회 사용).</p>
<h2>기타 지표</h2><table><tr><td>일평균</td><td>조회수 ÷ 게시 후 지난 날 수</td></tr><tr><td>급상승</td><td>게시 7일 이내이면서 일평균 조회수가 채널 평균 조회수의 1/5 이상(최소 1,000회)</td></tr><tr><td>업로드 주기</td><td>최근 영상 30개 사이 간격의 중앙값</td></tr><tr><td>최근 10개 추세</td><td>최근 10개 영상 채널 대비 중앙값 ÷ 그 이전 20개 채널 대비 중앙값 − 1</td></tr><tr><td>인기 동영상</td><td>YouTube가 국가별로 제공하는 인기 동영상 차트 50개</td></tr></table>
<h2>사용법</h2><ol><li>동영상 찾기에서 키워드를 검색하고, 위쪽 칩에서 기간·구독자 규모·길이·지역을 고릅니다.</li><li>열 제목을 눌러 채널 대비나 구독자 대비 순으로 정렬합니다.</li><li>참고할 영상을 선택하고 [보관함에 추가]를 누르면 보관함에 모입니다. 보관함에서는 영상을 선택해 [폴더 지정]으로 주제별 폴더에 나눠 담을 수 있습니다. 관련 없는 영상·채널은 [숨기기]·[채널 숨기기]로 결과에서 뺍니다.</li><li>제목을 눌러 상세 분석을 보고, 추천 키워드를 눌러 비슷한 주제로 넓혀 갑니다.</li></ol>
<h2>데이터와 한계</h2><p>모든 숫자는 YouTube Data API가 공개하는 값입니다. 구독자 수는 YouTube가 반올림해 공개하고, 조회수는 몇 시간 늦게 반영될 수 있습니다. 노출 클릭률·시청 시간처럼 채널 주인만 볼 수 있는 값은 제공하지 않습니다.</p>
<h2>이용 한도</h2><p>YouTube API 사용량 때문에 무료 이용자는 키워드 검색(동영상·채널) 하루 1회, 채널 분석 하루 1회까지 이용할 수 있습니다. 인기 동영상은 한도 없이 볼 수 있습니다.</p></div>""")


# ---- 요금제 (베이직 무료 → 플러스 → 프로)
page('pro/', '요금제 | 떡상 레이더', '떡상 레이더 요금제: 베이직(무료), 플러스 월 9,900원(매시간 지금 뜨는 영상 전체 순위·15개 분야 떡상 영상 전체·작은 채널 필터), 프로 월 19,900원(검색 넉넉·매일 아침 떡상 메일·경쟁 채널 알림).', """<div class="pro">
<div class="phero"><h1>다음 영상 주제,<br><em>감 말고 데이터로</em> 고르세요</h1><p>매일 아침 한국 유튜브에서 구독자보다 훨씬 많이 터진 영상을 분야별로 모아 드립니다.</p></div>
<div class="plans">
<div class="plan"><h2>베이직</h2><div class="price">무료</div><div class="yr">가입 없이 바로</div><ul><li>오늘의 떡상 영상 1개 공개</li><li>지금 뜨는 영상 1위 공개</li><li>키워드 검색 하루 1회</li><li>채널 분석 하루 1회</li><li>인기 동영상 차트</li><li>보관함</li></ul><a class="pbtn" href="/">무료로 쓰기</a></div>
<div class="plan hot"><span class="rec">추천</span><h2>플러스</h2><div class="price">9,900원<small> / 월</small></div><div class="yr">1년 결제 99,000원 (2개월 무료)</div><ul><li><b>🔥 지금 뜨는 영상 전체 순위</b> (한국·미국·일본, 매시간 갱신, 분야별·작은 채널·쇼츠)</li><li><b>15개 분야 떡상 영상 전체</b> (롱폼·쇼츠, 분야당 최대 30개, 매일 갱신)</li><li><b>구독자 1만 이하 작은 채널만</b> 골라 보기</li><li>키워드 검색 하루 10회</li><li>채널 분석 하루 10회</li><li>베이직 기능 전부</li></ul><span class="pbtn dark" aria-disabled="true">출시 준비 중</span></div>
<div class="plan"><h2>프로</h2><div class="price">19,900원<small> / 월</small></div><div class="yr">1년 결제 199,000원 (2개월 무료)</div><ul><li><b>플러스 기능 전부</b></li><li>키워드 검색 하루 30회</li><li>채널 분석 하루 50회</li><li><b>매일 아침 내 분야 떡상 메일</b></li><li><b>경쟁 채널 등록</b> 후 새 떡상 영상 알림</li></ul><span class="pbtn" aria-disabled="true">출시 준비 중</span></div>
</div>
<p class="soon">결제 기능 준비 중입니다. 출시되면 7일 무료 체험으로 시작할 수 있습니다.</p>
<div class="doc"><h2>자주 묻는 질문</h2>
<details><summary>플러스와 프로는 뭐가 다른가요?</summary><p>플러스는 매일 올라오는 15개 분야 떡상 영상을 전부 보고 직접 검색하는 요금제입니다. 프로는 여기에 검색·채널 분석 횟수를 늘리고, 매일 아침 내 분야 떡상 영상을 메일로 받고, 경쟁 채널을 등록해 새로 터진 영상을 알림으로 받는 요금제입니다. 매일 영상을 올리거나 여러 채널을 운영하는 분께 맞습니다.</p></details>
<details><summary>언제든 해지할 수 있나요?</summary><p>네. 결제 기능이 열리면 마이페이지에서 클릭 한 번으로 해지할 수 있고, 남은 기간까지는 계속 이용할 수 있습니다.</p></details>
<details><summary>데이터는 어디서 오나요?</summary><p>YouTube Data API로 공개된 조회수·구독자 수를 매일 새로 불러옵니다. 배수(구독자 대비, 채널 대비)는 떡상 레이더가 계산한 값이며 YouTube가 제공하는 수치가 아닙니다.</p></details>
<details><summary>베이직(무료)으로도 충분하지 않나요?</summary><p>베이직으로도 그날 가장 크게 터진 영상 1개와 하루 1번의 검색·채널 분석을 쓸 수 있습니다. 매일 주제를 찾아야 하는 분, 작은 채널이 터뜨린 주제를 따라가고 싶은 분께 플러스가 맞습니다.</p></details>
</div></div>""", '', 'pro', css)


# ---- 소개
page('about/', '서비스 소개 | 떡상 레이더', '떡상 레이더는 유튜브 크리에이터를 위한 무료 영상 성과 분석 도구입니다.', """<div class="doc"><h1>서비스 소개</h1>
<p>떡상 레이더는 유튜브 크리에이터와 마케터를 위한 영상 성과 분석 도구입니다. 조회수의 절대 크기가 아니라 <b>채널 규모와 평소 실적 대비 얼마나 성과를 냈는지</b>를 기준으로 영상을 찾고 비교합니다.</p>
<h2>주요 기능</h2><table><tr><td>지금 뜨는 영상</td><td>매시간 YouTube 공개 조회수를 받아 지난 1시간 동안 조회수가 가장 빨리 오른 영상을 한국·미국·일본별 순위로 보여 줌(분야별·작은 채널·쇼츠)</td></tr><tr><td>예상 수익</td><td>조회수 × 한국 평균 1,000회당 수익으로 채널·영상의 예상 수익 범위를 추정(YouTube 제공 값 아님)</td></tr><tr><td>동영상 찾기</td><td>키워드·기간·구독자 규모·길이·지역으로 동영상을 모아 채널 대비·구독자 대비 성과로 정렬</td></tr><tr><td>채널 분석</td><td>최근 영상 최대 200개의 평소 조회수, 성과 분포, 업로드 주기, 길이·요일별 성과, 최근 추세</td></tr><tr><td>떡상 지수</td><td>영상이 지금 크게 터지는 중인지 0~100 점수로 표시</td></tr><tr><td>동영상 상세</td><td>좋아요·댓글·시간당 조회수·좋아요율·태그를 한 화면에서</td></tr><tr><td>추천 키워드</td><td>결과 영상의 제목·태그에서 뽑은 확장 키워드로 바로 다시 검색</td></tr><tr><td>채널 찾기</td><td>구독자·평균 조회수·하루 평균 구독자로 빨리 크는 채널 찾기</td></tr><tr><td>관심 채널</td><td>경쟁 채널을 등록해 새 영상과 구독자 변화를 모아 보기</td></tr><tr><td>채널 비교</td><td>두 채널의 평소 조회수·업로드 주기·터진 영상 수를 나란히 비교</td></tr><tr><td>보관함</td><td>참고 영상을 폴더별로 모아 두고, 열 때마다 최신 조회수로 다시 보기</td></tr><tr><td>인기 동영상</td><td>국가별 YouTube 인기 동영상 차트를 성과 지표와 함께 보기</td></tr></table>
<h2>데이터 처리</h2><p>모든 정보는 YouTube Data API로 불러온 공개 데이터이며, 계산은 이용자 브라우저 안에서 이루어집니다. 분석한 채널과 검색어는 서버에 저장하지 않습니다.</p>
<h2>운영</h2><p>한국 AI 도구 디렉토리 <a href="https://aimanleb.com/" target="_blank" rel="noopener">AI만렙</a>이 운영합니다. 문의: rnrwndgur124@naver.com</p></div>""")

# ---- 개인정보처리방침 (YouTube API 정책 필수 항목 포함)
page('privacy/', '개인정보처리방침 | 떡상 레이더', '떡상 레이더 개인정보처리방침', """<div class="doc"><h1>개인정보처리방침</h1><p class="mut">시행일 2026년 12월 8일</p>
<h2>1. 수집하는 개인정보</h2><p>떡상 레이더는 로그인 없이 쓸 수 있습니다. 이용자가 직접 <b>[로그인]</b>을 눌러 구글 계정으로 로그인한 경우에만, 구글이 알려 주는 <b>계정 고유 번호·이름·이메일·프로필 사진 주소</b>를 Google Firebase 인증을 통해 받습니다. 이 정보는 로그인 상태를 유지하고 화면 오른쪽 위에 프로필을 보여 주는 데만 씁니다. 로그인은 보관함·관심 채널을 기기 사이에 옮기기 위한 것이며, 이용자의 YouTube 계정·구독 목록·시청 기록에는 접근하지 않습니다(YouTube 권한을 요청하지 않음). 전화번호 등 그 밖의 개인정보는 수집하지 않습니다.</p>
<h2>2. YouTube API 서비스 이용</h2><p>본 서비스는 <b>YouTube API 서비스</b>를 사용합니다. 서비스를 이용함으로써 이용자는 <a href="https://www.youtube.com/t/terms" target="_blank" rel="noopener">YouTube 서비스 약관</a>에 동의하게 됩니다. YouTube API 서비스를 통한 정보 처리는 <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google 개인정보처리방침</a>을 따릅니다.</p>
<h2>3. YouTube에서 가져오는 정보와 이용 방식</h2><p>이용자가 입력한 검색어와 채널 주소는 공개 동영상·채널 정보(제목, 썸네일, 조회수, 구독자 수 등)와, 이용자가 [댓글 반응 보기]를 누른 경우 해당 영상의 공개 댓글을 조회하기 위해 이용자 브라우저에서 YouTube Data API로 직접 전송됩니다. 조회한 정보는 화면에 보여 주는 데만 쓰며(댓글은 저장하지 않음) 제3자에게 제공하거나 판매하지 않습니다. 「오늘의 떡상」과 「지금 뜨는 영상」 목록을 만들기 위해 떡상 레이더 서버가 공개 동영상의 제목·조회수 등을 하루 1번·매시간 받아 오며, 최신 목록 1개만 두고 매번 덮어씁니다(게시 3일이 지난 영상은 추적에서 제외, 30일 넘게 보관하지 않음).</p>
<h2>4. 정보 보관과 삭제</h2><ul><li><b>오늘의 떡상 목록:</b> 하루 한 번 공개 인기 동영상 정보를 YouTube Data API로 받아 최신 목록 1개만 보관하며, 매일 새 목록으로 교체하고 이전 목록은 삭제합니다. 어떤 정보도 30일을 넘겨 보관하지 않습니다.</li><li><b>이용자 브라우저:</b> 일일 이용 횟수, 숨긴 영상·채널 ID, 보관함에 담은 동영상 ID와 폴더 이름, 관심 채널 ID와 그 채널의 구독자·동영상 수 기록, 보관함 영상의 조회수 기록(변화를 보여 주기 위한 것으로 30일이 지나면 자동 삭제)만 이용자 브라우저의 로컬 저장소에 저장합니다. 보관함을 열 때마다 YouTube에서 최신 정보를 다시 불러오며, 삭제되었거나 비공개로 바뀐 영상은 보관함에서 자동으로 빠집니다. 로그인하지 않으면 이 정보는 서버로 전송되지 않으며 브라우저 설정에서 언제든 지울 수 있습니다.</li><li><b>로그인한 경우:</b> 보관함 동영상 ID·폴더 이름, 관심 채널 ID, 숨긴 영상·채널 ID를 Google Firebase에 이용자 본인만 읽고 쓸 수 있게 저장합니다(다른 기기에서 불러오기 위함). 관심 채널로 등록한 공개 채널 ID는 매일 구독자 수를 기록하기 위해 누가 등록했는지 알 수 없는 형태로 따로 저장합니다. 로그아웃해도 계정 저장 내용은 남아 있으며, 삭제를 원하시면 아래 문의 메일로 요청해 주세요.</li><li><b>채널 구독자 기록:</b> 「구독자 변화」 그래프를 위해 오늘의 떡상·지금 뜨는 영상에 나온 채널과 관심 채널의 공개 구독자 수를 하루 1번 기록하며, 30일이 지난 기록은 매일 지웁니다.</li></ul>
<h2>5. 직접 계산한 지표</h2><p>채널 대비·구독자 대비 배수, 떡상 지수, 하루 평균 구독자, 시간당 조회수, 지난 1시간 조회수(지금 뜨는 영상), 예상 수익, 좋아요율·댓글률, 추천 키워드와 분야 분류는 떡상 레이더가 YouTube 공개 수치로 직접 계산·분류한 값이며 YouTube가 제공하거나 승인한 지표가 아닙니다.</p>
<h2>6. 쿠키·방문 통계·광고</h2><p>쿠키와 광고는 사용하지 않습니다. 방문자 수를 세기 위해 이용자 브라우저의 로컬 저장소에 무작위 방문자 번호를 만들고, 날짜별 방문 여부·마지막 접속 시각·유입 경로 종류(예: 네이버, 구글, 직접 방문)만 Google Firebase에 익명으로 기록합니다. 이름·이메일·IP 주소 등 개인을 알아볼 수 있는 정보는 기록하지 않으며, 이 기록은 방문자 수 합계를 보는 데만 씁니다. 브라우저 저장소를 지우면 번호도 지워집니다.</p>
<h2>7. 문의와 삭제 요청</h2><p>개인정보·데이터 삭제 요청과 문의는 rnrwndgur124@naver.com 으로 보내 주시면 7일 안에 처리합니다.</p><h2 id="en">English summary</h2><p><b>Tteoksang Radar</b> (tteoksang.com) uses <b>YouTube API Services</b>. By using this service you agree to be bound by the <a href="https://www.youtube.com/t/terms" target="_blank" rel="noopener">YouTube Terms of Service</a>. See also the <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google Privacy Policy</a>.</p><ul><li>Sign-in is optional. If a user chooses to sign in with Google (via Firebase Authentication), we receive the account ID, name, email and profile photo URL only to keep the session and show the profile. Signed-in users' saved video IDs, folder names, watched channel IDs and hidden IDs are stored in Firebase, readable only by that user, to sync across devices. We never request YouTube scopes and do not access users' YouTube data. Deletion requests: rnrwndgur124@naver.com.</li><li>Public subscriber counts of channels shown in our lists or watched by users are recorded once a day for trend graphs and deleted after 30 days.</li><li>Search keywords and channel URLs entered by users are sent from the user's browser to the YouTube Data API only to retrieve public video/channel data, which is displayed and never sold or shared with third parties.</li><li>Daily "trending" list: once a day we fetch public video statistics and keep only the latest single list; the previous list is replaced and deleted. No API data is stored longer than 30 days.</li><li>The user's browser (localStorage) stores only daily usage counters, hidden video/channel IDs, saved video IDs with folder names, watched channel IDs with their subscriber/video counts, and view counts of saved videos (kept to show changes and deleted automatically after 30 days). Saved items are re-fetched from the YouTube API each time the library is opened; deleted or private videos are removed automatically. Users can clear this data at any time in their browser settings.</li><li>Ratios (views vs. subscribers, views vs. channel average), the Tteoksang score (0-100), subscribers per day since channel creation, views per hour, like/comment rates, suggested keywords and topic categories are calculated by Tteoksang Radar and are not metrics provided or endorsed by YouTube.</li><li>We use no cookies and no ads. To count visitors, we store a random visitor number in the browser's localStorage and record only anonymous daily visit flags, last-seen time and the type of referrer (e.g. Naver, Google, direct) in Google Firebase. No names, emails or IP addresses are recorded.</li><li>Contact and data deletion requests: rnrwndgur124@naver.com (handled within 7 days).</li></ul></div>""")

# ---- 이용약관
page('terms/', '이용약관 | 떡상 레이더', '떡상 레이더 이용약관', """<div class="doc"><h1>이용약관</h1><p class="mut">시행일 2026년 12월 8일</p>
<ol><li>떡상 레이더는 YouTube API 서비스로 받은 공개 데이터를 바탕으로 한 참고용 분석 정보를 제공합니다. 데이터의 정확성이나 특정 성과를 보장하지 않습니다.</li><li>채널 대비·구독자 대비 배수와 분야 분류는 떡상 레이더가 직접 계산한 값이며 YouTube가 제공하거나 승인한 지표가 아닙니다.</li>
<li>이용자는 <a href="https://www.youtube.com/t/terms" target="_blank" rel="noopener">YouTube 서비스 약관</a>을 준수해야 합니다.</li>
<li>자동화 도구를 이용한 대량 요청 등 서비스 운영을 방해하는 이용은 제한될 수 있습니다.</li>
<li>분석 결과에 나온 타인의 제목·썸네일·영상을 무단으로 복제해 발생하는 문제의 책임은 이용자에게 있습니다.</li>
<li>서비스 내용은 사전 고지 후 변경되거나 중단될 수 있습니다.</li></ol><h2>English summary</h2><ol><li>Tteoksang Radar provides reference analytics based on public data obtained through YouTube API Services, without guaranteeing accuracy or results.</li><li>By using this service, users agree to be bound by the <a href="https://www.youtube.com/t/terms" target="_blank" rel="noopener">YouTube Terms of Service</a>.</li><li>Ratios and topic categories are calculated by Tteoksang Radar and are not provided or endorsed by YouTube.</li><li>Automated bulk requests or use that disrupts the service may be restricted.</li><li>Users are responsible for any unauthorized copying of others' titles, thumbnails or videos.</li></ol></div>""")


# 가이드 글
def _art_list(skip=''):
    return '<ul class="alist">' + ''.join(f'<li><a href="/guide/{a[0]}/">{a[1]}</a></li>' for a in ARTICLES if a[0] != skip) + '</ul>'
for slug, at, ad, ab in ARTICLES:
    ld_a = {"@context": "https://schema.org", "@type": "Article", "headline": at, "description": ad, "inLanguage": "ko", "dateModified": "2026-12-08", "author": {"@type": "Organization", "name": "떡상 레이더"}, "publisher": {"@type": "Organization", "name": "떡상 레이더"}, "mainEntityOfPage": U + 'guide/' + slug + '/'}
    page('guide/' + slug + '/', at + ' | 떡상 레이더', ad,
         '<div class="doc art"><p class="crumb"><a href="/guide/">가이드</a> › 유튜브 노하우</p><h1>' + at + '</h1><p class="mut">떡상 레이더 · 2026년 12월 8일</p>' + ab +
         '<div class="acta"><a class="pill dark" href="/">오늘의 떡상 보기</a><a class="pill" href="/search/">키워드 검색하기</a><a class="pill" href="/channel/">채널 분석하기</a></div>'
         '<h2>다른 글</h2>' + _art_list(slug) + '</div>',
         '<script type="application/ld+json">' + json.dumps(ld_a, ensure_ascii=False) + '</script>', 'guide',
         '.art h2{margin-top:28px}.art ol,.art ul{padding-left:22px}.art li{margin:6px 0}.crumb{font-size:13px;color:var(--sub)}.crumb a{color:var(--sub)}.acta{display:flex;flex-wrap:wrap;gap:8px;margin:26px 0 6px}.alist li{margin:8px 0}')


import shutil
shutil.copytree(H + '/icons', OUT + '/icons', dirs_exist_ok=True)
shutil.copy(H + '/sw.js', OUT + '/sw.js')
json.dump({"name": "떡상 알림기 - 실시간 떡상 영상 알림", "short_name": "떡상알림기", "description": "유튜브 크리에이터를 위한 실시간 떡상 영상 알림. 지금 뜨는 영상과 떡상 영상을 폰에서 바로 확인합니다. (떡상 레이더 제공)", "lang": "ko",
           "start_url": "/hot/?utm_source=pwa", "scope": "/", "display": "standalone", "background_color": "#0f0f0f", "theme_color": "#0f0f0f",
           "icons": [{"src": "/icons/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
           "shortcuts": [{"name": "지금 뜨는 영상", "url": "/hot/?utm_source=pwa"}, {"name": "오늘의 떡상", "url": "/?utm_source=pwa"}, {"name": "채널 분석", "url": "/channel/?utm_source=pwa"}]},
          open(OUT + '/manifest.webmanifest', 'w', encoding='utf-8'), ensure_ascii=False)
open(OUT + '/favicon.svg', 'w').write(LOGO.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" '))
open(OUT + '/robots.txt', 'w').write('User-agent: *\nAllow: /\nSitemap: ' + U + 'sitemap.xml\n')
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{U}{p}</loc><lastmod>2026-12-07</lastmod></url>' for p in ['', 'hot/', 'search/', 'channels/', 'channel/', 'trending/', 'pro/', 'guide/', 'about/', 'privacy/', 'terms/'] + ['guide/' + a[0] + '/' for a in ARTICLES]) + '</urlset>')
if not PFX: open(OUT + '/CNAME', 'w').write(DOM + '\n')
elif os.path.exists(OUT + '/CNAME'): os.remove(OUT + '/CNAME')
if PFX:
    import re as _re
    for d, _, fs in os.walk(OUT):
        for f in fs:
            if not f.endswith('.html'): continue
            p = os.path.join(d, f); t = open(p).read()
            t = _re.sub(r'(href|action|src)="/(?!/)', lambda m: m.group(1) + '="' + PFX + '/', t)
            t = t.replace("'/channel/?ch='", "'" + PFX + "/channel/?ch='").replace("location.href='/?q='", "location.href='" + PFX + "/?q='")
            t = t.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex">', 1)
            open(p, 'w').write(t)
open(OUT + '/404.html', 'w').write('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/"><a href="/">떡상 레이더로</a>')
print('built', DOM, 'key' if not K.startswith('__') else 'nokey')

# ---- 안드로이드 앱(떡상 알림기, 구글 플레이) 연결: 앱 안에서 주소창 없이 열리게 하는 Digital Asset Links
# 업로드 키 지문 + (플레이 콘솔 앱 서명 키 지문은 콘솔에서 확인 후 여기에 추가)
APP_FPS = ["CD:5E:6D:00:2E:EE:35:95:16:9E:C4:4E:D6:25:72:10:2E:8A:8D:75:D0:9F:78:35:03:67:57:AF:74:B0:5A:08"]
os.makedirs(OUT + '/.well-known', exist_ok=True)
open(OUT + '/.well-known/assetlinks.json', 'w').write(json.dumps([{"relation": ["delegate_permission/common.handle_all_urls"], "target": {"namespace": "android_app", "package_name": "kr.tteoksang.alarm", "sha256_cert_fingerprints": APP_FPS}}], indent=2))
