# File Integrity Monitoring (FIM) Tool

A Python-based File Integrity Monitoring (FIM) tool that detects unauthorized changes, deletions, and additions in real-time.

## 🚀 Features
- **SHA-256 Hashing**: Generates unique hashes to verify file contents.
- **Real-time Monitoring**: Uses `watchdog` to catch file system events instantly.
- **State Persistence**: Stores baseline hashes in a JSON database.
- **Comprehensive Logging**: Tracks all detected changes in `logs/activity.log`.
- **Automatic Setup**: Performs an initial scan if no baseline is found.

## 📁 Project Structure
```text
fim-tool/
├── main.py        (Entry point)
├── scanner.py     (Initial scanning logic)
├── monitor.py     (Real-time event handler)
├── hash_utils.py  (Hashing utility functions)
├── config.py      (Configuration settings)
├── logs/
│   └── activity.log (Log file)
└── database.json  (Stored metadata)
```

## 🛠️ Installation
Before running, you'll need `pip install watchdog`.

```bash
pip install watchdog
```

## 🏃 How to Run
### Step 1: Initialize Baseline (Optional)
This creates the initial `database.json` with hashes of the existing files in the target folder.
```bash
python scanner.py
```

### Step 2: Start Monitoring
Run the main script to start watching the `target_folder` for any modifications, deletions, or new files.
```bash
python main.py
```

## ⚙️ Configuration
You can change the target folder and other settings in `config.py`.
- **TARGET_FOLDER**: The directory you want to monitor.
- **DB_FILE**: Path to store the baseline database.
- **LOG_FILE**: Path for activity logs.
