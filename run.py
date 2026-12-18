"""
Quick start script for the ID Scanning System
"""
import sys
import os
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent / "backend"))

if __name__ == "__main__":
    import uvicorn
    os.chdir("backend")
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )

