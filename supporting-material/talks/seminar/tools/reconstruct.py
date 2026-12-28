"""The reconstruction drawings of seminar.pptx: slides 20 and 21, on top of deckdraw.py and lightpath.py.

A library, not a generator: seminar.pptx stays the master, and running a
drawing again over its slide discards edits made there in PowerPoint.

    from reconstruct import *
    build('seminar.pptx', 'copy.pptx', images, meta, notes)

images: folder written by reconstruct_images.py;
meta: its images.json, loaded; notes: {'20a': text, ...}.
On 20c a view slides inside its fixed frame because Morph moves the crop of the
picture; on 21b every pixel moves along its own shift, as a quick stack of pictures.
"""
import os
import re
import zipfile

from deckdraw import *
from lightpath import P, label, BLUE, ORANGE, GRAY

YEL='accent6'
FX,FY,FW=.6,1.639,5.194                       # the raw frame of slide 9b: 2920 px, first cell at 60 px
SX,SY,SW_=.6,1.45,3.5                         # the same frame, small
PX,PY,PW=4.4,1.45,4.85                        # the panel
RX=9.6                                        # text on the right
CENTER,EDGE=(3,3),(0,5)                       # column, row of the two views in the frame

class R(P):
    """P with cropped pictures that carry their own image files"""
    def __init__(s,title,tag,notes): super().__init__(title,tag,notes); s.files=[]
    def clicks(s,cl,auto=False):
        """as in P, plus 'in': appears at once"""
        super().clicks([[(d,n,'fade' if k=='in' else k) for d,n,k in c] for c in cl],auto)
        for c in cl:
            for d,n,k in c:
                if k!='in': continue
                t=f'spid="{s.ids[n]}"'; s.timing,j=re.subn(r'<p:animEffect (?:(?!</p:animEffect>).)*?'+t+r'.*?</p:animEffect>','',s.timing); assert j==1
                s.timing,j=re.subn(r'presetID="10"((?:(?!presetID).)*?'+t+')',r'presetID="1"\1',s.timing); assert j==1
    def img(s,name,file,x,y,w,descr,crop=None,lc=None,lw=1):
        """crop: (left, top, right, bottom) as fractions cut from the picture"""
        if file not in s.files: s.files.append(file)
        rid=f'rIdImg{s.files.index(file)+1}'
        src='' if crop is None else '<a:srcRect '+' '.join(f'{k}="{int(round(v*100000))}"' for k,v in zip('ltrb',crop))+'/>'
        s.b.append(f'<p:pic><p:nvPicPr><p:cNvPr id="{s.nid(name)}" name="{name}" descr="{escape(descr)}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="{rid}"/>{src}<a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="{E(x)}" y="{E(y)}"/><a:ext cx="{E(w)}" cy="{E(w)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>{s.line(lc,lw)}</p:spPr></p:pic>')

def frame(s,x,y,w):
    """the raw frame, its 7 x 7 grid and the two marked views"""
    px=w/2920; c=400*px; x0,y0=x+60*px,y+60*px
    s.img('!!frame','@raw-frame',x,y,w,'Raw frame of our microscope: 7 by 7 small images of the same beads',lc='accent4',lw=.75)
    for k in range(8):
        s.poly(f'!!grid-v{k}',[(x0+k*c,y0),(x0+k*c,y0+7*c)],lc='accent4',lw=1); s.poly(f'!!grid-h{k}',[(x0,y0+k*c),(x0+7*c,y0+k*c)],lc='accent4',lw=1)
    return x0,y0,c
def marks(s,x0,y0,c):
    for n_,(i,j),col in(('center',CENTER,BLUE),('edge',EDGE,ORANGE)): s.prst(f'!!mark-{n_}','rect',x0+i*c,y0+j*c,c,c,lc=col,lw=2.5)

