# Python Ad Blocker

A simple Python script that blocks advertisements by updating your system's hosts file with a comprehensive list of ad and tracker domains.

## Features
- Downloads latest hosts file from StevenBlack/hosts
- Creates backup of original hosts file
- Works on Windows, Linux, and macOS
- Blocks ads, trackers, and malware domains

## How to Use

1. Clone the repo
   ```bash
   git clone https://github.com/torreswanda358-code/python-adblocker.git
   cd python-adblocker
   ```

2. Run the script with administrator privileges:
   - **Windows**: Right-click Command Prompt → Run as administrator
   - **Linux/macOS**: `sudo python3 adblocker.py`

3. Restart your browser

## Warning
- This modifies system files. Use at your own risk.
- Some websites might break if they rely on blocked domains.
- To restore: Delete the added entries or restore from .bak file

## License
MIT