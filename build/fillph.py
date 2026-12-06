import re
exec(open('/home/claude/dateworld-site/build/brands.py').read())
NM={v['n']:v for v in B.values()}
NAMERX=re.compile('|'.join(re.escape('>'+n+'<') for n in sorted(NM,key=len,reverse=True))+r'|\[(PRIS|JA/NEJ|Fordel|Ulempe|x,x|Bedst til …)\]')
OPS={'finder':'Log ind og åbn dine kontoindstillinger. Medlemskab og betaling ligger typisk under punktet "Medlemskab" eller "Abonnement".',
 'fornyes':'Tjek, om medlemskabet fornyes automatisk. Slå fornyelsen fra i god tid før næste periode, så du ikke bliver trukket igen.',
 'sletter':'Under indstillingerne kan du slette profilen. Opsig medlemskabet først – en slettet profil stopper ikke altid en betaling.'}
def fill(t):
    cur=[None];cnt={}
    def rep(m):
        s=m.group(0)
        if s.startswith('>'):
            cur[0]=NM[s[1:-1]];return s
        v=cur[0];k=m.group(1)
        if not v: return s
        i=cnt[(v['n'],k)]=cnt.get((v['n'],k),-1)+1
        if k=='PRIS': return v['price']
        if k=='x,x': return v['score']
        if k=='Bedst til …': return v['chips'][-1]
        if k=='JA/NEJ': return v['free'] if i%2==0 else ('Nej' if v['app']=='Web' else 'Ja')
        L=v['pros'] if k=='Fordel' else v['cons']
        return L[i] if i<len(L) else '\x00'
    t=NAMERX.sub(rep,t)
    t=re.sub(r'<li>\x00</li>','',t)
    t=re.sub(r'<section class="lsec lgray" id="produkter">.*?</section>','',t,flags=re.S)
    t=t.replace('<span class="gimg">[BILLEDE]</span>','')
    t=re.sub(r'<section class="blk gauthor">.*?</section>','',t,flags=re.S)
    t=t.replace('[DATO]','november 2026').replace('[NAVN]','Dateworld-redaktionen')
    t=t.replace('[Pris og vilkår tjekkes i anmeldelsen]','Prisen vises først efter oprettelse')
    t=t.replace('[Hvordan siderne vises på kontoudtoget, fx under et neutralt firmanavn. Tjekkes for hver side.]','Det varierer fra side til side. Mange voksensider trækker betalingen under et neutralt firmanavn – navnet står typisk på betalingssiden, så tjek det, før du betaler.')
    for a,b in [(r'\[Hvor du finder[^\]]*\]',OPS['finder']),(r'\[Om [^\]]*(?:fornyes|abonnement)[^\]]*\]',OPS['fornyes']),(r'\[Hvor du sletter[^\]]*\]',OPS['sletter'])]: t=re.sub(a,b,t)
    return t
_fill0=fill
def fill(t):
    t=_fill0(t)
    def fx(m):
        n=m.group(3);v=NM.get(n)
        if m.group(1)==n: return m.group(0)
        return '<span class="plg"><b>%s</b></span><span><small>%s</small><b>%s</b>'%(n,v['chips'][-1] if v else m.group(2),n)
    return re.sub(r'<span class="plg"><b>([^<]*)</b></span><span><small>([^<]*)</small><b>([^<]*)</b>',fx,t)
HOME={'Dating.dk':'https://www.dating.dk/','Single.dk':'https://www.single.dk/','Senior.dk':'https://www.senior.dk/','Scor.dk':'https://www.scor.dk/','Sexhunt.dk':'https://www.sexhunt.dk/','Erox.dk':'https://www.erox.dk/','Victoria Milan':'https://www.victoriamilan.dk/','C-Date':'https://www.c-date.dk/','Singles50':'https://www.singles50.dk/','Academic Singles':'https://www.academicsingles.dk/','be2':'https://www.be2.dk/','NextLove':'https://www.nextlove.com/','Tinder':'https://tinder.com/','Hinge':'https://hinge.co/','Bumble':'https://bumble.com/','Badoo':'https://badoo.com/','Happn':'https://www.happn.com/','Grindr':'https://www.grindr.com/','40plus.dk':'https://www.40plus.dk/','iDates':'https://www.idates.com/','Only-flirts':'https://www.only-flirts.com/','Meet-n-Hook':'https://www.meet-n-hook.com/','Swirvy':'https://www.swirvy.com/'}
LP='/wp-content/uploads/dw-logos/'
LOGO={'Scor.dk':('scor2.svg',1),'Sexhunt.dk':('sexhunt.png',1),'Erox.dk':('erox.png',1),'Victoria Milan':('vm.png',0),'C-Date':('cdate.svg',0),'Singles50':('singles50.svg',0),'Academic Singles':('academic.svg',0),'be2':('be2.svg',0),'NextLove':('nextlove.png',0),'Hinge':('hinge.gif',0),'Grindr':('grindr.svg',0),'Badoo':('badoo.svg',0),'Bumble':('bumble.svg',0),'40plus.dk':('40plus.png',0),'iDates':('idates.svg',0)}
def limg(n):
    f,d=LOGO[n];st='max-width:84%;max-height:58%;object-fit:contain'+(';background:#1d1418;padding:5px 8px;border-radius:5px;box-sizing:content-box;max-height:44%' if d else '')
    return '<img src="%s%s" alt="%s" style="%s">'%(LP,f,n,st)
