# Laboratorio Nro 22 Ejercicio 5
# Autor: Tu nombre
# Colaboró: Gemini
# Tiempo: 15 min

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class MiHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            # HTML Estático
            self.send_response(200) 
            self.send_header("Content-type", "text/html")
            self.end_headers()
            html = "<html><body><h1>HTML Estatico</h1></body></html>"
            self.wfile.write(html.encode())
        elif self.path == "/saludo":
            # JSON con {"msg": "Hola"}
            self.send_response(200) 
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            data = {"msg": "Hola"}
            self.wfile.write(json.dumps(data).encode())

# Configuración del servidor
if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), MiHandler)
    print("Servidor corriendo en http://localhost:8000")
    server.serve_forever()