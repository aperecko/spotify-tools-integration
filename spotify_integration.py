#!/usr/bin/env python3
"""
Spotify Tools Integration
Combines spotapi's authentication with spotdl's downloading capabilities
"""

import json
import os
from pathlib import Path
from typing import Optional, Dict, List
import spotapi
from spotapi import Login, Config
from spotapi.utils.saver import JSONSaver
import spotipy
from spotipy.oauth2 import SpotifyOAuth, SpotifyClientCredentials


class SpotifyIntegration:
    """
    Integration class that combines spotapi and spotdl/spotipy
    
    Features:
    - Login using spotapi (username/password or saved session)
    - Access Spotify API using authenticated session
    - Search and retrieve detailed music information
    """
    
    def __init__(self, config_dir: str = None):
        """
        Initialize the integration
        
        Args:
            config_dir: Directory to store configuration and session files
        """
        if config_dir is None:
            config_dir = os.path.expanduser("~/.spotify-tools")
        
        self.config_dir = Path(config_dir)
        self.config_dir.mkdir(exist_ok=True)
        
        self.session_file = self.config_dir / "session.json"
        self.config_file = self.config_dir / "config.json"
        
        self.spotapi_client = None
        self.spotipy_client = None
        self.login = None
        
    def login_with_credentials(self, email: str = None, username: str = None, 
                               password: str = None, save_session: bool = True):
        """
        Login to Spotify using email/username and password via spotapi
        
        Args:
            email: User's email address
            username: User's username (alternative to email)
            password: User's password
            save_session: Whether to save the session for reuse
        """
        print("🔐 Logging in to Spotify...")
        
        # Create spotapi config
        cfg = Config()
        
        # Create login instance
        self.login = Login(cfg, password=password, email=email, username=username)
        
        # Perform login
        self.login.login()
        
        print("✅ Successfully logged in!")
        
        # Save session if requested
        if save_session:
            saver = JSONSaver(str(self.session_file))
            self.login.save(saver)
            print(f"💾 Session saved to {self.session_file}")
        
        return self.login
    
    def load_saved_session(self):
        """Load a previously saved spotapi session"""
        if not self.session_file.exists():
            raise FileNotFoundError("No saved session found. Please login first.")
        
        print("📂 Loading saved session...")
        
        cfg = Config()
        saver = JSONSaver(str(self.session_file))
        
        # Load login from saved session
        self.login = Login.from_saver(saver, cfg, identifier="session")
        
        print("✅ Session loaded successfully!")
        return self.login
    
    def get_access_token(self) -> Optional[str]:
        """
        Extract access token from spotapi session for use with spotipy
        
        Returns:
            Access token string or None
        """
        if not self.login:
            raise ValueError("Not logged in. Call login_with_credentials() or load_saved_session() first.")
        
        # Get access token from the client
        try:
            # Access the internal client to get the token
            client = self.login.client
            if hasattr(client, '_session'):
                # Try to extract token from session cookies/headers
                session = client._session
                if hasattr(session, 'cookies'):
                    # Look for sp_dc or sp_key cookie which contains auth info
                    for cookie in session.cookies:
                        if cookie.name == 'sp_dc':
                            return cookie.value
            
            # Alternative: check if client has direct token access
            if hasattr(client, 'token'):
                return client.token
                
        except Exception as e:
            print(f"⚠️  Could not extract token: {e}")
        
        return None
    
    def initialize_spotipy(self, access_token: str = None):
        """
        Initialize spotipy client with authentication
        
        Args:
            access_token: Optional access token from spotapi
        """
        if access_token is None and self.login:
            access_token = self.get_access_token()
        
        if access_token:
            self.spotipy_client = spotipy.Spotify(auth=access_token)
            print("✅ Spotipy client initialized with token")
        else:
            print("⚠️  No access token available, using public API only")
            self.spotipy_client = spotipy.Spotify(
                client_credentials_manager=SpotifyClientCredentials()
            )
        
        return self.spotipy_client
    
    def search_tracks(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Search for tracks using spotipy
        
        Args:
            query: Search query
            limit: Maximum number of results
            
        Returns:
            List of track dictionaries
        """
        if not self.spotipy_client:
            self.initialize_spotipy()
        
        results = self.spotipy_client.search(q=query, type='track', limit=limit)
        return results['tracks']['items']
    
    def get_track_info(self, track_id: str) -> Dict:
        """Get detailed information about a track"""
        if not self.spotipy_client:
            self.initialize_spotipy()
        
        return self.spotipy_client.track(track_id)
    
    def get_playlist_info(self, playlist_id: str) -> Dict:
        """Get detailed information about a playlist"""
        if not self.spotipy_client:
            self.initialize_spotipy()
        
        return self.spotipy_client.playlist(playlist_id)
    
    def get_album_info(self, album_id: str) -> Dict:
        """Get detailed information about an album"""
        if not self.spotipy_client:
            self.initialize_spotipy()
        
        return self.spotipy_client.album(album_id)
    
    def get_artist_info(self, artist_id: str) -> Dict:
        """Get detailed information about an artist"""
        if not self.spotipy_client:
            self.initialize_spotipy()
        
        return self.spotipy_client.artist(artist_id)
    
    def format_track_info(self, track: Dict) -> str:
        """Format track information for display"""
        artists = ", ".join([artist['name'] for artist in track['artists']])
        album = track['album']['name']
        duration_ms = track['duration_ms']
        duration_sec = duration_ms / 1000
        duration_min = int(duration_sec // 60)
        duration_sec = int(duration_sec % 60)
        
        return f"""
🎵 Track: {track['name']}
👤 Artist(s): {artists}
💿 Album: {album}
⏱️  Duration: {duration_min}:{duration_sec:02d}
🔗 Spotify URI: {track['uri']}
🆔 Track ID: {track['id']}
"""

    def get_user_playlists(self, limit: int = 50) -> List[Dict]:
        """Get current user's playlists (requires user authentication)"""
        if not self.spotipy_client:
            self.initialize_spotipy()
        
        try:
            results = self.spotipy_client.current_user_playlists(limit=limit)
            return results['items']
        except Exception as e:
            print(f"⚠️  Error getting playlists: {e}")
            print("This requires user authentication. Make sure you're logged in with spotapi.")
            return []
