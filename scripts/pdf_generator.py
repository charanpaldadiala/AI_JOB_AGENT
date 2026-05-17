from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(content, filename):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    paragraphs = content.split("\n")

    for para in paragraphs:

        story.append(Paragraph(para, styles['BodyText']))
        story.append(Spacer(1, 10))

    doc.build(story)

    print(f"\nPDF Generated: {filename}")