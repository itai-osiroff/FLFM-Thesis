"""Slides 8, 9a, 13 and 16 of seminar.pptx, and the blurred image of 6c, on top of deckdraw.py and lightpath.py.

One drawing from left to right on all of them: the sample with its emitters, the
objective, the wave, the lens or the small lenses, the image or the views.

A library, not a generator: seminar.pptx stays the master, and running a
drawing again over its slide discards edits made there in PowerPoint.

    from scene import *
    build('seminar.pptx', 'copy.pptx', notes)               # notes: {'8a': text, ..., '16': text}
    build('seminar.pptx', 'copy.pptx', notes, ['13'])       # one design slide only
"""
import hashlib
import os
import re
import zipfile

from blur import SPAN, png
from deckdraw import *
from lightpath import P, label, sample, vlens, BLUE, ORANGE, GRAY

YEL,DIM,LF='accent6','accent4','accent1'
EMITTER_3=np.array([.65,.2,-.4,.7,-.15,-.75,-.25])          # slides 8 and 9a only; unlike emitters 1 and 2
SHIFTS=(EMITTER_1,EMITTER_2,EMITTER_3)
COL=(BLUE,ORANGE,GRAY); HEX=('1FA9D6','E8862A','C9D3DC')
H=SW*N; YC=Y0+H/2; h=SW-.03
SEEDS=(6,3,5)                                                # of blur.png, for emitters 1 to 3
TRAIN=((-.36,'*35',1.75),(-.18,'*60',1.75),(0,'',3))

class Q(P):
    """P with colored spots and pictures of its own"""
    def __init__(s,title,tag,notes): super().__init__(title,tag,notes); s.media={}
    def glow(s,name,x,y,d,c,a=100):
        """a spot with a white core and a halo in the color of its emitter"""
        g=lambda p,al,k:f'<a:gs pos="{p*1000}"><a:schemeClr val="{k}"><a:alpha val="{int(al*a*10)}"/></a:schemeClr></a:gs>'
        s.prst(name,'ellipse',x-d/2,y-d/2,d,d,raw=f'<a:gradFill rotWithShape="1"><a:gsLst>{g(0,100,"tx1")}{g(28,100,"tx1")}{g(52,85,c)}{g(72,40,c)}{g(100,0,c)}</a:gsLst><a:path path="circle"><a:fillToRect l="50000" t="50000" r="50000" b="50000"/></a:path></a:gradFill>')
    def image(s,name,data,x,y,w,descr):
        rid='rIdBlur%d'%(len(s.media)+1); s.media[rid]=data; s.pic(name,rid,x,y,w,descr)

def rounds(s,pre,x,y,c,rad=(.24,.35,.46),mod=('','*70','*45')):
    """the wave close to its emitter: still round"""
    t=np.linspace(-.85,.85,31)
    for j,(r,m) in enumerate(zip(rad,mod)): s.poly(f'{pre}-round-{j}',list(zip(x+r*np.cos(t),y+r*np.sin(t))),lc=c+m,lw=1.75)
def dented(s,pre,x,sh,c,k=.62,y0=Y0,dx=1.0,amp=None):
    """the wave after the sample, at x; its slope over lens i is the shift sh[i]; k: depth against slide 14"""
    w=Wave(sh); t=np.linspace(0,H,121); f=w.f(t)*k
    if amp: f=(f-(f.max()+f.min())/2)*amp/np.abs(f-(f.max()+f.min())/2).max()
    for j,(d,m,lw) in enumerate(TRAIN): s.poly(f'{pre}-{j}',list(zip(x+d*dx+f,y0+t)),lc=c+m,lw=lw,box=(x+d*dx-.4,y0,.8,H))      # one frame for bent and flat: see Morph in the README

