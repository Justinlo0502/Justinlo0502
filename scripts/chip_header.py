"""Draws assets/chip-v2.svg, the profile header. Run from the repo root: python scripts/chip_header.py"""
W,H=1000,360
o=[];A=o.append
A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Justin Lo drawn as a chip floorplan. The core in the middle is Justin; around it on a ring bus sit RTL Systems Architect at Altera, Embedded Systems at EDL, Head of Electronics at UofT HPVDT, Healfy, the RC rover, the FPGA synth, the squat judge and the SSB demodulator.">')
A('''<defs><style>
.l{font:700 10.5px ui-monospace,'SFMono-Regular',Consolas,monospace;letter-spacing:.5px;fill:#efe6cf}
.s{font:400 9px ui-monospace,'SFMono-Regular',Consolas,monospace;letter-spacing:.3px;fill:#efe6cf;opacity:.68}
.n{font:900 46px 'Arial Black','Helvetica Neue',Arial,sans-serif;letter-spacing:2px;fill:#f3e9cf}
.t{font:400 11px ui-monospace,'SFMono-Regular',Consolas,monospace;letter-spacing:2px;fill:#c2b596}
.m{font:400 8.5px ui-monospace,'SFMono-Regular',Consolas,monospace;letter-spacing:1px;fill:#8a7f68}
.bus{fill:none;stroke:#c9a24a;opacity:.5}
.p{fill:none;stroke-width:2.4;stroke-linecap:round;animation:run linear infinite}
.r{fill:none;stroke-width:2.4;stroke-linecap:round;animation:rev linear infinite}
@keyframes run{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}
@keyframes rev{from{stroke-dashoffset:0}to{stroke-dashoffset:100}}
@media (prefers-reduced-motion: reduce){.p,.r{animation:none}}
</style>
<pattern id="cells" width="6" height="5" patternUnits="userSpaceOnUse"><rect width="6" height="1.3" fill="#fff" opacity=".07"/><rect y="1.3" width="2" height="3.7" fill="#fff" opacity=".035"/></pattern>
<pattern id="sram" width="5" height="5" patternUnits="userSpaceOnUse"><rect width="3.6" height="3.6" x=".7" y=".7" fill="#fff" opacity=".12"/></pattern>
<pattern id="diag" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="1.4" height="7" fill="#fff" opacity=".08"/></pattern>
<linearGradient id="m1" gradientUnits="userSpaceOnUse" x1="0" y1="144" x2="0" y2="181"><stop offset="0" stop-color="#f6ebc8"/><stop offset="1" stop-color="#d6b86e"/></linearGradient>
<linearGradient id="core" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a2340"/><stop offset="1" stop-color="#1a2a33"/></linearGradient>
<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".05"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#9a7cff" stop-opacity=".06"/></linearGradient>
</defs>''')
A(f'<rect width="{W}" height="{H}" rx="14" fill="#0e0f13"/>')
dx,dy,dw,dh=14,12,W-28,H-24
A(f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" rx="4" fill="#191b24" stroke="#3b3a33" stroke-width="2"/>')
A(f'<rect x="{dx+5}" y="{dy+5}" width="{dw-10}" height="{dh-10}" fill="none" stroke="#6b5a2e" stroke-width="1.1" opacity=".8"/>')
pad='#c9a24a'
padsL=[];padsR=[]
for x in range(dx+28,dx+dw-22,22):
    A(f'<rect x="{x}" y="{dy+11}" width="12" height="8" fill="{pad}" opacity=".85"/>')
    A(f'<rect x="{x}" y="{dy+dh-19}" width="12" height="8" fill="{pad}" opacity=".85"/>')
for y in range(dy+30,dy+dh-26,22):
    A(f'<rect x="{dx+11}" y="{y}" width="8" height="12" fill="{pad}" opacity=".85"/>'); padsL.append(y+6)
    A(f'<rect x="{dx+dw-19}" y="{y}" width="8" height="12" fill="{pad}" opacity=".85"/>'); padsR.append(y+6)

def bus(d,color,dur,delay=0,rev=False,n=6):
    A(f'<path d="{d}" class="bus" stroke-width="{n}" />')
    anim.append((d,color,dur,delay,rev))

# geometry
CX0,CX1,CY0,CY1=330,670,112,248          # core
RX0,RX1,RY0,RY1=316,684,96,264           # ring bus
LX0,LX1=50,262; RBX0,RBX1=738,950        # side blocks
TY0,TY1=34,84; BY0,BY1=276,326           # top/bottom blocks
TR=[]  # traces: (d, color, dur, delay, rev)
def hbus(x0,y0,x1,y1,xj,n,c,base_dur,rev=False):
    """n parallel traces from (x0,y0..) to (x1,y1..), 45-degree jog starting near xj."""
    s_=5; dy=y1-y0; sgn=(1 if x1>x0 else -1)
    for i in range(n):
        ya=y0+(i-(n-1)/2)*s_; yb=y1+(i-(n-1)/2)*s_
        k=(n-1-i if dy*sgn>0 else i)
        xj_i=xj+sgn*k*s_*0.414
        d=f'M{x0} {ya:.1f} H{xj_i:.1f} L{xj_i+sgn*abs(dy):.1f} {yb:.1f} H{x1}'
        TR.append((d,c,base_dur+0.35*i,-i*0.9,rev if i%2==0 else not rev))
        A(f'<path d="{d}" fill="none" stroke="#c9a24a" stroke-width="1.6" opacity=".55" stroke-linejoin="round"/>')
        for (px,py) in ((x0,ya),(x1,yb)):
            A(f'<circle cx="{px}" cy="{py:.1f}" r="1.9" fill="#e3c36c"/>')
def vbus(x0,y0,x1,y1,yj,n,c,base_dur,rev=False):
    s_=5; dx=x1-x0; sgn=(1 if y1>y0 else -1)
    for i in range(n):
        xa=x0+(i-(n-1)/2)*s_; xb=x1+(i-(n-1)/2)*s_
        k=(n-1-i if dx*sgn>0 else i)
        yj_i=yj+sgn*k*s_*0.414
        d=f'M{xa:.1f} {y0} V{yj_i:.1f} L{xb:.1f} {yj_i+sgn*abs(dx):.1f} V{y1}'
        TR.append((d,c,base_dur+0.3*i,-i*0.7,rev if i%2==0 else not rev))
        A(f'<path d="{d}" fill="none" stroke="#c9a24a" stroke-width="1.6" opacity=".55" stroke-linejoin="round"/>')
        for (px,py) in ((xa,y0),(xb,y1)):
            A(f'<circle cx="{px:.1f}" cy="{py}" r="1.9" fill="#e3c36c"/>')

def block(x0,y0,x1,y1,fill,pat,lines):
    A(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{fill}"/><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="url(#{pat})"/><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="#fff" stroke-opacity=".16"/>')
    y=y0+17
    for i,t in enumerate(lines):
        A(f'<text x="{x0+9}" y="{y}" class="{"l" if i==0 else "s"}">{t}</text>'); y+=13 if i==0 else 12

# side blocks (roles + healfy)
sides=[(LX0,58,LX1,158,'#2c2550','cells',['RTL SYSTEMS ARCHITECT','@ altera','pcie gen4 dma · agilex 5'],'#b9a4ff',108),
       (LX0,200,LX1,300,'#1f4245','sram',['EMBEDDED SYSTEMS','@ edl','cellular telemetry · zephyr'],'#7fd1c4',250),
       (RBX0,58,RBX1,158,'#4b3d18','cells',['HEAD OF ELECTRONICS','@ uoft hpvdt','speedbike boards · CAN'],'#f2c14e',108),
       (RBX0,200,RBX1,300,'#3a2236','diag',['HEALFY','ai training coach','next.js · claude'],'#ff8fb1',250)]
for i,(x0,y0,x1,y1,f,pt,ls,c,by) in enumerate(sides):
    left = x0==LX0
    # bus from block to ring
    core_y = (150 if y0<150 else 212)
    if left: hbus(x1,by,CX0,core_y,270,4,c,2.4,rev=(i%2==1))
    else:    hbus(x0,by,CX1,core_y,730,4,c,2.4,rev=(i%2==1))
    # io stubs to pads
    py=[p for p in (padsL if left else padsR) if y0+8<p<y1-8][:3]
    for p in py:
        d2 = f'M{dx+19} {p} H{x0}' if left else f'M{x1} {p} H{dx+dw-19}'
        A(f'<path d="{d2}" class="bus" stroke-width="1.5"/>')
    if py:
        p=py[len(py)//2]
        d2 = f'M{dx+19} {p} H{x0}' if left else f'M{x1} {p} H{dx+dw-19}'
        TR.append((d2,c,2.2,-i*0.5,not left))
    block(x0,y0,x1,y1,f,pt,ls)

# top/bottom project blocks
tb=[(338,TY0,494,TY1,'#22343f','sram',['RC_ROVER','stm32f446 controller'],'#7fd1c4'),
    (506,TY0,662,TY1,'#2c2550','diag',['FPGA_SYNTH','12-voice verilog'],'#b9a4ff'),
    (338,BY0,494,BY1,'#1f4245','cells',['SQUAT_JUDGE','nios v · vga'],'#7fd1c4'),
    (506,BY0,662,BY1,'#4a2c22','diag',['SSB_DEMOD','20 m sideband radio'],'#ff9a6b')]
for i,(x0,y0,x1,y1,f,pt,ls,c) in enumerate(tb):
    mx=(x0+x1)//2
    tx = 420 if x0<500 else 580
    if y0==TY0: vbus(mx,y1,tx,CY0,y1+4,3,c,1.4,rev=(i%2==0))
    else:       vbus(mx,y0,tx,CY1,y0-4,3,c,1.4,rev=(i%2==0))
    block(x0,y0,x1,y1,f,pt,ls)
# core
A(f'<rect x="{CX0}" y="{CY0}" width="{CX1-CX0}" height="{CY1-CY0}" fill="url(#core)"/>')
A(f'<rect x="{CX0}" y="{CY0}" width="{CX1-CX0}" height="{CY1-CY0}" fill="url(#cells)"/>')
A(f'<rect x="{CX0}" y="{CY0}" width="{CX1-CX0}" height="{CY1-CY0}" fill="none" stroke="#c9a24a" stroke-width="1.5" opacity=".9"/>')
A(f'<text x="{CX0+9}" y="{CY0+15}" class="m">CORE0</text>')
A(f'<text x="{CX1-9}" y="{CY0+15}" class="m" text-anchor="end">JL-0502 · REV B · 2026</text>')
GLYPHS={'J':["..###","...#.","...#.","...#.","...#.","#..#.",".##.."],
 'U':["#...#"]*6+[".###."],
 'S':[".####","#....","#....",".###.","....#","....#","####."],
 'T':["#####"]+["..#.."]*6,
 'I':["#####"]+["..#.."]*5+["#####"],
 'N':["#...#","##..#","#.#.#","#..##","#...#","#...#","#...#"],
 'L':["#...."]*6+["#####"],
 'O':[".###.","#...#","#...#","#...#","#...#","#...#",".###."],' ':["....."]*7}
def layout_text(txt,cx,top,cell):
    width=(len(txt)*6-1)*cell; x0=cx-width/2
    for k,ch in enumerate(txt):
        g=GLYPHS[ch]; gx=x0+k*6*cell
        for r,row in enumerate(g):
            for c,v in enumerate(row):
                if v=='#':
                    A(f'<rect x="{gx+c*cell:.1f}" y="{top+r*cell:.1f}" width="{cell+0.3:.1f}" height="{cell+0.3:.1f}" fill="url(#m1)"/>')
        # contact/via dots on stroke ends, like metal with vias
    for k,ch in enumerate(txt):
        g=GLYPHS[ch]; gx=x0+k*6*cell
        for r,row in enumerate(g):
            for c,v in enumerate(row):
                if v=='#' and (r*5+c)%4==1:
                    A(f'<rect x="{gx+c*cell+cell*0.32:.1f}" y="{top+r*cell+cell*0.32:.1f}" width="{cell*0.36:.1f}" height="{cell*0.36:.1f}" fill="#7a6331" opacity=".55"/>')
layout_text("JUSTIN LO",(CX0+CX1)//2,CY0+32,5.2)
A(f'<text x="{(CX0+CX1)//2}" y="{CY0+102}" class="t" text-anchor="middle">ECE · UNIVERSITY OF TORONTO</text>')
A(f'<text x="{(CX0+CX1)//2}" y="{CY0+118}" class="t" text-anchor="middle">RTL · FPGA · PCB · FIRMWARE</text>')
# animated packets on top
for d,c,dur,delay,rev in TR:
    A(f'<path d="{d}" pathLength="100" class="{"r" if rev else "p"}" stroke="{c}" stroke-dasharray="10 100" style="animation-duration:{dur}s;animation-delay:{delay}s"/>')
A(f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" rx="4" fill="url(#sheen)"/>')
A('</svg>')
open('assets/chip-v2.svg','w').write('\n'.join(o)+'\n')
