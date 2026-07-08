# game_logic.py
import json
import os

PROGRESS_FILE = "progress_gui.json"

def save_game(username, level, score):
    """Lưu cấp độ và điểm số của sinh viên"""
    data = {}
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
            try: data = json.load(f)
            except: data = {}
    data[username] = {"level": level, "score": score}
    with open(PROGRESS_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_game(username):
    """Tải lại cấp độ và điểm số cũ, mặc định là Màn 1 và 1000 điểm"""
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                if username in data:
                    return data[username]["level"], data[username]["score"]
            except: pass
    return 1, 1000