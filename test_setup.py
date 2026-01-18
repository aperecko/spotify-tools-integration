#!/usr/bin/env python3
"""
Test Suite for Spotify Integration
Run this to verify everything is working correctly
"""

import sys
import os

def check_imports():
    """Check if all required packages are installed"""
    print("=" * 70)
    print("Checking Package Installation")
    print("=" * 70)
    print()
    
    packages = {
        'spotapi': 'spotapi',
        'spotipy': 'spotipy', 
        'pymongo': 'pymongo',
        'spotdl': 'subprocess (spotdl CLI)'
    }
    
    all_good = True
    
    for package, name in packages.items():
        try:
            if package == 'spotdl':
                import subprocess
                result = subprocess.run(['python3', '-m', 'spotdl', '--version'], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    print(f"✅ {name}: {result.stdout.strip()}")
                else:
                    print(f"❌ {name}: Not found")
                    all_good = False
            else:
                __import__(package)
                module = sys.modules[package]
                version = getattr(module, '__version__', 'unknown')
                print(f"✅ {name}: {version}")
        except ImportError:
            print(f"❌ {name}: Not installed")
            all_good = False
    
    print()
    return all_good

def check_integration():
    """Test the integration module"""
    print("=" * 70)
    print("Testing Spotify Integration Module")
    print("=" * 70)
    print()
    
    try:
        from spotify_integration import SpotifyIntegration
        print("✅ Successfully imported SpotifyIntegration")
        
        # Test initialization
        integration = SpotifyIntegration()
        print("✅ Successfully initialized SpotifyIntegration")
        
        # Check config directory
        if integration.config_dir.exists():
            print(f"✅ Config directory exists: {integration.config_dir}")
        else:
            print(f"⚠️  Config directory will be created on first use: {integration.config_dir}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def check_session():
    """Check if a session already exists"""
    print()
    print("=" * 70)
    print("Checking for Saved Session")
    print("=" * 70)
    print()
    
    session_file = os.path.expanduser("~/.spotify-tools/session.json")
    
    if os.path.exists(session_file):
        print(f"✅ Session file found: {session_file}")
        print("   You can use load_saved_session() to login")
        return True
    else:
        print(f"ℹ️  No session file found: {session_file}")
        print("   Run example_usage.py to create a session")
        return False

def main():
    """Run all tests"""
    print()
    print("🧪 Spotify Tools Integration - Setup Test")
    print()
    
    checks = [
        check_imports(),
        check_integration(),
        check_session()
    ]
    
    print()
    print("=" * 70)
    print("Test Results")
    print("=" * 70)
    print()
    
    if all(checks[:2]):  # Only require imports and integration
        print("✅ All required components are working!")
        print()
        print("Next steps:")
        print("1. Run 'python3 example_usage.py' to create a session")
        print("2. Run 'python3 advanced_example.py' for advanced features")
        print("3. Read QUICKSTART.md for usage examples")
    else:
        print("❌ Some components are missing or not working")
        print()
        print("Please install missing packages:")
        print("  pip3 install -r requirements.txt")
        print()
        print("For spotdl, you may also need ffmpeg:")
        print("  brew install ffmpeg")
    
    print()

if __name__ == "__main__":
    main()