# ---------- 8 and 9a: from a normal camera to the FLFM
XE,XO,XL_,XT_=1.0,3.0,6.6,8.9                              # emitters, objective, lenses, views
OFF=(-1.0,-.05,.8); SX,SW_,SH_=.6,1.65,4.0                  # emitters from the axis, + = down; sample box
SC,RV=.17,.05                                                # emitter spacing and largest shift in a view
ACROSS=(-.24,.24,-.10)                                       # place of each emitter across an image, in widths of the image
XW=(3.98,4.75,5.52)                                          # where each wave is drawn
def front(s,lit=(0,1,2),clear=False):
    """sample, emitters, light and objective, up to the lens; clear: a sample that does not dent the waves"""
    n0=len(s.b); sample(s,SX,YC-SH_/2,SW_,SH_)
    if clear: del s.b[n0+1:]
    for i,o in enumerate(OFF):
        if i in lit: s.poly(f'!!cone-{i}',[(XE,YC+o),(XO,Y0),(XO,Y0+H)],fill=COL[i],fal=12,closed=True)
    s.poly('!!beam',[(XO,Y0),(XL_,Y0),(XL_,Y0+H),(XO,Y0+H)],fill=BLUE+'*13',closed=True)
    vlens(s,'!!objective',XO,YC,H+.1,.2)
    for i,o in enumerate(OFF):
        if i in lit: rounds(s,f'!!e{i}',XE,YC+o,COL[i],(.24,.35),('','*60')); dented(s,f'!!wave-{i}',XW[i],SHIFTS[i]*(not clear),COL[i],amp=None if clear else .2,dx=.6)
        s.glow(f'!!emitter-{i}',XE,YC+o,.36,COL[i],100 if i in lit else 35)
    label(s,'label-sample',SX+SW_/2,5.95,'clear sample' if clear else 'sample'); label(s,'label-objective',XO,5.95,'objective')
def camera(s,xc,yc,q,lit):
    """the one image of the normal camera, upside down, each emitter with its own blur"""
    s.prst('!!camera','rect',xc-q/2,yc-q/2,q,q,fill='bg2',lc=GRAY,lw=1.5); w=q*.44
    for i in lit: s.image(f'!!blur-{i}',png(SHIFTS[i],SEEDS[i],HEX[i]),xc+ACROSS[i]*q-w/2,yc-OFF[i]*SC/TW*q-w/2,w,f'Computed image of emitter {i+1} through the sample: a blur of its own shape')
def small(s,k,name,x,yc,w=TW,rv=RV,d=.12):
    """view k: the whole scene, upside down; each emitter shifted by the slope of its own wave over this lens (rv=0: no dents)"""
    for i,o in enumerate(OFF): s.glow(f'{name}-{i}',x+ACROSS[i]*w,yc+(-o*SC+SHIFTS[i][k]*rv)*w/TW,d*w/TW,COL[i])
def views(s,parts,rv=RV):
    for k in range(N):
        y=Y0+(k+.5)*SW; a=len(s.b)
        for i,o in enumerate(OFF): s.poly(f'beam-out-{k}-{i}',[(XL_,y-h/2),(XT_-TW/2,y-o*SC+SHIFTS[i][k]*rv),(XL_,y+h/2)],fill=COL[i],fal=13,closed=True)
        s.prst(f'view-{k}','rect',XT_-TW/2,y-TW/2,TW,TW,fill='bg2',lc=DIM,lw=1); small(s,k,f'image-{k}',XT_,y,rv=rv); s.group(f'{parts}-{k}',a)
    a=len(s.b)
    for k in range(N): vlens(s,f'lens-{k}',XL_,Y0+(k+.5)*SW,h,.09)
    s.group('!!lenses',a)