def slide20(meta,notes):
    y,x,L=meta['roi']; dy,dx=meta['globalShiftRowColumn']; full=400.
    crop=lambda ox=0,oy=0:((x-ox)/full,(y-oy)/full,1-(x-ox+L)/full,1-(y-oy+L)/full)
    out=[]
    # 20a: two of the 49 views
    s=R('First, one shift per view','20a',notes['20a']); x0,y0,c=frame(s,FX,FY,FW)
    for n_,(i,j),f in(('center',CENTER,'view-center-blue'),('edge',EDGE,'view-edge-orange')):
        s.prst(f'20-cell-{n_}','rect',x0+i*c,y0+j*c,c,c,fill='bg1')          # hides the gray view under the colored one
        s.img(f'!!view-{n_}',f,x0+i*c,y0+j*c,c,f'The {n_} view',crop=(0,0,0,0))
    marks(s,x0,y0,c)
    s.text('20-t-frame',6.6,1.95,5.8,.7,[[('49 views',"tx1",True),(' of the same beads',"tx1",False)]],22)
    s.text('20-t-center',6.6,3.2,5.8,.8,[[('The center view',BLUE,True)],[('our reference','tx1',False)]],20)
    s.text('20-t-edge',6.6,4.5,5.8,.8,[[('One view near the edge',ORANGE,True)],[('to be matched to it','tx1',False)]],20)
    s.clicks([[(0,'!!mark-center','fade'),(0,'20-cell-center','fade'),(0,'!!view-center','fade'),(0,'20-t-center','fade'),(500,'!!mark-edge','fade'),(500,'20-cell-edge','fade'),(500,'!!view-edge','fade'),(500,'20-t-edge','fade')]])
    out.append(s)
    # 20b, 20c: the edge view on the center view, before and after its shift
    for tag,ox,oy in(('20b',0,0),('20c',dx,dy)):
        after=tag=='20c'
        s=R('Shift the whole view until it matches' if after else 'The same beads sit in different places',tag,notes[tag])
        x0,y0,c=frame(s,SX,SY,SW_); marks(s,x0,y0,c)
        s.prst('!!panel','rect',PX,PY,PW,PW,fill='bg1',lc='accent4',lw=1)
        s.img('!!view-center','view-center-blue',PX,PY,PW,'The center view, in blue',crop=crop())
        s.img('!!view-edge','view-edge-orange',PX,PY,PW,'The edge view, in orange'+(', shifted as a whole' if after else ''),crop=crop(ox,oy))
        s.text('!!t-center',RX,1.75,3.2,.7,[[('Center view',BLUE,True)],[('stays in place','tx1',False)]],18)
        s.text('!!t-edge',RX,2.75,3.2,1.0,[[('Edge view',ORANGE,True)],[('shifts as a whole' if after else 'same beads, other places','tx1',False)]],18)
        if after:
            s.img('20-match','overlay-global',PX,PY,PW,'The two views added: beads that match turn white',lc='accent4')
            s.text('20-t-white',RX,3.75,3.2,.7,[[('White','tx1',True)],[('they match','tx1',False)]],18)
            s.text('20-t-eq',RX,4.95,3.2,.9,[[('Best shift',YEL,True)],[('highest cross-correlation','tx1',False)]],18)
            s.clicks([[(200,'20-match','fade'),(200,'20-t-white','fade')],[(0,'20-t-eq','fade')]],auto=True)
        out.append(s)
    # 20d: the average of all the views, without and with their shifts
    s=R('Align all the views, then average','20d',notes['20d']); frame(s,SX,SY,SW_)
    s.text('20-t-49',SX,5.1,SW_,.7,[[('All 49 views,','tx1',True)],[('each with its own shift','tx1',False)]],18)
    for t in(0,25,50,75,100): s.img(f'20-average-{t:03d}',f'average-{t:03d}',PX,PY,PW,'Average of the 49 views '+('without aligning' if t==0 else 'after global alignment' if t==100 else 'with part of each shift applied'))
    s.prst('20-panel-line','rect',PX,PY,PW,PW,lc='accent4',lw=1)
    s.text('20-t-raw',RX,1.75,3.2,.9,[[('Average','tx1',True)],[('without aligning','tx1',False)]],18)
    s.text('20-t-global',RX,2.75,3.2,.9,[[('Global average',YEL,True)],[('after global alignment','tx1',False)]],18)
    s.clicks([[(0,'20-average-025','fade'),(700,'20-average-050','fade'),(1400,'20-average-075','fade'),(2100,'20-average-100','fade'),(1900,'20-t-raw','outfade'),(2400,'20-t-global','fade')]])
    s.transition=FADE; out.append(s)
    return out

