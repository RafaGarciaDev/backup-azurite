# 💾 Backup Automático com Azurite

Exporta e versiona as definições de jobs do Control-M, comprime e envia para Azurite (Azure Blob Storage local). Agendado via Cron no Linux.

## 🛠️ Stack
`Python 3.11` `Shell Script` `Azurite` `Git` `Docker` `Cron` `Linux`

## ⚙️ Como Rodar
```bash
git clone https://github.com/RafaGarciaDev/backup-azurite.git
cd backup-azurite
docker-compose up -d
python src/backup.py

# Cron diário às 23h:
# 0 23 * * * /bin/bash /opt/backup-azurite/scripts/backup_cron.sh
```

## 🧪 Testes
```bash
pytest tests/ -v
```

## 📌 Funcionalidades
- ✅ Exportação de definições de jobs em JSON
- ✅ Compressão automática (.gz)
- ✅ Upload simulado para Azurite
- ✅ Agendamento via Shell Script + Cron
- ✅ Log de execução
