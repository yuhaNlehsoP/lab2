import json
import os

DATA_FILE = 'site_data.json'

# Стандартные данные по умолчанию
DEFAULT_DATA = {
    'playlists': [],
    'next_id': 1,
    'cookies': {
        'theme': 'rammstein',
        'language': 'ru',
        'recent_playlists': []
    }
}

def load_all_data():
    """Загружает ВСЕ данные из файла"""
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        print(f"Ошибка загрузки данных: {e}")
    
    return DEFAULT_DATA.copy()

def save_all_data(data):
    """Сохраняет ВСЕ данные в файл"""
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Ошибка сохранения данных: {e}")
        return False

def update_cookies(data, updates):
    """Обновляет куки в данных"""
    data['cookies'].update(updates)
    save_all_data(data)