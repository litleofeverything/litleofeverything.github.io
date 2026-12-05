import re,json,sys
META=[r'hindi (na)?(banggit|binanggit|sinabi|tinukoy)[^()]*',r'as written in the caption',r'as shown in the video',r'(मूल )?कैप्शन में (जैसा लिखा है|मात्रा स्पष्ट नहीं)',r'जैसा वीडियो में दिखता है',r'वीडियो की आवाज़ से',r'በካፕሽኑ እንደተጻፈው',r'ከቪዲዮው ንግግር',r'akka kaappishinii keessatti barreeffametti',r'akka viidiyoo keessatti mul.atutti',r'ayon sa pagkakasulat sa caption',r'ayon sa nasa video',r'mula sa boses sa video',r'من كلام الفيديو',r'كما في الفيديو',r'[^()]*\bnot (stated|given|specified|mentioned|clear|shown|defined)\b[^()]*',r'[^()]*غير (مذكورة?|مذكورين|مذكورتين|واضحة?|محددة?|موضحة?)[^()]*',r'[^()]*नहीं (बताई|बताया|बताईं|दिया|दी)[^()]*',r'[^()]*\b(in the speech|per the audio|from the speech|in the caption|the caption)\b[^()]*',r'[^()]*(في الكلام|حسب الصوت|من الكلام|في الوصف(?!ة)|الوصف يقول)[^()]*',
 r'(the )?(amounts?|quantit(y|ies)|spoon size|size|sizes|number|type|kind|unit|units|heat and time|time|temperature|tub size|can size|pot size|type and amount|recipe|brand)( and (amount|size|time|type))? (is |are )?not (stated|given|specified|mentioned|clear|shown)( in the (original )?(caption|source))?',
 r'no amount',r'(the )?(unit|units|amount|number) (is )?(missing|not defined|undefined)( in the (caption|source))?',r'from the( video)? speech',r'(in|from) the (video )?audio',r'per the (audio|video|speech)',r'in the speech',r'as (in|seen in|shown in) the video',r'(seen|shown|visible) in the video',r'from the video',r'video',r'caption',r'as written(:? «[^»]*»)?',r'caption: «[^»]*»',r'video: «[^»]*»',r'original: «[^»]*»',
 r'(ال)?(كمية|كميات|الكمية|الكميات|حجم الملعقة|حجم الملاعق|الحجم|العدد|النوع|الوحدة|الحرارة والمدة|المدة|الحرارة|حجم العلبة|النوع والكمية|الماركة)( والكمية)? غير (مذكورة?|مذكورين|مذكورتين|محدد(ة|ين)?|واضح(ة)?)( في (الوصف|المصدر)( الأصلي)?)?',
 r'بلا كمية',r'(من|في) الكلام',r'حسب (الصوت|المشاهد|الفيديو|الكلام)',r'كما (في|ظهر في) الفيديو',r'يظهر في (المقطع|الفيديو)',r'من الفيديو',r'الفيديو',r'الوصف',r'كما كُ?تبت?( في الوصف)?(:? «[^»]*»)?',r'الفيديو: «[^»]*»',r'في الوصف: «[^»]*»',
 r'(मात्रा|मात्राएँ|चम्मच का आकार|आकार|संख्या|प्रकार|इकाई|डिब्बे का आकार|आँच और समय|समय|तापमान)( और (मात्रा|समय))? नहीं (बताई|बताया|बताईं|दी|दिया)( गई| गया| गईं)?( है)?',r'मात्रा नहीं',r'बोली (में|से)',r'बोलने में',r'आवाज़ (के अनुसार|से)',r'जैसा वीडियो में (है|दिखता है)',r'वीडियो में (दिखता|दिखती|दिखाई देता) है',r'वीडियो से',r'वीडियो',r'कैप्शन',r'जैसा लिखा है(:? «[^»]*»)?',r'मूल शब्द:? «[^»]*»',r'कैप्शन:? «[^»]*»',r'वीडियो:? «[^»]*»',
 r'[^()]*?(አልተገለጸም|አልተገለጹም|አልተጠቀሰም|አልተገለጸ)',r'መጠን የለም',r'(ከ|በ)ንግግሩ',r'እንደ ድምፁ',r'በቪዲዮው (የታየ|ይታያል|እንዳለው|እንደሚታየው)',r'ከቪዲዮው',r'ቪዲዮ',r'መግለጫ',r'በመጀመሪያው፦? «[^»]*»',r'በመግለጫው፦? «[^»]*»',r'ቪዲዮ፦? «[^»]*»',
 r'[^()]*?(hin ibsamne|hin eeramne|hin ibsine|hin kennamne)',r'viidiyoo keessatti mul\'ata',r'dubbii( viidiyoo)? (irraa|keessaa)',r'caption',r'viidiyoo',r'akka barreeffametti:? «[^»]*»',r'caption:? «[^»]*»',r'viidiyoo:? «[^»]*»',
 r'hindi (binanggit|nakasaad|sinabi|tinukoy|nakasulat|malinaw)[^()]*',r'walang (dami|sukat)',r'(mula sa|ayon sa|nakita sa|tulad sa|makikita sa) video',r'sa pagsasalita',r'ayon sa boses',r'gaya ng nakasulat(:? «[^»]*»)?',
]
MRE=re.compile(r'(?:'+'|'.join(META)+r')',re.I)
def ismeta(c):
    parts=[x.strip() for x in re.split(r'[,;،؛፣፤]\s*',c) if x.strip()]
    return parts and all(MRE.fullmatch(x) for x in parts)

