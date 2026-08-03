from pathlib import Path
import os

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# --------------------------------------------------
# Project Paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
UPLOAD_DIR = DATA_DIR / "uploads"
CHROMA_DB_DIR = DATA_DIR / "chroma"

# Create directories if they don't exist
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
CHROMA_DB_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# Google Gemini
# --------------------------------------------------

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

LLM_MODEL = "models/gemini-3.6-flash"

EMBEDDING_MODEL = "models/gemini-embedding-2"

# --------------------------------------------------
# Text Splitting
# --------------------------------------------------

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# --------------------------------------------------
# Retrieval
# --------------------------------------------------

TOP_K_RESULTS = 3

# --------------------------------------------------
# LLM Parameters
# --------------------------------------------------

TEMPERATURE = 0.2