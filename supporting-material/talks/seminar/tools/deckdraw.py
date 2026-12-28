"""Drawing helpers for seminar.pptx: native PowerPoint shapes, Morph runs, install.

Saved 2026-12-22 from the scripts that built slide 14, for the other drawings.
This is a library, not a deck generator: seminar.pptx stays the master.

    from deckdraw import *
    s = S('Title', '13a', 'Speaker notes'); s.poly(...); s.clicks([...])
    install('seminar.pptx', 'copy.pptx', {'13': [s, ...]})

`install` finds the slides of a design id by the tag in the footer, replaces
their drawing, title and notes, and adds slides when the run needs more. It
writes a new file and leaves every other slide byte for byte as it was. Close
the deck in PowerPoint before installing into the master.

Rules (see ../README.md): lengths in inches; theme colors only; moving shapes
share a name that starts with "!!"; straight lines that turn are thin bars;
areas that change shape under Morph have opaque fills; a freeform keeps its
number of points in every state.
"""
import re
import zipfile
from xml.sax.saxutils import escape

import numpy as np
from lxml import etree
from scipy.interpolate import CubicSpline

E=lambda v:int(round(v*914400))
NSX='xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:a14="http://schemas.microsoft.com/office/drawing/2010/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'

# A color is a theme name ('accent3'), a darkened one ('accent3*16', 16 % of
# the luminance, opaque) or GREEN, the lighter green of the local tilts.
GREEN='accent1+'
def scheme(c,al=None):
    alpha=f'<a:alpha val="{int(al*1000)}"/>' if al is not None else ''
    if c==GREEN: return f'<a:schemeClr val="accent1"><a:lumMod val="80000"/><a:lumOff val="20000"/>{alpha}</a:schemeClr>'
    c,_,m=c.partition('*'); mod=f'<a:lumMod val="{int(float(m)*1000)}"/>' if m else ''
    return f'<a:schemeClr val="{c}">{mod}{alpha}</a:schemeClr>'

