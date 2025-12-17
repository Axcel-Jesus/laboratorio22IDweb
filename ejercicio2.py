import requests

try:
    url = "https://pokeapi.co/api/v2/pokemon?limit=10"
    respuesta = requests.get(url)
    datos = respuesta.json()
    for pokemon in datos["results"]:
        print(pokemon["name"])
except Exception as e:
    print(f"Error al conectar")