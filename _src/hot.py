# 매시간 "지금 뜨는 영상"을 한국·미국·일본별로 모아 data/hot.json 으로 저장 (GitHub Actions에서 실행)
# - 유튜브 인기 차트(전체·분야별, 1회 1단위)와 최근 6시간 업로드 검색(100단위, 한국 3시간·미국/일본 6시간마다)으로 후보를 모은다.
# - 지난 실행의 조회수와 비교해 '지난 1시간 동안 늘어난 조회수'로 순위를 매긴다.
# YouTube API 정책: 파일은 매시간 덮어쓰고, 게시 3일 넘은 영상은 추적에서 뺀다(30일 넘게 보관하지 않음).
import json, os, sys, datetime, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collect import get, dur, HANGUL, KEY

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
OUT, PREV = os.path.join(D, 'hot.json'), os.path.join(D, 'hot.prev.json')
CATS = {'1': '영화·애니', '2': '자동차', '10': '음악', '15': '동물', '17': '스포츠', '19': '여행', '20': '게임',
        '22': '인물·블로그', '23': '코미디', '24': '엔터테인먼트', '25': '뉴스·정치', '26': '노하우·스타일',
        '27': '교육', '28': '과학기술'}
JA = re.compile('[぀-ヿ一-鿿]')
# 지역, 검색 언어, 제목 글자 조건, 검색 주기(시간), 분야별 차트도 볼지 (하루 한도 1만 단위 안에서 아껴 쓰기)
REGIONS = [('KR', 'ko', HANGUL, 3, True), ('US', 'en', None, 12, False), ('JP', 'ja', JA, 12, False)]
NO_CHART = {'19', '27'}  # 한국에서 분야별 차트가 없는 분야
MAX_TRACK, MAX_AGE_H, MAX_OUT = 400, 72, 120


def iso(t): return t.strftime('%Y-%m-%dT%H:%M:%SZ')


def chart(rc, cat=None):
    ids, tok = [], ''
    for _ in range(4):
        p = dict(part='id', chart='mostPopular', regionCode=rc, maxResults=50)
        if cat: p['videoCategoryId'] = cat
        if tok: p['pageToken'] = tok
        r = get('videos', **p)
        ids += [x['id'] for x in r.get('items', [])]
        tok = r.get('nextPageToken')
        if not tok or cat: break
    return ids


