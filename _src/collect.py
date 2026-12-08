# 매일 아침 분야별 "오늘의 떡상 영상"을 모아 data/feed.json 으로 저장 (GitHub Actions에서 실행)
# YouTube API 정책: 저장 데이터는 매일 새로 덮어써서 30일을 넘기지 않는다.
import json, os, sys, time, urllib.parse, urllib.request, re, datetime

KEY = os.environ.get('YT_KEY', '').strip()
REF = os.environ.get('YT_REFERER', 'https://tteoksang.com/')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'feed.json')
API = 'https://www.googleapis.com/youtube/v3/'

# (id, 이름, 검색어, 유튜브 카테고리 id 또는 None)
CATS = [
    ('ai', 'AI·테크', 'AI|챗GPT|인공지능|클로드|제미나이', '28'),
    ('money', '부업·재테크', '부업|재테크|월급|투자|주식|수익', None),
    ('game', '게임', '게임|롤|메이플|발로란트|공략', '20'),
    ('anime', '애니·만화', '애니|만화|웹툰|애니메이션|애니 리뷰', None),
    ('food', '먹방·요리', '먹방|요리|레시피|맛집', None),
    ('vlog', '브이로그', '브이로그|일상|vlog', '22'),
    ('beauty', '뷰티·패션', '메이크업|화장품|패션|코디', '26'),
    ('edu', '교육·자기계발', '공부|자기계발|영어|강의|책 추천', '27'),
    ('fit', '운동·건강', '운동|다이어트|헬스|홈트|건강', '17'),
    ('music', '음악·커버', '커버|노래|cover|플레이리스트', '10'),
    ('pet', '반려동물', '강아지|고양이|반려동물', '15'),
    ('travel', '여행', '여행|해외여행|국내여행|여행 브이로그', '19'),
    ('car', '자동차', '자동차|시승기|중고차|자동차 리뷰', '2'),
    ('movie', '영화·드라마', '영화 리뷰|드라마 리뷰|결말|넷플릭스', None),
    ('kids', '키즈·육아', '육아|아기|육아 브이로그', None),
    ('news', '뉴스·시사', '뉴스|시사|이슈|사건', '25'),
    ('sports', '스포츠', '축구|야구|농구|하이라이트|골프', '17'),
    ('ent', '예능·코미디', '예능|웃긴|레전드|몰카|코미디', '23'),
    ('kpop', 'K팝·아이돌', '아이돌|직캠|컴백|케이팝|뮤비', None),
    ('econ', '경제·부동산', '경제|부동산|아파트|금리|환율', None),
    ('tech', 'IT·전자기기', '아이폰|갤럭시|노트북|언박싱|전자기기', '28'),
]
HANGUL = re.compile('[가-힣]')


def get(ep, **p):
    p['key'] = KEY
    url = API + ep + '?' + urllib.parse.urlencode(p)
    req = urllib.request.Request(url, headers={'Referer': REF, 'User-Agent': 'tteoksang-collector'})
    for i in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            body = e.read().decode('utf-8', 'ignore')[:300]
            if e.code in (500, 503) and i < 2:
                time.sleep(3); continue
            raise RuntimeError(f'{ep} {e.code} {body}')


def dur(s):
    m = re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', s or '') or None
    if not m: return 0
    d, h, mi, se = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + se



def collect(q, vcat, vd, after):
    p = dict(part='snippet', q=q, type='video', maxResults=50, order='viewCount', publishedAfter=after,
             regionCode='KR', relevanceLanguage='ko', safeSearch='moderate', videoDuration=vd)
    if vcat: p['videoCategoryId'] = vcat
    s = get('search', **p)
    ids = [it['id']['videoId'] for it in s.get('items', []) if it.get('id', {}).get('videoId')]
    if not ids: return []
    v = get('videos', part='snippet,statistics,contentDetails', id=','.join(ids), maxResults=50)
    vids = [x for x in v.get('items', []) if x['snippet'].get('liveBroadcastContent') == 'none' and HANGUL.search(x['snippet']['title'])]
    chs = list({x['snippet']['channelId'] for x in vids})
    cm = {}
    for i in range(0, len(chs), 50):
        c = get('channels', part='snippet,statistics', id=','.join(chs[i:i + 50]))
        for it in c.get('items', []):
            st = it['statistics']
            vc = max(int(st.get('videoCount', 0) or 0), 1)
            cm[it['id']] = {'subs': 0 if st.get('hiddenSubscriberCount') else int(st.get('subscriberCount', 0) or 0),
                            'avg': int(st.get('viewCount', 0) or 0) / vc, 'vids': vc,
                            'av': (it['snippet'].get('thumbnails', {}).get('default') or {}).get('url', '')}
    rows = []
    for x in vids:
        sn, st = x['snippet'], x['statistics']
        c = cm.get(sn['channelId'], {})
        views = int(st.get('viewCount', 0) or 0); subs = c.get('subs', 0)
        if subs < 100 or views < 3000: continue
        r = {'id': x['id'], 'title': sn['title'], 'ch': sn['channelTitle'], 'chId': sn['channelId'], 'at': sn['publishedAt'],
             'thumb': (sn['thumbnails'].get('medium') or sn['thumbnails'].get('default') or {}).get('url', ''),
             'views': views, 'likes': int(st.get('likeCount', 0) or 0), 'cm': int(st.get('commentCount', 0) or 0),
             'sec': dur(x['contentDetails'].get('duration')), 'subs': subs, 'chAvg': round(c.get('avg', 0)),
             'chVids': c.get('vids', 0), 'av': c.get('av', '')}
        r['perf'] = round(views / max(subs, 100), 2)
        r['contrib'] = round(views / r['chAvg'], 2) if r['chAvg'] else 0
        rows.append(r)
    rows.sort(key=lambda r: r['perf'], reverse=True)
    out, per = [], {}
    for r in rows:  # 한 채널이 목록을 독차지하지 않게 채널당 2개까지
        if per.get(r['chId'], 0) >= 2: continue
        per[r['chId']] = per.get(r['chId'], 0) + 1
        out.append(r)
        if len(out) >= 30: break
    return out

def main():
    if not KEY:
        print('YT_KEY 없음'); sys.exit(1)
    now = datetime.datetime.now(datetime.timezone.utc)
    after = (now - datetime.timedelta(days=7)).strftime('%Y-%m-%dT%H:%M:%SZ')
    feed = {'updated': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'window_days': 7, 'cats': []}
    total = 0
    for cid, name, q, vcat in CATS:
        entry = {'id': cid, 'name': name}
        for fmt, vd in (('long', 'medium'), ('short', 'short')):
            try:
                entry[fmt] = collect(q, vcat, vd, after)
                total += len(entry[fmt])
                print(cid, fmt, len(entry[fmt]))
            except Exception as e:
                entry[fmt] = []
                print('ERR', cid, fmt, e)
        feed['cats'].append(entry)
    if total == 0:
        print('수집 실패: 0개'); sys.exit(1)
    feed['total'] = total
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(feed, f, ensure_ascii=False, separators=(',', ':'))
    print('saved', total)


if __name__ == '__main__':
    main()
