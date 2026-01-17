import os

# Project Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)
INPUT_DIR = os.path.join(PROJECT_ROOT, "input")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "output")

# Target Directory (Simulating Google Drive)
# User should change this to their actual Google Drive path if they have it installed
# e.g., r"G:\My Drive\Team_Of_Wakers(TOW)"
TARGET_DRIVE_DIR = os.path.join(PROJECT_ROOT, "mock_drive")

# Ensure directories exist
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(TARGET_DRIVE_DIR, exist_ok=True)
