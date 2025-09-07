import markdown2
from fpdf import FPDF
import os

md_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'docs', 'architecture.md'))
pdf_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'docs', 'architecture.pdf'))

with open(md_path, 'r', encoding='utf-8') as f:
    md_content = f.read()

html = markdown2.markdown(md_content)

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, 'BlogWriter Architecture Design Document', ln=True, align='C')
        self.ln(10)

    def chapter_body(self, html):
        self.set_font('Arial', '', 10)
        # Remove HTML tags for simple text rendering
        import re
        text = re.sub('<[^<]+?>', '', html)
        # Replace problematic Unicode characters
        text = text.replace('\u2192', '->').replace('→', '->')
        self.multi_cell(0, 8, text)

pdf = PDF()
pdf.add_page()
pdf.chapter_body(html)
pdf.output(pdf_path)
print(f"PDF exported to {pdf_path}")
