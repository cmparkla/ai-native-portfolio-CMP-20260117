import shutil
import os
import datetime
from .config import TARGET_DRIVE_DIR

def sync_file(source_path, dest_folder=None):
    """
    Copies a file to the target directory (simulating Drive upload).
    """
    if dest_folder is None:
        dest_folder = TARGET_DRIVE_DIR
    
    if not os.path.exists(dest_folder):
        print(f"Target directory {dest_folder} does not exist. Creating it.")
        os.makedirs(dest_folder, exist_ok=True)

    filename = os.path.basename(source_path)
    dest_path = os.path.join(dest_folder, filename)

    try:
        shutil.copy2(source_path, dest_path)
        print(f"Synced {filename} to {dest_folder}")
        return True
    except Exception as e:
        print(f"Failed to sync {filename}: {e}")
        return False

def append_to_log(message, log_file_name="WORK_LOG.md"):
    """
    Appends a message to a log file in the target directory.
    """
    log_path = os.path.join(TARGET_DRIVE_DIR, log_file_name)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    entry = f"- **{timestamp}**: {message}\n"
    
    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(entry)
        print(f"Logged activity: {message}")
    except Exception as e:
        print(f"Failed to update log: {e}")
