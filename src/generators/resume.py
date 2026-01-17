import markdown2
from xhtml2pdf import pisa
import os

def convert_markdown_to_pdf(source_path, output_path):
    """
    Converts a markdown file to PDF using xhtml2pdf.
    """
    with open(source_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Convert Markdown to HTML
    html_content = markdown2.markdown(text)

    # Add some basic styling
    # In a real scenario, we would load this from a css file
    styled_html = f"""
    <html>
    <head>
    <style>
        body {{ font-family: Helvetica, sans-serif; font-size: 12pt; line-height: 1.5; }}
        h1 {{ color: #2c3e50; border-bottom: 2px solid #2c3e50; padding-bottom: 10px; }}
        h2 {{ color: #34495e; margin-top: 20px; border-bottom: 1px solid #eee; }}
        ul {{ padding-left: 20px; }}
        li {{ margin-bottom: 5px; }}
    </style>
    </head>
    <body>
    {html_content}
    </body>
    </html>
    """

    # Generate PDF
    with open(output_path, "wb") as result_file:
        pisa_status = pisa.CreatePDF(
            styled_html,
            dest=result_file
        )

    if pisa_status.err:
        print(f"Error converting {source_path} to PDF")
        return False
    
    print(f"Successfully created {output_path}")
    return True
