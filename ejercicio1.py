import requests

url = "https://httpbin.org/get"
parametros = {"usuario": "python_user", "tema": "api_test"}

try:
    respuesta = requests.get(url, params=parametros, timeout=10)
    respuesta.raise_for_status() 
    
    datos = respuesta.json()

    # 1. Mostrar la IP (en httpbin se llama 'origin')
    ip = datos.get("origin")
    print(f"1. IP DE ORIGEN: ", ip)

    # 2. Mostrar los HEADERS (Cabeceras)
    print("\n2. HEADERS (Cabeceras):")
    cabeceras = datos.get("headers", {})
    for clave, valor in cabeceras.items():
        print(f"   - {clave}: {valor}")

    # 3. Mostrar los ARGS (Argumentos de la URL)
    print("\n3. ARGS (Argumentos):")
    argumentos = datos.get("args", {})
    for clave, valor in argumentos.items():
        print(f"   - {clave}: {valor}")

except Exception as e:
    print(f"Error: {e}")