"""Draws assets/chip-v3.svg, the profile header. Run from the repo root: python scripts/chip_header.py"""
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
# "JUSTIN LO" in JetBrains Mono Bold (OFL), converted to outlines so it renders the same everywhere.
NAME_PATH="M13.5 0.5Q7.95 0.5 4.725 -2.5500000000000003Q1.5 -5.6000000000000005 1.5 -10.8H7.75Q7.75 -8.1 9.275 -6.525Q10.8 -4.95 13.5 -4.95Q16.150000000000002 -4.95 17.700000000000003 -6.5Q19.25 -8.05 19.25 -10.75V-36.5H25.5V-10.75Q25.5 -5.550000000000001 22.275 -2.5250000000000004Q19.05 0.5 13.5 0.5ZM45.0 0.5Q39.65 0.5 36.625 -2.4250000000000003Q33.6 -5.3500000000000005 33.6 -10.4V-36.5H39.9V-10.450000000000001Q39.9 -7.8500000000000005 41.2 -6.4Q42.5 -4.95 45.0 -4.95Q47.45 -4.95 48.775000000000006 -6.4Q50.1 -7.8500000000000005 50.1 -10.450000000000001V-36.5H56.400000000000006V-10.4Q56.400000000000006 -5.3500000000000005 53.400000000000006 -2.4250000000000003Q50.400000000000006 0.5 45.0 0.5ZM75.15 0.5Q71.45 0.5 68.67500000000001 -0.8Q65.9 -2.1 64.375 -4.525Q62.85 -6.95 62.85 -10.3H69.0Q69.0 -7.8500000000000005 70.675 -6.4Q72.35 -4.95 75.15 -4.95Q77.85 -4.95 79.425 -6.375Q81.0 -7.800000000000001 81.0 -10.200000000000001Q81.0 -12.0 79.975 -13.375Q78.95 -14.75 77.05 -15.25L72.15 -16.5Q68.2 -17.5 65.9 -20.25Q63.6 -23.0 63.6 -26.8Q63.6 -31.450000000000003 66.65 -34.225Q69.7 -37.0 74.8 -37.0Q78.25 -37.0 80.825 -35.75Q83.4 -34.5 84.80000000000001 -32.225Q86.2 -29.950000000000003 86.2 -26.900000000000002H80.1Q80.1 -29.0 78.65 -30.3Q77.2 -31.6 74.8 -31.6Q72.45 -31.6 71.075 -30.325000000000003Q69.7 -29.05 69.7 -27.0Q69.7 -25.3 70.67500000000001 -24.200000000000003Q71.65 -23.1 73.4 -22.6L78.45 -21.35Q82.5 -20.35 84.825 -17.35Q87.15 -14.350000000000001 87.15 -10.200000000000001Q87.15 -6.95 85.67500000000001 -4.55Q84.2 -2.15 81.5 -0.825Q78.8 0.5 75.15 0.5ZM101.85 0.0V-30.85H92.3V-36.5H117.7V-30.85H108.15V0.0ZM124.5 0.0V-5.65H131.85V-30.85H124.5V-36.5H145.5V-30.85H138.15V-5.65H145.5V0.0ZM153.6 0.0V-36.5H161.25L171.4 -7.0Q171.25 -8.6 171.1 -10.775Q170.95 -12.950000000000001 170.825 -15.2Q170.7 -17.45 170.7 -19.200000000000003V-36.5H176.4V0.0H168.75L158.7 -29.5Q158.8 -28.05 158.95 -26.0Q159.1 -23.950000000000003 159.2 -21.800000000000004Q159.3 -19.650000000000002 159.3 -17.85V0.0ZM216.05 0.0V-36.5H222.3V-5.65H237.8V0.0ZM255.0 0.5Q249.75 0.5 246.675 -2.5Q243.6 -5.5 243.6 -10.8V-25.700000000000003Q243.6 -31.0 246.675 -34.0Q249.75 -37.0 255.0 -37.0Q260.25 -37.0 263.325 -34.0Q266.4 -31.0 266.4 -25.75V-10.8Q266.4 -5.5 263.325 -2.5Q260.25 0.5 255.0 0.5ZM255.0 -5.0Q257.55 -5.0 258.85 -6.375Q260.15 -7.75 260.15 -10.3V-26.200000000000003Q260.15 -28.75 258.85 -30.125Q257.55 -31.5 255.0 -31.5Q252.45 -31.5 251.14999999999998 -30.125Q249.85 -28.75 249.85 -26.200000000000003V-10.3Q249.85 -7.75 251.14999999999998 -6.375Q252.45 -5.0 255.0 -5.0Z"
A(f'<path transform="translate({(CX0+CX1)/2-135:.1f} {CY0+76})" d="{NAME_PATH}" fill="#f3e9cf"/>')
A(f'<text x="{(CX0+CX1)//2}" y="{CY0+102}" class="t" text-anchor="middle">ECE · UNIVERSITY OF TORONTO</text>')
A(f'<text x="{(CX0+CX1)//2}" y="{CY0+118}" class="t" text-anchor="middle">RTL · FPGA · PCB · FIRMWARE</text>')
# animated packets on top
for d,c,dur,delay,rev in TR:
    A(f'<path d="{d}" pathLength="100" class="{"r" if rev else "p"}" stroke="{c}" stroke-dasharray="10 100" style="animation-duration:{dur}s;animation-delay:{delay}s"/>')
A(f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" rx="4" fill="url(#sheen)"/>')
A('</svg>')
open('assets/chip-v3.svg','w').write('\n'.join(o)+'\n')