OW=4.5                                        # the overview of slide 21
ZX,ZY,ZW=(5.7,9.33),2.0,3.4
STEP_MS=110                                   # time of one step of the per-pixel motion on 21b                   # the two enlarged regions
def slide21(meta,notes):
    y,x,L=meta['roi']; H,N_=meta['H'],meta['steps']; D=meta['regionMeanShiftRowColumn']; out=[]
    for tag in('21a','21b'):
        after=tag=='21b'
        s=R('So every pixel gets its own shift' if after else 'One shift per view is not enough',tag,notes[tag]); k=OW/L
        s.img('!!overlay-G','overlay-G',SX,SY+.05,OW,'The average after global alignment, in blue, and the edge view after its global shift, in orange',lc='accent4')
        for q,(ry,rx) in meta['regions'].items():
            bx,by,bw=SX+(rx-x)*k,SY+.05+(ry-y)*k,H*k; zx=ZX[int(q)-1]
            s.prst(f'!!box-{q}','rect',bx,by,bw,bw,lc='tx1',lw=2)
            s.text(f'!!box-n-{q}',bx+bw+.07,by,.3,.35,[[(q,'tx1',True)]],18)
            s.img(f'!!zoom-{q}',f'region{q}-step00',zx,ZY,ZW,f'Region {q}: the global average in blue, the edge view in orange')
            if after:
                for m in range(1,N_+1): s.img(f'21-region{q}-step{m:02d}',f'region{q}-step{m:02d}',zx,ZY,ZW,f'Region {q}, '+('after local refinement: the beads match' if m==N_ else f'moving, step {m} of {N_}'))
            s.prst(f'!!zoom-line-{q}','rect',zx,ZY,ZW,ZW,lc='tx1',lw=1.5)
            s.text(f'!!zoom-t-{q}',zx,ZY-.42,ZW,.35,[[(f'Region {q}','tx1',True)]],18)
            ay,ax=D[q]; g=1.15/np.hypot(ax,ay); cx,cy=zx+.62,ZY+ZW+.33
            if not after:
                s.poly(f'21-arrow-{q}',[(cx-ax*g/2,cy-ay*g/2),(cx+ax*g/2,cy+ay*g/2)],lc=YEL,lw=4,arrow=True)
                s.text(f'21-t-arrow-{q}',zx+1.4,ZY+ZW+.17,2.1,.35,[[('must move '+('right' if ax>0 else 'left'),YEL,True)]],18)
            else: s.text(f'21-t-white-{q}',zx,ZY+ZW+.17,ZW,.35,[[('White: they match','tx1',False)]],18)
        s.text('!!21-legend',SX,6.1,OW,.62,[[('Global average',BLUE,True)],[('The same edge view',ORANGE,True)]],16)
        if after:
            s.clicks([[(300+STEP_MS*m,f'21-region{q}-step{m:02d}','in') for m in range(1,N_+1) for q in '12']+[(500+STEP_MS*N_,f'21-t-white-{q}','fade') for q in '12']],auto=True); s.transition=morph(800)
        else: s.clicks([[(0,'21-arrow-1','fade'),(0,'21-t-arrow-1','fade'),(700,'21-arrow-2','fade'),(700,'21-t-arrow-2','fade')]])
        out.append(s)
    # 21c: the whole method
    s=R('The whole method: shift and average, twice','21c',notes['21c'])
    def arrows(name,x0,y0,w,f):
        s.prst(name+'-view','rect',x0,y0,w,w,fill='bg2',lc=GRAY,lw=1.25)
        for i in range(4):
            for j in range(4):
                u,v=f(i,j); cx,cy=x0+w*(i+.5)/4,y0+w*(j+.5)/4; g=w*.17/max(np.hypot(u,v),1e-6)
                s.poly(f'{name}-{i}{j}',[(cx-u*g/2,cy-v*g/2),(cx+u*g/2,cy+v*g/2)],lc=YEL,lw=2,arrow=True)
    def step(k,y0,f,head,sub,res,col):
        n0=len(s.b); arrows(f'21-step{k}',1.2,y0,1.75,f); s.group(f'21-step{k}',n0)
        n0=len(s.b); s.text(f'21-step{k}-t',3.35,y0+.4,3.6,1.0,[[(head,'tx1',True)],[(sub,GRAY,False)]],22)
        s.prst(f'21-step{k}-go','rightArrow',7.05,y0+.66,.75,.43,fill='accent4')
        s.text(f'21-step{k}-avg',8.15,y0+.4,4.4,1.0,[[('Average the views',"tx1",True)],[(res[0],col,True),(res[1],GRAY,False)]],22); s.group(f'21-step{k}-text',n0)
    step(1,1.6,lambda i,j:(.75,-.66),'1. One shift per view','global alignment',('global average',''),YEL)
    step(2,3.85,lambda i,j:(np.cos(2.9-1.0*i+.45*j),np.sin(.4+.8*j-.35*i)),'2. One shift per pixel','local refinement',('local average',': the final image'),'accent1')
    s.text('21-t-only',1.2,6.0,11,.45,[[('Only shifts and averages: ','tx1',True),('no deconvolution, nothing to invert','tx1',False)]],22)
    s.clicks([[(0,'21-step2','fade'),(0,'21-step2-text','fade')],[(0,'21-t-only','fade')]])
    s.transition=FADE; out.append(s)
    return out

