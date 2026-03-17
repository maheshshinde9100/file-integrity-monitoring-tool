import os

# Project Roots
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET_FOLDER = os.path.join(BASE_DIR, "target_folder")
DB_FILE = os.path.join(BASE_DIR, "database.json")
LOG_FILE = os.path.join(BASE_DIR, "logs", "activity.log")

# Create target folder if it doesn't exist for demo purposes
if not os.path.exists(TARGET_FOLDER):
    os.makedirs(TARGET_FOLDER)

# Configuration for hashing
HASH_ALGORITHM = "sha256"

# Email Configuration (Optional - Placeholder)
EMAIL_NOTIFICATIONS = False
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your-email@gmail.com"
RECEIVER_EMAIL = "target-email@gmail.com"
EMAIL_PASSWORD = "your-app-password"
