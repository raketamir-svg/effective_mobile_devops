from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Эндпоинт для Healthcheck
        if self.path == '/health':
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "UP"}).encode())
            return

        # Основной функционал по ТЗ [cite: 11-12]
        if self.path == '/':
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Hello from Effective Mobile!")
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    # Слушаем порт 8080 [cite: 16]
    server = HTTPServer(('0.0.0.0', 8080), MyHandler)
    server.serve_forever()
