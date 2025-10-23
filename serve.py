#!/usr/bin/env python3
"""
Simple HTTP server to test the molecular structure lesson
Run with: python3 serve.py
Then open: http://localhost:8000/index.html (for students)
Or: http://localhost:8000/teacher.html (for teacher dashboard)
"""

import http.server
import socketserver
import os

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

if __name__ == '__main__':
    # Change to the script's directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    Handler = MyHTTPRequestHandler

    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"\n{'='*60}")
        print(f"  🔬 Molecular Structure Lesson Server")
        print(f"{'='*60}")
        print(f"\n  Server running at http://localhost:{PORT}/")
        print(f"\n  Student Page:  http://localhost:{PORT}/index.html")
        print(f"  Teacher Page:  http://localhost:{PORT}/teacher.html")
        print(f"\n  Press Ctrl+C to stop the server")
        print(f"{'='*60}\n")

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\nServer stopped.")