def slide8(notes):
    out=[]; QB=3.3; XC=10.75
    for st,tag in enumerate('abc'):
        s=Q(['A normal camera: one large lens, one image','Every emitter gets its own blur, all in one image','A light-field camera: many small lenses, many images'][st],'8'+tag,notes['8'+tag])
        lit=(0,) if st==0 else (0,1,2); front(s,lit)
        if st<2:
            for i in lit:
                y=YC-OFF[i]*SC/TW*QB; s.poly(f'!!focus-{i}',[(XL_,Y0),(XC-QB/2,y-.13),(XC-QB/2,y+.13),(XL_,Y0+H)],fill=COL[i],fal=12,closed=True)
            vlens(s,'!!large-lens',XL_,YC,H+.1,.2); label(s,'label-lens',XL_,5.95,'one large lens',w=1.8)
            camera(s,XC,YC,QB,lit); label(s,'8-label-image',XC,YC+QB/2+.12,'one image',w=2.4,sz=16)
            t=[[('Emitter 1: blurred',BLUE,True)]] if st==0 else [[('Different dents, ','tx1',False),('different blurs',YEL,True)]]
            s.text('8-caption',XC-1.95,1.42,3.9,.4,t,20,'ctr')
        else:
            q=2.1; camera(s,9.75+q/2,1.85+q/2,q,lit); s.text('8-label-camera',9.75,1.42,3.0,.35,[[('Normal camera: one image',GRAY,True)]],17)
            views(s,'!!part'); label(s,'label-lenses',XL_-.2,5.95,'small lenses',al='l'); label(s,'label-views',XT_,5.95,'views')
            s.text('8-label-lf',9.75,4.4,3.0,1.5,[[('Light field: many images',LF,True)],[('every small lens forms','tx1',False)],[('its own image','tx1',False)],[('of the whole scene','tx1',False)]],17)
            s.clicks([[(0,'!!lenses','drop'),(300,'label-lenses','fade')],[(200*k,f'!!part-{k}','right') for k in range(N)]+[(1300,'label-views','fade'),(1300,'8-label-lf','fade')]])
        out.append(s)
    return out

def slide9(notes):
    s=Q('The FLFM: N lenses across, each view at 1/N of the resolution','9a',notes['9a']); front(s,clear=True); views(s,'!!part',0)      # no dents here: this slide is about the resolution only
    label(s,'label-lenses',XL_-.2,5.95,'small lenses',al='l'); label(s,'label-aperture',XL_-.2,6.2,'in the aperture',al='l'); label(s,'label-views',XT_,5.95,'views')
    s.text('9-name',9.75,1.35,3.0,.6,[[('Fourier light-field',GRAY,False)],[('microscope (FLFM)',GRAY,False)]],17)
    # N, counted on the drawing: one number per lens
    a=len(s.b)
    for i in range(N+1): s.poly(f'cut-{i}',[(XL_-.68,Y0+i*SW),(XL_-.1,Y0+i*SW)],lc=YEL,lw=1,dash='sysDot')
    for k in range(N): s.text(f'count-{k}',XL_-.62,Y0+k*SW,.42,SW,[[(str(k+1),YEL,k==N-1)]],16,'ctr','ctr')
    s.group('9-count',a)
    s.text('9-label-n',XL_-1.1,5.9,.8,.35,[[('N = 7',YEL,True)]],20,'r')
    # the same scene twice at one size: one view, and a normal camera with the whole aperture
    Z=1.72; zx,z1,z2=9.95,2.2,4.6; ky=Y0+3.5*SW; a=len(s.b)
    for v,(y1,y2) in enumerate(((ky-TW/2,z1),(ky+TW/2,z1+Z))): s.poly(f'zoom-line-{v}',[(XT_+TW/2,y1),(zx,y2)],lc=YEL,lw=1,dash='dash')
    s.prst('zoom-box','rect',XT_-TW/2,ky-TW/2,TW,TW,lc=YEL,lw=2); s.prst('zoom-view','rect',zx,z1,Z,Z,fill='bg2',lc=YEL,lw=2); small(s,3,'zoom-image',zx+Z/2,z1+Z/2,Z,0,.145)
    s.text('9-t-view',zx+Z+.15,z1,1.25,Z,[[('One view',YEL,True)],[('1/N of the','tx1',False)],[('aperture','tx1',False)]],16,'l','ctr'); s.group('zoom',a)
    a=len(s.b); s.prst('9-normal','rect',zx,z2,Z,Z,fill='bg2',lc=GRAY,lw=1.5); small(s,3,'9-normal-image',zx+Z/2,z2+Z/2,Z,0,.145/N)
    s.text('9-t-normal',zx+Z+.15,z2,1.25,Z,[[('Normal',GRAY,True)],[('camera',GRAY,True)],[('the whole','tx1',False)],[('aperture','tx1',False)]],16,'l','ctr'); s.group('9-normal-camera',a)
    s.text('9-t-price',zx,z1+Z+.1,3.0,.35,[[('1/N of the resolution',YEL,True)]],20)
    s.clicks([[(0,'9-count','down'),(500,'9-label-n','fade')],[(0,'zoom','fade')],[(0,'9-normal-camera','fade'),(700,'9-t-price','fade')]]); s.transition=morph(2000)
    return [s]

