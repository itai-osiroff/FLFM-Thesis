"""The blurred images of single emitters on slides 5a, 6a, 6c and 8a to 8c.

Each is computed, not drawn: the wave of the emitter over a round aperture, its
image by a Fourier transform (summed over a narrow band of colors, like
fluorescence), then the size of the bead. Along the middle column of the
aperture the wave is exactly the one drawn on the slides (shifts EMITTER_1, ...
of deckdraw.py); away from that column it is an invented smooth continuation,
since the slides draw one column only. Schematic: no measured data.

    png(shifts, seed, color)  ->  bytes of a square RGBA image, SPAN inches wide
"""
import io

import numpy as np
from PIL import Image
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter

SPAN=1.75                     # width of the picture on the slide, inches
PX=440                        # its pixels

def pupil_wave(sh,seed,n,side):
    """the wave whose slope along v is the shift sh; u and v in -1..1 over the aperture, v down"""
    k=len(sh); edge=np.linspace(-1,1,k+1); pot=CubicSpline(edge,np.concatenate([[0],np.cumsum(np.asarray(sh,float)*2/k)]))
    t=np.linspace(-1,1,n); u,v=np.meshgrid(t,t); w=pot(v)
    r=np.random.default_rng(seed); a=r.normal(size=5)
    # terms that vanish on the middle column u = 0, so the drawn wave stays exact there
    w=w+side*(a[0]*u**2*.6+a[1]*u**2*v*.7+a[2]*u*v*.5+a[3]*u**3*.4+a[4]*u*(v**2-.4)*.6)
    return u,v,w

def blur(sh,seed,scale=.4,dl=.10,bead=.20,side=.55):
    """image of one emitter; scale: inches per unit shift; dl: width of the diffraction spot; bead: width of the bead's own image"""
    n=257; out=np.zeros((PX,PX)); u,v,w=pupil_wave(sh,seed,n,side); disc=(u**2+v**2<=1)
    ax=(np.arange(PX)+.5)/PX*SPAN-SPAN/2
    for lam in np.linspace(.94,1.06,9):
        d=dl*lam; f=disc*np.exp(1j*np.pi*w*scale/d)            # a slope of 1 moves the image by scale inches
        K=np.exp(-1j*np.pi*np.outer(ax/d,np.linspace(-1,1,n)))   # direct transform on the pixels of the picture
        out+=np.abs(K@f@K.T)**2
    out=gaussian_filter(out,bead/SPAN*PX/2.355); return out/out.max()

def png(sh,seed,color='FFFFFF',gamma=.75,**k):
    i=blur(sh,seed,**k)**gamma; edge=np.minimum.reduce(np.meshgrid(*[np.minimum(np.arange(PX),np.arange(PX)[::-1])]*2)); i=i*np.sin(np.clip(edge/90,0,1)*np.pi/2)**2
    core=np.clip((i-.45)/.45,0,1)[...,None]; c=[int(color[j:j+2],16) for j in(0,2,4)]; rgb=np.array(c)*(1-core)+255*core
    b=io.BytesIO(); Image.fromarray(np.dstack([rgb,i*255]).round().astype('uint8'),'RGBA').save(b,'PNG',optimize=True); return b.getvalue()
