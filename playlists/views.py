from django.shortcuts import render, redirect
from datetime import datetime

# Сначала импортируем наш модуль
try:
    from .data_storage import load_all_data, save_all_data, update_cookies
except ImportError:
    # Если файла еще нет, создадим заглушки
    def load_all_data():
        return {
            'playlists': [],
            'next_id': 1,
            'cookies': {
                'theme': 'rammstein',
                'language': 'ru',
                'recent_playlists': []
            }
        }
    
    def save_all_data(data):
        return True
    
    def update_cookies(data, updates):
        data['cookies'].update(updates)
        save_all_data(data)

# Тексты на разных языках
TEXTS = {
    'ru': {
        'title': 'МУЗЫКА БЕЙБИ!!!',
        'home': 'Главная',
        'band': 'Группа',
        'create_playlist': 'Создать плейлист',
        'playlist_name': 'Название плейлиста',
        'description': 'Описание (необязательно)',
        'create': 'Создать плейлист',
        'recent_playlists': 'Недавние плейлисты',
        'no_playlists': 'У вас пока нет плейлистов',
        'all_playlists': 'Все плейлисты',
        'no_created_playlists': 'Пока нет созданных плейлистов',
        'songs_count': 'песен',
        'created': 'Создан',
        'hero_title': 'Создавайте свои уникальные плейлисты',
        'hero_subtitle': 'Добавляйте любимые треки и наслаждайтесь музыкой!',
        'songs_in_playlist': 'Песни в плейлисте',
        'no_songs': 'В этом плейлисте пока нет песен',
        'add_songs': 'Добавить песни',
        'add_selected': 'Добавить выбранную песню',
        'language': 'Язык'
    },
    'en': {
        'title': 'MUSIC BABY!!!',
        'home': 'Home',
        'band': 'Band',
        'create_playlist': 'Create Playlist',
        'playlist_name': 'Playlist Name',
        'description': 'Description (optional)',
        'create': 'Create Playlist',
        'recent_playlists': 'Recent Playlists',
        'no_playlists': 'You have no playlists yet',
        'all_playlists': 'All Playlists',
        'hero_title': 'Create your unique playlists',
        'hero_subtitle': 'Add your favorite tracks and enjoy the music!',
        'no_created_playlists': 'No playlists created yet',
        'songs_count': 'songs',
        'created': 'Created',
        'songs_in_playlist': 'Songs in Playlist',
        'no_songs': 'No songs in this playlist yet',
        'add_songs': 'Add Songs',
        'add_selected': 'Add Selected Song',
        'language': 'Language'
    }
}

def index(request):
    # Загружаем ВСЕ данные из файла
    data = load_all_data()
    
    playlists_storage = data['playlists']
    next_id = data['next_id']
    cookies_data = data['cookies']
    
    # Приоритет: браузерные куки > файловые куки
    theme = request.COOKIES.get('theme', cookies_data.get('theme', 'rammstein'))
    language = request.COOKIES.get('language', cookies_data.get('language', 'ru'))
    recent_playlists = cookies_data.get('recent_playlists', [])
    
    # Обновляем файловые куки если есть браузерные
    if 'theme' in request.COOKIES or 'language' in request.COOKIES:
        update_cookies(data, {
            'theme': theme,
            'language': language
        })
    
    songs = [
        {"id": 1, "title": "Schweiss", "artist": "Lindemann", "duration": "3:54"},
        {"id": 2, "title": "Sonne", "artist": "Rammstein", "duration": "4:32"},
        {"id": 3, "title": "Coming Undone", "artist": "Korn", "duration": "5:31"},
        {"id": 4, "title": "Creeping Death", "artist": "Metallica", "duration": "8:35"},
        {"id": 5, "title": "Когда я умер", "artist": "Константин Ступин", "duration": "4:41"},
        {"id": 6, "title": "Ace of Spades", "artist": "Motörhead", "duration": "6:28"},
    ]
    
    if request.method == 'POST' and 'playlist_name' in request.POST:
        playlist_name = request.POST['playlist_name']
        playlist_description = request.POST.get('playlist_description', '')
        
        new_playlist = {
            'id': next_id,
            'name': playlist_name,
            'description': playlist_description,
            'songs': [],
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        
        # Сохраняем плейлист в данные
        playlists_storage.append(new_playlist)
        data['playlists'] = playlists_storage
        data['next_id'] = next_id + 1
        
        # Обновляем историю
        recent_playlists.insert(0, {
            'id': new_playlist['id'],
            'name': new_playlist['name'],
            'date': new_playlist['created_at']
        })
        recent_playlists = recent_playlists[:5]
        
        data['cookies']['recent_playlists'] = recent_playlists
        
        # Сохраняем ВСЕ данные
        save_all_data(data)
        
        response = redirect('playlist_detail', playlist_id=new_playlist['id'])
        response.set_cookie('recent_playlists', '[]', max_age=30*24*60*60)
        return response
    
    context = {
        'theme': theme,
        'language': language,
        'texts': TEXTS[language],
        'recent_playlists': recent_playlists,
        'all_playlists': playlists_storage,
        'songs': songs,
    }
    return render(request, 'playlists/index.html', context)

def playlist_detail(request, playlist_id):
    # Загружаем данные из файла
    data = load_all_data()
    playlists_storage = data['playlists']
    cookies_data = data['cookies']
    
    playlist = None
    for p in playlists_storage:
        if p['id'] == int(playlist_id):
            playlist = p
            break
    
    if not playlist:
        return redirect('index')
    
    all_songs = [
        {"id": 1, "title": "Schweiss", "artist": "Lindemann", "duration": "3:54"},
        {"id": 2, "title": "Sonne", "artist": "Rammstein", "duration": "4:32"},
        {"id": 3, "title": "Coming Undone", "artist": "Korn", "duration": "5:31"},
        {"id": 4, "title": "Creeping Death", "artist": "Metallica", "duration": "8:35"},
        {"id": 5, "title": "Когда я умер", "artist": "Константин Ступин", "duration": "4:41"},
        {"id": 6, "title": "Ace of Spades", "artist": "Motörhead", "duration": "6:28"},
    ]
    
    if request.method == 'POST' and 'song_id' in request.POST:
        song_id = int(request.POST['song_id'])
        
        song_to_add = None
        for song in all_songs:
            if song['id'] == song_id:
                song_to_add = song
                break
        
        if song_to_add and song_to_add not in playlist['songs']:
            playlist['songs'].append(song_to_add)
            # Сохраняем изменения
            save_all_data(data)
    
    theme = request.COOKIES.get('theme', cookies_data.get('theme', 'rammstein'))
    language = request.COOKIES.get('language', cookies_data.get('language', 'ru'))
    
    context = {
        'playlist': playlist,
        'all_songs': all_songs,
        'theme': theme,
        'language': language,
        'texts': TEXTS[language],
    }
    return render(request, 'playlists/playlist_detail.html', context)

def set_theme(request, theme_name):
    if theme_name in ['rammstein', 'metallica']:
        data = load_all_data()
        update_cookies(data, {'theme': theme_name})
        
        response = redirect('index')
        response.set_cookie('theme', theme_name, max_age=30*24*60*60)
        return response
    return redirect('index')

def set_language(request, lang_code):
    if lang_code in ['ru', 'en']:
        data = load_all_data()
        update_cookies(data, {'language': lang_code})
        
        response = redirect('index')
        response.set_cookie('language', lang_code, max_age=30*24*60*60)
        return response
    return redirect('index')