# ---------- 13: one emitter's wave travels to the small lenses, they cut it into tilts, and one of them is enlarged
def slide13(notes):
    """a: the wave leaves the objective; b: it is at the lenses, seven pieces, seven tilts beside them; c: lens 7, with a clearly curved piece, enlarged, in the place it has on 14a and 14b"""
    out=[]; XE,XO,XL_=1.0,3.0,7.35; e=(-.75,.75); K=6; GAP=.42; Z=2.1/SW; LX,LY=5.5,2.95      # K: the lens of 14a and 14b; GAP: from the wave to its tilts; Z: enlargement; LX, LY: where 14a has the lens
    w=Wave(EMITTER_1); mid=(w.x[K]+w.x[K+1])/2; near=XL_-2.4/Z-GAP-mid; yk=Y0+(K+.5)*SW
    zoom=lambda p:(np.array(p)-(XL_,yk))*Z+(LX,LY)
    t=np.linspace(w.y[K],w.y[K+1],40); piece=np.array(list(zip(near+w.f(t),Y0+t))); fx,fy,fw,fh=near+mid-.26,yk-.35,GAP+.73+.26+.13,.7
    end=lambda k:((near+GAP+w.x[k],Y0+w.y[k]),(near+GAP+w.x[k+1],Y0+w.y[k+1]))
    for st,tag in enumerate('abc'):
        s=Q(['The dented wave travels toward the small lenses','Each small lens sees nearly a straight tilt','Zoom in on one lens: what does its tilt do?'][st],'13'+tag,notes['13'+tag])
        if st==2:
            a,b=(tuple(p) for p in zoom(end(K)))
            g=GAP*Z; s.poly('!!13-beam-piece',list(zoom(piece))+[b,a],fill=BLUE+'*16',closed=True)
            s.poly('!!beam-in-6',[a,(LX,a[1]),(LX,b[1]),b],fill=BLUE+'*16',closed=True)
            s.poly('!!piece',zoom(piece),lc=BLUE,lw=6); s.poly('!!13-chord',[(a[0]-g,a[1]),(b[0]-g,b[1])],lc=GREEN,lw=2,dash='sysDash'); s.bar('!!fit-6',a,b,.08,GREEN)
            s.poly('!!lens-6',lens(LX,LY,2.1,.17),fill='accent5',fal=45,lc='accent5',lw=1,closed=True)
            (x0,y0),(x1,y1)=zoom([(fx,fy),(fx+fw,fy+fh)]); s.prst('!!zoom','rect',x0,y0,x1-x0,y1-y0,lc=GRAY,lw=1.5)
            label(s,'13-label-piece',3.1-g,4.3,'piece of\nthe wave',BLUE,16,1.3); label(s,'13-label-tilt',3.1,4.3,'its straight\ntilt',GREEN,16,1.3); label(s,'label-lens',LX,4.3,'one small lens',GRAY,16,2.4)
            s.text('13-question',7.95,LY-.6,4.6,1.2,[[('What does a ','tx1',False),('tilt',GREEN,True)],[('do to the image?','tx1',False)]],24,'l','ctr'); out.append(s); continue
        x=(4.25,near)[st]
        sample(s,.6,YC-1.95,1.65,3.9)
        s.poly('!!13-cone',[(XE,YC+e[0]),(XO,Y0),(XO,Y0+H)],fill=BLUE,fal=20,closed=True)
        s.poly('!!13-beam',[(XO,Y0),(XL_,Y0),(XL_,Y0+H),(XO,Y0+H)],fill=BLUE+'*16',closed=True)
        rounds(s,'!!13',XE,YC+e[0],BLUE); vlens(s,'!!objective',XO,YC,H+.1,.18)
        for i in(1,0): s.spot(f'!!emitter-{i+1}',XE,YC+e[i],.36,45 if i else 100)
        for name,dx,m,lw in(('-back-2',-.6,'*35',2.25),('-back-1',-.3,'*60',2.25),('',0,'',4)): s.poly('!!wave'+name,w.line(x+dx,Y0),lc=BLUE+m,lw=lw)
        s.poly('!!piece',piece+(x-near,0),lc=BLUE,lw=4)      # on the wave in both states, so that it travels with it
        for k in range(N): s.poly(f'!!lens-{k}',lens(XL_,Y0+(k+.5)*SW,h,.09),fill='accent5',fal=45,lc='accent5',lw=1,closed=True)
        if st:
            for i in range(N+1): s.poly(f'!!13-cut-{i}',[(x+w.x[i]+.08,Y0+w.y[i]),(XL_-.03,Y0+w.y[i])],lc=GRAY,lw=1.25,dash='sysDot')
            for k in range(N): p,q=np.array(end(k)); g=(q-p)*.09; s.bar(f'!!fit-{k}',tuple(p+g),tuple(q-g),.055,GREEN)      # gaps: seven tilts, not one bent line
            s.prst('!!zoom','rect',fx,fy,fw,fh,lc='tx1',lw=2)
            s.text('13-caption-1',8.6,2.5,4.2,.95,[[('Each lens gets','tx1',False)],[('one piece of the wave',BLUE,True)]],24)
            s.text('13-caption-2',8.6,3.8,4.2,.95,[[('Each piece is nearly','tx1',False)],[('a straight tilt',GREEN,True)]],24)
            label(s,'label-tilts',near+GAP+.02,5.95,'local tilts',GREEN,w=1.0)
            s.clicks([[(130*k,f'!!fit-{k}','fade') for k in range(N)]+[(0,'label-tilts','fade'),(900,'13-caption-2','fade')],[(0,'!!zoom','fade')]])
        else: s.text('13-caption-1',8.6,2.75,4.2,1.9,[[('One emitter,','tx1',False)],[('one dented wave',BLUE,True)]],24,'l','ctr')
        label(s,'!!13-label-emitter',XE,YC+e[0]-.52,'emitter','tx1',w=.8)
        for n,xx,c_ in(('sample',.6+.825,GRAY),('objective',XO,GRAY),('wave',x-(.2,.33)[st],BLUE),('lenses',XL_,GRAY)): label(s,'!!label-'+n,xx,5.95,n,c_)
        out.append(s)
    return out

