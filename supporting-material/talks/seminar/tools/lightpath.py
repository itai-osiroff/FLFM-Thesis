"""Light-path drawings of seminar.pptx: slides 6, 8, 9a and 18, on top of deckdraw.py.

Saved 2026-12-22 from the scripts that built them. A library, not a generator:
seminar.pptx stays the master, and running a drawing again over its slide
discards edits made there in PowerPoint.

    from lightpath import *
    install('seminar.pptx', 'copy.pptx', {'8': slide8([notes_a, notes_b, notes_c])})

slide6, slide8 and slide18 take three notes texts, slide9 takes one (use the id '9a').
Slide 9a stands on the positions of slide 15a.
"""
import numpy as np
from deckdraw import *

BLUE,ORANGE,GRAY='accent3','accent2','accent5'
SAMPLE_BLOBS=[(.30,.10,.42,.24,20),(.62,.26,.36,.25,-15),(.28,.35,.30,.20,0),(.42,.52,.44,.24,15),(.74,.45,.27,.20,-10),
              (.28,.70,.34,.22,-20),(.64,.68,.40,.23,10),(.42,.88,.42,.22,-10)]

class P(S):
    """S with a drop-in effect ('drop': descends into place) and left-to-right wipe ('right')"""
    def clicks(s,cl,auto=False):          # auto: the first step plays by itself, after the transition
        c=[2]
        def n(): c[0]+=1; return c[0]
        out=''
        for ci,click in enumerate(cl):
            own=auto and ci==0
            inner=''
            for j,(d,name,k) in enumerate(click):
                sid=s.ids[name]; tgt=f'<p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl>'
                cls='exit' if k=='outfade' else 'entr'
                pid,sub={'fade':(10,0),'outfade':(10,0),'drop':(47,0),'right':(22,8),'down':(22,1)}[k]
                a,b=n(),n(); vis='hidden' if cls=='exit' else 'visible'
                f=lambda flt,dur,t='in':f'<p:animEffect transition="{t}" filter="{flt}"><p:cBhvr><p:cTn id="{n()}" dur="{dur}"/>{tgt}</p:cBhvr></p:animEffect>'
                if k=='fade': eff=f('fade',600)
                elif k=='outfade': eff=f('fade',500,'out')
                elif k=='right': eff=f('wipe(left)',700)
                elif k=='down': eff=f('wipe(up)',700)
                else:
                    eff=f('fade',500)+''.join(f'<p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="{n()}" dur="1000" fill="hold"/>{tgt}<p:attrNameLst><p:attrName>{at}</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:strVal val="{v0}"/></p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="{v1}"/></p:val></p:tav></p:tavLst></p:anim>' for at,v0,v1 in(('ppt_x','#ppt_x','#ppt_x'),('ppt_y','#ppt_y-.15','#ppt_y')))
                setv=lambda dl:f'<p:set><p:cBhvr><p:cTn id="{b}" dur="1" fill="hold"><p:stCondLst><p:cond delay="{dl}"/></p:stCondLst></p:cTn>{tgt}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="{vis}"/></p:to></p:set>'
                body=eff+setv(499) if cls=='exit' else setv(0)+eff
                inner+=f'<p:par><p:cTn id="{a}" presetID="{pid}" presetClass="{cls}" presetSubtype="{sub}" fill="hold" nodeType="{("afterEffect" if own else "clickEffect") if j==0 else "withEffect"}"><p:stCondLst><p:cond delay="{d}"/></p:stCondLst><p:childTnLst>{body}</p:childTnLst></p:cTn></p:par>'
            out+=f'<p:par><p:cTn id="{n()}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/>{'<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>' if own else ''}</p:stCondLst><p:childTnLst><p:par><p:cTn id="{n()}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        s.timing=f'<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{out}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'