FRAG={'amount','appliance','the appliance','type','oil amount','प्रकार','तेल की मात्रा','किस चरण में डालना है','መጠን','መሣሪያ','መሣሪያው','ዓይነቱ','hangi','gosti','meeshaan','spoon','init at oras','dami at oras','oras at init','tablespoon'}
stats={'full':0,'part':0}
def sub(m):
    c=m.group(1)
    if ismeta(c) or c.strip() in FRAG: stats['full']+=1;return ''
    parts=re.split(r'([,;،؛፣፤]\s*)',c)
    nonempty=[x for x in parts[::2] if x.strip()]
    keep=[x for x in nonempty if not MRE.fullmatch(x.strip())]
    if keep and len(keep)<len(nonempty):
        stats['part']+=1;sep=re.search(r'[,;،؛፣፤]\s*',c).group(0);new=sep.join(x.strip() for x in keep)
        if new.strip() in FRAG: return ''
        return m.group(0)[:m.group(0).index('(')+1]+new+')'
    return m.group(0)
def clean(s):
    s2=re.sub(r'[ \u00a0]?\(([^()]*)\)',sub,s)
    if s2!=s: s2=re.sub(r' +([,،.؛።፣])',r'\1',s2).strip()
    return s2
def walk(o):
    if isinstance(o,dict): return {k:(v if k in('videos','id','tags') else walk(v)) for k,v in o.items()}
    if isinstance(o,list): return [walk(x) for x in o]
    if isinstance(o,str): return clean(o)
    return o
p=sys.argv[1];files=sys.argv[2:]
t=open(p,encoding='utf-8').read();dec=json.JSONDecoder()
spans=[]  # (start,end,obj)
i=t.index('const R=')+8
arr,e=dec.raw_decode(t[i:])
arr_span=(i,i+e)
for m in re.finditer(r'R\.push\(',t):
    j=m.end()
    while True:
        o,e=dec.raw_decode(t[j:]);spans.append([j,j+e,o]);j+=e
        if t[j]==',':j+=1;continue
        break
m=re.search(r'/\*ETH\*/const ETH=',t);ETH,en_=dec.raw_decode(t[m.end():]);eth_span=(m.end(),m.end()+en_)
arr=walk(arr);spans=[[a,b,walk(o)] for a,b,o in spans];ETH=walk(ETH)
R={r['id']:r for r in arr};R.update({s[2]['id']:s[2] for s in spans})
# parse edits
E={}
for f in files:
    for blk in open(f,encoding='utf-8').read().split('\n@')[0:]:
        blk=blk.strip().lstrip('@')
        if not blk: continue
        lines=blk.split('\n');k=lines[0].strip()
        if len(lines)>1 and lines[1].strip()=='DEL': E[k]='DEL';continue
        d={}
        for ln in lines[1:]:
            if ln[:3] in('ar:','en:','hi:','am:','om:','tl:'): d[ln[:2]]=ln[3:].strip()
        assert set(d)=={'ar','en','hi','am','om','tl'},(k,d.keys())
        E[k]=d
def nn(blocks,idx):  # idx-th non-note block
    return [b for b in blocks if b['t']!='note'][idx]
dels=[];cnt=0
for k,v in E.items():
    rid,bi,ii=map(int,k.split(':'));r=R[rid]
    ordn=len([b for b in r['L']['en']['blocks'][:bi] if b['t']!='note'])
    targets={'ar':nn(r['L']['ar']['blocks'],ordn),'en':nn(r['L']['en']['blocks'],ordn),'hi':nn(r['blocks'],ordn)}
    for l in('am','om','tl'):
        src=ETH.get(str(rid),{}).get(l) or r['L'].get(l)
        targets[l]=nn(src['blocks'],ordn)
        if ETH.get(str(rid),{}).get(l) and r['L'].get(l): targets[l+'_L']=nn(r['L'][l]['blocks'],ordn)
    n0=len(targets['en']['items'])
    for l,b in targets.items(): assert len(b['items'])==n0,(k,l,len(b['items']),n0)
    allblocks=list(targets.values())
    if v=='DEL':
        for b in allblocks:
            del b['items'][ii]
            if 'ia' in b and len(b['ia'])==n0: del b['ia'][ii]
    else:
        for l,b in targets.items():
            b['items'][ii]=v[l.split('_')[0]]
            if 'ia' in b and len(b['ia'])==n0: b['ia'][ii]=v['ar']
    cnt+=1
def dump(o): return json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
# rebuild text from end to start
reps=[(eth_span,dump(ETH))]+[((s[0],s[1]),dump(s[2])) for s in spans]+[(arr_span,dump(arr))]
for (a,b),txt in sorted(reps,key=lambda x:-x[0][0]): t=t[:a]+txt+t[b:]
open(p,'w',encoding='utf-8').write(t);print('applied',cnt)

print(stats)
