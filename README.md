# Spotify Tools Integration

This project integrates **spotapi** and **spotdl** to provide a comprehensive Spotify toolkit that combines:
- **spotapi**: Direct Spotify login with username/password (bypassing OAuth)
- **spotipy** (used by spotdl): Rich API for searching and retrieving music information

## Features

✅ Login using your Spotify credentials (email/username + password)  
✅ Save and reuse authentication sessions  
✅ Search for tracks, albums, artists, and playlists  
✅ Get detailed metadata about music  
✅ Access your personal playlists and library  
✅ Ready for integration with spotdl for downloading

## Installation

The required packages are already installed:
```bash
pip3 install spotapi spotdl pymongo
```

## Quick Start

### Option 1: Interactive Example
```bash
cd /Users/test/spotify-tools-integration
python3 example_usage.py
```

### Option 2: Use in Your Code

```python
from spotify_integration import SpotifyIntegration

# Initialize
integration = SpotifyIntegration()

# Login (first time)
integration.login_with_credentials(
    email="your-email@example.com",
    password="your-password",
    save_session=True
)

# Or load saved session (subsequent uses)
integration.load_saved_session()

# Search for music
tracks = integration.search_tracks("Bohemian Rhapsody", limit=5)

for track in tracks:
    print(integration.format_track_info(track))

# Get track details
track_info = integration.get_track_info("track_id_here")

# Get your playlists
playlists = integration.get_user_playlists()
```

## How It Works

### 1. Authentication with spotapi
- Uses `spotapi.Login` to authenticate with Spotify credentials
- Saves session to `~/.spotify-tools/session.json` for reuse
- No need for Spotify Developer API credentials

### 2. API Access with spotipy
- Extracts authentication token from spotapi session
- Initializes spotipy client with the token
- Provides full access to Spotify Web API

### 3. Integration with spotdl
spotdl can use the authentication in several ways:

**Method A: Use saved credentials**
```bash
# After logging in with this integration
python3 -m spotdl download "spotify-url" --user-auth
```

**Method B: Environment variables**
```bash
export SPOTIPY_CLIENT_ID="your-client-id"
export SPOTIPY_CLIENT_SECRET="your-client-secret"
python3 -m spotdl download "spotify-url"
```


## API Reference

### SpotifyIntegration Class

#### Authentication Methods

**`login_with_credentials(email=None, username=None, password=None, save_session=True)`**
- Login using Spotify credentials
- Either email or username must be provided
- Saves session for future use if `save_session=True`

**`load_saved_session()`**
- Load previously saved authentication session
- Raises `FileNotFoundError` if no session exists

**`get_access_token()`**
- Extract access token from spotapi session
- Returns token string or None

#### Search & Discovery Methods

**`search_tracks(query, limit=10)`**
- Search for tracks on Spotify
- Returns list of track dictionaries

**`get_track_info(track_id)`**
- Get detailed information about a specific track
- Returns track dictionary

**`get_playlist_info(playlist_id)`**
- Get detailed information about a playlist
- Returns playlist dictionary

**`get_album_info(album_id)`**
- Get detailed information about an album
- Returns album dictionary

**`get_artist_info(artist_id)`**
- Get detailed information about an artist
- Returns artist dictionary


#### User Library Methods

**`get_user_playlists(limit=50)`**
- Get current user's playlists
- Requires user authentication
- Returns list of playlist dictionaries

#### Utility Methods

**`format_track_info(track)`**
- Format track dictionary into readable string
- Returns formatted string with track details

## Configuration

Configuration and session files are stored in:
```
~/.spotify-tools/
├── session.json    # Saved authentication session
└── config.json     # Configuration settings (future use)
```

## Use Cases

### 1. Music Discovery Bot
```python
integration = SpotifyIntegration()
integration.load_saved_session()

# Find similar tracks
tracks = integration.search_tracks("indie rock 2024", limit=20)
for track in tracks:
    print(integration.format_track_info(track))
```

### 2. Playlist Analyzer
```python
integration = SpotifyIntegration()
integration.load_saved_session()

playlists = integration.get_user_playlists()
for playlist in playlists:
    info = integration.get_playlist_info(playlist['id'])
    print(f"Playlist: {info['name']}")
    print(f"Tracks: {info['tracks']['total']}")
```


### 3. Download Manager with spotdl
```python
from spotify_integration import SpotifyIntegration
import subprocess

integration = SpotifyIntegration()
integration.load_saved_session()

# Search for a playlist
playlists = integration.get_user_playlists()
playlist_uri = playlists[0]['uri']

# Download using spotdl
subprocess.run([
    "python3", "-m", "spotdl", "download",
    playlist_uri,
    "--format", "mp3",
    "--output", "~/Music/{artist}/{album}/{title}"
])
```

## Advanced Features

### Custom Session Storage
```python
# Use a custom directory for session storage
integration = SpotifyIntegration(config_dir="/path/to/config")
```

### Token Sharing
```python
# Get token for use in other applications
token = integration.get_access_token()

# Use with spotipy directly
import spotipy
sp = spotipy.Spotify(auth=token)
```

## Troubleshooting

**Session Not Found**
- Run `example_usage.py` to create a new session
- Check that `~/.spotify-tools/session.json` exists

**Authentication Failed**
- Verify your Spotify credentials
- Check for 2FA (spotapi may not support 2FA)

- Try logging in again with `login_with_credentials()`

**Permission Denied**
- Ensure you have write permissions to the config directory
- Try using a custom config directory

**No Playlists Found**
- Make sure you're using user authentication (not client credentials)
- Verify the saved session is still valid

## Security Notes

⚠️ **Important Security Considerations:**

1. **Never commit credentials to version control**
   - Add `.spotify-tools/` to `.gitignore`
   - Use environment variables for sensitive data

2. **Session files contain authentication data**
   - Protect `session.json` file
   - Don't share session files

3. **Use secure input methods**
   - The example uses `getpass` for password input
   - Consider using keyring for production use

## Future Enhancements

- [ ] Direct spotdl integration for seamless downloading
- [ ] Batch operations for multiple tracks/playlists
- [ ] Automatic token refresh
- [ ] Support for podcasts and shows
- [ ] Playlist creation and management
- [ ] Advanced search filters
- [ ] Export functionality for track metadata

## License

This integration is provided as-is. Please respect Spotify's Terms of Service and API guidelines.

## Credits

- **spotapi**: For direct Spotify authentication
- **spotdl**: For music downloading capabilities  
- **spotipy**: For Spotify Web API access
