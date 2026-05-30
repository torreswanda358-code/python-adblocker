# Simple Python Ad Blocker
# Blocks ads by updating the system hosts file with known ad domains

import os
import urllib.request
import sys

def get_hosts_path():
    if os.name == 'nt':  # Windows
        return r'C:\Windows\System32\drivers\etc\hosts'
    else:  # Linux / macOS
        return '/etc/hosts'

def download_hosts_list():
    url = 'https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts'
    print('Downloading latest hosts file...')
    try:
        with urllib.request.urlopen(url) as response:
            data = response.read().decode('utf-8')
        return data
    except Exception as e:
        print(f'Error downloading: {e}')
        return None

def update_hosts_file(hosts_content):
    hosts_path = get_hosts_path()
    backup_path = hosts_path + '.bak'
    
    # Backup original
    if os.path.exists(hosts_path):
        with open(hosts_path, 'r') as f:
            original = f.read()
        with open(backup_path, 'w') as f:
            f.write(original)
        print('Backup created at', backup_path)
    
    try:
        with open(hosts_path, 'a') as f:  # Append mode for safety
            f.write('\n\n# === Ad Blocker Entries ===\n')
            for line in hosts_content.splitlines():
                if line.strip() and not line.startswith('#'):
                    if line.startswith('0.0.0.0') or line.startswith('127.0.0.1'):
                        f.write(line + '\n')
        print('✅ Hosts file updated successfully!')
        print('Restart your browser or run "ipconfig /flushdns" on Windows / "sudo systemd-resolve --flush-caches" on Linux')
    except PermissionError:
        print('❌ Permission denied. Run this script as Administrator (Windows) or with sudo (Linux/macOS)')
    except Exception as e:
        print(f'Error: {e}')

def main():
    print('🚀 Python Simple Ad Blocker')
    print('This will block many ads by modifying your system hosts file.')
    
    if os.geteuid() != 0 and os.name != 'nt':
        print('Please run with sudo on Linux/macOS')
        sys.exit(1)
    
    content = download_hosts_list()
    if content:
        update_hosts_file(content)

if __name__ == "__main__":
    main()