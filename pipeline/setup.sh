#!/bin/bash
# Betikleri /home/claude/carousel'e kopyalar (betikler bu yolu bekliyor).
set -e
D="$(cd "$(dirname "$0")" && pwd)"
mkdir -p /home/claude/carousel /home/claude/fonts
cp "$D"/carousel/* /home/claude/carousel/
cp "$D"/fonts/* /home/claude/fonts/
python3 -c "import PIL" 2>/dev/null || pip install --break-system-packages -q pillow
echo "pipeline hazir: /home/claude/carousel"
