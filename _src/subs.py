# 채널 구독자 변화 기록 (최근 30일만 보관, GitHub Actions에서 실행)
# - 매일 아침: 오늘의 떡상·지금 뜨는 영상에 나온 채널 + 기존 기록 채널의 구독자 수를 하루 1번 기록
# - 그 밖의 배포: 지금 사이트에 있는 기록을 그대로 다시 받아 배포본에 넣음
# YouTube API 정책: 저장 데이터는 30일을 넘기지 않는다(30일 지난 점은 매번 지움).
import json, os, sys, time, urllib.parse, urllib.request, datetime, string

KEY = os.environ.get('YT_KEY', '').strip()
REF = 'https://tteoksang.com/'
SITE = 'https://tteoksang.com/data/subs/'
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
OUTD = os.path.join(D, 'subs')
SHARDS = string.ascii_letters + string.digits + '-_'
MAXCH = 4000
KEEP_DAYS = 30


def shard_of(cid):
    return cid[2] if len(cid) > 2 and cid[2] in SHARDS else '_'


def fname(c):
    # 대소문자 구분이 없는 환경 대비: 대문자는 앞에 U를 붙임
    return ('U' + c if c.isupper() else 'l' + c if c.islower() else 'x' + c) + '.json'


def fetch_prev():
    hist = {}
    for c in SHARDS:
        try:
            with urllib.request.urlopen(SITE + fname(c), timeout=20) as r:
                hist.update(json.load(r))
        except Exception:
            pass
    return hist


def walk_ids(o, out):
    if isinstance(o, dict):
        v = o.get('chId')
        if isinstance(v, str) and v.startswith('UC'):
            out.append(v)
        for x in o.values():
            walk_ids(x, out)
    elif isinstance(o, list):
        for x in o:
            walk_ids(x, out)


def api(ids):
    p = {'part': 'statistics', 'id': ','.join(ids), 'key': KEY, 'maxResults': 50}
    req = urllib.request.Request('https://www.googleapis.com/youtube/v3/channels?' + urllib.parse.urlencode(p),
                                 headers={'Referer': REF, 'User-Agent': 'tteoksang-collector'})
    for i in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if i == 2:
                raise
            time.sleep(3)


def save(hist):
    os.makedirs(OUTD, exist_ok=True)
    sh = {}
    for cid, pts in hist.items():
        sh.setdefault(shard_of(cid), {})[cid] = pts
    for c, m in sh.items():
        with open(os.path.join(OUTD, fname(c)), 'w', encoding='utf-8') as f:
            json.dump(m, f, separators=(',', ':'))
    print('saved channels', len(hist), 'shards', len(sh))


def main():
    daily = len(sys.argv) > 1 and sys.argv[1] == 'daily'
    hist = fetch_prev()
    kst = datetime.datetime.utcnow() + datetime.timedelta(hours=9)
    today = kst.strftime('%Y-%m-%d')
    cut = (kst - datetime.timedelta(days=KEEP_DAYS)).strftime('%Y-%m-%d')
    hist = {k: [p for p in v if p[0] > cut] for k, v in hist.items()}
    hist = {k: v for k, v in hist.items() if v}
    if daily and KEY:
        ids = []
        for fn in ('feed.json', 'hot.json'):
            try:
                walk_ids(json.load(open(os.path.join(D, fn), encoding='utf-8')), ids)
            except Exception as e:
                print('skip', fn, e)
        try:
            with urllib.request.urlopen('https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/tt/wc.json?shallow=true', timeout=20) as r:
                wc = [k for k in (json.load(r) or {}) if k.startswith('UC')]
        except Exception as e:
            wc = []; print('wc skip', e)
        print('watched', len(wc))
        order = list(dict.fromkeys(wc + ids + list(hist.keys())))[:MAXCH]
        got = 0
        for i in range(0, len(order), 50):
            try:
                j = api(order[i:i + 50])
            except Exception as e:
                print('ERR', e); break
            for it in j.get('items', []):
                st = it.get('statistics', {})
                if st.get('hiddenSubscriberCount'):
                    continue
                s = int(st.get('subscriberCount', 0))
                pts = [p for p in hist.get(it['id'], []) if p[0] != today]
                pts.append([today, s])
                hist[it['id']] = pts
                got += 1
        print('updated', got, 'of', len(order))
    hist = {k: v for k, v in hist.items() if v}
    save(hist)


if __name__ == '__main__':
    main()
