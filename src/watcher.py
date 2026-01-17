import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from .config import INPUT_DIR, OUTPUT_DIR
from .generators.resume import convert_markdown_to_pdf
from .generators.slides import create_presentation
from .generators.dashboard import update_dashboard
from .local_sync import sync_file, append_to_log
from .ai_engine import enhance_slide_content

class PortfolioHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.is_directory:
            return
        
        filename = os.path.basename(event.src_path)
        if not filename.endswith(".md"):
            return
            
        # Ignore files that are already enhanced to prevent infinite loops
        if "_enhanced" in filename:
            return

        print(f"Detected change in {filename}")
        time.sleep(1) # Debounce

        source_path = event.src_path
        base_name = os.path.splitext(filename)[0]
        
        if "resume" in filename.lower():
            output_filename = f"{base_name}.pdf"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            
            if convert_markdown_to_pdf(source_path, output_path):
                sync_file(output_path)
                append_to_log(f"Generated Resume: {output_filename}")
                update_dashboard([])

        elif "pitch" in filename.lower() or "slide" in filename.lower():
            # 1. Generate Barebone Version
            output_filename = f"{base_name}_barebone.pptx"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            
            if create_presentation(source_path, output_path):
                sync_file(output_path)
                append_to_log(f"Generated Barebone Pitch: {output_filename}")
            
            # 2. Generate AI Enhanced Version
            with open(source_path, "r", encoding="utf-8") as f:
                raw_content = f.read()
            
            enhanced_content = enhance_slide_content(raw_content)
            enhanced_md_path = os.path.join(INPUT_DIR, f"{base_name}_enhanced.md")
            
            # Write enhanced markdown (optional, for debugging/viewing)
            with open(enhanced_md_path, "w", encoding="utf-8") as f:
                f.write(enhanced_content)
            
            enhanced_pptx_filename = f"{base_name}_enhanced.pptx"
            enhanced_pptx_path = os.path.join(OUTPUT_DIR, enhanced_pptx_filename)
            
            if create_presentation(enhanced_md_path, enhanced_pptx_path):
                sync_file(enhanced_pptx_path)
                append_to_log(f"[AI] Generated Enhanced Pitch: {enhanced_pptx_filename}")
            
            update_dashboard([])
        
        else:
            print(f"Unknown file type: {filename}. Skipping.")

def start_watching():
    print(f"Monitoring {INPUT_DIR} for changes...")
    event_handler = PortfolioHandler()
    observer = Observer()
    observer.schedule(event_handler, INPUT_DIR, recursive=False)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    start_watching()
