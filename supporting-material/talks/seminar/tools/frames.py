"""Slides 5, 7, 27 and 29 of seminar.pptx, on top of deckdraw.py and lightpath.py.

A library, not a generator: seminar.pptx stays the master, and running a
drawing again over its slide discards edits made there in PowerPoint.

    from frames import *
    build('seminar.pptx', 'copy.pptx', notes)          # notes: {'5a': text, '5b': text, ...}
    build('seminar.pptx', 'copy.pptx', notes, ['7'])   # one design slide only

The images of 5b are those of slide 2 and are taken from the deck itself. The blur
of 5a is computed: after installing slide 5, link it with
scene.add_media('copy.pptx', {'5a': {'rIdBlur1': lightpath.blur_1()}}).
"""
import os
import re
import zipfile

from deckdraw import *
from lightpath import P, label, sample, BLUE, ORANGE, GRAY

YEL,GRN,DIM='accent6','accent1','accent4'

class F(P):
    """P with pictures of slide 2, native tables and longer wipes"""
    def __init__(s,title,tag,notes): super().__init__(title,tag,notes); s.files=[]
    def pic2(s,name,src,x,y,w,h,descr,lc=None,lw=1.5):
        """src: name of a picture on slide 2"""
        if src not in s.files: s.files.append(src)
        s.b.append(f'<p:pic><p:nvPicPr><p:cNvPr id="{s.nid(name)}" name="{name}" descr="{escape(descr)}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="rIdImg{s.files.index(src)+1}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="{E(x)}" y="{E(y)}"/><a:ext cx="{E(w)}" cy="{E(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>{s.line(lc,lw)}</p:spPr></p:pic>')
    def table(s,name,x,y,widths,h,cells,head=False,cover=False):
        """one native row; cells: (text, color, bold, size). A row of its own, so that it can fade in;
        cover: black cells, for a row that is wiped over another one"""
        ln=lambda k:f'<a:{k} w="12700"><a:solidFill>{scheme(DIM+"*55")}</a:solidFill></a:{k}>'
        tc=''
        for i,(t,c,b,sz) in enumerate(cells):
            sym='<a:latin typeface="Segoe UI Symbol"/><a:ea typeface="Segoe UI Symbol"/>' if t in '✓✗○' and t else ''
            rp=f'lang="en-US" sz="{sz*100}" b="{int(b)}" dirty="0"'
            run=f'<a:r><a:rPr {rp}>{s.fill(c)}{sym}</a:rPr><a:t>{escape(t)}</a:t></a:r>' if t else f'<a:endParaRPr {rp}/>'
            fill=s.fill('bg2') if head and i else s.fill('bg1') if cover else '<a:noFill/>'
            tc+=f'<a:tc><a:txBody><a:bodyPr/><a:lstStyle/><a:p><a:pPr marL="0" indent="0" algn="{"l" if i==0 else "ctr"}"><a:buNone/></a:pPr>{run}</a:p></a:txBody><a:tcPr anchor="ctr">{"".join(ln(k) for k in("lnL","lnR","lnT","lnB"))}{fill}</a:tcPr></a:tc>'
        s.b.append(f'<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="{s.nid(name)}" name="{name}"/><p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr><p:nvPr/></p:nvGraphicFramePr><p:xfrm><a:off x="{E(x)}" y="{E(y)}"/><a:ext cx="{E(sum(widths))}" cy="{E(h)}"/></p:xfrm><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table"><a:tbl><a:tblPr/><a:tblGrid>{"".join(f"<a:gridCol w=\"{E(w)}\"/>" for w in widths)}</a:tblGrid><a:tr h="{E(h)}">{tc}</a:tr></a:tbl></a:graphicData></a:graphic></p:graphicFrame>')
    def slow(s,name,ms):
        """a longer wipe for one shape"""
        t=f'spid="{s.ids[name]}"'; s.timing,k=re.subn(r'(<p:animEffect transition="in" filter="wipe[^>]*><p:cBhvr><p:cTn id="\d+" dur=")\d+("/><p:tgtEl><p:spTgt '+t+')',rf'\g<1>{ms}\2',s.timing); assert k==1

