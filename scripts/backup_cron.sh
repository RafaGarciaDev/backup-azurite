#!/bin/bash
# Backup automático das definições de jobs do Control-M para Azurite
# Cron: 0 23 * * * /bin/bash /opt/backup-azurite/scripts/backup_cron.sh

TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')
LOG="/var/log/controlm_backup.log"
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "[$TIMESTAMP] Iniciando backup..." >> "$LOG"

cd "$PROJECT_DIR"
python3 src/backup.py >> "$LOG" 2>&1

if [ $? -eq 0 ]; then
  echo "[$TIMESTAMP] ✅ Backup concluído com sucesso." >> "$LOG"
else
  echo "[$TIMESTAMP] ❌ Falha no backup!" >> "$LOG"
fi
