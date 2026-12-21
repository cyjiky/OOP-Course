N_DEFAULT = "20"
MIN_DEFAULT = "-10"
MAX_DEFAULT = "10"

PIPE_OBJ2 = r'\\.\pipe\lab6_obj2'
PIPE_OBJ3 = r'\\.\pipe\lab6_obj3'

STATE = ["IDLE", "RUNNING", "READY", "CLOSED"]
MESSAGES = ["PING", "OK", "RUN", "CLOSE"]

FIELDS = [
    {"name": "n", "label": "n:", "default": N_DEFAULT},
    {"name": "min", "label": "Min:", "default": MIN_DEFAULT},
    {"name": "max", "label": "Max:", "default": MAX_DEFAULT},
]

__all__ = (
    "N_DEFAULT",
    "MIN_DEFAULT",
    "MAX_DEFAULT",
    "PIPE_OBJ2",
    "PIPE_OBJ3",
    "STATE",
    "MESSAGES",
    "FIELDS",
)