def label(s,name,x,y,t,c=GRAY,sz=14,w=1.6,al='ctr',b=False): s.text(name,x-(w/2 if al=='ctr' else 0),y,w,.3*(1+t.count('\n')),[[(l,c,b)] for l in t.split('\n')],sz,al)
def vlens(s,name,x,yc,h,t): s.poly(name,lens(x,yc,h,t),fill=GRAY,fal=45,lc=GRAY,lw=1.25 if h>1 else 1,closed=True)
def hlens(s,name,xc,y,w,t): s.poly(name,[(xc+b-y,y+a-xc) for a,b in lens(xc,y,w,t)],fill=GRAY,fal=45,lc=GRAY,lw=1.25 if w>1 else 1,closed=True)
def sample(s,x,y,w,h,k=1.0):
    """the sample of slide 4: glowing beads on the left, dark regions in front of them (light leaves to the right)"""
    s.prst('sample','roundRect',x,y,w,h,fill='bg2',lc=GRAY.replace('5','4'),lw=1.25,adj='<a:gd name="adj" fmla="val 3000"/>')
    for i,(u,v,a,b,r) in enumerate(SAMPLE_BLOBS):
        bw=w*.62; cx=x+w*.38+bw*u*1.0; cy=y+h*(.04+.92*v)
        s.prst(f'region-{i}','ellipse',cx-a*bw/2,cy-b*bw/2,a*bw,b*bw,fill='accent4*42')
        s.b[-1]=s.b[-1].replace('<a:xfrm>',f'<a:xfrm rot="{int(r%360*60000)}">')


