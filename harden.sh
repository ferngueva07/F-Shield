#!/usr/bin/env bash
set -euo pipefail

echo "[*] Updating packages and installing fail2ban and ufw..."
sudo apt-get update -y
sudo apt-get install -y fail2ban ufw

echo "[*] Configuring UFW firewall..."
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow OpenSSH
sudo ufw --force enable

echo "[*] Hardening SSH daemon config..."
SSHD_CONFIG="/etc/ssh/sshd_config"
if [ -f "$SSHD_CONFIG" ]; then
  sudo cp "$SSHD_CONFIG" "${SSHD_CONFIG}.bak.$(date +%F_%H%M%S)"
  if grep -qE "^#?PermitRootLogin" "$SSHD_CONFIG"; then
    sudo sed -i 's/^#\?PermitRootLogin.*/PermitRootLogin no/' "$SSHD_CONFIG"
  else
    echo "PermitRootLogin no" | sudo tee -a "$SSHD_CONFIG" >/dev/null
  fi
  sudo sshd -t
fi

echo "[*] Starting fail2ban..."
sudo systemctl enable --now fail2ban || sudo service fail2ban start

echo "[*] Verification:"
sudo ufw status verbose
