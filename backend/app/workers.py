from celery import Celery
import subprocess
import json

app = Celery("tasks", broker="redis://localhost:6379/0", backend="redis://localhost:6379/0")

@app.task
def submit_application(app_data, passport_path, photo_path):
    result = subprocess.check_output([
        "python", "automation/submit_visa.py",
        json.dumps(app_data),
        passport_path,
        photo_path
    ])
    return result.decode()
