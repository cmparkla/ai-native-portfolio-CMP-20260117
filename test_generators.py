import os
from src.generators.resume import convert_markdown_to_pdf
from src.generators.slides import create_presentation
from src.config import INPUT_DIR, OUTPUT_DIR

def test_resume():
    input_path = os.path.join(INPUT_DIR, "resume_sample.md")
    output_path = os.path.join(OUTPUT_DIR, "resume_sample.pdf")
    print(f"Testing Resume Generation: {input_path} -> {output_path}")
    if convert_markdown_to_pdf(input_path, output_path):
        print("Resume Generation SUCCESS")
    else:
        print("Resume Generation FAILED")

def test_slides():
    input_path = os.path.join(INPUT_DIR, "pitch_sample.md")
    output_path = os.path.join(OUTPUT_DIR, "pitch_sample.pptx")
    print(f"Testing Slide Generation: {input_path} -> {output_path}")
    if create_presentation(input_path, output_path):
        print("Slide Generation SUCCESS")
    else:
        print("Slide Generation FAILED")

if __name__ == "__main__":
    test_resume()
    test_slides()
