import json, os

SAVE_DIR = "saves"
os.makedirs(SAVE_DIR, exist_ok=True)

def save_profile(profile_name, data):
    path = os.path.join(SAVE_DIR, f"{profile_name}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return path

def load_profile(profile_name):
    path = os.path.join(SAVE_DIR, f"{profile_name}.json")
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def list_profiles():
    return [f[:-5] for f in os.listdir(SAVE_DIR) if f.endswith(".json")]
