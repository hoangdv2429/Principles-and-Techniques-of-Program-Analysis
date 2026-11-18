#!/bin/bash
# PLAN mục 3, bước 1–3 (phần cần root). Chạy: sudo bash ~/work/tools/setup-root.sh
set -euo pipefail
[ "$(id -u)" = 0 ] || { echo "Cần chạy bằng sudo"; exit 1; }

# 1. Bật systemd trong WSL (giữ nguyên các mục cũ, sao lưu trước)
if ! grep -q '^\s*systemd\s*=\s*true' /etc/wsl.conf; then
  cp -a /etc/wsl.conf /etc/wsl.conf.bak-20261117
  printf '\n[boot]\nsystemd=true\n' >> /etc/wsl.conf
fi
echo "--- /etc/wsl.conf"; cat /etc/wsl.conf

# 2. Delegate cgroup controllers cho phiên user
mkdir -p /etc/systemd/system/user@.service.d
cat > /etc/systemd/system/user@.service.d/delegate.conf <<'EOF'
[Service]
Delegate=cpu cpuset io memory pids
EOF
echo "--- delegate.conf"; cat /etc/systemd/system/user@.service.d/delegate.conf

# 3. Gói cho rootless Docker (dockerd/rootlesskit dùng bản static ở ~/work/tools/docker)
apt-get update
apt-get install -y uidmap slirp4netns zstd
echo "--- xong. Tiếp theo: từ Windows chạy 'wsl --shutdown', mở lại WSL."
