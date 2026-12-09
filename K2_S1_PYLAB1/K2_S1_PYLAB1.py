import json
from http.server import HTTPServer, SimpleHTTPRequestHandler    

print("Задание 2:")
with open("laba1.json","r") as jsonf:
    json_data = json.load(jsonf)

print(json.dumps(json_data, indent = 4))

print("Задание 3:")

log_flag = json_data.get("logging", True)


class BeerHandler(SimpleHTTPRequestHandler):
    def __init__(self, request, client_address, server, *, directory = json_data["path"]):
     super().__init__(request, client_address, server, directory=directory)
    def log_message(self, format, *args):
        if log_flag == True:
            super().log_message(format, *args)
    def do_GET(self):
        with open("logo.png", "rb") as file:
                logo_data = file.read()
        self.send_response(200)
        self.send_header("Content-type", "image/png")
        self.end_headers()
        self.wfile.write(logo_data)
webServer = HTTPServer((json_data["host"], int(json_data["port"])),BeerHandler)
print(f"Сервер запущен на http://{json_data['host']}:{json_data['port']}")
try:
    webServer.serve_forever()
except KeyboardInterrupt:
    webServer.server_close()
    print("Сервер остановлен")