# ---------- 29a and 29b: the sample with seven planes across the depth
# (plane 0-6, height 0-1, place across the page 0-1) of each bead
BEADS=[(0,.22,.30),(1,.70,.62),(1,.40,.80),(2,.14,.55),(3,.52,.28),(3,.86,.74),(4,.30,.45),(5,.66,.70),(6,.44,.22),(6,.82,.50)]
def planes(s,x,y,w,h,pre,d=.26,lw=1.25):
    """box, dashed planes, beads; returns the x of each plane"""
    s.prst(pre+'-sample','roundRect',x,y,w,h,fill='bg2',lc=DIM,lw=1.25,adj='<a:gd name="adj" fmla="val 3000"/>')
    px=[x+w*(.1+.8*k/6) for k in range(7)]; a,b=y+h*.05,y+h*.95
    for k,q in enumerate(px): s.poly(f'{pre}-plane-{k}',[(q,a),(q,b)],lc=DIM,lw=lw,dash='dash')
    for i,(k,v,_) in enumerate(BEADS): s.spot(f'{pre}-bead-{i}',px[k],a+(b-a)*v,d)
    return px,a,b
def image(s,name,x,y,q,k=None,lc=DIM,faint=True):
    """what the camera sees with plane k in focus; k None: every bead sharp; faint: also the blurred beads one plane away"""
    n0=len(s.b); s.prst(name+'-frame','rect',x,y,q,q,fill='bg1',lc=lc,lw=1.25)
    for i,(p,v,u) in enumerate(BEADS):
        off=0 if k is None else abs(p-k)
        if off<=(1 if faint else 0): s.spot(f'{name}-bead-{i}',x+q*u,y+q*(.08+.84*v),q*(.13 if off==0 else .30),100 if off==0 else 26)
    s.group(name,n0)

# ---------- 5: deconvolution
def slide5(notes):
    s=F('The image of one point: the point spread function (PSF)','5a',notes['5a']); q,y=2.7,1.75; xa,xb=1.6,9.0; yc=y+q/2
    s.prst('5-point','rect',xa,y,q,q,fill='bg2',lc=DIM,lw=1.5); s.spot('5-point-bead',xa+q/2,yc,.42)
    s.prst('5-blur','rect',xb,y,q,q,fill='bg2',lc=DIM,lw=1.5)
    s.pic('5-blur-image','rIdBlur1',xb,y,q,'Computed image of one point through the sample: a blur')
    s.text('5-t-point',xa,y+q+.12,q,.4,[[('one point','tx1',True)]],20,'ctr')
    s.text('5-t-psf',xb-.6,y+q+.12,q+1.2,.4,[[('its image: ','tx1',False),('the PSF','tx1',True)]],20,'ctr')
    s.prst('5-go','rightArrow',xa+q+.45,yc-.5,xb-xa-q-.9,.42,fill=DIM)
    s.text('5-t-go',xa+q+.3,yc-.98,xb-xa-q-.6,.4,[[('microscope and sample',GRAY,False)]],18,'ctr')
    s.prst('5-back','leftArrow',xa+q+.45,yc+.15,xb-xa-q-.9,.42,fill=YEL)
    s.text('5-t-back',xa+q+.3,yc+.68,xb-xa-q-.6,.4,[[('software',YEL,True)]],18,'ctr')
    s.text('5-t-known',1.6,5.55,10.1,.5,[[('Deconvolution: ',YEL,True),('if the PSF is known, software can undo the blur','tx1',False)]],24,'ctr')
    s.clicks([[(0,'5-back','fade'),(0,'5-t-back','fade'),(300,'5-t-known','fade')]]); s.transition=FADE
    r=F('Deconvolution needs a PSF for every region','5b',notes['5b'])
    X,Y,W,H=.6,1.639,2.931,5.194; Z=2.528; ZX=4.15
    r.text('5-label',X,1.3,6,.3,[[('Normal camera, through the gel','tx1',False)]],16)
    r.pic2('5-image','2-image-conventional',X,Y,W,H,'Conventional image of the beads through the gel, as on slide 2',DIM,.75)
    for n,yz,box,t in(('arcs',Y,BOX['arcs'],'an arc here'),('streaks',4.306,BOX['streaks'],'a streak there')):
        n0=len(r.b); r.prst(f'5-box-{n}-line','rect',*box,lc=YEL,lw=1.75); r.group(f'5-box-{n}',n0)
        r.pic2(f'5-zoom-{n}',f'2-zoom-conventional-{n}',ZX,yz,Z,Z,f'Zoom: beads blurred into {n}',YEL)
        r.text(f'5-t-{n}',ZX+Z+.3,yz+.9,3.5,.7,[[(t,YEL,True)]],22)
    n0=len(r.b); c,rw=4,7
    for i in range(1,c): r.poly(f'5-v{i}',[(X+W*i/c,Y),(X+W*i/c,Y+H)],lc=GRAY,lw=1)
    for j in range(1,rw): r.poly(f'5-h{j}',[(X,Y+H*j/rw),(X+W,Y+H*j/rw)],lc=GRAY,lw=1)
    for j in range(rw):
        for i in range(c): r.text(f'5-q-{j}{i}',X+W*i/c,Y+H*j/rw,W/c,H/rw,[[('?','tx1',True)]],24,'ctr','ctr')
    r.group('5-grid',n0)
    r.text('5-t-every',9.45,3.35,3.3,1.8,[[('A PSF for',"tx1",True)],[('every region,','tx1',True)],[('and none is known','tx1',False)],[('in advance','tx1',False)]],22)
    r.clicks([[(0,'5-box-arcs','fade'),(0,'5-zoom-arcs','fade'),(0,'5-t-arcs','fade'),(900,'5-box-streaks','fade'),(900,'5-zoom-streaks','fade'),(900,'5-t-streaks','fade')],
              [(0,'5-box-arcs','outfade'),(0,'5-box-streaks','outfade'),(300,'5-grid','fade'),(300,'5-t-every','fade')]]); r.transition=FADE
    return [s,r]

