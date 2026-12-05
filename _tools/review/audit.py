import sys,re,json;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)));from load import load
from collections import Counter,defaultdict
t,R,E=load(sys.argv[1] if len(sys.argv)>1 else 'index.html')
SCRIPT={'ar':r'[؀-ۿ]','hi':r'[ऀ-ॿ]','am':r'[ሀ-፿]','en':r'[A-Za-z]','om':r'[A-Za-z]','tl':r'[A-Za-z]'}
def get(r,l):
    if l=='hi': return {'t':r.get('hi',''),'blocks':r['blocks']}
    if l in ('am','om','tl'):
        return (E.get(r['id'],{}).get(l)) or r['L'].get(l)
    return r['L'].get(l)
def struct(d): return [(b['t'],len(b['items'])) for b in d['blocks'] if b['t']!='note']
def nums(s):
    s=s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹०१२३४५६७८९','012345678901234567890123456789'))
    return sorted(re.findall(r'\d+',s))
P=defaultdict(list)
for r in R:
    i=r['id'];en=get(r,'en')
    for l in SCRIPT:
        d=get(r,l)
        if not d or not d.get('t'): P[i].append(f'{l}: missing');continue
        if l!='en' and en and struct(d)!=struct(en): P[i].append(f'{l}: structure {struct(d)} vs en {struct(en)}');continue
        for b in [{'h':d['t'],'items':[]}]+[b for b in d['blocks'] if b['t']!='note']:
            for s in [b['h']]+b['items']:
                if not s or not s.strip(): P[i].append(f'{l}: empty text');continue
                if not re.search(SCRIPT[l],s) and re.search(r'[^\W\d_]',s): P[i].append(f'{l}: wrong script: {s[:60]}')
        if l in('om','tl') and en:
            same=[a for ba,bb in zip([b for b in d['blocks'] if b['t']!='note'],[b for b in en['blocks'] if b['t']!='note']) for a,c in zip(ba['items'],bb['items']) if a==c and len(a)>25]
            if same: P[i].append(f'{l}: {len(same)} lines identical to English, e.g. {same[0][:60]}')
        if l!='en' and en:
            for ba,bb in zip([b for b in d['blocks'] if b['t']!='note'],[b for b in en['blocks'] if b['t']!='note']):
                for a,c in zip(ba['items'],bb['items']):
                    if nums(a)!=nums(c) and l not in ('ar','hi'): P[i].append(f'{l}: numbers differ: "{a[:50]}" vs "{c[:50]}"')
        if l=='am' and en:
            for ba,bb in zip([b for b in d['blocks'] if b['t']!='note'],[b for b in en['blocks'] if b['t']!='note']):
                for a,c in zip(ba['items'],bb['items']):
                    if 'ነጭ ሽንኩርት' in a and 'garlic' not in c.lower(): P[i].append(f'am: garlic word for: {c[:60]}')
    # ar vs en structure
    ar=get(r,'ar')
    if ar and en and struct(ar)!=struct(en): pass
tit=Counter((get(r,'en') or {}).get('t') for r in R)
dupt=[k for k,c in tit.items() if c>1]
print('recipes',len(R),'with problems',len(P))
c=Counter(p.split(':')[0]+':'+p.split(':')[1].split()[0] for v in P.values() for p in v);print(c.most_common())
print('duplicate English titles',[(k,[r['id'] for r in R if (get(r,'en') or {}).get('t')==k]) for k in dupt])
json.dump({str(k):v for k,v in P.items()},open('/tmp/audit.json','w'),ensure_ascii=False,indent=0)