def build(src,dst,images,meta,notes):
    """install both runs, then add their image files to the package"""
    runs={'20':slide20(meta,notes),'21':slide21(meta,notes)}; tmp=str(dst)+'.tmp'; install(src,tmp,runs)
    z=zipfile.ZipFile(tmp); f={n:z.read(n) for n in z.namelist()}; order=z.namelist(); z.close(); os.remove(tmp)
    num=max(int(x) for n in order for x in re.findall(r'^ppt/media/image(\d+)\.',n)); media={}
    raw=next('ppt/'+re.search(r'Target="\.\./(media/[^"]+)"',l)[1] for n in order if re.match(r'ppt/slides/slide\d+\.xml$',n) and b'"9-image-frame"' in f[n]
             for rid in [re.search(r'name="9-image-frame".*?r:embed="(\w+)"',f[n].decode(),re.S)[1]] for l in re.findall(r'<Relationship [^>]*>',f[n.replace('slides/','slides/_rels/')+'.rels'].decode()) if f'Id="{rid}"' in l)
    for states in runs.values():
        for s in states:
            n=next(n for n in order if re.match(r'ppt/slides/slide\d+\.xml$',n) and re.search(rf'<a:t>\s*{s.tag}\s+·',f[n].decode('utf8'))); rn=n.replace('slides/','slides/_rels/')+'.rels'; add=''
            for k,file in enumerate(s.files):
                if file=='@raw-frame': target=raw
                else:
                    if file not in media:
                        num+=1; media[file]=f'ppt/media/image{num}.png'; f[media[file]]=open(f'{images}/{file}.png','rb').read(); order.append(media[file])
                    target=media[file]
                add+=f'<Relationship Id="rIdImg{k+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../{target[4:]}"/>'
            f[rn]=f[rn].decode().replace('</Relationships>',add+'</Relationships>').encode()
    with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as o:
        for n in order: o.writestr(n,f[n])
    return media
