#!/usr/bin/env python3
"""
Cell2Sentence Enhanced - GUI Launch Script

Simple script to launch the Cell2Sentence web interface.
"""

import sys
import argparse

def main():
    parser = argparse.ArgumentParser(
        description="Launch Cell2Sentence Enhanced GUI"
    )
    parser.add_argument(
        "--share",
        action="store_true",
        help="Create a public link for sharing (useful for remote access)"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=7860,
        help="Port to run the server on (default: 7860)"
    )
    parser.add_argument(
        "--host",
        type=str,
        default="127.0.0.1",
        help="Host address to bind to (default: 127.0.0.1)"
    )
    
    args = parser.parse_args()
    
    try:
        import cell2sentence as cs
        
        print("🎨 Launching Cell2Sentence Enhanced GUI...")
        print(f"📡 Server: http://{args.host}:{args.port}")
        
        if args.share:
            print("🌐 Creating public link...")
        
        print("\n💡 Instructions:")
        print("1. Upload your H5AD file")
        print("2. Click 'Validate Data' to check format")
        print("3. Click 'Preprocess Data' if needed")
        print("4. Click 'Predict Cell Types' to analyze")
        print("\n✨ Press Ctrl+C to stop the server\n")
        
        cs.launch_gui(
            share=args.share,
            server_port=args.port,
            server_name=args.host
        )
        
    except ImportError as e:
        print(f"❌ Error: {e}")
        print("\n📦 Install GUI dependencies with:")
        print("   pip install cell2sentence-enhanced[gui]")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down GUI server...")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error launching GUI: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
