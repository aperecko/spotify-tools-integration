# Quick Start Guide

## 🚀 Getting Started in 3 Steps

### Step 1: Navigate to the Project
```bash
cd /Users/test/spotify-tools-integration
```

### Step 2: Run the Basic Example
```bash
python3 example_usage.py
```

This will:
- Prompt you to login with your Spotify credentials
- Save your session for future use
- Demonstrate basic search functionality
- Show your playlists

### Step 3: Try Advanced Features
```bash
python3 advanced_example.py
```

Choose from:
1. **Search and Download** - Search for tracks and download them with spotdl
2. **Analyze Playlist** - Deep dive into your playlist details and download entire playlists
3. **Export Metadata** - Save playlist information to JSON files

## 📁 Project Structure

```
spotify-tools-integration/
├── spotify_integration.py    # Main integration class
├── example_usage.py          # Basic usage examples
├── advanced_example.py       # Advanced features demo
├── README.md                 # Full documentation
└── QUICKSTART.md            # This file
```

## 🔑 First Time Setup

When you run `example_usage.py` for the first time:

1. You'll be asked for your Spotify email/username
2. Enter your password (hidden input)
3. Session is saved to `~/.spotify-tools/session.json`
4. Next time, session loads automatically!


## 💡 Common Use Cases

### Search for Music
```python
from spotify_integration import SpotifyIntegration

integration = SpotifyIntegration()
integration.load_saved_session()

tracks = integration.search_tracks("indie folk", limit=10)
for track in tracks:
    print(integration.format_track_info(track))
```

### Download a Track
```bash
python3 advanced_example.py
# Choose option 1, search for a song, and download it
```

### Download a Playlist
```bash
python3 advanced_example.py
# Choose option 2, select a playlist, and download it
```

### Get Your Playlists
```python
from spotify_integration import SpotifyIntegration

integration = SpotifyIntegration()
integration.load_saved_session()

playlists = integration.get_user_playlists()
for p in playlists:
    print(f"{p['name']} - {p['tracks']['total']} tracks")
```

## 🛠️ Using with spotdl Directly

Once you have URIs from the integration, use spotdl:

```bash
# Download a single track
python3 -m spotdl download "spotify:track:TRACK_ID"

# Download a playlist
python3 -m spotdl download "spotify:playlist:PLAYLIST_ID"

# Download an album
python3 -m spotdl download "spotify:album:ALBUM_ID"
```


## 🎯 What Can You Do?

✅ Login with your Spotify account (no OAuth setup needed!)  
✅ Search for any music on Spotify  
✅ Get detailed information about tracks, albums, artists  
✅ Access your personal playlists  
✅ Download music with spotdl integration  
✅ Export metadata to JSON  
✅ Save and reuse authentication sessions  

## 📝 Notes

- **Session Storage**: Sessions are saved in `~/.spotify-tools/`
- **Security**: Never share your session.json file
- **2FA**: If you have 2-factor authentication, spotapi may not work
- **Rate Limits**: Spotify API has rate limits, be respectful

## 🆘 Troubleshooting

**"No saved session found"**
→ Run `example_usage.py` first to create a session

**"Authentication failed"**
→ Check your credentials, ensure no 2FA is enabled

**"Permission denied"**
→ Ensure you have write permissions to your home directory

**spotdl not working**
→ Make sure ffmpeg is installed: `brew install ffmpeg`

## 🔗 Next Steps

- Read the full [README.md](README.md) for detailed API documentation
- Explore the source code in `spotify_integration.py`
- Try the advanced examples in `advanced_example.py`
- Integrate into your own Python projects!

---

Happy listening! 🎵
