from http.server import BaseHTTPRequestHandler, HTTPServer
import sys

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Обрабатываем путь /
        if self.path == '/':
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Hello from Effective Mobile!") # Текст из ТЗ
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    # Слушаем порт 8080
    server = HTTPServer(('0.0.0.0', 8080), MyHandler)
    print("Server started on port 8080...")
    server.serve_forever()
