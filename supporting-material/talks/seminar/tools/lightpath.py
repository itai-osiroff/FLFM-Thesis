"""Light-path drawings of seminar.pptx: slides 6 and 18, on top of deckdraw.py.
Slides 8, 9a, 13 and 16 are in scene.py.

Saved 2026-12-22 from the scripts that built them. A library, not a generator:
seminar.pptx stays the master, and running a drawing again over its slide
discards edits made there in PowerPoint.

    from lightpath import *
    install('seminar.pptx', 'copy.pptx', {'18': slide18([notes_a, notes_b, notes_c])})

slide6 and slide18 take three notes texts. The blurred images on 6a and 6c are
pictures computed by blur.py: after installing slide 6, link them with
scene.add_media('copy.pptx', {'6a': {'rIdBlur1': blur_1()}, '6c': {'rIdBlur1': blur_6c()}}).
"""
import numpy as np
from blur import png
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


def blur_6c():
    """what is left of emitter 2's wave on the mirror shape of emitter 1, as an image"""
    return png((EMITTER_2-EMITTER_1)*.8,5)

def blur_1():
    """the image of emitter 1 through the sample, on 5a and 6a; the same shape as on slide 8"""
    return png(EMITTER_1,6)

def _slide6():
    H=2.0; Y0_=1.45; YC=Y0_+H/2; XM0=4.95; AMP=.17
    XO=3.05; YL,HS=5.0,1.0                     # sensor: top of the box, height
    n=121; T_=np.linspace(0,1,n)
    def dents(sh):
        w=Wave(sh); f=w.f(T_*w.y[-1]); return f*AMP/np.abs(f).max()
    W1,W2=dents(EMITTER_1),dents(EMITTER_2)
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
            # the sensor as a closed box: how it measures (small lenses, shifted spots) waits for slides 13 and 14
            s.prst('sensor-box','roundRect',XM0-.1,YL,H+.2,HS,fill=GRAY+'*35',lc=GRAY,lw=1.25,adj='<a:gd name="adj" fmla="val 6000"/>')
            s.prst('sensor-screen','rect',XM0+.03,YL+.13,H-.06,HS-.26,fill='bg1')
            s.poly('!!sensor-wave' if st<2 else 'sensor-wave2',list(zip(XM0+.12+T_*(H-.24),YL+HS/2+r)),lc=col,lw=2.5,box=(XM0+.12,YL+HS/2-.4,H-.24,.8))
            label(s,'label-objective',XO,Y0_+H+.12,'objective')
            label(s,'label-wave',4.0,Y0_+H+.12,'wave',col)
            s.text('label-mirror',XM0+1.2,Y0_+.42,2.2,.6,[[('mirror, flat' if st==0 else 'mirror, bent',GRAY,False)]]+([[('for Emitter 1',GRAY,False)]] if st==2 else []),14)
            s.text('label-sensor',XM0-2.4,YL+HS/2-.27,2.15,.55,[[('wavefront sensor','tx1',True)],[('measures the wave',GRAY,False)]],15,'r')
            if st==1:
                x=XM0+H+.45; s.poly('6-loop',[(XM0+H+.12,YL+HS/2),(x,YL+HS/2),(x,YC+.55),(XM0+H-.05,YC+.55)],lc='accent6',lw=2,arrow=True)
                s.text('6-loop-label',x+.12,4.35,1.3,.6,[[('sets the mirror','accent6',False)],[('shape','accent6',False)]],15)
            # what the camera behind the microscope sees
            def image(i,y,sh,name,c,txt,strong):
                q=1.75; X=9.35; s.prst(f'image-{i}','rect',X,y,q,q,fill='bg2',lc=c,lw=1.5)
                for k in range(N): s.spot(f'!!img{i}-{k}',X+q/2,y+q/2+sh[k]*.4,.38,100 if np.ptp(sh)>0 else 45)
                s.text(f'image-label-{i}',X+q+.2,y+.35,1.75,1.1,[[(name,c,True)],[(txt,'tx1',strong)]],18,'l','ctr')
            z=np.zeros(N)
            image(1,1.45,EMITTER_1 if st==0 else z,'Emitter 1',BLUE,'blurred' if st==0 else 'clear',st==1)
            if st==0:
                s.b=[b for b in s.b if 'name="!!img1-' not in b]; s.pic('img1-blur','rIdBlur1',9.35,1.45,1.75,'Computed image of emitter 1 through the sample: blurred')
            if st==2:
                image(2,3.75,z,'Emitter 2',ORANGE,'still blurred',True); s.b=[b for b in s.b if 'name="!!img2-' not in b]
                s.pic('img2-blur','rIdBlur1',9.35,3.75,1.75,'Computed image of emitter 2 behind the mirror shape of emitter 1: still blurred')
            if st==2: s.text('6-caption',9.35,5.75,3.4,.7,[[('Each region needs','tx1',False)],[('its own mirror shape','accent6',True)]],17)
            out.append(s)
        out[2].transition=FADE
        return out
    return slide6
slide6=_slide6()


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
