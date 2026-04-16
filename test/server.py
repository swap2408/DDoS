# server.py
from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        print(f"Request received from {self.client_address}")
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

server = HTTPServer(("localhost", 8000), Handler)
print("Server running on http://localhost:8000")
server.serve_forever() 
