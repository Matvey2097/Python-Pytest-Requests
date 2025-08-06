import requests

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = 'ad26248d3cee03fbe8a95258d1326144'
HEADER = {'Content-Type' : 'application/json', 'trainer_token': TOKEN}

body_pokemons_create = {
    "name": "Ельчух",
    "photo_id": 55
}

body_pokemons_change = {
    "pokemon_id": "371347",
    "name": "Андроид",
    "photo_id": 2
}

body_add_pokeball = {
    "pokemon_id": "371347"
}


response_create = requests.post(url = f'{URL}/pokemons', headers = HEADER, json = body_pokemons_create)
print(response_create.text)

response_change  = requests.put(url = f'{URL}/pokemons', headers = HEADER, json = body_pokemons_change)
print(response_change.text)

esponse_pokeball  = requests.post(url = f'{URL}/trainers/add_pokeball', headers = HEADER, json = body_add_pokeball)
print(response_pokeball.text)




