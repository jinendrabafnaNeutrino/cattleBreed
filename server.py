#!/usr/bin/env python3
"""
Simple HTTP Server for Cattle Breed Recognition Prototype
Automatically finds available port if 8000 is in use
Run: python server.py
"""

import http.server
import socketserver
import os
import webbrowser
import socket
from threading import Timer


def find_free_port(start_port=8000, max_port=8100):
    """Find a free port starting from start_port"""
    for port in range(start_port, max_port):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('', port))
                return port
        except OSError:
            continue
    raise OSError(f"No free port found between {start_port} and {max_port}")


class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add headers to prevent caching during development
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def log_message(self, format, *args):
        # Suppress default request logging for cleaner output
        return


def open_browser(port):
    """Open browser after a short delay"""
    webbrowser.open(f'http://localhost:{port}')


if __name__ == "__main__":
    # Change to the directory containing this script
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    try:
        # Find available port
        PORT = find_free_port()

        with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
            print("=" * 60)
            print("🐄 CATTLE BREED RECOGNITION PROTOTYPE")
            print("=" * 60)
            print(f"🚀 Server running at: http://localhost:{PORT}")
            print(f"📁 Serving files from: {os.getcwd()}")
            print(f"🔗 Browser will open automatically in 2 seconds...")
            print(f"⭐ Press Ctrl+C to stop the server")
            print("=" * 60)
            print("✨ Features Available:")
            print("   • Image upload and camera capture")
            print("   • AI breed recognition simulation")
            print("   • 6+ Indian cattle & buffalo breeds")
            print("   • Professional government interface")
            print("   • Real-time confidence scoring")
            print("=" * 60)

            # Open browser after 2 second delay
            Timer(2.0, open_browser, args=[PORT]).start()

            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                print(f"\n")
                print("=" * 60)
                print("🛑 Server stopped gracefully")
                print("📧 Thank you for using Cattle Breed Recognition!")
                print("=" * 60)
                httpd.shutdown()

    except OSError as e:
        print("=" * 60)
        print(f"❌ Error starting server: {e}")
        print("💡 Possible solutions:")
        print("   1. Close other applications using ports 8000-8100")
        print("   2. Run: netstat -ano | findstr :8000")
        print("   3. Or double-click index.html to run without server")
        print("=" * 60)
        input("Press Enter to exit...")
    except Exception as e:
        print("=" * 60)
        print(f"❌ Unexpected error: {e}")
        print("💡 Alternative: Try running 'python -m http.server 8000'")
        print("=" * 60)
        input("Press Enter to exit...")
