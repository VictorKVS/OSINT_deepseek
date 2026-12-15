from PIL import Image,ImageDraw,ImageFont
import math
from pathlib import Path
p=Path("dist/assets")
def f(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def text(d,xy,s,size=24,color='#d9f3f1',anchor='mm',bold=False):d.text(xy,s,font=f(size,bold),fill=color,anchor=anchor)
# Informational visual, original diagram.
w,h=900,640
im=Image.new('RGB',(w,h),'#102e42');d=ImageDraw.Draw(im)
for x in range(0,w,40):
 d.line((x,0,x,h),fill='#183e4c',width=1)
for y in range(0,h,40):d.line((0,y,w,y),fill='#183e4c',width=1)
cx,cy=450,310
for r in [95,150,205,260]:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline='#28606a',width=2)
nodes=[(450,64,'Наука','Патенты'),(720,145,'Реестры','НПА'),(750,420,'CTI / DRP','Dark web'),(450,565,'ALINA','Knowledge'),(155,420,'СМИ','Архивы'),(175,145,'Web / API','Источники')]
for x,y,a,b in nodes:
 d.line((cx,cy,x,y),fill='#4c9f9b',width=2)
 for k in [.33,.68]:
  qx,qy=cx+(x-cx)*k,cy+(y-cy)*k
  d.ellipse((qx-4,qy-4,qx+4,qy+4),fill='#7ee1cd')
 d.rounded_rectangle((x-91,y-38,x+91,y+38),12,fill='#163f4e',outline='#72bdba',width=2)
 text(d,(x,y-8),a,21,'#e5f8f6',bold=True);text(d,(x,y+16),b,16,'#a2c9ce')
d.ellipse((cx-111,cy-111,cx+111,cy+111),fill='#0e514f',outline='#59e4c5',width=4)
text(d,(cx,cy-28),'OSINT',37,'#f1fffe',bold=True);text(d,(cx,cy+10),'FACTORY',27,'#86f2d9',bold=True);text(d,(cx,cy+43),'Research engine',16,'#e1f9f2')
im.save(p/'research-network.png',optimize=True)
# Process diagram, readable in docs.
w,h=1500,710;im=Image.new('RGB',(w,h),'#f1f6f9');d=ImageDraw.Draw(im)
text(d,(750,53),'Цикл доказательного исследования',35,'#193449',bold=True)
text(d,(750,100),'Концепция взаимодействия · проектная схема, не реализация',20,'#60788c')
blocks=[(50,174,320,340,'ALINA ANALYST','Задание / дефицит','знаний','#235c91'),(400,174,670,340,'OSINT FACTORY','Поиск и сбор','материалов','#0d756d'),(750,174,1020,340,'EVIDENCE VAULT','Происхождение,','проверка, версии','#12685f'),(1100,174,1370,340,'ALINA KNOWLEDGE','RAG, граф знаний,','промпты','#235c91')]
for (x1,y1,x2,y2,t,l1,l2,c) in blocks:
 d.rounded_rectangle((x1,y1,x2,y2),18,fill=c)
 text(d,((x1+x2)//2,y1+44),t,20,'#ffffff',bold=True);text(d,((x1+x2)//2,y1+88),l1,22,'#ddf5f4');text(d,((x1+x2)//2,y1+117),l2,22,'#ddf5f4')
for x in [320,670,1020]:
 y=257;d.line((x+12,y,x+64,y),fill='#65869a',width=4);d.polygon([(x+64,y-9),(x+78,y),(x+64,y+9)],fill='#65869a')
d.line((1235,340,1235,400,750,400,750,452),fill='#65869a',width=4)
d.polygon([(740,442),(750,458),(760,442)],fill='#65869a')
d.rounded_rectangle((450,458,1050,578),18,fill='#152d44')
text(d,(750,495),'FATHER QUALIFICATION',27,'#88efda',bold=True);text(d,(750,540),'Испытания · оценка качества · доказательства',22,'#e6f4f9')
text(d,(750,649),'Источник → утверждение → проверка → результат → квалификация',20,'#476479')
im.save(p/'process.png',optimize=True)
