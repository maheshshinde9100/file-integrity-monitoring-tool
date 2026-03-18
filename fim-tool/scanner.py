import os
import json
import logging
from hash_utils import generate_hash
from config import TARGET_FOLDER, DB_FILE, LOG_FILE

# Setup logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def scan_directory(directory):
    """
    Scans the given directory and creates a baseline of file hashes.
    """
    print(f"[*] Starting baseline scan for: {directory}")
    logger.info(f"Starting baseline scan for: {directory}")
    
    file_hashes = {}
    file_count = 0

    if not os.path.exists(directory):
        print(f"[!] Directory {directory} does not exist. Creating it.")
        os.makedirs(directory)

    for root, dirs, files in os.walk(directory):
        for file in files:
            path = os.path.normpath(os.path.join(root, file))
            file_hash = generate_hash(path)
            if file_hash:
                file_hashes[path] = file_hash
                file_count += 1
                # print(f"[+] Scanned: {path}")

    with open(DB_FILE, "w") as f:
        json.dump(file_hashes, f, indent=4)

    msg = f"[+] Baseline created! Scanned {file_count} files. Saved to {DB_FILE}."
    print(msg)
    logger.info(msg)

if __name__ == "__main__":
    scan_directory(TARGET_FOLDER)