# ---------- 16: two emitters of the same sample
def slide16(notes):
    s=Q('Different emitters, different shifts','16',notes['16']); y0=1.85; yc0=y0+H/2; e=(-.8,.8)
    for i,(dx,sh,c) in enumerate(((.6,EMITTER_1,BLUE),(7.2,EMITTER_2,ORANGE))):
        a=len(s.b); p=f'16-e{i+1}-'; w=Wave(sh); xe,xo,xw,xg,xl,xt=dx+.27,dx+1.72,dx+2.62,dx+3.32,dx+4.05,dx+5.3
        n0=len(s.b); sample(s,dx,yc0-1.9,1.2,3.8); s.group(p+'sample',n0)
        s.poly(p+'cone',[(xe,yc0+e[i]),(xo,y0),(xo,y0+H)],fill=c,fal=20,closed=True)
        s.poly(p+'beam',[(xo,y0),(xl,y0),(xl,y0+H),(xo,y0+H)],fill=c+'*16',closed=True)
        rounds(s,p,xe,yc0+e[i],c,(.22,.32),('','*60')); vlens(s,p+'objective',xo,yc0,H+.1,.13)
        for j in(1-i,i): s.spot(p+f'emitter-{j+1}',xe,yc0+e[j],.32,100 if j==i else 40)
        for j,(d,m,lw) in enumerate(((-.3,'*35',2),(-.15,'*60',2),(0,'',3.25))): s.poly(p+f'wave-{j}',[(xw+d+(x-xw)*.8,y) for x,y in w.line(xw,y0)],lc=c+m,lw=lw)
        s.poly(p+'ideal',[(xg,y0-.05),(xg,y0+H+.05)],lc=DIM,lw=1.5,dash='dash')
        for k in range(N):
            y=y0+(k+.5)*SW; q=w.sl[k]*SW/2
            s.poly(p+f'beam-out-{k}',[(xl,y-h/2),(xt-TW/2,y+sh[k]*R),(xl,y+h/2)],fill=c+'*26',closed=True)
            s.bar(p+f'fit-{k}',(xg-q,y-SW/2),(xg+q,y+SW/2),.06,GREEN); vlens(s,p+f'lens-{k}',xl,y,h,.09)
            s.prst(p+f'view-{k}','rect',xt-TW/2,y-TW/2,TW,TW,fill='bg2',lc=DIM,lw=1)
            for n,z in(('h',[(xt-TW/2,y),(xt+TW/2,y)]),('v',[(xt,y-TW/2),(xt,y+TW/2)])): s.poly(p+f'cross-{n}-{k}',z,lc=DIM,lw=.75,dash='sysDash',lal=70)
            s.spot(p+f'bead-{k}',xt,y+sh[k]*R,BD)
        for n,x,cc in(('sample',dx+.6,GRAY),('objective',xo,GRAY),('wave',xw-.05,c),('tilts',xg,GREEN),('lenses',xl+.05,GRAY),('views',xt,GRAY)): label(s,p+'label-'+n,x,y0+H+.1,'local tilts' if n=='tilts' else n,cc,14,.9)
        s.text(f'16-label-{i+1}',dx,1.3,5.8,.38,[[('Emitter 1' if i==0 else 'Emitter 2, elsewhere in the same sample',c,True)]],20)
        if i: s.group('16-emitter-2',a)
    s.clicks([[(0,'16-emitter-2','fade')]]); s.transition=FADE
    return [s]

