# app.py
from flask import Flask, jsonify, request, render_template
app = Flask(__name__)
import combat as cp

pokemones = []

@app.route('/guardar_pokemon', methods=['GET', 'POST'])
def hello():

    if request.method == 'POST':
        pokemones.append(request.get_json())
        print(f"Llego el pokemon \n{request.get_json()}\n\n")
        return 'OK', 200

    # # GET request
    # else:
    #     message = {'greeting':'Hello from Flask!'}
    #     return jsonify(message)  # serialize and use JSON headers

@app.route('/combate', methods=['POST'])
def combate():
            
    if request.method == 'POST':
        pokemones = request.get_json();
        nuestro_speed = pokemones["nuestro_pokemon"]
        suyo_speed = pokemones["su_pokemon"]
        if combate :
            ataca, defiende = cp.atacante(nuestro_speed, suyo_speed )
            print(f'Inicia : {ataca["sprite_name"]}')
            logs = cp.combate(ataca, defiende)
            return jsonify({
                "mensaje": f'Inicia : {ataca["sprite_name"]}',
                "logs" : logs,
                "status": "ok"
                }), 200


@app.route('/')
def test_page():
    # look inside `templates` and serve `index.html`
    return render_template('index.html')

