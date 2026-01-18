#!/usr/bin/env python3
"""
Advanced Spotify Integration Example
Demonstrates searching, getting info, and preparing for spotdl downloads
"""

from spotify_integration import SpotifyIntegration
import subprocess
import json


def search_and_download_example():
    """Example: Search for music and download with spotdl"""
    
    integration = SpotifyIntegration()
    
    # Load or create session
    try:
        integration.load_saved_session()
    except FileNotFoundError:
        print("Please run example_usage.py first to create a session")
        return
    
    print("=" * 70)
    print("Advanced Integration Example: Search and Download")
    print("=" * 70)
    print()
    
    # Search for tracks
    query = input("Enter search query (artist, song, album): ").strip()
    if not query:
        query = "lofi hip hop"
    
    print(f"\n🔍 Searching for: {query}")
    tracks = integration.search_tracks(query, limit=10)
    
    print(f"\n📋 Found {len(tracks)} tracks:")
    print()
    
    for i, track in enumerate(tracks, 1):
        artists = ", ".join([a['name'] for a in track['artists']])
        print(f"{i}. {track['name']} - {artists}")
        print(f"   URI: {track['uri']}")
        print()
    
    # Select a track
    choice = input("Select track number to download (or press Enter to skip): ").strip()
    
    if choice and choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(tracks):
            selected_track = tracks[idx]
            track_uri = selected_track['uri']
            
            print(f"\n✅ Selected: {selected_track['name']}")
            print(integration.format_track_info(selected_track))
            
            # Ask if user wants to download
            download = input("Download this track with spotdl? (y/n): ").strip().lower()
            
            if download == 'y':
                print("\n⬇️  Downloading with spotdl...")
                try:
                    result = subprocess.run([
                        "python3", "-m", "spotdl", "download",
                        track_uri,
                        "--format", "mp3",
                        "--output", "~/Music/spotdl-downloads/{artist}/{album}/{title}"
                    ], capture_output=True, text=True)
                    
                    print("STDOUT:", result.stdout)
                    if result.stderr:
                        print("STDERR:", result.stderr)
                    
                    if result.returncode == 0:
                        print("✅ Download complete!")
                    else:
                        print(f"⚠️  Download failed with code {result.returncode}")
                        
                except Exception as e:
                    print(f"❌ Error: {e}")


def analyze_playlist_example():
    """Example: Analyze a playlist in detail"""
    
    integration = SpotifyIntegration()
    
    try:
        integration.load_saved_session()
    except FileNotFoundError:
        print("Please run example_usage.py first to create a session")
        return
    
    print("=" * 70)
    print("Playlist Analyzer")
    print("=" * 70)
    print()
    
    # Get user playlists
    playlists = integration.get_user_playlists(limit=20)
    
    if not playlists:
        print("No playlists found")
        return
    
    print(f"Your Playlists ({len(playlists)}):")
    print()
    
    for i, playlist in enumerate(playlists, 1):
        owner = playlist['owner']['display_name']
        tracks_count = playlist['tracks']['total']
        print(f"{i}. {playlist['name']}")
        print(f"   Owner: {owner} | Tracks: {tracks_count}")
        print(f"   URI: {playlist['uri']}")
        print()
    
    # Select a playlist to analyze
    choice = input("Select playlist number to analyze (or press Enter to skip): ").strip()
    
    if choice and choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(playlists):
            selected = playlists[idx]
            
            print(f"\n📊 Analyzing: {selected['name']}")
            print()
            
            # Get full playlist details
            playlist_info = integration.get_playlist_info(selected['id'])
            
            print(f"Name: {playlist_info['name']}")
            print(f"Description: {playlist_info.get('description', 'N/A')}")
            print(f"Owner: {playlist_info['owner']['display_name']}")
            print(f"Followers: {playlist_info['followers']['total']}")
            print(f"Total Tracks: {playlist_info['tracks']['total']}")
            print(f"Public: {playlist_info['public']}")
            print()
            
            # Show first 10 tracks
            print("First 10 tracks:")
            for i, item in enumerate(playlist_info['tracks']['items'][:10], 1):
                track = item['track']
                if track:
                    artists = ", ".join([a['name'] for a in track['artists']])
                    print(f"{i}. {track['name']} - {artists}")
            
            # Option to download entire playlist
            print()
            download = input("Download entire playlist with spotdl? (y/n): ").strip().lower()
            
            if download == 'y':
                print(f"\n⬇️  Downloading playlist with spotdl...")
                print("This may take a while...")
                
                try:
                    result = subprocess.run([
                        "python3", "-m", "spotdl", "download",
                        selected['uri'],
                        "--format", "mp3",
                        "--output", f"~/Music/spotdl-downloads/{selected['name']}/{{artist}}/{{title}}"
                    ], capture_output=True, text=True)
                    
                    print(result.stdout)
                    if result.stderr:
                        print("STDERR:", result.stderr)
                    
                    if result.returncode == 0:
                        print("✅ Playlist download complete!")
                    else:
                        print(f"⚠️  Download failed with code {result.returncode}")
                        
                except Exception as e:
                    print(f"❌ Error: {e}")


def export_playlist_metadata():
    """Example: Export playlist metadata to JSON"""
    
    integration = SpotifyIntegration()
    
    try:
        integration.load_saved_session()
    except FileNotFoundError:
        print("Please run example_usage.py first to create a session")
        return
    
    print("=" * 70)
    print("Export Playlist Metadata")
    print("=" * 70)
    print()
    
    playlists = integration.get_user_playlists(limit=20)
    
    if not playlists:
        print("No playlists found")
        return
    
    print("Select a playlist to export:")
    for i, playlist in enumerate(playlists, 1):
        print(f"{i}. {playlist['name']} ({playlist['tracks']['total']} tracks)")
    
    choice = input("\nPlaylist number: ").strip()
    
    if choice and choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(playlists):
            selected = playlists[idx]
            playlist_info = integration.get_playlist_info(selected['id'])
            
            # Export to JSON
            filename = f"{selected['name'].replace('/', '_')}_metadata.json"
            with open(filename, 'w') as f:
                json.dump(playlist_info, f, indent=2)
            
            print(f"\n✅ Exported to: {filename}")
            print(f"Contains {len(playlist_info['tracks']['items'])} tracks")


def main():
    print("Spotify Tools Integration - Advanced Examples")
    print()
    print("Choose an example:")
    print("1. Search and Download")
    print("2. Analyze Playlist")
    print("3. Export Playlist Metadata")
    print()
    
    choice = input("Enter choice (1-3): ").strip()
    
    if choice == "1":
        search_and_download_example()
    elif choice == "2":
        analyze_playlist_example()
    elif choice == "3":
        export_playlist_metadata()
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
