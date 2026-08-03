from pathlib import Path
import shutil

CHROMA_DB_DIR = Path(r"D:\projects\resume-rag-poc\data\chroma")

try:
    if CHROMA_DB_DIR.exists():
        shutil.rmtree(CHROMA_DB_DIR)
        print("✅ Chroma database deleted successfully.")
    else:
        print("Database folder does not exist.")
except PermissionError:
    print("❌ Database is currently in use. Stop the Streamlit app first.")
except Exception as e:
    print(f"Error: {e}")