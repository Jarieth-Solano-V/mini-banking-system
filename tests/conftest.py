import sys
from pathlib import Path

# Agrega la carpeta raíz del proyecto al sys.path
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))