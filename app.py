# app.py
from flask import Flask, jsonify, request, render_template
app = Flask(__name__)
import combat as cp

# request.get_json(): {'nombre': 'ditto', 'hp': 48, 'defense': 48, 'ataque': 48, 'velocidad': 48, 'tipo': 'normal'}
# 127.0.0.1 - - [29/Mar/2026 10:56:06] "POST /guardar_pokemon HTTP/1.1" 200 -
# Incoming..
# request.get_json(): {'nombre': 'krokorok', 'hp': 60, 'defense': 45, 'ataque': 82, 'velocidad': 74, 'tipo': 'ground'}
# 127.0.0.1 - - [29/Mar/2026 10:56:06] "POST /guardar_pokemon HTTP/1.1" 200 -

pokemones = []
combatiente_count = 1

@app.route('/guardar_pokemon', methods=['GET', 'POST'])
def hello():

    if request.method == 'POST':
        pokemones.append(request.get_json())
        print(f'Nuestro pokemon {pokemones[0]}')
        print(f'Primer pokemon {pokemones[1]}\n\n')
        return 'OK', 200

    # GET request
    else:
        message = {'greeting':'Hello from Flask!'}
        return jsonify(message)  # serialize and use JSON headers

@app.route('/combate', methods=['POST'])
def combate():
        
    if request.method == 'POST':
        combate = request.get_json();
        if combate :
            print(combate)
            print(f'Inicia : {cp.atacante(pokemones[0], pokemones[combatiente_count])["nombre"]}')
        return 'OK', 200


@app.route('/')
def test_page():
    # look inside `templates` and serve `index.html`
    return render_template('index.html')

