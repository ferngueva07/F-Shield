# F-Shield

Automated Linux server hardening and SSH authentication log monitoring toolkit built for Ubuntu/WSL environments.

## Features
- **Server Hardening (`harden.sh`):**
  - Installs and enables `ufw` (firewall) and `fail2ban`.
  - Sets default firewall policies (`deny incoming`, `allow outgoing`) and allows OpenSSH.
  - Backs up `/etc/ssh/sshd_config`, disables `PermitRootLogin`, and validates SSH config syntax (`sshd -t`).
- **SSH Log Monitoring (`monitor_logs.py`):**
  - Parses failed SSH password login attempts from auth logs using regex.
  - Aggregates attempts by IP address and targeted username.
  - Flags potential brute-force IPs exceeding a configurable failure threshold (default: `3`).

## Usage

### 1. Harden the host
chmod +x harden.sh
./harden.sh

### 2. Analyze an SSH auth log
python3 monitor_logs.py sample_auth.log

## Sample Output
=== F-Shield SSH Log Report: sample_auth.log ===
Total failed login attempts: 9
Alert threshold: >= 3 failed attempts

[ALERT] Potential brute-force IPs:
  - 185.220.101.4: 4 failed attempts
  - 45.155.205.233: 3 failed attempts

Top targeted usernames:
  - root: 4
  - admin: 2
  - test: 1
  - ubuntu: 1
  - oracle: 1
