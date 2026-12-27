from pathlib import Path

# paths
# root: note-taker/
BASE_PATH = Path(__file__).resolve().parents[2]

# front end: note-taker/frontend
FRONTEND_PATH = BASE_PATH / "frontend"

# back end: note-taker/backend
BACKEND_PATH = BASE_PATH / "backend"

# database path
DATABASE_PATH = BACKEND_PATH / "data"
