import re
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.colors import HexColor

doc = SimpleDocTemplate("Pocket_FM_Interview_Prep.pdf", pagesize=letter, rightMargin=50, leftMargin=50, topMargin=50, bottomMargin=50)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CustomTitle', parent=styles['Heading1'], fontSize=18, spaceAfter=20, textColor=HexColor('#1a1a2e')))
styles.add(ParagraphStyle(name='CustomH1', parent=styles['Heading1'], fontSize=14, spaceBefore=20, spaceAfter=10, textColor=HexColor('#2a2a4a')))
styles.add(ParagraphStyle(name='CustomH2', parent=styles['Heading2'], fontSize=12, spaceBefore=15, spaceAfter=8, textColor=HexColor('#3a3a5a')))
styles.add(ParagraphStyle(name='CustomBody', parent=styles['Normal'], fontSize=10, spaceAfter=10, leading=14))
styles.add(ParagraphStyle(name='CustomList', parent=styles['Normal'], fontSize=10, spaceAfter=5, leftIndent=20, leading=14))

with open("COMPLETE_INTERVIEW_PREP.md", "r", encoding="utf-8") as f:
    text = f.read()

story = []
lines = text.split('\n')

for line in lines:
    line = line.strip()
    if not line:
        continue
    
    # Process bold text
    line = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', line)
    
    if line.startswith('# '):
        story.append(Paragraph(line[2:], styles['CustomTitle']))
    elif line.startswith('## '):
        story.append(Spacer(1, 10))
        story.append(Paragraph(line[3:], styles['CustomH1']))
        story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#dddddd'), spaceBefore=5, spaceAfter=10))
    elif line.startswith('### '):
        story.append(Paragraph(line[4:], styles['CustomH2']))
    elif line.startswith('**Q: '):
        story.append(Spacer(1, 5))
        story.append(Paragraph(line, styles['CustomBody']))
    elif line.startswith('*Answer') or line.startswith('*Answer:'):
        story.append(Paragraph(f"<i>{line}</i>", styles['CustomBody']))
    elif line.startswith('- ') or line.startswith('* '):
        story.append(Paragraph(f"• {line[2:]}", styles['CustomList']))
    elif line.startswith('1.') or line.startswith('2.') or line.startswith('3.') or line.startswith('4.'):
        story.append(Paragraph(line, styles['CustomList']))
    elif line.startswith('---'):
        pass # handled by HRFlowable above
    elif line.startswith('> ') or line.startswith('Warning:') or line.startswith('Note:'):
        pass # ignore blockquotes for simplicity
    else:
        story.append(Paragraph(line, styles['CustomBody']))

doc.build(story)
print("✅ PDF generated successfully!")
