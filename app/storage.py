from pathlib import Path
import json
import threading

file=Path("users.json")
file_lock=threading.Lock()

def load_users():
    if not file.exists():
        return {}
    try:
        with file.open("r",encoding="utf-8") as f:
            data=json.load(f)
            return data
    except Exception:
        return {}


def save_user(user):

    with file.open("w", encoding="utf-8") as f:
        json.dump(user,f,indent=2)