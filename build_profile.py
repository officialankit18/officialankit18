import json, shutil, pathlib, requests, textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.font_manager import FontProperties
from PIL import Image

root=pathlib.Path('work/profile'); assets=root/'assets'; assets.mkdir(exist_ok=True)
shutil.copyfile('C:/Users/Ankit Yadav/Downloads/Untitled design.png',assets/'ankit-original.png')
photo=Image.open(assets/'ankit-original.png')
repos=json.loads(pathlib.Path('work/repos.json').read_text(encoding='utf-8'))
user=requests.get('https://api.github.com/users/officialankit18').json()
font=FontProperties(fname='C:/Windows/Fonts/comic.ttf'); bold=FontProperties(fname='C:/Windows/Fonts/comicbd.ttf')
plt.rcParams['svg.fonttype']='path'
def panel(name,h):
 f=plt.figure(figsize=(12,h/100),dpi=140,facecolor='#fbfcff'); a=f.add_axes([0,0,1,1]); a.set_xlim(0,1200); a.set_ylim(h,0); a.axis('off'); return f,a
def txt(a,x,y,s,size=20,color='#17243c',b=False): a.text(x,y,s,fontproperties=bold if b else font,fontsize=size,color=color,va='top')
def box(a,x,y,w,h,c='#eef3ff'): a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=20',facecolor=c,edgecolor='#c4d1ed',linewidth=1.3))
def line(a,x,y,w): a.plot([x,x+w*.5,x+w],[y,y-4,y],color='#7392ff',lw=3,solid_capstyle='round')
def save(f,n): f.savefig(assets/(n+'.svg')); f.savefig(assets/(n+'.png'),dpi=140); plt.close(f)
f,a=panel('hero',530)
txt(a,45,38,'Hi there!  /  welcome to my corner',20,color='#4666be')
txt(a,42,105,"I'm Ankit Yadav",39,b=True); line(a,45,180,560)
txt(a,48,215,'B.Tech CSE @ PSIT, Kanpur',23)
txt(a,48,264,'Full Stack Developer | AI Enthusiast',22)
txt(a,48,325,'Building practical solutions with code.\nCurious every day. Creating with purpose.',20)
box(a,45,430,565,55); txt(a,65,441,'Kanpur, India  /  Code. Build. Learn. Repeat.',17)
a.imshow(photo,extent=(710,1106,510,15),aspect='auto'); save(f,'hero')
f,a=panel('about',350)
txt(a,40,30,'A little about me',27,b=True); line(a,40,85,360)
txt(a,40,110,'Computer Science student building practical,\nuser-focused applications. Interested in\nfull stack development, AI integration,\nbackend engineering and scalable systems.',19)
txt(a,650,30,'Tools in my notebook',27,b=True); line(a,650,85,470)
txt(a,650,110,'React / JavaScript / TypeScript\nNode.js / Express / MongoDB\nPython / C++ / PHP / MySQL\nREST APIs / WebGIS / Git / Postman',19)
txt(a,40,290,'Learning by building. Solving real problems, one project at a time.',18,color='#4666be'); save(f,'about')
f,a=panel('builder',610)
box(a,110,0,48,115,'#dce7ff'); box(a,40,88,365,475,'#eef3ff')
txt(a,65,110,'ANKIT / BUILDER PASS',19,b=True)
a.imshow(photo,extent=(110,330,425,150),aspect='auto')
txt(a,65,438,'Ankit Yadav',28,b=True); txt(a,65,490,'Full Stack Developer\nPSIT Kanpur / India',16)
txt(a,465,45,'Real work. Always learning.',30,b=True); line(a,470,105,660)
values=[(str(len(repos)),'Public repos'),(str(sum(r['stargazers_count'] for r in repos)),'Repo stars'),(str(user.get('followers',0)),'Followers')]
for i,(v,l) in enumerate(values):
 x=470+i*235; box(a,x,145,210,135); txt(a,x+18,165,v,34,color='#5077d5',b=True); txt(a,x+18,225,l,16)
