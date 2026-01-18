#!/usr/bin/env python3
"""
Example usage of Spotify Tools Integration
"""

from spotify_integration import SpotifyIntegration
import sys


def main():
    # Initialize the integration
    integration = SpotifyIntegration()
    
    print("=" * 60)
    print("Spotify Tools Integration - Example")
    print("=" * 60)
    print()
    
    # Try to load saved session first
    try:
        integration.load_saved_session()
    except FileNotFoundError:
        print("No saved session found.")
        print()
        print("To login, you need to provide:")
        print("  - Email or Username")
        print("  - Password")
        print()
        
        # For security, you should use environment variables or a secure method
        # This is just an example
        email = input("Email (or leave blank to use username): ").strip()
        username = input("Username (if not using email): ").strip() if not email else None
        
        
        if not email and not username:
            print("❌ You must provide either email or username")
            sys.exit(1)
        
        import getpass
        password = getpass.getpass("Password: ")
        
        if not password:
            print("❌ Password is required")
            sys.exit(1)
        
        # Login with credentials
        integration.login_with_credentials(
            email=email,
            username=username,
            password=password,
            save_session=True
        )
    
    print()
    print("=" * 60)
    print("Testing Search Functionality")
    print("=" * 60)
    print()
    
    # Search for tracks
    query = input("Enter a search query (or press Enter for 'The Beatles'): ").strip()
    if not query:
        query = "The Beatles"
    
    print(f"\n🔍 Searching for: {query}")
    print()
    
    tracks = integration.search_tracks(query, limit=5)
    
    if not tracks:
        print("No tracks found")
    else:
        for i, track in enumerate(tracks, 1):
            print(f"--- Result {i} ---")
            print(integration.format_track_info(track))
    
    print()
    print("=" * 60)
    print("Testing User Playlists")
    print("=" * 60)
    print()
    
    playlists = integration.get_user_playlists(limit=10)
    
    if playlists:
        print(f"Found {len(playlists)} playlists:")
        for i, playlist in enumerate(playlists, 1):
            owner = playlist['owner']['display_name']
            tracks_total = playlist['tracks']['total']
            print(f"{i}. {playlist['name']} by {owner} ({tracks_total} tracks)")
    else:
        print("No playlists found or authentication issue")
    
    print()
    print("=" * 60)
    print("Integration test complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
