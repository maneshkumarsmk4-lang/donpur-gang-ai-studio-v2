
import os
import platform
from datetime import datetime

PROJECT_NAME = "DONPUR GANG AI STUDIO"

def show_dashboard():
    print("=" * 45)
    print(PROJECT_NAME)
    print("=" * 45)
    print("Production System: READY")
    print("Operating System:", platform.system())
    print("Python Version:", platform.python_version())
    print("Date:", datetime.now().strftime("%Y-%m-%d"))
    print("Paid APIs: DISABLED")
    print("Free Tools: ENABLED")
    print("=" * 45)

def create_folders():
    folders = [
        "assets",
        "characters",
        "scripts",
        "audio",
        "videos",
        "shorts",
        "episodes",
        "exports"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print("Folder ready:", folder)

if __name__ == "__main__":
    show_dashboard()
    create_folders()
    print("\nDONPUR GANG STUDIO initialized!")
  