_fill1=fill
def fill(t):
    # links uden affiliate -> tjenestens forside
    names=sorted(HOME,key=len,reverse=True);cur=[None]
    rx=re.compile('|'.join(re.escape('>'+n+'<') for n in names)+r'|<a ([^>]*)href="#"([^>]*)>')
    def lk(m):
        s=m.group(0)
        if not s.startswith('<a'):
            cur[0]=s[1:-1];return s
        tail=t[m.end():m.end()+400]
        b=re.search(r'Besøg ('+'|'.join(re.escape(n) for n in names)+')',s+tail[:200])
        n=b.group(1) if b else cur[0]
        if not n or 'Besøg' not in s+tail[:250] and 'visit' not in s and 'cta' not in s: return s
        return ('<a %shref="%s"%s>'%(m.group(1),HOME[n],m.group(2))).replace('rel="sponsored nofollow"','rel="nofollow noopener"')
    t=rx.sub(lk,t)
    t=_fill1(t)
    for n in LOGO:
        t=re.sub(r'(<(?:span|div) class="(?:alg|lc-lg|lg|plg|rlogo)"[^>]*>)<b>%s</b>'%re.escape(n),lambda m:m.group(1)+limg(n),t)
        t=t.replace('<span class="tl">%s</span>'%n.replace('.dk',''),limg(n))
    return t
_fill2=fill
def fill(t):
    t=_fill2(t)
    def r(m):
        n=m.group(1)
        return '<a href="%s" rel="nofollow noopener">%s<b>%s</b>'%(HOME[n],m.group(2),n) if n in HOME else m.group(0)
    return re.sub(r'<a href="#" rel="sponsored nofollow">((?:(?!</a>).){0,400}?)<b>([^<]+)</b>',lambda m:r(type('M',(),{'group':lambda s,i:[m.group(0),m.group(2),m.group(1)][i]})()),t,flags=re.S)
_fill3=fill
def fill(t):
    t=_fill3(t)
    for a,b in [('Det påvirker ikke rækkefølgen eller det, vi skriver.','Tjenester, vi samarbejder med, vises først, og betalingen påvirker rækkefølgen. Den påvirker ikke, hvad vi skriver om tjenesterne.'),
                ('Betalingen påvirker ikke vores vurderinger eller rækkefølgen.','Tjenester, vi samarbejder med, vises først, og betalingen påvirker rækkefølgen på vores sammenligninger. Den påvirker ikke, hvad vi skriver om tjenesterne.'),
                ('Rangeret ud fra vores samlede vurdering af de tjenester, vi har gennemgået.','Tjenester, vi samarbejder med, vises først. Rækkefølgen er påvirket af den betaling, vi får fra dem.'),
                ('Rækkefølgen følger vores samlede vurdering.','Tjenester, vi samarbejder med, vises først, og rækkefølgen er påvirket af den betaling, vi får fra dem.'),
                ('Rangeret ud fra vores samlede vurdering.','Tjenester, vi samarbejder med, vises først. Rækkefølgen er påvirket af den betaling, vi får fra dem.')]:
        t=t.replace(a,b)
    return t
# Lange SEO-tekster på anmeldelser
_RS={}
exec(open('/home/claude/dateworld-site/build/review_seo_all.py').read(),_RS)
_RMAP={'40plus':'40plus-dk','academic':'academic-singles','swirvy':'swirvy-date','scor':'scor-dk'}
_RSEC={}
for _k,_v in _RS['S'].items():
    _slug=_RMAP.get(_k,_k)+'-anmeldelse'
    _RSEC[_slug]=''.join('<section %sclass="blk"><h2>%s</h2>%s</section>'%('id="baggrund" ' if i==0 else '',h,''.join('<p>%s</p>'%p for p in ps)) for i,(h,ps) in enumerate(_v))