# ---------- 7 and 27c: the requirements
TX,TY,TW_,RH=.6,1.55,[2.4,1.75,2.9,2.35,2.73],.86
def header(s,h=RH): s.table('table-head',TX,TY,TW_,h,[('','tx1',False,18)]+[(t,'tx1',True,18) for t in('One capture','Aberration found from the capture itself','No active hardware','Correction varies across the image')],head=True)
def row(s,name,i,head,marks,col='tx1',h=RH,cover=False):
    c={'✓':GRN,'✗':GRAY,'○':YEL}
    s.table(name,TX,TY+h*(i+1),TW_,h,[(head,col,True,20)]+[(m,c.get(m,'tx1'),m in c,30 if m in c else 17) for m in marks],cover=cover)
METHODS=(('row-deconvolution','Deconvolution',('✓','needs a known PSF','✓','needs a PSF per region')),('row-ao','Adaptive optics',('✗','measured separately','✗','one region at a time')))
def slide7(notes):
    s=F('What we want: all four at once','7',notes['7']); h=1.08; header(s,h)
    for i,m in enumerate(METHODS): row(s,m[0],i,*m[1:],h=h)
    row(s,'row-want',2,'What we want','○○○○',YEL,h)
    s.text('7-t-price',.6,6.2,12.1,.45,[[('The price, with a light field: ',YEL,True),('coarser resolution','tx1',False)]],22)
    s.clicks([[(0,n,'fade')] for n in('row-deconvolution','row-ao','row-want','7-t-price')]); s.transition=FADE
    return [s]

