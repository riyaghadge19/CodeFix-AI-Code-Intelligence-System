import logging
import os
from datetime import datetime

# =========================
# LOG DIRECTORY SETUP
# =========================
LOG_DIR = "logs"

if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

# log file with date
LOG_FILE = os.path.join(
    LOG_DIR,
    f"codefix_{datetime.now().strftime('%Y-%m-%d')}.log"
)

# =========================
# LOGGER CONFIGURATION
# =========================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("CodeFix")

# =========================
# OPTIONAL HELPERS
# =========================
def log_info(message: str):
    logger.info(message)

def log_error(message: str):
    logger.error(message)

def log_warning(message: str):
    logger.warning(message)