import os
import shutil
from src.watcher import PortfolioHandler
from src.config import INPUT_DIR, OUTPUT_DIR, TARGET_DRIVE_DIR

# Mock event class to simulate watchdog event
class MockEvent:
    def __init__(self, src_path):
        self.src_path = src_path
        self.is_directory = False

def test_ai_workflow():
    print("Testing AI Workflow...")
    
    # 1. Setup: Create a fresh pitch deck
    test_file = os.path.join(INPUT_DIR, "pitch_test_ai.md")
    with open(test_file, "w", encoding="utf-8") as f:
        f.write("# AI Startup Idea\n- Automated coding\n- Infinite scale")
    
    print(f"Created test file: {test_file}")

    # 2. Simulate Watcher Event
    handler = PortfolioHandler()
    event = MockEvent(test_file)
    
    print("Triggering handler...")
    handler.on_modified(event)

    # 3. Verify Outputs
    barebone_pptx = os.path.join(OUTPUT_DIR, "pitch_test_ai_barebone.pptx")
    enhanced_md = os.path.join(INPUT_DIR, "pitch_test_ai_enhanced.md")
    enhanced_pptx = os.path.join(OUTPUT_DIR, "pitch_test_ai_enhanced.pptx")
    dashboard_html = os.path.join(TARGET_DRIVE_DIR, "Project_Status_Dashboard.html")

    if os.path.exists(barebone_pptx):
        print(f"PASS: Barebone PPTX created: {barebone_pptx}")
    else:
        print(f"FAIL: Barebone PPTX missing")

    if os.path.exists(enhanced_md):
        print(f"PASS: Enhanced Markdown created: {enhanced_md}")
        with open(enhanced_md, "r") as f:
            print(f"   Content preview: {f.read()[:100]}...")
    else:
        print(f"FAIL: Enhanced Markdown missing")

    if os.path.exists(enhanced_pptx):
        print(f"PASS: Enhanced PPTX created: {enhanced_pptx}")
    else:
        print(f"FAIL: Enhanced PPTX missing")

    if os.path.exists(dashboard_html):
        print(f"PASS: Dashboard HTML created: {dashboard_html}")
    else:
        print(f"FAIL: Dashboard HTML missing")

if __name__ == "__main__":
    test_ai_workflow()