def region(rc, lang, rx, every, bycat, now, prev_r, snap):
    ts = now.timestamp()
    prank = {x['id']: i + 1 for i, x in enumerate(prev_r.get('items', []))}
    pool, src = [], {}

    def add(ids, s):
        for i in ids:
            if i not in src: pool.append(i); src[i] = s
    try: add(chart(rc), 'chart')
    except Exception as e: print('ERR chart', rc, e)
    for c in (CATS if bycat else []):
        if c in NO_CHART: continue
        try: add(chart(rc, c), 'chart')
        except Exception as e: print('skip cat', rc, c, str(e)[:40])
    if now.hour % every == 0 or not snap:
        try:
            s = get('search', part='id', type='video', order='viewCount', maxResults=50, regionCode=rc,
                    relevanceLanguage=lang, safeSearch='moderate', publishedAfter=iso(now - datetime.timedelta(hours=6)))
            add([x['id']['videoId'] for x in s.get('items', []) if x.get('id', {}).get('videoId')], 'new')
        except Exception as e: print('ERR search', rc, e)
    add(list(snap.keys()), 'track')
    pool = pool[:MAX_TRACK + 250]

    vids = []
    for i in range(0, len(pool), 50):
        r = get('videos', part='snippet,statistics,contentDetails', id=','.join(pool[i:i + 50]), maxResults=50)
        vids += [x for x in r.get('items', []) if x['snippet'].get('liveBroadcastContent') == 'none']
    fresh = []
    for x in vids:
        at = datetime.datetime.fromisoformat(x['snippet']['publishedAt'].replace('Z', '+00:00')).timestamp()
        if (ts - at) / 3600 <= MAX_AGE_H and (rx is None or rx.search(x['snippet']['title'])): fresh.append((x, at))
    chs = list({x['snippet']['channelId'] for x, _ in fresh})
    cm = {}
    for i in range(0, len(chs), 50):
        c = get('channels', part='snippet,statistics', id=','.join(chs[i:i + 50]))
        for it in c.get('items', []):
            st = it['statistics']; vc = max(int(st.get('videoCount', 0) or 0), 1)
            cm[it['id']] = {'subs': 0 if st.get('hiddenSubscriberCount') else int(st.get('subscriberCount', 0) or 0),
                            'avg': int(st.get('viewCount', 0) or 0) / vc,
                            'av': (it['snippet'].get('thumbnails', {}).get('default') or {}).get('url', '')}
    rows, nsnap = [], {}
    for x, at in fresh:
        sn, st = x['snippet'], x['statistics']
        age_h = max((ts - at) / 3600, 0.5)
        views = int(st.get('viewCount', 0) or 0)
        nsnap[x['id']] = [round(ts), views]
        p = snap.get(x['id'])
        if p and ts - p[0] >= 20 * 60 and views >= p[1]:
            hrs = (ts - p[0]) / 3600; gain = views - p[1]; vph = gain / hrs; est = False
        else:
            hrs = 0; gain = 0; vph = views / age_h; est = True
        if views < 1000: continue
        c = cm.get(sn['channelId'], {})
        rows.append({'id': x['id'], 'title': sn['title'], 'ch': sn['channelTitle'], 'chId': sn['channelId'], 'at': sn['publishedAt'],
                     'thumb': (sn['thumbnails'].get('medium') or sn['thumbnails'].get('default') or {}).get('url', ''),
                     'views': views, 'likes': int(st.get('likeCount', 0) or 0), 'cm': int(st.get('commentCount', 0) or 0),
                     'sec': dur(x['contentDetails'].get('duration')), 'subs': c.get('subs', 0), 'chAvg': round(c.get('avg', 0)),
                     'av': c.get('av', ''), 'cat': CATS.get(sn.get('categoryId', ''), '기타'),
                     'vph': round(vph), 'gain': gain, 'hrs': round(hrs, 2), 'est': est,
                     'src': src.get(x['id'], 'track'), 'prk': prank.get(x['id'], 0)})
    # 측정값이 있는 영상을 먼저, 그다음 이번에 처음 잡힌 영상(게시 후 평균 속도)
    meas = sorted([r for r in rows if not r['est']], key=lambda r: r['vph'], reverse=True)
    ests = sorted([r for r in rows if r['est']], key=lambda r: r['vph'], reverse=True)
    rows = meas + ests
    out, per = [], {}
    for r in rows:  # 한 채널이 독차지하지 않게 채널당 2개
        if per.get(r['chId'], 0) >= 2: continue
        per[r['chId']] = per.get(r['chId'], 0) + 1
        out.append(r)
        if len(out) >= MAX_OUT: break
    keep = {r['id'] for r in rows[:MAX_TRACK]}
    print(rc, 'items', len(out), 'measured', len(meas), 'tracked', len(keep))
    return {'items': out}, {k: v for k, v in nsnap.items() if k in keep}


def main():
    if not KEY:
        print('YT_KEY 없음'); sys.exit(1)
    now = datetime.datetime.now(datetime.timezone.utc)
    prev = {}
    if os.path.exists(PREV):
        try: prev = json.load(open(PREV, encoding='utf-8'))
        except Exception: prev = {}
    if prev.get('updated') and prev.get('regions'):
        pt = datetime.datetime.fromisoformat(prev['updated'].replace('Z', '+00:00')).timestamp()
        if now.timestamp() - pt < 50 * 60:  # 50분 안에 받았으면 그대로 쓴다(17분·47분 두 번 실행 중 한 번만 수집, 한도 절약)
            json.dump(prev, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
            print('최근 목록 재사용'); return
    psnap = prev.get('snap', {})
    if psnap and not isinstance(next(iter(psnap.values())), dict):  # 예전 형식(한국만)
        psnap = {'KR': psnap}
    pregs = prev.get('regions') or ({'KR': {'items': prev.get('items', [])}} if prev.get('items') else {})
    regs, snaps = {}, {}
    for rc, lang, rx, every, bycat in REGIONS:
        try:
            regs[rc], snaps[rc] = region(rc, lang, rx, every, bycat, now, pregs.get(rc, {}), psnap.get(rc, {}))
        except Exception as e:
            print('ERR region', rc, e)
            if rc in pregs: regs[rc], snaps[rc] = pregs[rc], psnap.get(rc, {})
    if not any(r.get('items') for r in regs.values()):
        print('수집 실패: 0개'); sys.exit(1)
    hot = {'updated': iso(now), 'prev': prev.get('updated', ''), 'regions': regs, 'snap': snaps}
    os.makedirs(D, exist_ok=True)
    json.dump(hot, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('saved', {k: len(v.get('items', [])) for k, v in regs.items()})


if __name__ == '__main__':
    main()