# ---------- 27: discussion
def slide27(notes):
    out=[]; XG_=1.24; XB,YB,D,TAN=1.45,3.75,1.0,.45; XE=5.75; EM=((YB-D/2,BLUE),(YB+D/2,ORANGE)); T_=np.linspace(0,1,121); XS=4.75
    def dents(f,amp): f=f-f.mean(); return f*amp/np.abs(f).max()
    bumpy=[dents(Wave(e).f(T_*SW*N),.27) for e in(EMITTER_1,EMITTER_2)]
    smooth=[dents(np.sin(2*np.pi*(T_*.95-p)),.24) for p in(.05,.075)]
    for tag in('27a','27b'):
        gel=tag=='27a'; s=F('Discussion: under the gel, nearby beads share their dents' if gel else 'Discussion: in tissue, each bead gets its own dents',tag,notes[tag])
        dome=lambda t:XS-.75*((t-YB)/2.35)**2
        yy=np.linspace(YB-2.35,YB+2.35,60)
        if gel: s.poly('27-gel',[(XG_,yy[0])]+[(dome(t),t) for t in yy]+[(XG_,yy[-1])],fill='bg2',closed=True)
        else:
            s.prst('27-tissue','roundRect',XB+.05,YB-2.35,1.12,4.7,fill='bg2',lc=DIM,lw=1.25,adj='<a:gd name="adj" fmla="val 6000"/>')
            for i,(u,v,w,h,r_) in enumerate(((.33,.06,.42,.24,20),(.72,.15,.36,.22,-15),(.30,.25,.34,.26,5),(.74,.33,.38,.24,25),(.34,.43,.40,.22,-10),(.72,.52,.34,.28,0),(.32,.62,.38,.24,15),(.73,.71,.40,.22,-20),(.33,.81,.36,.26,10),(.70,.91,.42,.22,-5))):
                s.prst(f'27-region-{i}','ellipse',XB+.12+1.05*u-w/2,YB-2.35+4.7*v-h/2,w,h,fill='accent4*42'); s.b[-1]=s.b[-1].replace('<a:xfrm>',f'<a:xfrm rot="{int(r_%360*60000)}">')
        for i,(y,c) in enumerate(EM): s.poly(f'!!light-{i}',[(XB,y),(XE,y-(XE-XB)*TAN),(XE,y+(XE-XB)*TAN)],fill=c,fal=20,closed=True)
        if gel: s.poly('27-surface',[(dome(t),t) for t in yy],lc=GRAY,lw=4)
        for i,(y,c) in enumerate(EM):
            xf=(XS if gel else XB+.85); hw=(xf-XB)*TAN; x=xf+(.17 if gel else .50)+.16*i
            s.bar(f'!!patch-{i}',(x,y-hw),(x,y+hw),.1,c); s.spot(f'!!bead-{i}',XB,y,.38)
        s.poly('27-slide',[(XG_,YB-2.35),(XG_,YB+2.35)],lc=GRAY,lw=4)
        label(s,'27-label-sample',3.0 if gel else XB+.65,6.2,'gel' if gel else 'tissue',GRAY,18,2.2)
        for i,c in enumerate((BLUE,ORANGE)):
            x=7.1+.95*i; w=(smooth if gel else bumpy)[i]; s.poly(f'!!wave-{i}',list(zip(x+w,YB-1.75+3.5*T_)),lc=c,lw=4,box=(x-.5,YB-1.75,1.0,3.5))
        label(s,'27-label-waves',7.58,6.2,'the two waves',GRAY,18,2.6)
        rows=[[('Gel drop','tx1',True)],[('one smooth surface,','tx1',False)],[('above the beads','tx1',False)],[('',"tx1",False)],[('Nearly the same dents:',"tx1",True)],[('global alignment',YEL,True)],[('does most of the work',YEL,True)]] if gel else \
             [[('Tissue','tx1',True)],[('uneven throughout,','tx1',False)],[('right on the beads','tx1',False)],[('',"tx1",False)],[('Different dents:',"tx1",True)],[('local refinement',GRN,True)],[('matters more',GRN,True)]]
        s.text('27-caption',9.3,2.3,3.45,3.2,rows,22)
        if gel: s.transition=FADE
        out.append(s)
    s=F('Discussion: all four, at a price','27c',notes['27c']); header(s)
    for i,m in enumerate(METHODS): row(s,m[0],i,*m[1:])
    row(s,'row-want',2,'What we want','○○○○',YEL); row(s,'row-this-work',2,'This work','✓✓✓✓',GRN,cover=True)
    s.text('27-t-price',.6,5.4,12.1,.45,[[('The price: ',YEL,True),('coarser resolution, that of a single view','tx1',False)]],22)
    s.text('27-t-limits',.6,6.05,12.1,.45,[[('The limits: ',YEL,True),('it corrects shifts only, and the scenes so far are flat','tx1',False)]],22)
    s.clicks([[(0,'row-this-work','right')],[(0,'27-t-price','fade'),(700,'27-t-limits','fade')]]); s.slow('row-this-work',1800); s.transition=FADE; out.append(s)
    return out

