#!/usr/bin/env python3

import http.server
import socketserver
import json
import os
import cgi
import socket
from pathlib import Path
from datetime import datetime

PORT = 9999
UPLOAD_DIR = 'uploads'

# Create uploads directory if it doesn't exist
Path(UPLOAD_DIR).mkdir(exist_ok=True)


class FileShareHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Handle file list API
        if self.path == '/api/files':
            try:
                files = os.listdir(UPLOAD_DIR)
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(files).encode())
            except Exception as e:
                self.send_error(500, str(e))
        else:
            # Serve static files
            super().do_GET()

    def do_POST(self):
        # Handle file uploads
        if self.path == '/upload':
            try:
                content_type = self.headers['Content-Type']
                if not content_type.startswith('multipart/form-data'):
                    self.send_error(400, 'Invalid content type')
                    return

                # Parse multipart form data
                form = cgi.FieldStorage(
                    fp=self.rfile,
                    headers=self.headers,
                    environ={
                        'REQUEST_METHOD': 'POST',
                        'CONTENT_TYPE': content_type,
                    }
                )

                # Get file from form
                if 'file' not in form:
                    self.send_error(400, 'No file provided')
                    return

                fileitem = form['file']
                if fileitem.filename:
                    # Save file with timestamp to avoid overwrites
                    filename = fileitem.filename
                    timestamp = datetime.now().strftime('%s')
                    filename = f"{timestamp}-{filename}"
                    filepath = os.path.join(UPLOAD_DIR, filename)

                    with open(filepath, 'wb') as f:
                        f.write(fileitem.file.read())

                    self.send_response(200)
                    self.send_header('Content-type', 'text/plain')
                    self.end_headers()
                    self.wfile.write(b'File uploaded successfully!')
                else:
                    self.send_error(400, 'No file selected')
            except Exception as e:
                self.send_error(500, str(e))
        else:
            self.send_error(404, 'Not found')

    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        super().end_headers()


def get_local_ip():
    """Get the local network IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"


if __name__ == '__main__':
    try:
        Handler = FileShareHandler
        httpd = socketserver.TCPServer(("0.0.0.0", PORT), Handler)
        
        local_ip = get_local_ip()
        print(f"\n✓ File sharing server running!")
        print(f"✓ Local: http://localhost:{PORT}")
        print(f"✓ Network: http://{local_ip}:{PORT}\n")
        
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n✓ Server stopped")
        httpd.server_close()
    except OSError as e:
        print(f"Error: {e}")