def _slide6():
    H=2.0; Y0_=1.45; YC=Y0_+H/2; XM0=4.95; AMP=.17
    XO=3.05; YL,YS=5.0,5.75                    # sensor: small lenses, camera
    n=121; T_=np.linspace(0,1,n)
    def dents(sh):
        w=Wave(sh); f=w.f(T_*w.y[-1]); return f*AMP/np.abs(f).max()
    W1,W2=dents(EMITTER_1),dents(EMITTER_2)
    def slope(f): e=np.linspace(0,1,N+1); v=np.interp(e,T_,f); return np.diff(v)
    def slide6(notes):
        out=[]
        for st,tag in enumerate('abc'):
            w=W2 if st==2 else W1; m=np.zeros(n) if st==0 else W1; r=w-m; col=ORANGE if st==2 else BLUE
            s=P(['Adaptive optics (AO): first, measure the dented wave','Then a mirror that changes shape flattens the wave','Adaptive optics: extra hardware, one region at a time'][st],'6'+tag,notes[st])
            s.text('label-1',.6,3.75,1.75,.3,[[('sample',GRAY,False)]],14,'ctr')
            sample(s,.6,1.35,1.75,2.2)
            E1,E2=(.98,YC-.42),(.98,YC+.42); e=E2 if st==2 else E1
            s.poly('cone-%d'%(st==2),[e,(XO,Y0_),(XO,Y0_+H)],fill=col,fal=24,closed=True)
            ys=Y0_+T_*H; xm=XM0+T_*H+m
            # the light in thin four-cornered strips: one area with a curved edge tears under Morph
            M=20
            for k in range(M):
                i,j=k*(n-1)//M,(k+1)*(n-1)//M; o=.012 if k<M-1 else 0; nm=(lambda z:f'!!{z}-{k}') if st<2 else (lambda z:f'{z}2-{k}')
                s.poly(nm('light-in'),[(XO,ys[i]),(xm[i],ys[i]),(xm[j]+o,ys[j]+o),(XO,ys[j]+o)],fill=col+'*16',closed=True)
            for k in range(M):
                i,j=k*(n-1)//M,(k+1)*(n-1)//M; o=.012 if k<M-1 else 0; nm=(lambda z:f'!!{z}-{k}') if st<2 else (lambda z:f'{z}2-{k}')
                x1,x2=XM0+T_[i]*H,XM0+T_[j]*H+o
                s.poly(nm('light-down'),[(xm[i],ys[i]-.0),(xm[j]+o,ys[j]+o),(x2,YL),(x1,YL)],fill=col+'*16',closed=True)
            vlens(s,'objective',XO,YC,H+.08,.12)
            for i,(p,on) in enumerate(((E1,st<2),(E2,st==2))): s.spot(f'emitter-{i+1}',*p,.3,100 if on else 45)
            a=len(s.b) 
            for j,(dx,mod,lw) in enumerate(((-.36,'*45',2),(-.18,'*65',2),(0,'',3.25))):
                s.poly(f'!!in-{j}' if st<2 else f'in2-{j}',list(zip(4.1+dx+w,ys)),lc=col+mod,lw=lw,box=(3.6+dx,Y0_,1.0,H))
                s.poly(f'!!out-{j}' if st<2 else f'out2-{j}',list(zip(XM0+T_*H,4.35+dx+r)),lc=col+mod,lw=lw,box=(XM0,3.85+dx,H,1.0))
            s.poly('!!mirror',list(zip(xm+.03,ys-.03)),lc=GRAY,lw=6,box=(XM0-.4,Y0_-.1,H+.8,H+.2))
            d=slope(r); p=H/N; G=.11/max(np.abs(slope(W2-W1)).max(),np.abs(slope(W1)).max())
            for k in range(N):
                x=XM0+(k+.5)*p; sh=float(d[k]*G)
                s.poly(f'!!s-beam-{k}' if st<2 else f's-beam2-{k}',[(x-p/2+.01,YL),(x+p/2-.01,YL),(x-sh,YS)],fill=col+'*30',closed=True)
                hlens(s,f's-lens-{k}',x,YL,p-.02,.05)
            s.prst('s-camera','roundRect',XM0-.05,YS,H+.1,.14,fill=GRAY)
            for k in range(N):
                x=XM0+(k+.5)*p; sh=float(d[k]*G); s.spot(f'!!s-spot-{k}',x-sh,YS,.15)
            label(s,'label-objective',XO,Y0_+H+.12,'objective')
            label(s,'label-wave',4.0,Y0_+H+.12,'wave',col)
            s.text('label-mirror',XM0+1.2,Y0_+.42,2.2,.6,[[('mirror' if st==0 else 'mirror, bent',GRAY,False)]],14)
            s.text('label-sensor',XM0-2.35,YL-.02,2.15,.9,[[('wavefront sensor:','tx1',True)],[('small lenses',GRAY,False)],[('and a camera',GRAY,False)]],15,'r')
            if st==1:
                x=XM0+H+.45; s.poly('6-loop',[(XM0+H+.12,YS+.07),(x,YS+.07),(x,YC+.55),(XM0+H-.05,YC+.55)],lc='accent6',lw=2,arrow=True)
                s.text('6-loop-label',x+.12,4.35,1.3,.6,[[('sets the','accent6',False)],[('mirror','accent6',False)]],15)
            # what the camera behind the microscope sees
            def image(i,y,sh,name,c,txt,strong):
                q=1.75; X=9.35; s.prst(f'image-{i}','rect',X,y,q,q,fill='bg2',lc=c,lw=1.5)
                for k in range(N): s.spot(f'!!img{i}-{k}',X+q/2,y+q/2+sh[k]*.4,.38,100 if np.ptp(sh)>0 else 45)
                s.text(f'image-label-{i}',X+q+.2,y+.35,1.75,1.1,[[(name,c,True)],[(txt,'tx1',strong)]],18,'l','ctr')
            z=np.zeros(N)
            image(1,1.45,EMITTER_1 if st==0 else z,'Emitter 1',BLUE,'blurred' if st==0 else 'clear',st==1)
            if st==2: image(2,3.75,(EMITTER_2-EMITTER_1)*.8,'Emitter 2',ORANGE,'still blurred',True)
            if st==2: s.text('6-caption',9.35,5.75,3.4,.7,[[('A mirror shape fits one region:','tx1',False)],[('a large field needs many','accent6',True)]],17)
            out.append(s)
        out[2].transition=FADE
        return out
    return slide6
