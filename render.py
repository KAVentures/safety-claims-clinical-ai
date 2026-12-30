from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
import re,html
for name,f in [('Body','Serif'),('Head','Sans-Bold'),('Strong','Serif-Bold')]:
 fm.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/DejaVu'+f+'.ttf'))
fm.registerFontFamily('Body',normal='Body',bold='Strong')
c=Canvas('Clinical_AI_safety_claims_v4.pdf',invariant=1,pagesize=(595,842))
c.setTitle('What does a clinical AI safety statement rule out?')
for i,page in enumerate(open('manuscript.md').read().split('\n---\n'),1):
 def render(s,draw):
    y=778
    for line in page.splitlines():
        if not line or line.startswith('|---'):continue
        if line.startswith('|'):
            fields=line.strip('|').split('|')
            head=fields[0] in ['Function','Assumed case detection','Measure','Where events could be missed']
            w=[107,52,336] if fields[0] in ['Function','Observation','Interpretation','Attribution','Signal review','Objective'] else ([217,131,147] if i in (4,5) else [160,165,170])
            if draw:
                c.setFillColor('#145954' if head else '#eef5f5');c.rect(50,y-19,495,18,fill=1,stroke=0)
                c.setFillColor('white' if head else '#132535');c.setFont('Head' if head else 'Body',9)
                for j,v in enumerate(fields):
                    assert c.stringWidth(v,'Head' if head else 'Body',9)<w[j]-6,v
                    c.drawString(56+sum(w[:j]),y-13,v)
            y-=20
            continue
        a=line.startswith('# ');b=line.startswith('## ')
        size=19 if a else 12 if b else s
        st=ParagraphStyle('p',fontName='Head' if a or b else 'Body',fontSize=size,leading=size*1.29,textColor='#103043' if not b else '#116962')
        p=Paragraph(re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',html.escape(line.lstrip('# '))),st)
        y-=p.wrap(495,800)[1]+(4 if b else 0)
        if draw:p.drawOn(c,50,y)
        y-=5 if i==9 else 8
    return y
 s=11.5
 while render(s,False)<49:s-=.1
 print(i,s,render(s,True))
 c.setFillColor('#176761');c.setFont('Head',8);c.drawString(50,803,'CLINICAL AI    /    RESEARCH METHODS                                          30 DECEMBER 2026')
 c.setFont('Head',8);c.drawString(50,26,'SAFETY STATEMENTS     •     AUTHOR REVIEW DRAFT     /     V4');c.drawRightString(545,26,str(i)+'   /   9');c.showPage()
c.save()
