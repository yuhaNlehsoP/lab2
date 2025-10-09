from django.shortcuts import render, redirect
import json
from datetime import datetime

playlists_storage = []
next_id = 1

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
    global next_id
    
    theme = request.COOKIES.get('theme', 'rammstein')
    language = request.COOKIES.get('language', 'ru')
    recent_playlists = json.loads(request.COOKIES.get('recent_playlists', '[]'))
    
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
        
        playlists_storage.append(new_playlist)
        next_id += 1
        
        recent_playlists.insert(0, {
            'id': new_playlist['id'],
            'name': new_playlist['name'],
            'date': new_playlist['created_at']
        })
        recent_playlists = recent_playlists[:5]
        
        response = redirect('playlist_detail', playlist_id=new_playlist['id'])
        response.set_cookie('recent_playlists', json.dumps(recent_playlists), max_age=30*24*60*60)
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
    playlist = None
    for p in playlists_storage:
        if p['id'] == playlist_id:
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
    
    theme = request.COOKIES.get('theme', 'rammstein')
    language = request.COOKIES.get('language', 'ru')
    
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
        response = redirect('index')
        response.set_cookie('theme', theme_name, max_age=30*24*60*60)
        return response
    return redirect('index')

def set_language(request, lang_code):
    if lang_code in ['ru', 'en']:
        response = redirect('index')
        response.set_cookie('language', lang_code, max_age=30*24*60*60)
        return response
    return redirect('index')