import logging, sys
from .config import settings

def setup_logging():
    root = logging.getLogger()
    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s", "%Y-%m-%d %H:%M:%S")
    handler.setFormatter(formatter)
    if not root.handlers:
        root.addHandler(handler)
    root.setLevel(level)

setup_logging()
logger = logging.getLogger("voice-to-text-analyzer")
