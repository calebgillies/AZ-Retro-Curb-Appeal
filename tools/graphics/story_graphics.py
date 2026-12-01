import base64, subprocess, math, os
RED="#D22B2B"; CREAM="#F5F5DC"; CH="#333333"; CHROME="#C9CCD1"; WHITE="#FFFFFF"
HERE=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(HERE,"inputs")+"/"; OUT=os.path.join(HERE,"build")+"/"; os.makedirs(OUT,exist_ok=True)
def b64(n,mime): return f"data:{mime};base64,"+base64.b64encode(open(P+n,"rb").read()).decode()
IMG={k:b64(k+".jpg","image/jpeg") for k in ["flag","cactus","grass","plain"]}; LOGO=b64("logo.png","image/png")
H='font-family="Bitter" font-weight="900"'; B='font-family="Poppins" font-weight="700"'; M='font-family="Poppins" font-weight="500"'
R='font-family="Bitter" font-weight="800" font-style="italic"'
def text(x,y,s,size,fill,font=H,anchor="middle",extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {font} font-size="{size}" fill="{fill}" {extra}>{s}</text>'
def photo(i,key,x,y,w,h,r=28,border=CREAM,bw=8,rot=0,fx=0.5,fy=0.5):
    cx,cy=x+w/2,y+h/2
    return f'''<g transform="rotate({rot} {cx} {cy})"><rect x="{x-bw}" y="{y-bw}" width="{w+2*bw}" height="{h+2*bw}" rx="{r+bw}" fill="{border}"/>
<clipPath id="c{i}{key}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>
<image href="{IMG[key]}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#c{i}{key})"/></g>'''
def checker(y,h=40,sq=20,col=CH,bg=CREAM):
    return f'''<defs><pattern id="ck{y}" width="{sq*2}" height="{sq*2}" patternUnits="userSpaceOnUse"><rect width="{sq*2}" height="{sq*2}" fill="{bg}"/><rect width="{sq}" height="{sq}" fill="{col}"/><rect x="{sq}" y="{sq}" width="{sq}" height="{sq}" fill="{col}"/></pattern></defs>
<rect x="0" y="{y}" width="1080" height="{h}" fill="url(#ck{y})"/>'''
def footer():
    return f'''{checker(1556)}<rect y="1596" width="1080" height="96" fill="{CH}"/><rect y="1596" width="1080" height="4" fill="{CHROME}"/>
{text(60,1634,"TEXT US",19,CHROME,M,"start",'letter-spacing="3"')}{text(60,1672,"(520) 736-2552",34,CREAM,B,"start")}
{text(1020,1634,"BOOK ONLINE",19,CHROME,M,"end",'letter-spacing="3"')}{text(1020,1672,"azretrocurbappeal.com",32,CREAM,B,"end")}'''
def logo(cx=540,y=250,s=170): return f'<image href="{LOGO}" x="{cx-s/2}" y="{y}" width="{s}" height="{s}"/>'
def wrap(bg,body,top_checker=True):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="{bg}"/>
{checker(0,40,20,CH,CREAM) if top_checker else ""}{body}{footer()}</svg>'''
def pill(x,y,w,h,fill,label,size,tc,r=None):
    r=r if r is not None else h/2
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'+text(x+w/2,y+h/2+size*0.35,label,size,tc,B)
def chevrons(x,y,c=CREAM):
    return "".join(f'<path d="M{x+i*44},{y} l22,0 l22,22 l-22,22 l-22,0 l22,-22Z" fill="{c}"/>' for i in range(3))
S={}
# 1 OUR WORK  (Zelda layout: hero + overlapped card, huge headline, swipe)
S["our-work"]=wrap(CH, logo(130,250,150)+photo(1,"flag",60,420,800,640,30,CREAM,8,-2,0.5,0.55)+photo(1,"cactus",540,930,440,300,26,RED,8,4,0.5,0.55)
 +text(60,1330,"FRESH CURB,",132,CREAM,H,"start")+text(60,1470,"FRESH LOOK!",132,RED,H,"start")
 +text(60,1530,"REAL CURBS  •  REAL NEIGHBORS  •  MARICOPA, AZ",24,CHROME,M,"start",'letter-spacing="2"')
 +text(900,320,"Word On The Street",38,CREAM,R,"end"))
# 2 PRICING (Arena layout: stacked headline + stacked cards)
def tier(y,name,price,desc,star=False):
    s=f'<rect x="60" y="{y}" width="960" height="200" rx="26" fill="{CREAM}" stroke="{CH}" stroke-width="6"/>'
    s+=text(100,y+78,name,56,CH,H,"start")+text(100,y+138,desc,28,CH,M,"start")
    s+=f'<rect x="740" y="{y+30}" width="250" height="140" rx="22" fill="{CH}"/>'+text(865,y+128,price,88,CREAM,H)
    if star: s+=f'<rect x="60" y="{y-18}" width="290" height="42" rx="21" fill="{CH}"/>'+text(205,y+11,"MOST POPULAR",22,CREAM,B,"middle",'letter-spacing="2"')
    return s
S["pricing"]=wrap(RED, logo(540,230,150)+text(540,520,"PREMIUM",120,CREAM,H)+text(540,650,"CURB PAINTING",96,CH,H)
 +tier(730,"CLASSIC","$60","White reflective base + bold black numbers")+tier(965,"ELITE","$79","Classic + ONE custom design or logo",True)+tier(1200,"DELUXE","$99","Classic + TWO designs or logos")
 +text(540,1450,"+ $10 flat travel fee on every booking",32,CREAM,B)+text(540,1500,"PLATINUM CUSTOM: $149 to $199, by quote",26,CREAM,M,"middle",'letter-spacing="1"'))
# 3 BOOK NOW (Arena layout: hero photo + stacked headline + steps)
def step(y,n,t):
    return f'<circle cx="112" cy="{y}" r="38" fill="{RED}"/>'+text(112,y+18,n,50,CREAM,H)+text(176,y+14,t,40,CH,B,"start")
S["book-now"]=wrap(CREAM, logo(540,200,140)+photo(3,"grass",90,370,900,520,30,CH,8,0,0.5,0.45)
 +text(540,1020,"BOOK YOUR CURB",96,CH,H)+text(540,1130,"IN 3 EASY STEPS",84,RED,H)
 +step(1215,"1","Text us or book online")+step(1295,"2","Pick your package")+step(1375,"3","We roll up and paint")
 +pill(90,1425,900,90,RED,"TEXT US (520) 736-2552",42,CREAM))
# 4 SERVICE AREAS (Dan Martell text layout: header + big statement + chips)
def chip(x,y,w,label,hot=False):
    return f'<rect x="{x}" y="{y}" width="{w}" height="74" rx="37" fill="{RED if hot else CREAM}"/>'+text(x+w/2,y+49,label,34,CREAM if hot else CH,B)
S["service-areas"]=wrap(CH, f'<clipPath id="lg"><circle cx="130" cy="330" r="62"/></clipPath><image href="{LOGO}" x="68" y="268" width="124" height="124" clip-path="url(#lg)"/>'
 +text(220,320,"AZ Retro Curb Appeal",44,CREAM,B,"start")+text(220,365,"Premium Curb Painting",30,CHROME,M,"start")
 +text(60,540,"Now painting curbs",84,CREAM,H,"start")+text(60,640,"all across the",84,CREAM,H,"start")+text(60,740,"East Valley:",84,RED,H,"start")
 +chip(60,820,250,"Maricopa",True)+chip(330,820,330,"Casa Grande")+chip(680,820,250,"Gilbert")
 +chip(60,914,270,"Chandler")+chip(350,914,320,"Sun Lakes")+chip(690,914,300,"Ahwatukee")
 +chip(60,1008,340,"Queen Creek")+chip(420,1008,380,"San Tan Valley")
 +chip(60,1102,300,"Scottsdale")+chip(380,1102,320,"East Mesa")
 +text(60,1240,"Not sure if we cover your street?",40,CREAM,B,"start")+text(60,1295,"Text your ZIP code and we'll check.",34,CHROME,M,"start")
 +pill(60,1360,520,86,RED,"TEXT (520) 736-2552",38,CREAM)
 +text(60,1500,"East Mesa only • West Mesa not included",24,CHROME,M,"start"))
# 5 REVIEWS (rating card)
def star(cx,cy,R,r,fill):
    pts=[]
    for i in range(10):
        a=math.radians(-90+i*36); rad=R if i%2==0 else r
        pts.append(f"{cx+rad*math.cos(a):.1f},{cy+rad*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{fill}" stroke-width="8" stroke-linejoin="round"/>'
S["reviews"]=wrap(RED, logo(540,230,150)+text(540,520,"NEIGHBORS WHO",74,CREAM,H)+text(540,605,"GOT NOTICED",74,CREAM,H)
 +f'<rect x="90" y="680" width="900" height="560" rx="40" fill="{CREAM}" stroke="{CH}" stroke-width="8"/>'
 +text(540,950,"5.0",300,RED,H)+"".join(star(210+i*165,1040,62,26,CH) for i in range(5))
 +text(540,1165,"GOOGLE RATING",44,CH,B,"middle",'letter-spacing="4"')+text(540,1215,"5 out of 5 stars",30,CH,M)
 +pill(130,1320,820,92,CH,"LEAVE US A GOOGLE REVIEW",40,CREAM)+text(540,1480,"Painted with us? We would love your feedback.",28,CREAM,M))
# 6 ADD-ONS (grid cards)
def ico(kind,cx,cy):
    c=CREAM
    if kind=="bin": return f'<path d="M{cx-50},{cy-30} h100 l-12,90 h-76z" fill="{c}"/><rect x="{cx-62}" y="{cy-52}" width="124" height="16" rx="6" fill="{c}"/><rect x="{cx-18}" y="{cy-68}" width="36" height="16" rx="6" fill="{c}"/><path d="M{cx-18},{cy-8} v52 M{cx+18},{cy-8} v52 M{cx},{cy-8} v52" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>'
    if kind=="wash": return f'<path d="M{cx-70},{cy-30} h70 l30,-20 v70 l-30,-20 h-70z" fill="{c}"/>'+"".join(f'<path d="M{cx+45},{cy-18+i*22} l55,{ -6+i*10}" stroke="{c}" stroke-width="9" stroke-linecap="round"/>' for i in range(3))+f'<circle cx="{cx-55}" cy="{cy+50}" r="10" fill="{c}"/><circle cx="{cx-20}" cy="{cy+62}" r="8" fill="{c}"/><circle cx="{cx+20}" cy="{cy+55}" r="9" fill="{c}"/>'
    if kind=="window": return f'<rect x="{cx-62}" y="{cy-62}" width="124" height="124" rx="10" fill="{c}"/><path d="M{cx},{cy-62} v124 M{cx-62},{cy} h124" stroke="{RED}" stroke-width="9"/>'+star(cx+52,cy-52,26,9,CH)
    if kind=="junk": return f'<rect x="{cx-70}" y="{cy-20}" width="140" height="80" rx="8" fill="{c}"/><rect x="{cx-52}" y="{cy-62}" width="70" height="42" rx="6" fill="{c}" transform="rotate(-8 {cx} {cy})"/><path d="M{cx-70},{cy+20} h140" stroke="{RED}" stroke-width="8"/><circle cx="{cx-40}" cy="{cy+66}" r="16" fill="{c}" stroke="{RED}" stroke-width="6"/><circle cx="{cx+40}" cy="{cy+66}" r="16" fill="{c}" stroke="{RED}" stroke-width="6"/>'
def card(x,y,kind,l1,l2):
    return f'<rect x="{x}" y="{y}" width="450" height="400" rx="30" fill="{RED}" stroke="{CH}" stroke-width="6"/>'+ico(kind,x+225,y+120)+text(x+225,y+265,l1,44,CREAM,H)+text(x+225,y+318,l2,36,CREAM,H)
S["add-ons"]=wrap(CREAM, logo(540,200,140)+text(540,470,"ONE TRUCK,",110,CH,H)+text(540,585,"MANY TRICKS",110,RED,H)
 +card(60,650,"bin","TRASH BIN","CLEANING")+card(570,650,"wash","PRESSURE","WASHING")+card(60,1085,"window","WINDOW","CLEANING")+card(570,1085,"junk","JUNK HAUL","REMOVAL")
 +text(540,1530,"Ask for a quote while the truck is on your street",28,CH,B))
# 7 PROMOS (Market Movers this-or-that layout)
S["promos"]=wrap(CH, logo(540,200,140)+photo(7,"cactus",70,370,440,560,26,CREAM,8,-2)+photo(7,"flag",570,370,440,560,26,CREAM,8,2)
 +text(540,1075,"FIRST CURB?",64,CREAM,H)+text(540,1200,"CODE CURB10",110,RED,H)
 +pill(190,1250,700,100,RED,"$10 OFF",64,CREAM,22)
 +text(540,1420,"For first-time customers on any curb package",30,CREAM,B)+text(540,1470,"Enter it at checkout on azretrocurbappeal.com",26,CHROME,M))
# 8 FAQ (Dan Martell text layout, Q&A)
def qa(y,n,q,a1,a2=None):
    s=f'<circle cx="100" cy="{y}" r="36" fill="{CREAM}"/>'+text(100,y+17,n,46,RED,H)+text(168,y+12,q,44,CREAM,H,"start")
    s+=text(168,y+62,a1,30,CREAM,M,"start")
    if a2: s+=text(168,y+102,a2,30,CREAM,M,"start")
    return s
S["faq"]=wrap(RED, f'<clipPath id="lg2"><circle cx="130" cy="330" r="62"/></clipPath><image href="{LOGO}" x="68" y="268" width="124" height="124" clip-path="url(#lg2)"/>'
 +text(220,320,"AZ Retro Curb Appeal",44,CREAM,B,"start")+text(220,365,"Quick answers before you book:",30,CREAM,M,"start")
 +text(60,520,"Good questions,",78,CREAM,H,"start")+text(60,610,"straight answers.",78,CH,H,"start")
 +qa(720,"1","Do I pay first?","Yes. 100% upfront, signed agreement,","then the crew rolls out.")
 +qa(900,"2","What if it rains?","Heat, monsoon, wind or humidity: we","reschedule to your next priority window.")
 +qa(1080,"3","Any HOA rules?","Check your HOA or city guidelines first.","Homeowners handle approvals.")
 +qa(1260,"4","Any extra fees?","Just a flat $10 travel fee on every","booking, in every city.")
 +pill(60,1400,640,86,CH,"QUESTIONS? TEXT US",38,CREAM))

NAMES=["DIN Next Stencil Heavy","Allerta Stencil","Black Ops One","Varsity Letter","DIN Next Stencil Light","Agincourt Com","BFC Retro Babe","Americana","Bodoni Poster","BFC Blue Sports Car","Transport","Billion Dreams"]
FIMG=[b64(f"font{i:02d}.png","image/png") for i in range(12)]
def fcard(x,y,w,h,i,lab=22):
    sw=w-28; sh=sw*69/211
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="{CREAM}" stroke="{CHROME}" stroke-width="5"/>'
      f'<image href="{FIMG[i]}" x="{x+14}" y="{y+14}" width="{sw}" height="{sh:.1f}" preserveAspectRatio="none"/>'
      +text(x+w/2,y+h-18,NAMES[i],lab,CH,B))
def fgrid(x0,y0,w,h,gx,gy,lab=22):
    return "".join(fcard(x0+(i%3)*(w+gx),y0+(i//3)*(h+gy),w,h,i,lab) for i in range(12))
S["fonts"]=wrap(CH, logo(540,215,150)+text(540,470,"PICK YOUR FONT",100,CREAM,H)+text(540,545,"12 STYLES \u2022 MAKE IT YOURS",44,RED,H)
 +fgrid(60,600,300,175,30,22,21)
 +pill(130,1420,820,92,RED,"CHOOSE YOURS WHEN YOU BOOK",38,CREAM))
# feed post 1080x1350
def feed(bg,body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="{bg}"/>
{checker(0,48,24,CH,CREAM)}{body}{checker(1210,44,22)}<rect y="1254" width="1080" height="96" fill="{CH}"/><rect y="1254" width="1080" height="4" fill="{CHROME}"/>
{text(60,1292,"TEXT US",19,CHROME,M,"start",'letter-spacing="3"')}{text(60,1330,"(520) 736-2552",34,CREAM,B,"start")}
{text(1020,1292,"BOOK ONLINE",19,CHROME,M,"end",'letter-spacing="3"')}{text(1020,1330,"azretrocurbappeal.com",32,CREAM,B,"end")}</svg>"""
FEED={"fonts":feed(RED, logo(130,66,140)+text(1020,160,"Word On The Street",44,CREAM,R,"end")
 +text(60,330,"PICK YOUR",100,CREAM,H,"start")+text(60,430,"ADDRESS FONT",100,CH,H,"start")
 +fgrid(60,478,300,160,30,14,21)
 )}
for k,v in S.items():
    open(f"{OUT}{k}.svg","w").write(v)
    subprocess.run(["rsvg-convert","-w","1080","-h","1920",f"{OUT}{k}.svg","-o",f"{OUT}story-{k}.png"],check=True)
for k,v in FEED.items():
    open(f"{OUT}feed-{k}.svg","w").write(v)
    subprocess.run(["rsvg-convert","-w","1080","-h","1350",f"{OUT}feed-{k}.svg","-o",f"{OUT}feed-{k}.png"],check=True)
print("done")
