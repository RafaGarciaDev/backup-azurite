import os, json, gzip, shutil, datetime

MOCK_JOBS_PATH = os.path.join(os.path.dirname(__file__), "../mock_data/jobs_definitions.json")
BACKUP_DIR = "/tmp/controlm_backups"

def load_job_definitions() -> dict:
    with open(MOCK_JOBS_PATH) as f:
        return json.load(f)

def create_backup() -> str:
    os.makedirs(BACKUP_DIR, exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"controlm_jobs_{timestamp}.json.gz"
    filepath = os.path.join(BACKUP_DIR, filename)

    jobs = load_job_definitions()
    json_bytes = json.dumps(jobs, indent=2).encode("utf-8")

    with gzip.open(filepath, "wb") as f:
        f.write(json_bytes)

    size_kb = os.path.getsize(filepath) / 1024
    print(f"✅ Backup criado: {filename} ({size_kb:.2f} KB)")
    return filepath

def simulate_upload_azurite(filepath: str):
    """Simula upload para Azurite (Azure Blob Storage local)."""
    filename = os.path.basename(filepath)
    print(f"☁️  Upload simulado para Azurite: container=backups/{filename}")
    print(f"   URL: http://127.0.0.1:10000/devstoreaccount1/backups/{filename}")

def run():
    print("🔄 Iniciando processo de backup Control-M...")
    filepath = create_backup()
    simulate_upload_azurite(filepath)
    print("🏁 Backup concluído com sucesso!")

if __name__ == "__main__":
    run()