# ---------- package
FN={'8':('8',slide8),'9a':('9a',slide9),'13':('13',slide13),'16':('16',slide16)}
def add_media(path,want):
    """want: {tag: {relationship id: png bytes}}; stores each picture once and links it from the slide with that footer tag"""
    z=zipfile.ZipFile(path); f={n:z.read(n) for n in z.namelist()}; order=z.namelist(); z.close()
    have={hashlib.sha256(f[n]).hexdigest():n for n in order if n.startswith('ppt/media/')}
    for tag,media in want.items():
        n=next(n for n in order if re.match(r'ppt/slides/slide\d+\.xml$',n) and re.search(rf'<a:t>\s*{tag}\s+·',f[n].decode())); rn=n.replace('slides/','slides/_rels/')+'.rels'
        r=re.sub(r'<Relationship [^>]*Id="rIdBlur[^>]*/>','',f[rn].decode())
        for rid,data in media.items():
            k=hashlib.sha256(data).hexdigest()
            if k not in have:
                num=1+max(int(x) for m in order for x in re.findall(r'^ppt/media/image(\d+)\.',m)); have[k]=f'ppt/media/image{num}.png'; order.append(have[k]); f[have[k]]=data
            r=r.replace('</Relationships>',f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/{have[k].split("/")[-1]}"/></Relationships>')
        f[rn]=r.encode()
    used=set(re.findall(r'media/([^"]+)"',''.join(f[n].decode() for n in order if n.endswith('.rels'))))      # drop pictures of an earlier version
    order=[n for n in order if not n.startswith('ppt/media/') or n.split('/')[-1] in used]
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as o:
        for n in order: o.writestr(n,f[n])
def build(src,dst,notes,which=None):
    runs={FN[k][0]:FN[k][1](notes) for k in which or FN}; install(src,dst,runs)
    add_media(dst,{s.tag:s.media for st in runs.values() for s in st if s.media})
