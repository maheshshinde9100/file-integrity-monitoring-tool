import hashlib
import logging
from config import LOG_FILE

# Set up logging for hash_utils if needed, but usually it's handled in main/monitor
logger = logging.getLogger(__name__)

def generate_hash(file_path):
    """
    Generates SHA-256 hash of a file.
    """
    sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    except PermissionError:
        # logging.error(f"Permission denied: {file_path}")
        return None
    except FileNotFoundError:
        # logging.error(f"File not found: {file_path}")
        return None
    except Exception as e:
        # logging.error(f"Error generating hash for {file_path}: {e}")
        return None
