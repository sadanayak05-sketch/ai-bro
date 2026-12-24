import sys
import os
import json
from http.server import HTTPServer, BaseHTTPRequestHandler

class AIBroSystemHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        status_data = {
            "system": "AI Bro Virtual Assistant",
            "status": "initialized",
            "version": "1.0.0",
            "mode": "active"
        }
        self.wfile.write(json.dumps(status_data, indent=2).encode('utf-8'))

def main():
    port = int(os.environ.get('PORT', 8000))
    server_address = ('', port)
    httpd = HTTPServer(server_address, AIBroSystemHandler)
    print(f"AI Bro system initialized and running on port {port}...")
    httpd.serve_forever()

if __name__ == '__main__':
    main()
