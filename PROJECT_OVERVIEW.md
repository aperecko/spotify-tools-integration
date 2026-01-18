# 🎵 Spotify Tools Integration - Project Overview

## What We Built

A seamless integration between **spotapi** and **spotdl** that allows you to:
- Login to Spotify using your regular credentials (no OAuth setup!)
- Search and browse Spotify's catalog
- Access your personal playlists and library
- Download music with full metadata using spotdl

## Why This Integration?

### The Problem
- **spotdl** requires Spotify API credentials (client ID/secret) or OAuth setup
- **spotapi** provides direct login but limited functionality
- No easy way to combine authentication with downloading

### The Solution
Our integration uses:
1. **spotapi** for authentication (username/password login)
2. **spotipy** (spotdl's dependency) for rich API access
3. Session management to avoid repeated logins
4. Seamless integration with spotdl for downloads

## Project Files

```
spotify-tools-integration/
├── 📄 spotify_integration.py   # Main integration class (197 lines)
├── 🚀 example_usage.py         # Basic usage demo
├── ⚡ advanced_example.py      # Advanced features (search, download, analyze)
├── 🧪 test_setup.py           # Verify installation and setup
├── 📚 README.md               # Complete documentation
├── ⚡ QUICKSTART.md           # Quick start guide
├── 📦 requirements.txt        # Package dependencies
└── 📋 PROJECT_OVERVIEW.md     # This file
```

## Core Features

### 1. Authentication
```python
# Login once, use forever
integration = SpotifyIntegration()
integration.login_with_credentials(
    email="your@email.com",
    password="yourpassword",
    save_session=True  # Saves to ~/.spotify-tools/session.json
)

# Later sessions - instant login!
integration.load_saved_session()
```

### 2. Music Search & Discovery
```python
# Search for anything
tracks = integration.search_tracks("jazz piano", limit=20)

# Get detailed info
track_info = integration.get_track_info(track_id)
album_info = integration.get_album_info(album_id)
artist_info = integration.get_artist_info(artist_id)

# Access your library
playlists = integration.get_user_playlists()
```

### 3. Download Integration
```python
# Get Spotify URI from search
tracks = integration.search_tracks("song name")
track_uri = tracks[0]['uri']

# Download with spotdl
subprocess.run([
    "python3", "-m", "spotdl", "download", track_uri
])
```

### 4. Data Export
```python
# Export playlist metadata
playlist = integration.get_playlist_info(playlist_id)
with open('playlist.json', 'w') as f:
    json.dump(playlist, f, indent=2)
```


## How It Works

### Architecture

```
User Credentials
      ↓
   spotapi.Login ──→ Authenticated Session ──→ Token Extraction
                                                      ↓
                                              spotipy.Spotify
                                                      ↓
                                              Spotify Web API
                                                      ↓
                                    ┌────────────────┴────────────────┐
                                    ↓                                  ↓
                              Search & Browse                    spotdl Download
                              (Track/Album/Artist)              (with metadata)
```

### Data Flow

1. **Login Phase**
   - User provides credentials → spotapi
   - spotapi authenticates with Spotify
   - Session saved locally (encrypted cookies)

2. **API Access Phase**
   - Session loaded from disk
   - Token extracted from session
   - spotipy initialized with token
   - Full API access granted

3. **Download Phase**
   - Search finds desired content
   - URI extracted from results
   - spotdl downloads with metadata
   - Files saved with proper tagging

## Use Cases

### 🎧 Personal Music Library Manager
- Search your favorite artists
- Download entire discographies
- Organize by artist/album/year
- Keep metadata intact

### 📊 Playlist Analyzer
- Analyze your playlists
- Export track information
- Identify patterns and trends
- Backup playlist metadata

### 🤖 Automated Music Downloader
- Monitor playlists for new tracks
- Auto-download additions
- Maintain local mirror
- Batch processing

### 📱 Discovery Bot
- Search trending music
- Filter by genre/year/popularity
- Create custom playlists
- Share discoveries

## Technical Details

### Dependencies
- **spotapi 1.2.7**: Direct Spotify login
- **spotdl 4.4.3**: Music downloader with metadata
- **spotipy**: Spotify Web API wrapper
- **pymongo**: Database support for spotapi

### Authentication Method
- Uses spotapi's TLS client
- Bypasses OAuth flow
- Direct cookie-based auth
- Session persistence via JSON

### Session Storage
- Location: `~/.spotify-tools/session.json`
- Format: JSON with encrypted cookies
- Reusable across sessions
- Automatic token refresh (via spotapi)

### API Rate Limits
- Respects Spotify's rate limits
- Built-in retry logic (spotipy)
- Batch operations supported
- Concurrent requests safe

## Getting Started

### 1️⃣ Verify Installation
```bash
python3 test_setup.py
```


### 2️⃣ First Login
```bash
python3 example_usage.py
# Enter your Spotify credentials
# Session saved automatically
```

### 3️⃣ Explore Features
```bash
python3 advanced_example.py
# Try search, download, and analysis
```

## Example Workflows

### Download Your Liked Songs
```python
from spotify_integration import SpotifyIntegration
import subprocess

integration = SpotifyIntegration()
integration.load_saved_session()

# Get liked songs (requires proper auth)
# Note: Use spotdl directly for this
subprocess.run([
    "python3", "-m", "spotdl", "download",
    "saved",  # Special keyword for liked songs
    "--format", "mp3"
])
```

### Search and Download Album
```python
integration = SpotifyIntegration()
integration.load_saved_session()

# Search for album
tracks = integration.search_tracks("album:Random Access Memories artist:Daft Punk")
album_uri = tracks[0]['album']['uri']

# Download entire album
subprocess.run([
    "python3", "-m", "spotdl", "download", album_uri
])
```

### Backup Playlist Metadata
```python
import json
from datetime import datetime

integration = SpotifyIntegration()
integration.load_saved_session()

playlists = integration.get_user_playlists(limit=50)

backup = {
    'date': datetime.now().isoformat(),
    'playlists': []
}

for playlist in playlists:
    full_info = integration.get_playlist_info(playlist['id'])
    backup['playlists'].append(full_info)

with open(f'spotify_backup_{datetime.now().strftime("%Y%m%d")}.json', 'w') as f:
    json.dump(backup, f, indent=2)

print(f"Backed up {len(playlists)} playlists")
```

## Advanced Features

### Custom Output Formats (spotdl)
```bash
# High quality FLAC
python3 -m spotdl download URI --format flac

# Organized by artist/album
python3 -m spotdl download URI --output "{artist}/{album}/{title}"

# Include album art
python3 -m spotdl download URI --playlist-numbering
```

### Batch Processing
```python
# Download multiple playlists
for playlist in playlists:
    subprocess.run([
        "python3", "-m", "spotdl", "download",
        playlist['uri'],
        "--format", "mp3",
        "--output", f"~/Music/{playlist['name']}/{{title}}"
    ])
```


### Token Sharing
```python
# Use with other Spotify libraries
token = integration.get_access_token()

# tekore library
import tekore as tk
client = tk.Spotify(token)

# requests library
import requests
headers = {'Authorization': f'Bearer {token}'}
response = requests.get('https://api.spotify.com/v1/me', headers=headers)
```

## Limitations & Considerations

### ⚠️ Authentication
- Requires valid Spotify account
- May not work with 2FA enabled
- Session expires (but auto-refreshes)
- Free accounts may have download limits

### ⚠️ Rate Limits
- Spotify API: ~180 requests/minute
- spotdl: Limited by YouTube availability
- Batch operations should be throttled

### ⚠️ Legal
- Respect Spotify's Terms of Service
- Personal use only
- Don't redistribute downloaded content
- Support artists by subscribing

## Troubleshooting

### Common Issues

**Import Error: No module named 'spotapi'**
```bash
pip3 install spotapi pymongo
```

**Session Expired**
```python
# Just login again
integration.login_with_credentials(...)
```

**spotdl: ffmpeg not found**
```bash
brew install ffmpeg
```


**Download Quality Issues**
- Check YouTube availability
- Try different audio providers
- Use `--audio youtube-music` flag

## Future Enhancements

### Planned Features
- [ ] Automatic playlist syncing
- [ ] Podcast support
- [ ] Lyrics integration
- [ ] Collaborative filtering
- [ ] Machine learning recommendations
- [ ] Web interface
- [ ] Docker container
- [ ] Scheduled downloads

### Community Contributions Welcome!
This is an open integration project. Feel free to:
- Add new features
- Fix bugs
- Improve documentation
- Share use cases

## Performance Tips

### Speed Up Downloads
```bash
# Use multiple threads
python3 -m spotdl download URI --threads 8

# Preload metadata
python3 -m spotdl download URI --preload

# Use faster audio provider
python3 -m spotdl download URI --audio youtube-music
```

### Optimize API Calls
```python
# Batch requests
track_ids = [t['id'] for t in tracks]
batch_info = integration.spotipy_client.tracks(track_ids)

# Cache results
import functools

@functools.lru_cache(maxsize=100)
def get_cached_track(track_id):
    return integration.get_track_info(track_id)
```


## Resources

### Documentation
- 📖 **README.md** - Complete API documentation
- ⚡ **QUICKSTART.md** - Get started in 5 minutes
- 📋 **This File** - Technical overview

### External Links
- [spotapi GitHub](https://github.com/spotapi/spotapi)
- [spotdl Documentation](https://spotdl.rtfd.io/)
- [Spotify Web API Reference](https://developer.spotify.com/documentation/web-api/)
- [spotipy Documentation](https://spotipy.readthedocs.io/)

### Examples
- `example_usage.py` - Basic authentication and search
- `advanced_example.py` - Download, analyze, export
- `test_setup.py` - Verify installation

## Summary

This integration provides a complete Spotify toolkit that:
✅ Simplifies authentication (no OAuth setup)
✅ Provides rich API access (search, browse, playlists)
✅ Enables music downloads (with full metadata)
✅ Maintains session persistence (login once)
✅ Offers extensibility (use with any Python code)

Perfect for:
- Music enthusiasts building personal libraries
- Developers creating Spotify-powered apps
- Data analysts studying music trends
- Anyone who wants programmatic Spotify access

---

**Ready to start?**

```bash
cd /Users/test/spotify-tools-integration
python3 test_setup.py        # Verify setup
python3 example_usage.py     # First login
python3 advanced_example.py  # Explore features
```

Happy coding! 🎵🚀
