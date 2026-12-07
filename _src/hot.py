# 매시간 "지금 뜨는 영상"을 모아 data/hot.json 으로 저장 (GitHub Actions에서 실행)
# - 유튜브 인기 차트(전체·분야별, 1회 1단위)와 3시간마다 최근 6시간 업로드 검색(100단위)으로 후보를 모은다.
# - 지난 실행의 조회수와 비교해 '지난 1시간 동안 늘어난 조회수'로 순위를 매긴다.
# YouTube API 정책: 파일은 매시간 덮어쓰고, 3일 넘은 영상은 추적에서 뺀다(30일 넘게 보관하지 않음).
import json, os, sys, time, datetime, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collect import get, dur, HANGUL, KEY

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
OUT, PREV = os.path.join(D, 'hot.json'), os.path.join(D, 'hot.prev.json')
CATS = {'1': '영화·애니', '2': '자동차', '10': '음악', '15': '동물', '17': '스포츠', '19': '여행', '20': '게임',
        '22': '인물·블로그', '23': '코미디', '24': '엔터테인먼트', '25': '뉴스·정치', '26': '노하우·스타일',
        '27': '교육', '28': '과학기술'}
MAX_TRACK, MAX_AGE_H = 400, 72


def iso(t): return t.strftime('%Y-%m-%dT%H:%M:%SZ')


def chart(cat=None):
    ids, tok = [], ''
    for _ in range(4):
        p = dict(part='id', chart='mostPopular', regionCode='KR', maxResults=50)
        if cat: p['videoCategoryId'] = cat
        if tok: p['pageToken'] = tok
        r = get('videos', **p)
        ids += [x['id'] for x in r.get('items', [])]
        tok = r.get('nextPageToken')
        if not tok or cat: break
    return ids


def main():
    if not KEY:
        print('YT_KEY 없음'); sys.exit(1)
    now = datetime.datetime.now(datetime.timezone.utc)
    ts = now.timestamp()
    prev = {}
    if os.path.exists(PREV):
        try: prev = json.load(open(PREV, encoding='utf-8'))
        except Exception: prev = {}
    if prev.get('updated'):
        pt = datetime.datetime.fromisoformat(prev['updated'].replace('Z', '+00:00')).timestamp()
        if ts - pt < 25 * 60:  # 바로 전에 받았으면 그대로 쓴다(한도 절약, 너무 짧은 간격은 속도가 부정확)
            json.dump(prev, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
            print('최근 목록 재사용'); return
    snap = prev.get('snap', {})
    prank = {x['id']: i + 1 for i, x in enumerate(prev.get('items', []))}

    pool, src = [], {}
    def add(ids, s):
        for i in ids:
            if i not in src: pool.append(i); src[i] = s
    try: add(chart(), 'chart')
    except Exception as e: print('ERR chart', e)
    for c in CATS:
        try: add(chart(c), 'chart')
        except Exception as e: print('skip cat', c, str(e)[:80])
    # 3시간마다: 최근 6시간 안에 올라온 영상 중 조회수 높은 것(차트에 오르기 전 후보)
    if now.hour % 3 == 0 or not prev:
        for vd in ('any', 'short'):
            try:
                s = get('search', part='id', type='video', order='viewCount', maxResults=50, regionCode='KR',
                        relevanceLanguage='ko', safeSearch='moderate', videoDuration=vd,
                        publishedAfter=iso(now - datetime.timedelta(hours=6)))
                add([x['id']['videoId'] for x in s.get('items', []) if x.get('id', {}).get('videoId')], 'new')
            except Exception as e: print('ERR search', e)
    add(list(snap.keys()), 'track')
    pool = pool[:MAX_TRACK + 200]

    vids = []
    for i in range(0, len(pool), 50):
        r = get('videos', part='snippet,statistics,contentDetails', id=','.join(pool[i:i + 50]), maxResults=50)
        vids += [x for x in r.get('items', []) if x['snippet'].get('liveBroadcastContent') == 'none']
    chs = list({x['snippet']['channelId'] for x in vids})
    cm = {}
    for i in range(0, len(chs), 50):
        c = get('channels', part='snippet,statistics', id=','.join(chs[i:i + 50]))
        for it in c.get('items', []):
            st = it['statistics']; vc = max(int(st.get('videoCount', 0) or 0), 1)
            cm[it['id']] = {'subs': 0 if st.get('hiddenSubscriberCount') else int(st.get('subscriberCount', 0) or 0),
                            'avg': int(st.get('viewCount', 0) or 0) / vc,
                            'av': (it['snippet'].get('thumbnails', {}).get('default') or {}).get('url', '')}

    rows, nsnap = [], {}
    for x in vids:
        sn, st = x['snippet'], x['statistics']
        at = datetime.datetime.fromisoformat(sn['publishedAt'].replace('Z', '+00:00')).timestamp()
        age_h = max((ts - at) / 3600, 0.5)
        views = int(st.get('viewCount', 0) or 0)
        if age_h > MAX_AGE_H or not HANGUL.search(sn['title']): continue
        nsnap[x['id']] = [round(ts), views]
        p = snap.get(x['id'])
        if p and ts - p[0] >= 20 * 60 and views >= p[1]:
            hrs = (ts - p[0]) / 3600; gain = views - p[1]; vph = gain / hrs; est = False
        else:
            hrs = 0; gain = 0; vph = views / age_h; est = True
        c = cm.get(sn['channelId'], {})
        r = {'id': x['id'], 'title': sn['title'], 'ch': sn['channelTitle'], 'chId': sn['channelId'], 'at': sn['publishedAt'],
             'thumb': (sn['thumbnails'].get('medium') or sn['thumbnails'].get('default') or {}).get('url', ''),
             'views': views, 'likes': int(st.get('likeCount', 0) or 0), 'cm': int(st.get('commentCount', 0) or 0),
             'sec': dur(x['contentDetails'].get('duration')), 'subs': c.get('subs', 0), 'chAvg': round(c.get('avg', 0)),
             'av': c.get('av', ''), 'cat': CATS.get(sn.get('categoryId', ''), '기타'),
             'vph': round(vph), 'gain': gain, 'hrs': round(hrs, 2), 'est': est,
             'avg_vph': round(views / age_h), 'src': src.get(x['id'], 'track'), 'prk': prank.get(x['id'], 0)}
        if r['views'] < 1000: continue
        rows.append(r)
    # 측정값이 있는 영상을 먼저, 그다음 추정값(새로 들어온 영상) 순
    meas = [r for r in rows if not r['est']]; ests = [r for r in rows if r['est']]
    meas.sort(key=lambda r: r['vph'], reverse=True); ests.sort(key=lambda r: r['vph'], reverse=True)
    rows = (meas + ests)
    out, per = [], {}
    for r in rows:  # 한 채널이 독차지하지 않게 채널당 2개
        if per.get(r['chId'], 0) >= 2: continue
        per[r['chId']] = per.get(r['chId'], 0) + 1
        out.append(r)
        if len(out) >= 150: break
    keep = {r['id'] for r in rows[:MAX_TRACK]}
    nsnap = {k: v for k, v in nsnap.items() if k in keep}
    if not out:
        print('수집 실패: 0개'); sys.exit(1)
    hot = {'updated': iso(now), 'prev': prev.get('updated', ''), 'items': out, 'snap': nsnap}
    os.makedirs(D, exist_ok=True)
    json.dump(hot, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('saved', len(out), 'measured', len(meas), 'tracked', len(nsnap))


if __name__ == '__main__':
    main()
