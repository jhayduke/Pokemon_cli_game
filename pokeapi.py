import requests

def get_pokemon_data():
    url = "https://pokeapi.co/api/v2/pokemon?limit=151"
    response = requests.get(url)
    print(response.status_code)

get_pokemon_data()
