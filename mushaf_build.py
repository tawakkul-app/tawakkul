# mushaf.js: Tanzil Uthmani text laid out on the 604 pages of the 1441H Madinah mushaf, letters stretched as in print.
# Layout and font: npm quran-madina-html 2.2.2 (Waqf GPL 2.0; font by DigitalKhatt, OFL 1.1). Checked against the King Fahd Complex text.
import json,base64,bisect
B='/tmp/qr/quran-madina-html/package/assets/db/v2/';H=json.load(open(B+'Madina-1441H.json'))
d=json.load(open('/tmp/qr/_quran.ws_text/package/data/hafs.json'));A=d['ayah_starts'];P=d['page_starts'];R=d['rubu_al_hizb_starts']
N=[(s,a+1) for s,x in enumerate(d['surahs']) for a in range(x['ayah_count'])]
pages=[[[] for _ in p] for p in H['lines']];words=0
for j in range(30):
    for s,a,p,parts in json.load(open(B+'Madina-1441H/juz-%02d.json'%(j+1)))['d']:
        for x in parts:
            if x['t']:pages[p-1][x['l']-1].append((s,x))
out=[]
for p,(ls,rows) in enumerate(zip(pages,H['lines'])):
    o=[]
    for l,r in zip(ls,rows):
        t=[];f=[]
        for s,x in l:
            tk=x['t'].split(' ');ff=x.get('f') or ['']*len(tk);g=x.get('g') or [None]*len(tk);assert len(tk)==len(ff),(p,x)
            if r['k']!='text':ff=[g[i] if g[i] is not None else ','.join(q for q in ff[i].split(',') if q[:1]=='z') for i in range(len(tk))]
            t+=tk;f+=ff
        if r['k']=='text':assert len(r['s'])==len(t)-1,(p,len(r['s']),len(t));words+=sum(not w.startswith('\u06dd') for w in t)
        o.append([{'sura':1,'bism':2,'text':0}[r['k']],' '.join(t),'|'.join(f),r['w'],r.get('z',1),r.get('c',0),r.get('x',0),r.get('s',[]),l[0][0]+1])
    out.append(o)
at=lambda L,w:bisect.bisect_right(L,w)
top=[]
for i,w in enumerate(P):
    e=P[i+1]-1 if i<603 else len(d['words'])-1
    top.append([N[at(A,w)-1][0]+1,at(d['juz_starts'],w),(at(R,w)-1)//4+1,N[at(A,e)-1][0]+1])
js={"w":H['line_width'],"p":out,"t":top,"s":[[at(P,A[s['first_ayah']]),s['ayah_count'],int(s['revelation']!='makki')] for s in d['surahs']],"j":[at(P,w) for w in d['juz_starts']],"e":[at(P,w-1) for w in R[1:]]+[604],"f":base64.b64encode(open(B+'madina-qmh.woff2','rb').read()).decode()}
t='/* Quran text: Tanzil Project (tanzil.net), Uthmani 1.1, CC BY 3.0, unchanged. Font: DigitalKhatt New Madina, by Amine Anane, sponsored by Tarteel, SIL OFL 1.1, in the modified copy "QMH New Madina". Page layout: quran-madina-html by Tarek Eldeeb, Waqf General Public License 2.0. */\nwindow.QM='+json.dumps(js,ensure_ascii=False,separators=(',',':'))+';'
open('/home/claude/ramadan/mushaf.js','w').write(t);print(len(t.encode())//1024,'KB, words',words)
