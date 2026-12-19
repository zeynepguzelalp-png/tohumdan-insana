# Builds veri/rehber/<kod>.json: clean paragraphs of the main books for the
# myUNSAID guide ("Kendi cümlenle sor"). A paragraph is kept only if it has no
# Arabic image, its words are in order, and it has a printed page number.
# Words are joined by the board's own flags (1 and 3 = join to previous word).
import json,glob,re,os,collections
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN={'sozler':'Sözler','mektubat':'Mektubat','lemalar':"Lem'alar",'sualar':'Şualar','mesnevi':'Mesnevi-i Nuriye','asa':'Asa-yı Musa','isarat':"İşarat-ül İ'caz"}
# The site never shows the author's name, and court papers are not reading passages.
DROP=re.compile(r'Bediüzzaman|Bedîüzzaman|Said|Saîd|Üstad|Üstâd|mahkeme|müddei|savcı|iddianame|hapis|polis|zabıta|vali|jandarma|gazete|hükûmet|hükümet|Cumhuriyet|parti|müdafaa',re.I)
# Only the books' own text. Printed pages outside these ranges hold index
# pages, lectures and letters by others, court defences and prison letters
# (Manus, 19 Dec 2026: for "para" a line from the lecture printed at the end
# of Sözler came up, about the qualities of a commentator).
PAGES={'sozler':[(5,745)],'mektubat':[(1,519)],'lemalar':[(1,458)],'sualar':[(5,277),(597,684)],'mesnevi':[(1,239)],'asa':[(1,238)],'isarat':[(1,219)]}
os.makedirs(f'{ROOT}/veri/rehber',exist_ok=True)
for kod,ad in MAIN.items():
    out=[];tot=0
    fs=sorted(glob.glob(f'{ROOT}/kitaplar/{kod}_*.js'),key=lambda x:int(re.search(r'_(\d+)\.js',x).group(1)))
    for f in fs:
        t=open(f,encoding='utf8').read(); j=json.loads(t[t.index('(')+1:t.rindex(')')])
        for pg in j['sayfalar']:
            if not isinstance(pg.get('bs'),int): continue
            if not any(lo<=pg['bs']<=hi for lo,hi in PAGES[kod]): continue
            for b in pg['b']:
                if b[0]!='p': continue
                rs=[r for r in b[1] if isinstance(r,list)]
                if not rs: continue
                tot+=1
                if any(r[0]=='@' for r in rs): continue
                ids=[r[0] for r in rs]
                if ids!=sorted(ids): continue
                s=''
                for r in rs: s+=('' if r[2] in (1,3) or not s else ' ')+r[1]
                if len(s)<80 or DROP.search(s): continue
                out.append([pg['no'],pg['bs'],ids[0],s])
    json.dump({'k':kod,'ad':ad,'p':out},open(f'{ROOT}/veri/rehber/{kod}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    print(kod,tot,len(out),os.path.getsize(f'{ROOT}/veri/rehber/{kod}.json'))
