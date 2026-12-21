"""Draws assets/die-shot.svg, the profile header: a procedurally generated FPGA die photo (JPEG, embedded) with annotations and animated clock/lane signals on top. Run from the repo root: python scripts/die_header.py"""
import numpy as np, base64, io, math
from PIL import Image, ImageDraw, ImageFilter
rng=np.random.default_rng(502)
S=2; W,H=1000,360; w,h=W*S,H*S

def smooth(shape, scale):
    a=rng.random((shape[0]//scale+2, shape[1]//scale+2)).astype(np.float32)
    im=Image.fromarray((a*255).astype(np.uint8)).resize((shape[1]+scale*2, shape[0]+scale*2), Image.BICUBIC)
    return np.asarray(im,dtype=np.float32)[:shape[0],:shape[1]]/255

img=np.zeros((h,w,3),np.float32); img[:]=(0.045,0.045,0.05)
# geometry in 1x
D=(16,12,984,348)
def R(x0,y0,x1,y1): return slice(y0*S,y1*S), slice(x0*S,x1*S)
def fill(box,col): img[R(*box)]=col
def tint(box,arr): img[R(*box)]=arr

# die base: bronze metal with speckle
ys,xs=R(*D); dh,dw=img[ys,xs].shape[:2]
base=np.array([0.36,0.31,0.20],np.float32)
n=smooth((dh,dw),3)*0.7+rng.random((dh,dw)).astype(np.float32)*0.3
img[ys,xs]=base*(0.75+0.35*n[...,None])

def logic(box,col,row=6):
    sl=R(*box); hh,ww=img[sl].shape[:2]
    blk=rng.random((hh//2+1,ww//3+1)).astype(np.float32)
    blk=np.kron(blk,np.ones((2,3),np.float32))[:hh,:ww]
    rows=((np.arange(hh)//(row*S))%2)[:,None]*0.12
    v=0.78+0.22*blk-rows*0.8
    img[sl]=np.array(col,np.float32)*v[...,None]

def sram(box,hue_shift=0.0,pitch=2):
    sl=R(*box); hh,ww=img[sl].shape[:2]
    y=np.arange(hh)[:,None]; x=np.arange(ww)[None,:]
    g=(np.sin(x*math.pi/pitch)**2*0.5+np.sin(y*math.pi/(pitch+1))**2*0.5)
    t=(y/hh*1.3+x/ww*0.6+hue_shift)
    # thin-film-ish iridescence: purple -> teal -> gold
    c=np.stack([0.30+0.06*np.sin(2*math.pi*t),0.30+0.06*np.sin(2*math.pi*t+2.1),0.40+0.07*np.sin(2*math.pi*t+4.2)],-1)
    img[sl]=c*(0.72+0.38*g[...,None])

def dsp(box):
    sl=R(*box); hh,ww=img[sl].shape[:2]
    y=np.arange(hh)[:,None]; x=np.arange(ww)[None,:]
    tile=((y%(18*S))<2)|((x%(ww))<2)
    v=0.8+0.25*rng.random((hh,ww))
    c=np.array([0.22,0.30,0.34],np.float32)*v[...,None]
    c[tile]=(0.55,0.5,0.36)
    img[sl]=c

def metalplane(box):
    sl=R(*box); hh,ww=img[sl].shape[:2]
    y=np.arange(hh)[:,None]; x=np.arange(ww)[None,:]
    dummy=((x%8)<4)&((y%8)<4)
    v=0.86+0.08*smooth((hh,ww),40)
    c=np.array([0.40,0.34,0.22],np.float32)*v[...,None]
    c[dummy]*=0.9
    img[sl]=c

# pad ring zone
fill((16,12,984,34),(0.2,0.19,0.15)); fill((16,326,984,348),(0.2,0.19,0.15))
fill((16,12,36,348),(0.2,0.19,0.15)); fill((964,12,984,348),(0.2,0.19,0.15))
# left: transceiver column (analog, copper)
logic((38,36,92,324),(0.42,0.27,0.20),row=9)
# hard IP blocks
logic((96,36,252,176),(0.30,0.33,0.22))        # PCIe HIP (Altera)
sram((200,46,246,166),0.15,pitch=2)            # its buffers
logic((96,184,252,324),(0.26,0.30,0.30))       # EDL RF/embedded
sram((102,250,150,318),0.55)
logic((748,36,906,324),(0.34,0.29,0.22))       # HPVDT IO/power
sram((852,46,900,120),0.35)
# right IO column
sl=R(910,36,962,324); hh,ww=img[sl].shape[:2]
yy=np.arange(hh)[:,None]
img[sl]=np.array([0.30,0.28,0.24])*(0.8+0.3*((yy%(12*S))<(9*S)))[...,None]*np.ones((1,ww,1))
# fabric columns
x=256; kinds="LLLBLLDLLLBLLLDLLBLLL"
cw=(744-256)/len(kinds)
for i,k in enumerate(kinds):
    x0=int(256+i*cw); x1=int(256+(i+1)*cw)-1
    if k=='L': logic((x0,36,x1,324),(0.50,0.43,0.28))
    elif k=='B': sram((x0,36,x1,324),i*0.07)
    else: dsp((x0,36,x1,324))
# clock rows (HCLK) as darker bands
for yc in (108,180,252):
    fill((256,yc-1,744,yc+1),(0.16,0.15,0.12))
# center hole for etched name
metalplane((372,122,628,238))

ys,xs=R(*D)
f=smooth(img[ys,xs].shape[:2],160)
wash=np.stack([0.5+0.5*np.sin(6.2*f),0.5+0.5*np.sin(6.2*f+2.3),0.5+0.5*np.sin(6.2*f+4.4)],-1)
img[ys,xs]=img[ys,xs]*(0.9+0.16*wash)
im=Image.fromarray((np.clip(img,0,1)*255).astype(np.uint8))
dr=ImageDraw.Draw(im)
# spiral inductors in transceiver column
for k,cy in enumerate((72,144,216,288)):
    cx=65
    pts=[]
    for t in np.linspace(0,8*math.pi,400):
        r=(18-t*1.6/ (2*math.pi)*1.0)*S*0.9
        a=t+math.pi/8
        # octagonal-ish
        pts.append((cx*S+r*math.cos(a)/math.cos((a%(math.pi/4))-math.pi/8)*0.95, cy*S+r*math.sin(a)/math.cos((a%(math.pi/4))-math.pi/8)*0.95))
    dr.line(pts,fill=(214,160,110),width=3)
    dr.rectangle([cx*S-30,(cy-26)*S,cx*S+30,(cy-24)*S],fill=(120,90,60))
# bond pads (aluminium, silvery)
def pad(x,y,ww,hh):
    dr.rectangle([x*S,y*S,(x+ww)*S,(y+hh)*S],fill=(176,178,180),outline=(90,90,92),width=2)
    dr.rectangle([(x+2)*S,(y+2)*S,(x+ww-2)*S,(y+hh-2)*S],fill=(198,200,202))
for xx in range(44,956,20): pad(xx,16,12,14); pad(xx,330,12,14)
for yy in range(42,320,20): pad(19,yy,14,12); pad(967,yy,14,12)
# seal ring
dr.rectangle([D[0]*S+4,D[1]*S+4,D[2]*S-4,D[3]*S-4],outline=(150,128,80),width=2)
dr.rectangle([D[0]*S+9,D[1]*S+9,D[2]*S-9,D[3]*S-9],outline=(105,90,60),width=1)

# thin-film interference wash across the whole die
a=np.asarray(im,dtype=np.float32)/255
# light falloff
yy,xx=np.mgrid[0:h,0:w]
v=1.08-0.35*(((xx-w*0.42)/w)**2+((yy-h*0.4)/h)**2)
a*=v[...,None]
im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.45))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=84); jpg=base64.b64encode(buf.getvalue()).decode()

print('jpeg KB',len(buf.getvalue())//1024)

# ---------- SVG overlay ----------
o=[];A=o.append
A(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="An annotated FPGA die with JUSTIN LO etched in the top metal. Hard blocks are labelled RTL Systems Architect at Altera, Embedded Systems at EDL and Head of Electronics at UofT HPVDT; smaller blocks in the fabric are Healfy, the RC rover, the FPGA synth, the squat judge and the SSB demodulator.">')
A('''<defs><style>
.r{font:700 11px 'Helvetica Neue',Arial,sans-serif;fill:#fff;letter-spacing:.3px}
.rs{font:400 9.5px 'Helvetica Neue',Arial,sans-serif;fill:#fff;opacity:.85}
.p{font:700 9.5px ui-monospace,'SFMono-Regular',Consolas,monospace;fill:#fff;letter-spacing:.4px}
.etch{font:900 44px 'Arial Black','Helvetica Neue',Arial,sans-serif;letter-spacing:3px}
.mk{font:700 9px ui-monospace,'SFMono-Regular',Consolas,monospace;letter-spacing:1.5px}
.clk{fill:none;stroke-width:2.4;stroke-linecap:round;animation:go linear infinite}
@keyframes go{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}
@media (prefers-reduced-motion: reduce){.clk{animation:none}}
</style>
<linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3e3b4"/><stop offset=".55" stop-color="#cdb47a"/><stop offset="1" stop-color="#a88d55"/></linearGradient>
<filter id="glow" filterUnits="userSpaceOnUse" x="0" y="0" width="1000" height="360"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>''')
A(f'<rect width="{W}" height="{H}" rx="12" fill="#0b0b0d"/>')
A(f'<image x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none" href="data:image/jpeg;base64,{jpg}"/>')
# clock network + lanes (animated)
paths=[('M500 36 V122','#ffe08a',2.2,0),('M500 238 V324','#ffe08a',2.2,-1.1),
       ('M256 108 H744','#ffe08a',3.4,-.4),('M744 252 H256','#ffe08a',3.4,-1.9),('M256 180 H372','#ffe08a',2.0,-.7),('M744 180 H628','#ffe08a',2.0,-1.5),
       ('M252 70 H92','#8fe3ff',1.6,0),('M92 140 H252','#8fe3ff',1.6,-.8),
       ('M252 220 H92','#9dffc4',1.8,-.3),('M92 290 H252','#9dffc4',1.8,-1.2),
       ('M748 100 H962','#ffb38a',1.7,-.2),('M962 260 H748','#ffb38a',1.7,-1.0)]
for d,c,dur,dl in paths:
    A(f'<path d="{d}" fill="none" stroke="{c}" stroke-opacity=".22" stroke-width="1"/>')
    A(f'<path d="{d}" pathLength="100" class="clk" stroke="{c}" stroke-dasharray="7 100" filter="url(#glow)" style="animation-duration:{dur}s;animation-delay:{dl}s"/>')
# etched name (top-metal die art)
A('<g text-anchor="middle">')
A('<text x="501" y="196" class="etch" fill="#15100a" opacity=".8">JUSTIN LO</text>')
A('<text x="500" y="195" class="etch" fill="url(#metal)">JUSTIN LO</text>')
A('<text x="500" y="146" class="mk" fill="#d9c48f">JL0502 · REV B · © 2026</text>')
A('<text x="500" y="222" class="mk" fill="#d9c48f">ECE · UNIVERSITY OF TORONTO</text>')
A('</g>')
# annotations: roles (amber) and projects (cyan), die-shot style outlines
def ann(x0,y0,x1,y1,col,lines,cls=('r','rs'),dash=None):
    A(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="{col}" stroke-width="1.6"{" stroke-dasharray=%s" % chr(34)+dash+chr(34) if dash else ""}/>')
    tw=max(len(t) for t in lines)*(6.25 if cls[0]=='r' else 6.2)+12
    th=6+13*len(lines)
    A(f'<rect x="{x0}" y="{y0}" width="{tw:.0f}" height="{th}" fill="#000" fill-opacity=".62"/>')
    yy=y0+13
    for i,t in enumerate(lines):
        A(f'<text x="{x0+6}" y="{yy}" class="{cls[0] if i==0 else cls[1]}">{t}</text>'); yy+=13
amber='#ffc857'; cyan='#5ee7ff'
ann(96,36,252,176,amber,['RTL SYSTEMS ARCHITECT','@ Altera · PCIe Gen4 DMA'])
ann(96,184,252,324,amber,['EMBEDDED SYSTEMS','@ EDL · cellular telemetry'])
ann(748,36,906,324,amber,['HEAD OF ELECTRONICS','@ UofT HPVDT · speedbikes'])
ann(262,40,352,100,cyan,['RC_ROVER'],('p','p'))
ann(648,40,738,100,cyan,['FPGA_SYNTH'],('p','p'))
ann(440,40,560,100,cyan,['HEALFY'],('p','p'))
ann(262,262,352,320,cyan,['SQUAT_JUDGE'],('p','p'))
ann(648,262,738,320,cyan,['SSB_DEMOD'],('p','p'))
A('</svg>')
open('assets/die-shot.svg','w').write('\n'.join(o)+'\n')