slide6=_slide6()


def _slide8():
    PIT=.62; XA,YA=3.05,3.78; RAD=3.5; HALF=.47       # pitch, center, radius in pitches, half a piece
    def shape(i,j):
        """piece (row i, column j) of the round aperture, in pitches from the center of its cell: equal
        squares, cut only by the rim. The four corner squares lie outside the round aperture and are empty"""
        u,v=j-3,i-3; q=[(RAD*np.cos(a),RAD*np.sin(a)) for a in np.linspace(0,2*np.pi,360,endpoint=False)]
        for ax,c in ((0,u),(1,v)):
            for sg in (1,-1):
                lim=sg*c+HALF; out=[]
                for p,r in zip(q,q[1:]+q[:1]):
                    dp,dr=lim-sg*p[ax],lim-sg*r[ax]
                    if dp>=0: out.append(p)
                    if dp*dr<0: t=dp/(dp-dr); out.append((p[0]+t*(r[0]-p[0]),p[1]+t*(r[1]-p[1])))
                q=out
                if not q: return None
        return np.array(q)-(u,v)
    SH={(i,j):shape(i,j) for i in range(7) for j in range(7)}; SH={k:v for k,v in SH.items() if v is not None}
    def piece(i,j,cx,cy,p,k=1): return SH[i,j]*k*p+(cx+(j-3)*p,cy+(i-3)*p)      # k < 1 sets the pieces apart
    def stacked(i,j,cx,cy,w):                                                  # every piece on the same square
        return SH[i,j]*w/(2*HALF)+(cx,cy)
    def slide8(notes):
        out=[]; BX,BW=7.55,2.3; Y1,Y2=1.42,4.12; ps=.305; shade=lambda i,j:'accent5*%d'%(62 if (i+j)%2 else 48)
        for st,tag in enumerate('abc'):
            s=P(['Divide the aperture into small pieces','A normal camera brings all the pieces together','A light field keeps the parts of the aperture apart'][st],'8'+tag,notes[st])
            if st>0:
                s.prst('8-box-camera','rect',BX,Y1,BW,BW,fill='bg2',lc=GRAY,lw=1.5)
                s.text('8-label-camera',BX+BW+.25,Y1+.4,2.65,1.5,[[('Normal camera',GRAY,True)],[('all the pieces land','tx1',False)],[('in the same place','tx1',False)]],18,'l','ctr')
            if st>1:
                s.prst('8-box-lf','rect',BX,Y2,BW,BW,fill='bg2',lc='accent1',lw=1.5)
                s.text('8-label-lf',BX+BW+.25,Y2+.4,2.65,1.5,[[('Light field','accent1',True)],[('each piece lands','tx1',False)],[('in its own place','tx1',False)]],18,'l','ctr')
            s.prst('8-rim','ellipse',XA-RAD*PIT-.045,YA-RAD*PIT-.045,2*RAD*PIT+.09,2*RAD*PIT+.09,lc=GRAY,lw=1.5)
            sets=[('lf',st<2,Y2),('cam',st<1,Y1)]
            for nm,home,yb in sets:
                for i,j in sorted(SH,key=lambda q:-np.hypot(q[0]-3,q[1]-3)):
                        if home: P_=piece(i,j,XA,YA,PIT)
                        elif nm=='lf': P_=piece(i,j,BX+BW/2,yb+BW/2,ps,.86)
                        else: P_=stacked(i,j,BX+BW/2,yb+BW/2,.27)
                        s.poly(f'!!{nm}-{i}-{j}',P_,fill=shade(i,j) if home or nm=='lf' else 'accent5',closed=True)
            for i,j in SH: s.poly(f'!!piece-{i}-{j}',piece(i,j,XA,YA,PIT),fill=shade(i,j),closed=True)
            s.text('8-label-aperture',XA-2.2,6.3,4.4,.3,[[('the aperture, seen from the front',GRAY,False)]],15,'ctr')
            if st==0:
                s.text('8-caption',7.0,2.7,5.5,2.0,[[('Aperture:','accent3',True)],[('the round opening that',"tx1",False)],[('all the light passes through','tx1',False)]],24,'l','ctr')
            if st==2:
                a=len(s.b)
                for i in range(7):
                    s.poly(f'8-col-{i}',piece(i,3,XA,YA,PIT),fill=BLUE,closed=True); s.poly(f'8-col-lf-{i}',piece(i,3,BX+BW/2,Y2+BW/2,ps,.86),fill=BLUE,closed=True)
                s.group('8-column',a)
                s.text('8-column-label',5.55,3.42,1.75,.75,[[('one column:',BLUE,True)],[('drawn next',BLUE,False)]],15)
                s.clicks([[(0,'8-column','fade'),(0,'8-column-label','fade')]])
            out.append(s)
        return out
    return slide8
