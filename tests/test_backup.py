import sys, os, gzip, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))
from backup import create_backup, load_job_definitions

def test_load_job_definitions_has_jobs():
    data = load_job_definitions()
    assert "jobs" in data
    assert len(data["jobs"]) > 0

def test_create_backup_creates_file():
    path = create_backup()
    assert os.path.exists(path)
    assert path.endswith(".gz")

def test_backup_is_valid_gzip():
    path = create_backup()
    with gzip.open(path, "rb") as f:
        content = json.loads(f.read())
    assert "jobs" in content

def test_backup_filename_has_timestamp():
    path = create_backup()
    filename = os.path.basename(path)
    assert "controlm_jobs_" in filename