# ---------- 29: what's next
def dose(s,lit):
    """the row of seven units of light; lit: how many of them are drawn"""
    s.text('29-t-dose',5.35,5.86,3.1,.4,[[('Light on the sample:','tx1',False)]],20)
    for k in range(7): s.prst(f'29-dose-empty-{k}','rect',8.55+k*.42,5.92,.34,.3,lc=DIM,lw=1)
    for k in range(lit): s.prst(f'29-dose-{k}','rect',8.55+k*.42,5.92,.34,.3,fill=YEL)
def depth(s):
    """the sample of 29a and 29b, at the same place on both; a bar of light on each plane"""
    px,a,b=planes(s,.6,1.35,4.1,4.75,'29'); label(s,'29-label-depth',2.65,6.2,'depth  →',GRAY,16)
    for k,q in enumerate(px): s.prst(f'29-focus-{k}','roundRect',q-.05,a,.1,b-a,fill=YEL,fal=75)
def slide29(notes):
    s=F("What's next: 3D samples, scanned plane by plane today",'29a',notes['29a']); depth(s); Q,X,Y=1.62,5.35,1.35; T=650
    for k in range(7): image(s,f'29-image-{k}',X+(k%4)*(Q+.22),Y+(k//4)*(Q+.22),Q,k)
    s.text('29-t-images',5.35,5.25,7.3,.4,[[('One image per plane: ','tx1',True),('slow','tx1',False)]],22); dose(s,7); c=[]
    for k in range(7):
        c+=[(k*T,f'29-focus-{k}','fade'),(k*T+150,f'29-image-{k}','fade'),(k*T+150,f'29-dose-{k}','fade')]
        if k<6: c.append(((k+1)*T,f'29-focus-{k}','outfade'))
    s.clicks([c]); s.transition=FADE
    r=F("What's next: 3D samples from one capture",'29b',notes['29b']); depth(r); q=2.6; y=1.85
    r.text('29-h-focus',5.35,1.35,3,.4,[[('First: ',YEL,True),('all in focus','tx1',False)]],20); image(r,'29-all-focus',5.35,y,q,None,GRAY)
    r.prst('29-go','rightArrow',8.12,y+q/2-.18,.5,.36,fill=DIM); w=.9; g=.13; x0=8.8
    r.text('29-h-3d',x0,1.35,4,.4,[[('Then: ',YEL,True),('every plane in 3D','tx1',False)]],20)
    for k in range(7): image(r,f'29-plane-{k}',x0+(k%4)*(w+g),y+.33+(k//4)*(w+g),w,k,GRAY,False)
    r.text('29-t-one',5.35,5.25,7.3,.4,[[('One light-field capture: ','tx1',True),('all the planes at once','tx1',False)]],22); dose(r,1)
    r.clicks([[(0,f'29-focus-{k}','fade') for k in range(7)]+[(0,'29-t-one','fade'),(300,'29-dose-0','fade')],
              [(0,'29-h-focus','fade'),(0,'29-all-focus','fade')],
              [(0,'29-go','fade'),(300,'29-h-3d','fade')]+[(300,f'29-plane-{k}','fade') for k in range(7)]]); r.transition=FADE
    u=F("What's next: structured illumination",'29c',notes['29c']); q=3.0; y=1.75; x1,x2=.6,4.7; t=np.linspace(0,1,50)
    C=[(.08+.76*t,.30+.13*np.sin(5.2*t)),(.14+.72*t,.72-.30*t+.06*np.sin(7*t)),(.30+.55*t,.80+.07*np.sin(6*t))]
    for n,x in(('dense',x1),('striped',x2)):
        n0=len(u.b); u.prst(f'29-{n}','rect',x,y,q,q,fill='bg1',lc=GRAY,lw=1.25)
        for i,(a,v) in enumerate(C): u.poly(f'29-{n}-{i}',list(zip(x+q*a,y+q*v)),lc=GRAY,lw=14)
        if n=='striped':
            for k in range(6): u.prst(f'29-stripe-{k}','rect',x+.02+k*q/6,y+.02,q/6*.56,q-.04,fill='bg1')
            u.prst('29-striped-line','rect',x,y,q,q,lc=GRAY,lw=1.25)
        u.text(f'29-t-{n}',x,y+q+.1,q,.4,[[('a dense sample' if n=='dense' else 'lit by stripes',GRAY,False)]],18,'ctr')
        if n=='striped': u.group('29-stripes',n0)
    u.prst('29-go2','rightArrow',x1+q+.28,y+q/2-.2,.54,.4,fill=DIM)
    u.text('29-t-gain',8.35,2.0,4.4,2.4,[[('Separate pieces:','tx1',True)],[('easier to align','tx1',False)],[('','tx1',False)],[('One plane at a time:','tx1',True)],[('thin sections','tx1',False)]],22)
    u.text('29-t-price',.6,5.75,12.1,.45,[[('The price: ',YEL,True),('about nine captures instead of one','tx1',False)]],22)
    u.clicks([[(0,'29-go2','fade'),(200,'29-stripes','fade'),(700,'29-t-gain','fade')],[(0,'29-t-price','fade')]]); u.transition=FADE
    return [s,r,u]

BOX={}
IDS={'5':'5','7':'7(?![a-z])','27':'27','29':'29'}          # 7a is a slide of its own
def build(src,dst,notes,which=None):
    z=zipfile.ZipFile(src); rel={}; S2=next(n for n in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$',n) and b'"2-image-conventional"' in z.read(n))
    t=z.read(S2).decode(); rr=dict(re.findall(r'Id="(\w+)"[^>]*Target="\.\./(media/[^"]+)"',z.read(S2.replace('slides/','slides/_rels/')+'.rels').decode()))
    for n,r in re.findall(r'<p:pic>.*?name="([^"]+)".*?r:embed="(\w+)".*?</p:pic>',t,re.S): rel[n]=rr[r]
    for k in('arcs','streaks'):
        m=re.search(rf'name="[^"]*box-conventional-{k}[^"]*".*?<a:off x="(\d+)" y="(\d+)"/><a:ext cx="(\d+)" cy="(\d+)"/>',t,re.S); BOX[k]=[int(v)/914400 for v in m.groups()]
    z.close(); fn={'5':slide5,'7':slide7,'27':slide27,'29':slide29}; which=which or list(fn)
    runs={k:fn[k](notes) for k in which}; tmp=str(dst)+'.tmp'; install(src,tmp,{IDS[k]:v for k,v in runs.items()})
    z=zipfile.ZipFile(tmp); f={n:z.read(n) for n in z.namelist()}; order=z.namelist(); z.close(); os.remove(tmp)
    for st in runs.values():
        for s in st:
            if not s.files: continue
            n=next(n for n in order if re.match(r'ppt/slides/slide\d+\.xml$',n) and re.search(rf'<a:t>\s*{s.tag}\s+·',f[n].decode())); rn=n.replace('slides/','slides/_rels/')+'.rels'
            f[rn]=re.sub(r'<Relationship Id="rIdImg[^>]*/>','',f[rn].decode()).replace('</Relationships>',''.join(f'<Relationship Id="rIdImg{i+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../{rel[x]}"/>' for i,x in enumerate(s.files))+'</Relationships>').encode()
    with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as o:
        for n in order: o.writestr(n,f[n])
