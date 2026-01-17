import sys
import os

# Ensure the current directory is in the python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from src.watcher import start_watching
except ImportError:
    # Fallback if run directly
    from src.watcher import start_watching

if __name__ == "__main__":
    print("[INFO] Starting AI Native Portfolio Automation...")
    print("   - Watching 'input/' folder")
    print("   - Syncing to 'mock_drive/'")
    print("   - Press Ctrl+C to stop")
    start_watching()