slide8=_slide8()


def _slide9():
    OFF=[-.88,0,.58]                       # beads in the sample plane, from the axis, + = down
    def scene(s,pre,x,yc,sc,d):            # a view: the scene upside down, as the lenses form it
        for i,o in enumerate(OFF): s.spot(f'{pre}-{i}',x,yc-o*sc,d)
    def slide9(notes):
        s=P('The FLFM: one view per piece of the aperture','9a',notes)
        XE,XO,XL_,XT_,Y,H=2.15,3.75,7.4,9.7,Y0,SW*N; yc=Y+H/2; h=SW-.03
        for i,o in enumerate(OFF): s.poly(f'cone-{i}',[(XE,yc+o),(XO,Y),(XO,Y+H)],fill=BLUE,fal=13,closed=True)
        s.poly('beam',[(XO,Y),(XL_,Y),(XL_,Y+H),(XO,Y+H)],fill=BLUE+'*16',closed=True)
        vlens(s,'objective',XO,yc,H+.1,.2)
        for i,o in enumerate(OFF): s.spot(f'bead-{i}',XE,yc+o,.36)
        s.poly('aperture',[(XL_,Y-.05),(XL_,Y+H+.05)],lc='accent4',lw=1.5,dash='dash')
        label(s,'label-beads',XE,yc+.95,'beads'); label(s,'label-objective',XO,5.95,'objective'); label(s,'label-aperture',XL_,5.95,'aperture')
        a=len(s.b)
        for i in range(N+1): s.poly(f'cut-{i}',[(XO+.35,Y+i*SW),(XL_-.12,Y+i*SW)],lc='accent4',lw=1,dash='sysDot')
        s.group('cuts',a)
        label(s,'label-lenses',XL_,6.25,'small lenses')
        for k in range(N):
            y=Y+(k+.5)*SW; a=len(s.b)
            for i,o in enumerate(OFF): s.poly(f'beam-out-{k}-{i}',[(XL_,y-h/2),(XT_-TW/2,y-o*.22),(XL_,y+h/2)],fill=BLUE,fal=17,closed=True)
            s.prst(f'view-{k}','rect',XT_-TW/2,y-TW/2,TW,TW,fill='bg2',lc='accent4',lw=1)
            scene(s,f'image-{k}',XT_,y,.22,.11); s.group(f'part-{k}',a)
        a=len(s.b)
        for k in range(N): vlens(s,f'lens-{k}',XL_,Y+(k+.5)*SW,h,.09)
        s.group('lenses',a)
        label(s,'label-views',XT_,5.95,'views')
        s.text('9-name',10.35,1.42,2.5,.7,[[('Fourier light-field',GRAY,False)],[('microscope (FLFM)',GRAY,False)]],18)
        # one view, enlarged
        Z=2.3; zx,zy=10.75,yc-Z/2; a=len(s.b)
        for v,(y1,y2) in enumerate(((yc-TW/2,zy),(yc+TW/2,zy+Z))): s.poly(f'zoom-line-{v}',[(XT_+TW/2,y1),(zx,y2)],lc='accent6',lw=1,dash='dash')
        s.prst('zoom-box','rect',XT_-TW/2,yc-TW/2,TW,TW,lc='accent6',lw=2)
        s.prst('zoom-view','rect',zx,zy,Z,Z,fill='bg2',lc='accent6',lw=2); scene(s,'zoom-image',zx+Z/2,yc,.22*Z/TW,.11*Z/TW)
        s.text('9-caption-view',zx-.35,zy+Z+.12,Z+.55,.7,[[('Every small lens forms',"tx1",False)],[('an image of the whole scene','accent6',True)]],15,'ctr')
        s.group('zoom',a)
        s.clicks([[(0,'lenses','drop'),(300,'label-lenses','fade'),(900,'cuts','fade')],
                  [(250*k,f'part-{k}','right') for k in range(N)]+[(1500,'label-views','fade')],
                  [(0,'zoom','fade')]])
        return s
    return slide9
