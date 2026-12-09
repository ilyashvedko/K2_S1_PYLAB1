#Задание 4.

import os
from http.server import HTTPServer, SimpleHTTPRequestHandler    

print("Задание 4:")
pl_host = os.environ['PL_HOST']
pl_port = os.environ['PL_PORT'] 
pl_path = os.environ['PL_PATH']
pl_log = os.environ['PL_LOG']

log_flag = pl_log in "true"

class BeerHandler(SimpleHTTPRequestHandler):
    def __init__(self, request, client_address, server, *, directory = pl_path):
     super().__init__(request, client_address, server, directory=directory)
    def log_message(self, format, *args):
        if log_flag:
            super().log_message(format, *args)
    def do_GET(self):
        with open("logo.png", "rb") as file:
                logo_data = file.read()
        self.send_response(200)
        self.send_header("Content-type", "image/png")
        self.end_headers()
        self.wfile.write(logo_data)
webServer = HTTPServer((pl_host, int(pl_port)),BeerHandler)
print(f"Сервер запущен на http://{pl_host}:{pl_port}")
print(f"Путь: {pl_path}\nЛогирование: {pl_log}")
try:
    webServer.serve_forever()
except KeyboardInterrupt:
    webServer.server_close()
    print("Сервер остановлен")
