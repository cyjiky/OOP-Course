from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


EXPORT_DIR = BASE_DIR / "export_files"
LOGO_DIR = BASE_DIR / 'widgets' / 'icons'

__all__ = (
    'EXPORT_DIR', 
    'LOGO_DIR'
)