txt(a,470,315,'Now building',23,b=True)
txt(a,470,360,'Useful web experiences, AI-powered tools,\nand systems that solve everyday problems.',20)
txt(a,470,440,'185+ DSA problems / freelance delivery\nHackathons / research / student guidance',18)
txt(a,470,535,'Public GitHub snapshot / 09 December 2026',13,color='#61708c'); save(f,'builder')
f,a=panel('connect',390)
txt(a,40,30,"Let's connect",32,b=True); line(a,40,92,370)
a.imshow(photo,extent=(100,324,385,105),aspect='auto')
txt(a,475,35,'Build something meaningful.',28,b=True)
txt(a,475,105,'Ideas, collaborations, freelance work\nor a good conversation about technology.',20)
txt(a,475,205,'Find me through the cards below.',20,color='#4666be'); save(f,'connect')
links=[('LinkedIn','Connect & exchange ideas','https://www.linkedin.com/in/ankityadav-304a932a9/'),('GitHub','Explore everything I build','https://github.com/officialankit18'),('LeetCode','Problem solving notebook','https://leetcode.com/u/__official_ankit_/')]
for name,desc,url in links:
 f,a=panel(name,120); box(a,5,5,1190,110); txt(a,35,20,name,26,b=True); txt(a,430,35,desc+'  >',21); save(f,name.lower())
md='# Ankit Yadav\n\n![Ankit Yadav — developer introduction](assets/hero.png)\n\n![About me and tech stack](assets/about.svg)\n\n## Projects / my complete public notebook\n\n'
colors=['#eef4ff','#f4efff','#fff0f5','#eff9f0']
projects=[r for r in repos if r['name']!='officialankit18']
priority=['Shiksharthi','room-companion','Fridge-to-Fusion','Van-Amriti-Portal-Atlas']
projects.sort(key=lambda r:(priority.index(r['name']) if r['name'] in priority else 99,r['name'].lower()))
for i,r in enumerate(projects):
 title=r['name'].replace('-',' ').strip(); title={'Fridge-to-Fusion':'FridgeFusion','room-companion':'RoomCompanion','Van-Amriti-Portal-Atlas':'Vanamriti'}.get(r['name'],title)
 desc=r['description'] or 'Explore the source code and project details in this repository.'
 desc=desc.replace('वन','Van').encode('ascii','ignore').decode(); desc=desc.split('Frontend link:')[0].split('LinkedIn:')[0].strip().strip('"')
 f,a=panel('project',245); box(a,8,8,1184,229,colors[i%4]); txt(a,35,25,textwrap.fill(title,60),23,b=True)
 txt(a,35,95,textwrap.fill(desc,95)[:410],16)
 txt(a,35,208,(r['language'] or 'Project')+' / Explore repository >',13,color='#4666be'); n=f'project-{i:02}'; save(f,n)
 md+=f'[![{title}](assets/{n}.svg)]({r["html_url"]})\n\n'
 if r.get('homepage') and r['homepage'].startswith('http'): md+=f'[Live project]({r["homepage"]})\n\n'
md+='[Profile source repository](https://github.com/officialankit18/officialankit18)\n\n![Builder pass and GitHub snapshot](assets/builder.png)\n\n'
md+='## Research & milestones\n\n- B.Tech CSE at PSIT Kanpur; CGPA: 7.94/10 (as listed in my profile).\n- OCR and Blockchain Based Framework for Secure Land Record Digitization — listed as under review.\n- 185+ LeetCode problems solved; qualified internal Smart India Hackathon rounds twice.\n- Freelance web delivery, production deployments, and AI/career guidance sessions for students.\n\n'
md+='### Selected live work\n\n[Shiksharthi](https://shiksharthi.online) · [Vanamriti](https://vanamriti-portal.netlify.app/) · [Land record research](https://research-kadh.onrender.com/) · [MJEC School](https://mjeckanpur.in/) · [Client portfolio](https://himanshusinghparmar.info/)\n\n'
md+='![Let us connect](assets/connect.png)\n\n'
for name,desc,url in links: md+=f'[![{name} — {desc}](assets/{name.lower()}.svg)]({url})\n\n'
md+='*Building reliable software, solving real-world problems, and learning something new every day.*\n'
(root/'README.md').write_text(md,encoding='utf-8')
shutil.copyfile('work/repos.json',root/'public-repositories.json')
print('Built',len(projects),'project cards and all profile sections.')