_fill4=fill
def fill(t):
    t=_fill4(t)
    m=re.search(r'<link rel="canonical" href="[^"]*/([a-z0-9-]+-anmeldelse)/"',t) or re.search(r'href="/([a-z0-9-]+-anmeldelse)/" aria-current',t)
    slug=m.group(1) if m else None
    if slug in _RSEC and 'id="baggrund" class="blk bg"' in t:
        t=re.sub(r'<section id="baggrund" class="blk bg">.*?</section>',lambda _:_RSEC[slug],t,count=1,flags=re.S)
    return t
# Sortér sammenligningslister: højeste provision først
CN={'Dating.dk':56,'Senior.dk':40,'Scor.dk':33,'Erox.dk':16,'Sexhunt.dk':16}
def _reorder(t):
    out=[];pos=0
    for m in re.finditer(r'(?:<article class="tr[^"]*"[^>]*>.*?</article>\s*){2,}',t,flags=re.S):
        block=m.group(0);arts=re.findall(r'<article class="tr[^"]*"[^>]*>.*?</article>',block,flags=re.S)
        def nm(a):
            h=re.search(r'<h3>([^<]+)</h3>',a);return h.group(1) if h else ''
        srt=sorted(arts,key=lambda a:-CN.get(nm(a),0))
        if [nm(a) for a in srt]==[nm(a) for a in arts]: continue
        new=[]
        for i,a in enumerate(srt):
            a=re.sub(r'<article class="tr( top)?"',('<article class="tr top"' if i==0 else '<article class="tr"'),a,count=1)
            a=a.replace('<span class="pick-tab">Vores anbefaling</span>','')
            if i==0: a=a.replace('<span class="no">','<span class="pick-tab">Vores anbefaling</span><span class="no">',1)
            a=re.sub(r'<span class="no">\d+</span>','<span class="no">%d</span>'%(i+1),a,count=1)
            new.append(a)
        out.append((m.start(),m.end(),''.join(new)))
    for s,e,n in reversed(out): t=t[:s]+n+t[e:]
    return t
_fill5=fill
def fill(t):
    t=_reorder(_fill5(t))
    # "Reklamelink" kun ved rigtige affiliate-links
    t=re.sub(r'(<a class="(?:visit|cta)[^"]*" href="[^"]*" rel="nofollow noopener"[^>]*>.*?</a>\s*<div class="under">)<span>Reklamelink</span>',r'\1',t,flags=re.S)
    return t
_SS={};exec(open('/home/claude/dateworld-site/build/seo_static.py').read(),_SS)
def _seo_groups(items,minw=165):
    gs=[];cur=[]
    for h,p in items:
        cur.append((h,p))
        if sum(len(x[1].split()) for x in cur)>=minw: gs.append(cur);cur=[]
    if cur:
        if gs: gs[-1]+=cur
        else: gs.append(cur)
    return '<section class="prose seo-long" id="mere"><div class="wrap"><div class="seo-col">%s</div></div></section>'%''.join('<h2>%s</h2>'%g[0][0]+''.join(('<h3>%s</h3>'%h if i else '')+'<p>%s</p>'%p for i,(h,p) in enumerate(g)) for g in gs)
_fill6=fill
def fill(t):
    t=_fill6(t)
    m=re.search(r'<link rel="canonical" href="https://dateworld\.dk/([a-z-]+)/"',t)
    if m and m.group(1) in _SS['SS'] and 'class="prose" id="mere"' in t:
        t=re.sub(r'<section class="prose" id="mere">.*?</section>',lambda _:_seo_groups(_SS['SS'][m.group(1)][1]),t,count=1,flags=re.S)
    return t
# --- Logoer: Tinder og Happn (WP-medier) ---
LOGO['Tinder']=('/wp-content/uploads/2026/12/tinder-logo.png',0)
LOGO['Happn']=('/wp-content/uploads/2026/12/happn-logo.png',0)
def limg(n):
    f,d=LOGO[n];src=f if f.startswith('/') else LP+f
    st='max-width:84%;max-height:58%;object-fit:contain'+(';background:#1d1418;padding:5px 8px;border-radius:5px;box-sizing:content-box;max-height:44%' if d else '')
    return '<img src="%s" alt="%s" style="%s">'%(src,n,st)
