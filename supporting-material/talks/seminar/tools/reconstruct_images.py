"""Export the images of slides 20 and 21 of seminar.pptx from the saved run of the first gel scene.

    python reconstruct_images.py <workspace.npz of the run> <capture .tiff> <output folder>

Writes the PNGs and images.json (sources, windows, shifts and regions), which
reconstruct.build takes as its images and meta. Reads the run, never reruns it.
"""
import sys,json,hashlib,numpy as np
from PIL import Image
from scipy.ndimage import shift as nshift
run,capture,out=sys.argv[1:4]; out+='/'; z=np.load(run,allow_pickle=True); frame=np.asarray(Image.open(capture))
CX,CY,PITCH=2723,2346,400                     # center of the central view, zero-based, and the view pitch
o=np.array([[frame[CY-200+(j-3)*PITCH:CY+200+(j-3)*PITCH,CX-200+(i-3)*PITCH:CX+200+(i-3)*PITCH] for j in range(7)] for i in range(7)]).astype(float)   # o[i,j]: column i, row j
a=z['global_rectified_views'];r=z['pixel_rectified_views'];G=z['average_rectified_global_image'];sh=z['global_rectification_matrix'][3,3]
fy=z['pixel_displacements_y'];fx=z['pixel_displacements_x']
BL=np.array([0x1f,0xa9,0xd6]);OR=np.array([0xe8,0x86,0x2a])
V=(0,5); ROI=(80,75,250); H=48; PAD=12; REG={'1':(98,130),'2':(258,202)}
rec={}; STEPS=14
def save(name,arr,k,**info):
    im=Image.fromarray(arr); im=im.resize((im.width*k,im.height*k),0); im.save(out+name+'.png',optimize=True)
    rec[name]=dict(sha256=hashlib.sha256(open(out+name+'.png','rb').read()).hexdigest(),enlargement=f'{k}x nearest neighbor',**info)
n=lambda x,w,g=.7:np.clip((x-w[0])/(w[1]-w[0]),0,1)**g
def rgba(v,c): return np.dstack([np.broadcast_to(c,v.shape+(3,)).astype('uint8'),(255*v).round().astype('uint8')])
def add(b,o_): return np.clip(b[...,None]*BL+o_[...,None]*OR,0,255).astype('uint8')
C=o[3,3]; E_=o[V]; y,x,L=ROI
wC=(110.,float(np.percentile(C[y:y+L,x:x+L],99.8))); wE=(110.,float(np.percentile(a[V][y:y+L,x:x+L],99.8)))
save('view-center-blue',rgba(n(C,wC),BL),3,content='center view (4,4), raw, as a blue transparency',displayWindow=wC,gamma=.7)
save('view-edge-orange',rgba(n(E_,wE),OR),3,content='view (1,6), raw, as an orange transparency',displayWindow=wE,gamma=.7)
save('overlay-global',add(n(C,wC)[y:y+L,x:x+L],n(a[V],wE)[y:y+L,x:x+L]),4,content='center view (blue) plus view (1,6) after its global shift (orange), added',cropColumnRowWidthHeight=[x,y,L,L],displayWindow=[wC,wE],gamma=.7)
# averages: every view moved by a fraction t of its saved global shift
wG=(90.,float(np.percentile(G[98:316,137:260],99.8)))
for t in (0,.25,.5,.75,1):
    A=np.zeros((400,400))
    for i,j in np.ndindex(7,7): A+=nshift(o[i,j],t*sh[i,j],order=1,mode='constant',cval=0)
    A/=49
    if t==1: print('t=1 equals G:',np.abs(A-G).max())
    save(f'average-{int(t*100):03d}',(255*n(A,wG,.8)[y:y+L,x:x+L]).round().astype('uint8'),4,content=f'mean of the 49 raw views, each moved by {t:g} of its saved global shift'+(' (this is G)' if t==1 else ''),cropColumnRowWidthHeight=[x,y,L,L],displayWindow=wG,gamma=.8)
wg=(120.,float(np.percentile(G[y:y+L,x:x+L],99.8)))
save('overlay-G',add(n(G,wg)[y:y+L,x:x+L],n(a[V],wE)[y:y+L,x:x+L]),4,content='global-stage average G (blue) plus view (1,6) after its global shift (orange), added',cropColumnRowWidthHeight=[x,y,L,L],displayWindow=[wg,wE],gamma=.7)
D={}
for k,(ry,rx) in REG.items():
    g=G[ry:ry+H,rx:rx+H]; wide=np.s_[ry-PAD:ry+H+PAD,rx-PAD:rx+H+PAD]; A,Rr=a[V][ry:ry+H,rx:rx+H],r[V][ry:ry+H,rx:rx+H]
    w1=(float(np.percentile(g,30)),float(np.percentile(g,99.7))); w2=(float(np.percentile(A,40)),float(np.percentile(A,99.7)))
    c=np.clip(A-np.percentile(A,85),0,None); d=[float((c*f[ry:ry+H,rx:rx+H,V[0],V[1]]).sum()/c.sum()) for f in(fy,fx)]
    D[k]=d
    # every pixel moves along its own saved shift, from the globally aligned view (step 00) to the locally rectified one (last step)
    U=16; yy,xx=np.mgrid[:H*U,:H*U]; py,px=ry+yy//U,rx+xx//U; dy,dx=fy[py,px,V[0],V[1]],fx[py,px,V[0],V[1]]; bl=n(g,w1,.8).repeat(U,0).repeat(U,1)
    for q in range(STEPS+1):
        t=q/STEPS; t=t*t*(3-2*t); view=a[V][np.floor(ry+(yy+.5)/U-t*dy).astype(int),np.floor(rx+(xx+.5)/U-t*dx).astype(int)]
        if q==STEPS: print(k,'last step equals the saved result:',np.array_equal(view[::U,::U],Rr) and np.array_equal(view[U-1::U,U-1::U],Rr))
        if q==0: print(k,'first step equals the aligned view:',np.array_equal(view[::U,::U],A))
        save(f'region{k}-step{q:02d}',add(bl,n(view,w2,.8)),1,content=f'G (blue) plus view (1,6) (orange), added; every pixel moved by {t:.3f} of its saved local shift',cropColumnRowWidthHeight=[rx,ry,H,H],displayWindow=[w1,w2],gamma=.8,pixelsPerCameraPixel=U)
json.dump(dict(images=rec,globalShiftRowColumn=sh[V].tolist(),regionMeanShiftRowColumn=D,steps=STEPS,roi=ROI,regions=REG,H=H,PAD=PAD),open(out+'images.json','w'),indent=1)
print(sh[V],D); 
