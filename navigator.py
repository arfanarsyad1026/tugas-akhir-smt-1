import tkinter as tk
import json, os

# --- Save ke saves/<profile>.json ---
def save_state(state):
    name = state.get("profile", {}).get("name", "default")
    os.makedirs("saves", exist_ok=True)
    path = os.path.join("saves", f"{name}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

# --- Load dari saves/<profile>.json ---
def load_state(profile_name):
    path = os.path.join("saves", f"{profile_name}.json")
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print("Load error:", e)
        return None

# --- List semua profile tersimpan ---
def list_saves():
    saves = {}
    if not os.path.exists("saves"):
        return saves
    for fname in os.listdir("saves"):
        if fname.endswith(".json"):
            path = os.path.join("saves", fname)
            try:
                with open(path, "r", encoding="utf-8") as f:
                    state = json.load(f)
                    name = state.get("profile", {}).get("name", fname[:-5])
                    saves[name] = state
            except Exception as e:
                print(f"Gagal baca {fname}: {e}")
    return saves

# --- Hapus profile tersimpan ---
def delete_save(profile_name):
    path = os.path.join("saves", f"{profile_name}.json")
    if os.path.exists(path):
        os.remove(path)

# --- Navigator class ---
class Navigator:
    def __init__(self, root):
        self.root = root
        self.scenes = {}
        self.state = {
            "profile": {"name": "junior"},
            "balance": 1_000_000.0,
            "score": 0,
            "timeline_idx": 0,
            "risk": "Saham",
            "ending": None,
        }
        root.grid_rowconfigure(0, weight=1)
        root.grid_columnconfigure(0, weight=1)

    def init_scenes(self):
        from scene_intro import create_scene as intro
        self.scenes["intro"] = intro(self.root, self)
        self.scenes["intro"].grid(row=0, column=0, sticky="nsew")

def ensure_scene(self, name):
    if name in self.scenes and self.scenes[name] is not None:
        return

    if name == "menu":
        from scene_menu import create_scene as menu
        self.scenes["menu"] = menu(self.root, self)
    elif name == "intro":
        from scene_intro import create_scene as intro
        self.scenes["intro"] = intro(self.root, self)
    elif name == "name":
        from scene_name import create_scene as name_scene
        self.scenes["name"] = name_scene(self.root, self)
    elif name == "story":
        from scene_story import create_scene as story
        self.scenes["story"] = story(self.root, self)
    elif name == "ending":
        from scene_ending import create_scene as ending
        self.scenes["ending"] = ending(self.root, self)
    elif name == "load":
        from scene_load import create_scene as load_scene
        self.scenes["load"] = load_scene(self.root, self)
    else:
        raise ValueError(f"Scene '{name}' tidak dikenal")

    self.scenes[name].grid(row=0, column=0, sticky="nsew")

def show_scene(self, name):
    self.ensure_scene(name)
    self.scenes[name].tkraise()

