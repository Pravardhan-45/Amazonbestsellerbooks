import markdown
from weasyprint import HTML, CSS
import os

md_file = "COMPLETE_INTERVIEW_PREP.md"
pdf_file = "Pocket_FM_Interview_Prep.pdf"

# Read markdown
with open(md_file, "r", encoding="utf-8") as f:
    text = f.rom_string()

# Convert to HTML
html_content = markdown.markdown(text, extensions=['tables'])

# Wrap in basic HTML structure with styling
full_html = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }}
        h1 {{ color: #1a1a2e; border-bottom: 2px solid #eee; padding-bottom: 10px; }}
        h2 {{ color: #2a2a4a; margin-top: 30px; }}
        h3 {{ color: #4a4a6a; }}
        p {{ margin-bottom: 15px; }}
        li {{ margin-bottom: 8px; }}
        hr {{ border: 0; border-top: 1px solid #ddd; margin: 30px 0; }}
        strong {{ color: #000; }}
        @page {{ margin: 2cm; }}
    </style>
</head>
<body>
    {html_content}
</body>
</html>
"""

# Generate PDF with WeasyPrint
HTML(string=full_html).write_pdf(pdf_file)
print(f"✅ Successfully created {pdf_file}")