class S:
    def __init__(s,title,tag,notes,pics=()):
        s.t,s.tag,s.notes,s.pics=title,tag,notes,list(pics); s.b=[]; s.id=10; s.ids={}; s.timing=''
    def nid(s,name): s.id+=1; s.ids[name]=s.id; return s.id
    def fill(s,c,al=None):
        if c is None: return '<a:noFill/>'
        return f'<a:solidFill>{scheme(c,al)}</a:solidFill>'
    def line(s,c,w,dash=None,al=None,tail=False):
        if c is None: return '<a:ln><a:noFill/></a:ln>'
        return f'<a:ln w="{int(w*12700)}" cap="rnd">{s.fill(c,al)}'+(f'<a:prstDash val="{dash}"/>' if dash else '')+'<a:round/>'+('<a:tailEnd type="triangle"/>' if tail else '')+'</a:ln>'
    def poly(s,name,pts,fill=None,fal=None,lc=None,lw=1,closed=False,dash=None,lal=None,arrow=False,descr='',box=None):
        # box (x, y, w, h): a frame larger than the drawing. Morph scales the frame, so a
        # curve that bends between two states needs the same frame in both, or it swells.
        P=np.array(pts,float); x0,y0=P.min(0); w,h=np.maximum(P.max(0)-P.min(0),1e-4)
        if box: x0,y0,w,h=box
        q=[(E(x-x0),E(y-y0)) for x,y in P]
        path=f'<a:moveTo><a:pt x="{q[0][0]}" y="{q[0][1]}"/></a:moveTo>'+''.join(f'<a:lnTo><a:pt x="{a}" y="{b}"/></a:lnTo>' for a,b in q[1:])+('<a:close/>' if closed else '')
        s.b.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{s.nid(name)}" name="{name}" descr="{escape(descr)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{E(x0)}" y="{E(y0)}"/><a:ext cx="{E(w)}" cy="{E(h)}"/></a:xfrm><a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="{E(w)}" h="{E(h)}"{"" if fill else " fill=\"none\""}>{path}</a:path></a:pathLst></a:custGeom>{s.fill(fill,fal)}{s.line(lc,lw,dash,lal,arrow)}</p:spPr></p:sp>')
    def prst(s,name,g,x,y,w,h,fill=None,fal=None,lc=None,lw=1,dash=None,raw=None,adj=''):
        s.b.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{s.nid(name)}" name="{name}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{E(x)}" y="{E(y)}"/><a:ext cx="{E(w)}" cy="{E(h)}"/></a:xfrm><a:prstGeom prst="{g}"><a:avLst>{adj}</a:avLst></a:prstGeom>{raw or s.fill(fill,fal)}{s.line(lc,lw,dash)}</p:spPr></p:sp>')
    def bar(s,name,p,q,t,c,al=None):
        """a straight piece as a rotated thin bar, so Morph turns it instead of stretching it"""
        (x1,y1),(x2,y2)=p,q; L=float(np.hypot(x2-x1,y2-y1)); rot=-np.degrees(np.arctan2(x2-x1,y2-y1))%360; cx,cy=(x1+x2)/2,(y1+y2)/2
        s.prst(name,'roundRect',cx-t/2,cy-L/2,t,L,fill=c,fal=al,adj='<a:gd name="adj" fmla="val 50000"/>')
        s.b[-1]=s.b[-1].replace('<a:xfrm>',f'<a:xfrm rot="{int(rot*60000)}">')
    def spot(s,name,x,y,d,a=100):
        g=lambda p,al:f'<a:gs pos="{p*1000}"><a:schemeClr val="tx1"><a:alpha val="{int(al*a*10)}"/></a:schemeClr></a:gs>'
        s.prst(name,'ellipse',x-d/2,y-d/2,d,d,raw=f'<a:gradFill rotWithShape="1"><a:gsLst>{g(0,100)}{g(35,85)}{g(65,30)}{g(100,0)}</a:gsLst><a:path path="circle"><a:fillToRect l="50000" t="50000" r="50000" b="50000"/></a:path></a:gradFill>')
    def text(s,name,x,y,w,h,runs,sz=16,al='l',anchor='t'):
        if isinstance(runs,str): runs=[[(runs,'tx1',False)]]
        ps=''.join(f'<a:p><a:pPr algn="{al}"/>'+''.join(f'<a:r><a:rPr lang="en-US" sz="{int(sz*100)}"{" b=\"1\"" if b else ""} dirty="0">{s.fill(c)}</a:rPr><a:t>{escape(t)}</a:t></a:r>' for t,c,b in p)+'</a:p>' for p in runs)
        s.b.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{s.nid(name)}" name="{name}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{E(x)}" y="{E(y)}"/><a:ext cx="{E(w)}" cy="{E(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="{anchor}"/><a:lstStyle/>{ps}</p:txBody></p:sp>')
    def pic(s,name,rid,x,y,w,descr):
        s.b.append(f'<p:pic><p:nvPicPr><p:cNvPr id="{s.nid(name)}" name="{name}" descr="{escape(descr)}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="{E(x)}" y="{E(y)}"/><a:ext cx="{E(w)}" cy="{E(w)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')
    def eq(s,name,x,y,w,h,parts,fallback,sz=28,al='ctr'):
        """native equation; parts: (text, color, kind), kind 'i' italic, 't' upright, 'sup' raised on the part before"""
        rp=lambda c,k:f'<a:rPr lang="en-US" sz="{sz*100}" i="{0 if k=="t" else 1}" dirty="0">{s.fill(c)}<a:latin typeface="Cambria Math"/></a:rPr>'
        run=lambda t,c,k:f'<m:r>{"<m:rPr><m:nor/></m:rPr>" if k=="t" else ""}{rp(c,k)}<m:t xml:space="preserve">{escape(t)}</m:t></m:r>'
        out=[]
        for t,c,k in parts:
            if k=='sup': out[-1]=f'<m:sSup><m:sSupPr><m:ctrlPr>{rp("tx1","i")}</m:ctrlPr></m:sSupPr><m:e>{out[-1]}</m:e><m:sup>{run(t,c,"i")}</m:sup></m:sSup>'
            else: out.append(run(t,c,k))
        i=s.nid(name); jc={'ctr':'center','l':'left'}[al]
        sp=lambda body:f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{name}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{E(x)}" y="{E(y)}"/><a:ext cx="{E(w)}" cy="{E(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="ctr"/><a:lstStyle/><a:p><a:pPr algn="{al}"/>{body}</a:p></p:txBody></p:sp>'
        native=f'<a14:m><m:oMathPara><m:oMathParaPr><m:jc m:val="{jc}"/></m:oMathParaPr><m:oMath>{"".join(out)}</m:oMath></m:oMathPara></a14:m>'
        plain=f'<a:r><a:rPr lang="en-US" sz="{sz*100}"/><a:t>{escape(fallback)}</a:t></a:r>'
        s.b.append(f'<mc:AlternateContent><mc:Choice Requires="a14">{sp(native)}</mc:Choice><mc:Fallback>{sp(plain)}</mc:Fallback></mc:AlternateContent>')
    def group(s,name,start):
        """put the shapes added since len(s.b) == start into one group, so one effect moves them together"""
        box=[]
        for x in s.b[start:]:
            m=re.search(r'<a:off x="(-?\d+)" y="(-?\d+)"/><a:ext cx="(\d+)" cy="(\d+)"/>',x); box.append([int(v) for v in m.groups()])
        q=np.array(box); x0,y0=q[:,:2].min(0); w,h=(q[:,:2]+q[:,2:]).max(0)-(x0,y0)
        g=f'<p:grpSp><p:nvGrpSpPr><p:cNvPr id="{s.nid(name)}" name="{name}"/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="{x0}" y="{y0}"/><a:ext cx="{w}" cy="{h}"/><a:chOff x="{x0}" y="{y0}"/><a:chExt cx="{w}" cy="{h}"/></a:xfrm></p:grpSpPr>'
        s.b[start:]=[g+''.join(s.b[start:])+'</p:grpSp>']
    # ----- timing: clicks = list of clicks; click = list of (delay_ms, name, 'fade'|'wipe'|'in'|'out'); 'wipe' runs top to bottom
    def clicks(s,cl):
        c=[2]
        def n(): c[0]+=1; return c[0]
        out=''; bld=set()
        for click in cl:
            inner=''
            for j,(d,name,k) in enumerate(click):
                sid=s.ids[name]; cls,pid=('exit',1) if k=='out' else ('entr',{'fade':10,'wipe':22}.get(k,1))
                a,b,e=n(),n(),n()
                vis='hidden' if k=='out' else 'visible'
                eff=f'<p:animEffect transition="in" filter="{"wipe(up)" if k=="wipe" else "fade"}"><p:cBhvr><p:cTn id="{n()}" dur="600"/><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cBhvr></p:animEffect>' if k in('fade','wipe') else ''
                inner+=f'<p:par><p:cTn id="{a}" presetID="{pid}" presetClass="{cls}" presetSubtype="{1 if k=="wipe" else 0}" fill="hold" nodeType="{"clickEffect" if j==0 else "withEffect"}"><p:stCondLst><p:cond delay="{d}"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="{b}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="{vis}"/></p:to></p:set>{eff}</p:childTnLst></p:cTn></p:par>'
            out+=f'<p:par><p:cTn id="{n()}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{n()}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        s.timing=f'<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{out}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'

def lens(x,yc,h,t):
    y=np.linspace(-1,1,25); b=t*(1-y**2)
    return [(x+q,yc+h/2*v) for q,v in zip(b,y)]+[(x-q,yc+h/2*v) for q,v in zip(b[::-1],y[::-1])]


# ---------- one column of the 7 x 7 views, as on 14c: wave, local tilts, lenses, views
N=7
SW=0.64                       # height of one piece of the wave
SL=0.62                       # drawn slope of a piece for the largest shift
R=.19                         # largest shift of a bead in its view
XF,XG,XL,XT,TW,BD=1.33,2.55,3.5,5.8,.58,.21   # leading wave, tilts, lenses, views; view and bead size
Y0=1.4                        # top of the column on slide 14
# shift of each view, top to bottom, + = down, in units of the largest; each is
# the mean slope of the drawn wave over its lens
EMITTER_1=np.array([0.45,-0.55,-1.0,0.0,0.85,0.35,-0.7])      # slides 4, 13, 14, 16
EMITTER_2=np.array([-0.85,0.0,0.75,0.35,0.45,-0.3,-0.3])       # slides 4, 16; unlike emitter 1 and unlike defocus
DEFOCUS=np.linspace(1,-1,N)                                   # backup B11 (former slide 15), emitter too far from the objective
class Wave:
    """the wave whose mean slope over lens k gives shift sh[k]; x(y) with y from the top of the column"""
    def __init__(w,sh,stretch=1):
        w.sh=np.asarray(sh,float); w.sl=-SL*stretch*w.sh
        w.y=SW*np.arange(N+1); x=np.concatenate([[0],np.cumsum(w.sl*SW)]); w.off=x.mean(); w.x=x-w.off
        w.f=CubicSpline(w.y,w.x); w.c=(w.y[:-1]+w.y[1:])/2
    def line(w,x,y0,n=120):
        t=np.linspace(0,w.y[-1],n); return list(zip(x+w.f(t),y0+t))

def view(s,k,x,yc,w=TW):
    s.prst(f'!!view-{k}','rect',x-w/2,yc-w/2,w,w,fill='bg2',lc='accent4',lw=1)
    s.poly(f'!!cross-h-{k}',[(x-w/2,yc),(x+w/2,yc)],lc='accent4',lw=.75,dash='sysDash',lal=70)
    s.poly(f'!!cross-v-{k}',[(x,yc-w/2),(x,yc+w/2)],lc='accent4',lw=.75,dash='sysDash',lal=70)

def column(s,sh,dx=0,y0=Y0,col='accent3',labels=True,bends=False):
    """the drawing of 14c for the shifts sh, moved right by dx; col is the color of the wave;
    bends: the wave changes shape under Morph, so its frame is fixed"""
    w=Wave(sh); yc=y0+w.c; h=SW-.03; xg,xl,xt=dx+XG,dx+XL,dx+XT
    for k in range(N):
        a=w.sl[k]*h/2; t,b=yc[k]-h/2,yc[k]+h/2
        s.poly(f'!!beam-in-{k}',[(xg-a,t),(xl,t),(xl,b),(xg+a,b)],fill=col+'*16',closed=True)
        s.poly(f'!!beam-out-{k}',[(xl,t),(xt-TW/2,yc[k]+w.sh[k]*R),(xl,b)],fill=col+'*26',closed=True)
    s.poly('!!ideal',[(xg,y0-.05),(xg,y0+w.y[-1]+.05)],lc='accent4',lw=1.5,dash='dash')
    for i in range(N+1): s.poly(f'!!cut-{i}',[(dx+XF+w.x[i]+.07,y0+w.y[i]),(xg-.24,y0+w.y[i])],lc='accent4',lw=1,dash='sysDot')
    for name,x,m,lw in(('-back-2',.44,'*35',2.25),('-back-1',.22,'*60',2.25),('',0,'',3.5)):
        s.poly('!!wave'+name,w.line(dx+XF-x,y0),lc=col+m,lw=lw,box=(dx+XF-x-.6,y0,1.2,w.y[-1]) if bends else None)
    for k in range(N):
        a=w.sl[k]*SW/2
        s.bar(f'!!fit-{k}',(xg-a,yc[k]-SW/2),(xg+a,yc[k]+SW/2),.06,GREEN)
        s.poly(f'!!lens-{k}',lens(xl,yc[k],h,.09),fill='accent5',fal=45,lc='accent5',lw=1,closed=True)
        view(s,k,xt,yc[k]); s.spot(f'!!bead-{k}',xt,yc[k]+w.sh[k]*R,BD)
    if labels:
        for x,t,c in((dx+XF-.2,'wave',col),(xg,'local tilts',GREEN),(xl,'lenses','accent5'),(xt,'views','accent5')):
            s.text('label-'+t.split()[-1],x-.7,y0+4.55,1.4,.3,[[(t,c,False)]],14,'ctr')

# ---------- package
FADE='<p:transition spd="med"><p:fade/></p:transition>'
def morph(ms=2000):
    return f'<mc:AlternateContent><mc:Choice xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159"><p:transition spd="slow" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" p14:dur="{ms}"><p159:morph option="byObject"/></p:transition></mc:Choice><mc:Fallback><p:transition spd="slow"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>'

def install(src,dst,runs):
    """runs: {'13': [state, ...]}; a state may set .transition (default: fade in, then Morph)"""
    z=zipfile.ZipFile(src); f={n:z.read(n) for n in z.namelist()}; order=z.namelist()
    T=lambda n:f[n].decode('utf8')
    def put(n,b):
        if n not in f: order.append(n)
        f[n]=b if isinstance(b,bytes) else b.encode('utf8')
    relid=lambda rels:{re.search(r'Target="([^"]+)"',r)[1]:re.search(r'\bId="([^"]+)"',r)[1] for r in re.findall(r'<Relationship [^>]*>',rels)}
    P,PR,CT='ppt/presentation.xml','ppt/_rels/presentation.xml.rels','[Content_Types].xml'
    for did,states in runs.items():
        rid=relid(T(PR)); at={v:k for k,v in rid.items()}
        ids=re.findall(r'<p:sldId id="(\d+)" r:id="(\w+)"/>',T(P))
        tag=lambda n:(re.findall(r'<a:t>\s*([0-9]+[a-z]?|B[0-9]+[a-z]?)\s+·\s',T(n)) or [''])[0]
        have=[(i,r,'ppt/'+at[r]) for i,r in ids if re.fullmatch(did+'[a-z]?',tag('ppt/'+at[r]))]
        assert have and len(have)<=len(states),(did,have)
        base=T(have[0][2]); brel=T(have[0][2].replace('slides/','slides/_rels/')+'.rels')
        head=[x for x in re.findall(r'<p:sp>.*?</p:sp>',base,re.S) if '<p:ph' in x]; assert len(head)==2,did
        root=re.sub(r'<p:sld [^>]*>',f'<p:sld {NSX}>',base[:base.index('<p:sp>')])
        nname='ppt/notesSlides/'+re.search(r'notesSlides/(notesSlide\d+\.xml)',brel)[1]; bn=T(nname); bnr=T(nname.replace('notesSlides/','notesSlides/_rels/')+'.rels')
        last=have[-1]
        for i,s in enumerate(states):
            if i<len(have): sn=have[i][2]
            else:
                num=1+max(int(x) for n in order for x in re.findall(r'^ppt/(?:slides/slide|notesSlides/notesSlide)(\d+)\.xml$',n)); sn=f'ppt/slides/slide{num}.xml'; nn=f'ppt/notesSlides/notesSlide{num}.xml'
                nid=1+max(int(x) for x in re.findall(r'<p:sldId id="(\d+)"',T(P))); nr='rId%d'%(1+max(int(x) for x in re.findall(r'\bId="rId(\d+)"',T(PR))))
                put(CT,T(CT).replace('</Types>',f'<Override PartName="/{sn}" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/><Override PartName="/{nn}" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"/></Types>'))
                put(PR,T(PR).replace('</Relationships>',f'<Relationship Id="{nr}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{num}.xml"/></Relationships>'))
                p=T(P); o=f'<p:sldId id="{last[0]}" r:id="{last[1]}"/>'; o2=f'<p14:sldId id="{last[0]}"/>'; assert p.count(o)==1 and p.count(o2)==1
                put(P,p.replace(o,o+f'<p:sldId id="{nid}" r:id="{nr}"/>').replace(o2,o2+f'<p14:sldId id="{nid}"/>')); last=(str(nid),nr)
                put(sn.replace('slides/','slides/_rels/')+'.rels',re.sub(r'notesSlide\d+\.xml',f'notesSlide{num}.xml',brel))
                put(nn.replace('notesSlides/','notesSlides/_rels/')+'.rels',re.sub(r'slides/slide\d+\.xml',f'slides/slide{num}.xml',bnr)); put(nn,bn)
            hd=re.sub(r'(<a:t>).*?(</a:t>)',lambda m:m[1]+escape(s.t)+m[2],head[0],count=1,flags=re.S)
            ft,k=re.subn(r'(<a:t>\s*)'+did+r'[a-z]?(\s+·)',lambda m:m[1]+s.tag+m[2],head[1]); assert k==1 and len(re.findall('<a:t>',head[0]))==1
            tr=getattr(s,'transition',None) or (FADE if i==0 else morph())
            xml=re.sub(r'<p:cSld name="[^"]*"',f'<p:cSld name="Slide {s.tag}"',root)+hd+ft+''.join(s.b)+'</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>'+tr+s.timing+'</p:sld>'
            shapes=re.sub(r'<mc:Fallback>.*?</mc:Fallback>','',xml,flags=re.S); q=re.findall(r'<p:cNvPr id="(\d+)"',shapes); assert len(q)==len(set(q)),s.tag
            put(sn,xml)
            nn='ppt/notesSlides/'+re.search(r'notesSlides/(notesSlide\d+\.xml)',T(sn.replace('slides/','slides/_rels/')+'.rels'))[1]
            paras=''.join(f'<a:p><a:r><a:rPr lang="en-US" dirty="0"/><a:t>{escape(l)}</a:t></a:r></a:p>' for l in s.notes.split('\n'))
            nx,k=re.subn(r'(<p:ph type="body"(?:(?!</p:sp>).)*?<a:lstStyle/>).*?(</p:txBody>)',lambda m:m[1]+paras+m[2],T(nn),count=1,flags=re.S); assert k==1
            if i>=len(have): nx=re.sub(r'(creationId [^>]*val=")\d+',lambda m:m[1]+str(1500000000+num*7919),nx)
            put(nn,nx)
    with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as o:
        for n in order:
            if n.endswith(('.xml','.rels')): etree.fromstring(f[n])
            o.writestr(n,f[n])
