import subprocess, math, sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,"build")
os.makedirs(OUT,exist_ok=True)
RED="#D22B2B"; CREAM="#F5F5DC"; CH="#333333"; CHROME="#C9CCD1"
def star(cx,cy,R,r=None,rot=-90):
    r=r or R*0.4; pts=[]
    for i in range(10):
        a=math.radians(rot+i*36); rad=R if i%2==0 else r
        pts.append(f"{cx+rad*math.cos(a):.1f},{cy+rad*math.sin(a):.1f}")
    return " ".join(pts)
F='font-family="Poppins" font-weight="700"'
icons={}
icons["our-work"]=f'''
<rect x="-190" y="-90" width="380" height="170" rx="18" fill="{CREAM}"/>
<text x="0" y="38" text-anchor="middle" {F} font-size="128" fill="{RED}" letter-spacing="6">1234</text>
<path d="M-230,110 H230 V150 H-230Z" fill="{CREAM}"/>
<path d="M-230,110 H230" stroke="{CH}" stroke-width="6"/>
<polygon points="{star(0,-150,34)}" fill="{CREAM}"/>'''
icons["pricing"]=f'''
<path d="M-115,-170 H115 V100 L0,195 L-115,100Z" fill="{CREAM}" stroke="{CREAM}" stroke-width="12" stroke-linejoin="round"/>
<circle cx="0" cy="-120" r="30" fill="{RED}"/>
<text x="0" y="62" text-anchor="middle" {F} font-size="200" fill="{RED}">$</text>'''
icons["book-now"]=f'''
<rect x="-170" y="-140" width="340" height="320" rx="28" fill="{CREAM}"/>
<rect x="-170" y="-140" width="340" height="86" rx="28" fill="{CREAM}"/>
<path d="M-170,-54 H170" stroke="{RED}" stroke-width="10"/>
<rect x="-105" y="-185" width="28" height="80" rx="14" fill="{CREAM}" stroke="{RED}" stroke-width="10"/>
<rect x="77" y="-185" width="28" height="80" rx="14" fill="{CREAM}" stroke="{RED}" stroke-width="10"/>
<path d="M-75,60 L-20,115 L80,5" fill="none" stroke="{RED}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'''
icons["service-areas"]=f'''
<path d="M0,210 C-40,150 -150,60 -150,-45 A150,150 0 0 1 150,-45 C150,60 40,150 0,210Z" fill="{CREAM}"/>
<circle cx="0" cy="-50" r="58" fill="{RED}"/>
<ellipse cx="0" cy="232" rx="95" ry="16" fill="{CREAM}" opacity="1"/>'''
icons["reviews"]=f'''
<polygon points="{star(0,0,215,85)}" fill="{CREAM}" stroke="{CREAM}" stroke-width="14" stroke-linejoin="round"/>
<polygon points="{star(-215,150,48,20)}" fill="{CREAM}" stroke="{CREAM}" stroke-width="6" stroke-linejoin="round"/>
<polygon points="{star(215,150,48,20)}" fill="{CREAM}" stroke="{CREAM}" stroke-width="6" stroke-linejoin="round"/>'''
icons["add-ons"]=f'''
<rect x="-250" y="-120" width="270" height="190" rx="14" fill="{CREAM}"/>
<path d="M30,-70 H120 L215,10 V70 H30Z" fill="{CREAM}" stroke="{CREAM}" stroke-width="10" stroke-linejoin="round"/>
<path d="M60,-40 H112 L170,14 H60Z" fill="{RED}"/>
<rect x="-250" y="52" width="465" height="26" fill="{CREAM}"/>
<circle cx="-150" cy="92" r="52" fill="{CREAM}" stroke="{RED}" stroke-width="12"/>
<circle cx="-150" cy="92" r="16" fill="{RED}"/>
<circle cx="130" cy="92" r="52" fill="{CREAM}" stroke="{RED}" stroke-width="12"/>
<circle cx="130" cy="92" r="16" fill="{RED}"/>
<path d="M-205,-70 q20,-26 40,0 t40,0 t40,0" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>
<path d="M-205,-30 q20,-26 40,0 t40,0 t40,0" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>'''
icons["promos"]=f'''
<path d="M-220,-110 H220 V-35 A40,40 0 0 0 220,45 V120 H-220 V45 A40,40 0 0 0 -220,-35Z" fill="{CREAM}" transform="rotate(-8)"/>
<g transform="rotate(-8)">
<path d="M95,-90 V100" stroke="{RED}" stroke-width="8" stroke-dasharray="16 14"/>
<text x="-62" y="46" text-anchor="middle" {F} font-size="150" fill="{RED}">$10</text>
<text x="158" y="38" text-anchor="middle" {F} font-size="52" fill="{RED}" transform="rotate(90 158 0)">OFF</text></g>'''
icons["fonts"]=f'''<text x="0" y="70" text-anchor="middle" font-family="Bitter" font-weight="900" font-size="215" fill="{CREAM}" letter-spacing="4">123</text><path d="M-190,120 H190" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/><path d="M-190,-120 H190" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/>'''
icons["faq"]=f'''
<path d="M-200,-170 H200 A40,40 0 0 1 240,-130 V70 A40,40 0 0 1 200,110 H-30 L-130,200 V110 H-200 A40,40 0 0 1 -240,70 V-130 A40,40 0 0 1 -200,-170Z" fill="{CREAM}"/>
<text x="0" y="45" text-anchor="middle" {F} font-size="240" fill="{RED}">?</text>'''

def ring():
    n=84
    def row(r,off):
        c=2*math.pi*r; d=c/n
        return f'<circle cx="540" cy="960" r="{r}" fill="none" stroke="{CH}" stroke-width="30" stroke-dasharray="{d:.3f} {d:.3f}" stroke-dashoffset="{off*d:.3f}" transform="rotate(-90 540 960)"/>'
    return f'''<circle cx="540" cy="960" r="413" fill="none" stroke="{CREAM}" stroke-width="66"/>
{row(398,0)}{row(428,1)}
<circle cx="540" cy="960" r="372" fill="none" stroke="{CREAM}" stroke-width="7"/>'''

def svg(name,body,label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">
<rect width="1080" height="1920" fill="{RED}"/>
{ring()}
<g transform="translate(540,960) scale(1.25)"><g transform="translate(7,7)" opacity="1">{body.replace(CREAM,CH).replace(RED,CH)}</g>{body}</g>
</svg>'''
for k,v in icons.items():
    sp=os.path.join(OUT,f"{k}.svg"); open(sp,"w").write(svg(k,v,k))
    subprocess.run(["rsvg-convert","-w","1080","-h","1920",os.path.join(OUT,f"{k}.svg"),"-o",os.path.join(OUT,f"cover-{k}.png")],check=True)
print("ok")
