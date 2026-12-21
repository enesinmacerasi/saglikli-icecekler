import subprocess,sys
from PIL import Image,ImageDraw,ImageFont
P={
6:dict(ad="Fıstık yeşili + sarı",bg="#B8DB8A",ring="#1F3B24",ol="#1F3B24",cap="#F7D51D",capd="#D9B60C",top="#FFE45C",bot="#7ED321",lem="#FFE45C",lemi="#FFF6C2",l1="#5FB236",l2="#3E8E2A",txt="#1F3B24",gl="#FFFFFF"),
7:dict(ad="Koyu yeşil + neon",bg="#16301F",ring="#C8F560",ol="#0B1A10",cap="#F7D51D",capd="#D9B60C",top="#FFE45C",bot="#A8F03C",lem="#FFE45C",lemi="#FFF6C2",l1="#A8F03C",l2="#6CC72B",txt="#C8F560",gl="#FFFFFF"),
8:dict(ad="Neon yeşil zemin",bg="#C8F560",ring="#16301F",ol="#16301F",cap="#16301F",capd="#0B1A10",top="#FFE45C",bot="#4CB944",lem="#FFE45C",lemi="#FFF6C2",l1="#4CB944",l2="#2E8B3A",txt="#16301F",gl="#FFFFFF"),
9:dict(ad="Fıstık yeşili + mor",bg="#B8DB8A",ring="#4B2E83",ol="#2A1A4A",cap="#7B4FC4",capd="#5E3AA0",top="#FFE45C",bot="#7ED321",lem="#FFE45C",lemi="#FFF6C2",l1="#5FB236",l2="#3E8E2A",txt="#4B2E83",gl="#FFFFFF"),
}
def svg(c):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080">
<defs><clipPath id="ic"><path d="M400 400 H680 V820 Q680 880 620 880 H460 Q400 880 400 820 Z"/></clipPath></defs>
<rect width="1080" height="1080" fill="{c['ring']}"/>
<circle cx="540" cy="540" r="505" fill="{c['bg']}"/>
<g transform="translate(540 395) scale(0.86) translate(-540 -575)">
<g transform="translate(735 420) rotate(18)"><circle r="132" fill="{c['ol']}"/><circle r="118" fill="{c['lem']}"/><circle r="100" fill="{c['lemi']}"/>
<g fill="{c['lem']}" stroke="{c['lemi']}" stroke-width="10"><path d="M0 0 L0 -88 A88 88 0 0 1 76 -44 Z"/><path d="M0 0 L76 -44 A88 88 0 0 1 76 44 Z"/><path d="M0 0 L76 44 A88 88 0 0 1 0 88 Z"/><path d="M0 0 L0 88 A88 88 0 0 1 -76 44 Z"/><path d="M0 0 L-76 44 A88 88 0 0 1 -76 -44 Z"/><path d="M0 0 L-76 -44 A88 88 0 0 1 0 -88 Z"/></g><circle r="12" fill="{c['lemi']}"/></g>
<g stroke="{c['ol']}" stroke-width="14" stroke-linejoin="round"><path d="M330 760 C250 720 230 640 270 580 C340 610 370 690 330 760 Z" fill="{c['l1']}"/><path d="M345 770 C300 830 220 840 170 800 C210 750 290 740 345 770 Z" fill="{c['l2']}"/></g>
<path d="M325 745 C300 690 290 640 275 600" stroke="{c['ol']}" stroke-width="7" fill="none" stroke-linecap="round"/>
<g transform="translate(540 600) rotate(-7) translate(-540 -600)">
<path d="M412 412 H692 V832 Q692 892 632 892 H472 Q412 892 412 832 Z" fill="#000" opacity="0.22"/>
<rect x="430" y="300" width="220" height="70" rx="18" fill="{c['cap']}" stroke="{c['ol']}" stroke-width="14"/>
<rect x="490" y="250" width="100" height="56" rx="14" fill="{c['cap']}" stroke="{c['ol']}" stroke-width="14"/>
<rect x="415" y="365" width="250" height="40" rx="10" fill="{c['capd']}" stroke="{c['ol']}" stroke-width="14"/>
<path d="M400 400 H680 V820 Q680 880 620 880 H460 Q400 880 400 820 Z" fill="{c['gl']}"/>
<g clip-path="url(#ic)"><path d="M380 520 Q450 495 540 520 T700 515 V900 H380 Z" fill="{c['top']}"/><path d="M380 670 Q460 645 540 672 T700 665 V900 H380 Z" fill="{c['bot']}"/>
<circle cx="470" cy="600" r="11" fill="#fff" opacity="0.6"/><circle cx="610" cy="760" r="14" fill="#fff" opacity="0.5"/><circle cx="575" cy="580" r="7" fill="#fff" opacity="0.6"/><circle cx="500" cy="800" r="8" fill="#fff" opacity="0.5"/>
<rect x="425" y="430" width="26" height="380" rx="13" fill="#fff" opacity="0.5"/></g>
<path d="M400 400 H680 V820 Q680 880 620 880 H460 Q400 880 400 820 Z" fill="none" stroke="{c['ol']}" stroke-width="16" stroke-linejoin="round"/>
<g stroke="{c['ol']}" stroke-width="9" stroke-linecap="round"><line x1="640" y1="470" x2="666" y2="470"/><line x1="650" y1="560" x2="666" y2="560"/><line x1="640" y1="650" x2="666" y2="650"/><line x1="650" y1="740" x2="666" y2="740"/></g></g>
<g fill="{c['gl']}" stroke="{c['ol']}" stroke-width="9"><path d="M800 690 C800 690 772 726 772 744 A28 28 0 0 0 828 744 C828 726 800 690 800 690 Z"/><path d="M760 800 C760 800 742 823 742 835 A18 18 0 0 0 778 835 C778 823 760 800 760 800 Z"/></g>
</g>
<g font-family="Anton" text-anchor="middle" fill="{c['txt']}" letter-spacing="4">
<text x="540" y="830" font-size="112">SAĞLIKLI</text>
<text x="540" y="958" font-size="112">İÇECEKLER</text></g>
</svg>'''
m=Image.new('L',(1080,1080),0);ImageDraw.Draw(m).ellipse((0,0,1079,1079),fill=255)
sheet=Image.new('RGB',(4*420+60,560),'white');d=ImageDraw.Draw(sheet)
f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',22)
for k,c in P.items():
    open(f'profil_{k}.svg','w').write(svg(c))
    subprocess.run(['rsvg-convert','-w','1080','-h','1080',f'profil_{k}.svg','-o',f'profil_{k}.png'],check=True)
    im=Image.open(f'profil_{k}.png').convert('RGB')
    x=30+(k-6)*420; sheet.paste(im.resize((380,380)),(x,30),m.resize((380,380)))
    sheet.paste(im.resize((70,70)),(x+155,470),m.resize((70,70)))
    d.text((x,410),f"{k}. {c['ad']}",fill='black',font=f)
sheet.save('paletler2.png')