slide9=_slide9()


def _slide18():
    YC,H=2.98,2.24; T_,B_=YC-H/2,YC+H/2
    XB,XO,XM,XL_,XT_=2.42,4.45,6.0,7.75,9.2       # beads, objective, mirror center, small lenses, views
    OFF=[-.62,0,.42]; LIT=[(1,0)]        # beads in the sample; the light is drawn for the middle one only
    # the wave of slides 6a and 14c: dented after the tissue, with the shifts it gives in the views
    TT=np.linspace(0,1,121); w0=Wave(EMITTER_1); DENT=w0.f(TT*w0.y[-1]); DENT=DENT*.14/np.abs(DENT).max()
    SH=EMITTER_1*.075                    # shift of the bead in each view, + = down
    TRAIN=((-.36,'*45',1.75),(-.18,'*65',1.75),(0,'',2.75))
    def slide18(notes):
        out=[]
        for st,tag in enumerate('abc'):
            s=P(['Our microscope: 7×7 views over about 550 µm','A flip mirror sends the light to a conventional camera','Three cameras see the same beads'][st],'18'+tag,notes[st])
            sx,sw=2.05,1.75; p=H/N; ml,mr=XM-H/2,XM+H/2
            sample(s,sx,T_-.35,sw,H+.7)
            if st==2:
                a=len(s.b)
                for i,o in LIT:
                    s.poly(f'v-cone-{i}',[(XB,YC+o),(1.35,YC-.62),(1.35,YC+.62)],fill=GRAY,fal=22,closed=True)
                    s.poly(f'v-beam-{i}',[(1.35,YC-.62),(.78,YC-o*.45),(1.35,YC+.62)],fill=GRAY,fal=22,closed=True)
                    for j,(rad,(_,mod,lw)) in enumerate(zip((.42,.6,.78),TRAIN)):      # smooth: nothing in the way
                        q=np.linspace(-1,1,41)*np.arctan2(.62,XB-1.35); s.poly(f'v-wave-{j}',list(zip(XB-rad*np.cos(q),YC+o+rad*np.sin(q))),lc=BLUE+mod,lw=lw)
                vlens(s,'v-objective',1.35,YC,1.34,.09)
                s.prst('v-camera','roundRect',.62,YC-.42,.16,.84,fill=GRAY)
                s.spot('v-image',.79,YC,.13)
                s.group('18-validation',a)
            for i,o in LIT: s.poly(f'cone-{i}',[(XB,YC+o),(XO,T_),(XO,B_)],fill=BLUE,fal=22,closed=True)
            s.poly('!!beam-near',[(XO,T_),(ml,T_),(mr,B_),(XO,B_)],fill=BLUE+'*16',closed=True)
            if st==0:
                s.poly('beam-far',[(ml-.03,T_),(XL_,T_),(XL_,B_),(mr-.03,B_)],fill=BLUE+'*16',closed=True)
                for j,(dx,mod,lw) in enumerate(TRAIN): s.poly(f'wave-{j}',list(zip(5.75+dx+DENT,T_+TT*H)),lc=BLUE+mod,lw=lw)
            else:
                a=len(s.b)
                s.poly('beam-down',[(ml,T_),(mr,B_),(mr,4.95),(ml,4.95)],fill=BLUE+'*16',closed=True)
                for j,(dy,mod,lw) in enumerate(TRAIN): s.poly(f'wave-down-{j}',list(zip(ml+TT*H,4.62+dy+DENT)),lc=BLUE+mod,lw=lw)
                [s.poly(f'beam-cam-out-{i}',[(ml,4.95),(mr,4.95),(XM-o*.6+.15,6.27),(XM-o*.6-.15,6.27)],fill=BLUE+'*26',closed=True) for i,o in LIT]
                hlens(s,'camera-lens',XM,4.95,H+.06,.13)
                s.prst('camera','roundRect',XM-.6,6.27,1.2,.16,fill=GRAY)
                for k in range(N): s.spot(f'camera-image-{k}',XM+EMITTER_1[k]*.15,6.26,.13)      # the shifted copies add up to a smear
                label(s,'label-camera',XM+.75,6.18,'conventional camera',al='l',sz=16,w=2.4,b=True)
                s.group('18-conventional-camera',a)
            vlens(s,'objective',XO,YC,H+.08,.13)
            for i,o in enumerate(OFF): s.spot(f'bead-{i}',XB,YC+o,.26,100 if (i,o) in LIT else 45)
            for k in range(N):
                y=T_+(k+.5)*p
                if st==0:
                    for i,o in LIT: s.poly(f'beam-out-{k}-{i}',[(XL_,y-p/2+.01),(XT_-.15,y-o*.16+SH[k]),(XL_,y+p/2-.01)],fill=BLUE+'*26',closed=True)
                vlens(s,f'!!lens-{k}',XL_,y,p-.02,.055)
                s.prst(f'!!view-{k}','rect',XT_-.145,y-.145,.29,.29,fill='bg2',lc='accent4',lw=.75)
                if st==0:
                    for i,o in LIT: s.spot(f'image-{k}-{i}',XT_,y-o*.16+SH[k],.09)
            L=H*np.sqrt(2)*1.03/2; q=L/np.sqrt(2)
            s.bar('!!mirror',*(((XM-L,1.5),(XM+L,1.5)) if st==0 else ((XM-q,YC-q),(XM+q,YC+q))),.09,GRAY)
            label(s,'label-mirror',(XM+L+.1) if st==0 else XM+.05,1.35 if st==0 else T_+.45,'flip mirror, out' if st==0 else 'flip mirror',al='l')
            label(s,'label-sample',sx+sw/2,B_+.42,'sample'); label(s,'label-objective',XO,B_+.12,'objective') 
            label(s,'label-lenses',XL_,B_+.12,'small lenses'); label(s,'label-views',XT_,B_+.12,'views')
            if st==2: s.text('label-validation',.6,B_+.95,1.9,.9,[[('validation camera:','accent6',True)],[('from the other side,','tx1',False)],[('nothing in the way','tx1',False)]],16)
            for i,(a,b) in enumerate((('7 × 7 views','in one capture'),('≈ 550 µm','field of view'))):
                s.text(f'18-number-{i}',10.15,2.15+i*.98,2.75,.85,[[(a,'tx1',True)],[(b,GRAY,False)]],20)
                s.b[-1]=s.b[-1].replace('sz="2000" dirty','sz="1500" dirty')
            if st==0: s.clicks([[(0,'18-number-0','fade')],[(0,'18-number-1','fade')]])
            if st==1: s.clicks([[(0,'18-conventional-camera','fade')]],auto=True)
            out.append(s)
        out[2].transition=FADE
        return out
    return slide18
slide18=_slide18()
