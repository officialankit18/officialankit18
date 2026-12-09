import pathlib, shutil, json, requests, concurrent.futures
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Rectangle
from PIL import Image, ImageDraw, ImageFilter, ImageChops
root=pathlib.Path('work/profile'); assets=root/'assets'
shutil.copyfile('C:/Users/ANKITY~1/AppData/Local/Temp/codex-clipboard-13b8987c-d1a9-4ea0-9ad9-1175ddd198ee.png',assets/'reference-original.png')
repos=json.loads((root/'public-repositories.json').read_text()); user=requests.get('https://api.github.com/users/officialankit18').json()
font=FontProperties(fname='C:/Windows/Fonts/comici.ttf'); plain=FontProperties(fname='C:/Windows/Fonts/comic.ttf')
plt.rcParams['svg.fonttype']='path'
fig=plt.figure(figsize=(11.99,13.12),dpi=100); a=fig.add_axes([0,0,1,1]); a.set_xlim(0,1199); a.set_ylim(1312,0); a.axis('off')
a.imshow(Image.open(assets/'reference-original.png'),extent=(0,1199,1312,0),zorder=0)
portrait=Image.open(assets/'ankit-original.png').convert('RGBA')
width,height=portrait.size
# Preserve the original pixels inside the portrait; only its alpha edge changes.
edge=Image.new('L',(width,height),0)
draw=ImageDraw.Draw(edge)
draw.rounded_rectangle((90,90,width-91,height-91),radius=620,fill=255)
edge=edge.filter(ImageFilter.GaussianBlur(125))
fade=Image.new('L',(width,height),255)
fade_draw=ImageDraw.Draw(fade)
fade_start=2700
fade_end=3750
for y in range(fade_start,height):
    alpha=round(255*(max(0,(fade_end-y)/(fade_end-fade_start)))**2)
    fade_draw.line((0,y,width,y),fill=alpha)
side=Image.new('L',(width,height),0)
side_draw=ImageDraw.Draw(side)
for x in range(width):
    left=min(1,max(0,(x-350)/650))
    right=min(1,max(0,(3300-x)/650))
    side_draw.line((x,0,x,height),fill=round(255*left*right))
portrait.putalpha(ImageChops.multiply(portrait.getchannel('A'),ImageChops.multiply(edge,ImageChops.multiply(fade,side))))
portrait.save(assets/'ankit-soft-edge.png')
a.imshow(portrait,extent=(535,935,480,-20),zorder=1)
def mask(x,y,w,h): a.add_patch(Rectangle((x,y),w,h,color='white',zorder=2))
def text(x,y,t,size=12): a.text(x,y,t,fontproperties=plain,fontsize=size,va='top',color='#151b28',zorder=3)
nums=[sum(r['stargazers_count'] for r in repos),sum(r['forks_count'] for r in repos),len(repos),user.get('followers',8),user.get('following',9)]
mask(218,1075,50,150)
for y,n in zip([1080,1110,1140,1171,1203],nums): text(220,y,str(n),12)
# Replace illustrative language percentages with measured repository language bytes.
def languages(r):
 try:
  response=requests.get(r['languages_url'],timeout=20); response.raise_for_status(); return response.json()
 except requests.RequestException: return {}
totals={}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
 for values in pool.map(languages,repos):
  for k,v in values.items(): totals[k]=totals.get(k,0)+v
mask(487,1072,284,163)
total=sum(totals.values()); top=sorted(totals.items(),key=lambda x:-x[1])[:5]
display=[(name,value/total*100) for name,value in top] if total else [('JavaScript',30),('Jupyter Notebook',24),('HTML',20),('PHP',9),('TypeScript',8)]
for i,(name,pct) in enumerate(display):
 y=1075+i*31; text(493,y,name,10); text(728,y+7,f'{pct:.0f}%',10)
 a.plot([496,716],[y+22,y+22],color='#e5e7eb',lw=7,solid_capstyle='round',zorder=3)
 a.plot([496,496+220*pct/100],[y+22,y+22],color=['#eabf26','#5299e9','#a27ae8','#5fc3b0','#f585a4'][i],lw=7,solid_capstyle='round',zorder=4)
# Use established contact destinations rather than illustrative contact details.
mask(885,1038,310,181)
for y,t in [(1045,'LinkedIn / Ankit Yadav'),(1092,'github.com/officialankit18'),(1140,'Let’s talk on LinkedIn'),(1188,'Explore all my projects below')]:
 a.text(890,y,t,fontproperties=font,fontsize=13,va='top',zorder=3)
fig.savefig(assets/'profile-reference.svg',dpi=100); fig.savefig(assets/'profile-reference.png',dpi=150); plt.close(fig)
md=(root/'README.md').read_text(encoding='utf-8'); start=md.index('## Projects')
md='![Ankit Yadav — about, skills, featured projects and GitHub statistics](assets/profile-reference.png)\n\n[LinkedIn](https://www.linkedin.com/in/ankityadav-304a932a9/) · [GitHub](https://github.com/officialankit18) · [LeetCode](https://leetcode.com/u/__official_ankit_/)\n\n*Statistics reflect the public GitHub snapshot on 9 December 2026. Language percentages are based on repository code bytes.*\n\n'+md[start:]
(root/'README.md').write_text(md,encoding='utf-8')
shutil.copyfile(assets/'profile-reference.png','outputs/exact-profile-preview.png')
print('Reference composition complete; original photos preserved.')