# --- Konvertering ---
def _cro(t):
    # 1) Knaptekst: "Opret gratis profil" hvor oprettelse er gratis
    def btn(a):
        if 'Gratis oprettelse</small><b>Ja</b>' in a:
            a=a.replace('<span>Besøg siden</span>','<span>Opret gratis profil</span>')
        return a
    t=re.sub(r'<article class="tr[^"]*"[^>]*>.*?</article>',lambda m:btn(m.group(0)),t,flags=re.S)
    # 2) Sticky mobilknap for nr. 1 på sammenligningssider
    m=re.search(r'<article class="tr top"[^>]*>.*?<h3>([^<]+)</h3>.*?<a class="visit" href="([^"]+)" rel="([^"]+)"',t,flags=re.S)
    if m and 'sponsored' in m.group(3) and 'class="mcta"' not in t:
        n,h,r=m.groups()
        bar='<div class="mcta"><span><small>Vores nr. 1</small><b>%s</b></span><a class="visit" href="%s" rel="%s"><span>Besøg %s</span><i></i></a></div>'%(n,h,r,n)
        t=t.replace('</main>',bar+'</main>',1)
    # 3) Ekstra knapper i anmeldelser efter Priser og Konklusion
    c=re.search(r'<a class="cta" href="([^"]+)" rel="([^"]+)"[^>]*>',t)
    nm=re.search(r'<link rel="canonical" href="https://dateworld\.dk/[a-z0-9-]+-anmeldelse/"',t)
    if c and nm and 'sponsored' in c.group(2) and 'class="rcta"' not in t:
        h1=re.search(r'<h1[^>]*>([^<]+?) anmeldelse',t);name=h1.group(1).strip() if h1 else 'siden'
        btn2='<p class="rcta"><a class="cta" href="%s" rel="%s">Besøg %s</a></p>'%(c.group(1),c.group(2),name)
        for sid in ('priser','konklusion'):
            t=re.sub(r'(<section id="%s"[^>]*>.*?)(</section>)'%sid,lambda mm:mm.group(1)+btn2+mm.group(2),t,count=1,flags=re.S)
    # 4) Partnerboks midt i guides
    if '<article class="rart">' in t and 'class="gpart"' not in t:
        box=('<aside class="gpart"><b>Klar til at møde nogen?</b><p>To danske datingsider, vi samarbejder med:</p>'
             '<a href="https://www.partner-ads.com/dk/klikbanner.php?partnerid=14854&amp;bannerid=39174" rel="sponsored nofollow" class="cta">Opret gratis profil på Dating.dk</a>'
             '<a href="https://www.partner-ads.com/dk/klikbanner.php?partnerid=14854&amp;bannerid=37441" rel="sponsored nofollow" class="cta">Senior.dk – for dig over 50</a>'
             '<small>Reklamelinks</small></aside>')
        hs=[m.start() for m in re.finditer(r'<h2',t[t.find('<article class="rart">'):])]
        if len(hs)>=3:
            pos=t.find('<article class="rart">')+hs[2];t=t[:pos]+box+t[pos:]
    return t
_fill7=fill
def fill(t): return _cro(_fill7(t))
_RI={};exec(open('/home/claude/dateworld-site/build/review_intro.py').read(),_RI)
_RIS={_RMAP.get(k,k)+'-anmeldelse':v for k,v in _RI['R'].items()}
_fill8=fill
def fill(t):
    t=_fill8(t)
    m=re.search(r'<link rel="canonical" href="https://dateworld\.dk/([a-z0-9-]+-anmeldelse)/"',t)
    if m and m.group(1) in _RIS and 'class="rintro"' not in t:
        intro='<div class="rintro">'+''.join('<p>%s</p>'%p for p in _RIS[m.group(1)])+'</div>'
        t=re.sub(r'(<section id="kort"[^>]*>\s*<h2>[^<]*</h2>)',lambda mm:mm.group(1)+intro,t,count=1)
    return t
_RV={};exec(open('/home/claude/dateworld-site/build/review_vsum.py').read(),_RV)
_RVS={_RMAP.get(k,k)+'-anmeldelse':v for k,v in _RV['V'].items()}
_fill9=fill
def fill(t):
    t=_fill9(t)
    m=re.search(r'<link rel="canonical" href="https://dateworld\.dk/([a-z0-9-]+-anmeldelse)/"',t)
    if m and m.group(1) in _RVS and 'class="vsum"' not in t:
        box='<div class="vsum"><h3>Samlet set</h3>'+''.join('<p>%s</p>'%p for p in _RVS[m.group(1)])+'</div>'
        t=re.sub(r'(<section id="vurdering"[^>]*>.*?)(</section>)',lambda mm:mm.group(1)+box+mm.group(2),t,count=1,flags=re.S)
    return t
