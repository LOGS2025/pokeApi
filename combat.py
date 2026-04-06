# Tabla de tipos
tipos = {
    "normal": {
        "strong_against": None,
        "weak_against": ["rock", "ghost", "steel"],
        "resistant_to": ["ghost"],
        "vulnerable_to": ["fighting"],
    },
    "fighting": {
        "strong_against": ["normal"],
        "weak_against": ["flying", "poison", "psychic", "bug", "ghost", "fairy"],
        "resistant_to": ["rock", "bug", "dark"],
        "vulnerable_to": ["flying", "psychic", "fairy"],
    },
    "flying": {
        "strong_against": ["fighting", "bug", "grass"],
        "weak_against": ["rock", "steel", "electric"],
        "resistant_to": ["fighting", "ground", "grass"],
        "vulnerable_to": ["rock", "electric", "ice"],
    },
    "poison": {
        "strong_against": ["grass", "fairy"],
        "weak_against": ["poison", "ground", "rock", "ghost", "steel"],
        "resistant_to": ["poison", "grass", "fairy"],
        "vulnerable_to": ["ground", "psychic"],
    },
    "ground": {
        "strong_against": ["poison", "rock", "steel", "fire", "electric"],
        "weak_against": ["flying", "bug", "grass"],
        "resistant_to": ["poison", "rock", "electric"],
        "vulnerable_to": ["water", "grass", "ice"],
    },
    "rock": {
        "strong_against": ["flying", "bug", "fire", "ice"],
        "weak_against": ["fighting", "ground", "steel"],
        "resistant_to": ["normal", "flying", "poison", "fire"],
        "vulnerable_to": ["fighting", "ground", "steel", "water", "grass"],
    },
    "bug": {
        "strong_against": ["grass", "psychic", "dark"],
        "weak_against": ["fighting", "flying", "poison", "ghost", "steel", "fire", "fairy"],
        "resistant_to": ["fighting", "ground", "grass"],
        "vulnerable_to": ["flying", "rock", "fire"],
    },
    "ghost": {
        "strong_against": ["ghost", "psychic"],
        "weak_against": ["normal", "dark"],
        "resistant_to": ["normal", "fighting", "poison", "bug"],
        "vulnerable_to": ["ghost", "dark"],
    },
    "steel": {
        "strong_against": ["rock", "ice", "fairy"],
        "weak_against": ["steel", "fire", "water", "electric"],
        "resistant_to": ["normal", "flying", "poison", "rock", "bug", "steel", "grass", "psychic", "ice", "dragon", "fairy"],
        "vulnerable_to": ["fighting", "ground", "fire"],
    },
    "fire": {
        "strong_against": ["bug", "steel", "grass", "ice"],
        "weak_against": ["rock", "fire", "water", "dragon"],
        "resistant_to": ["bug", "steel", "fire", "grass", "ice"],
        "vulnerable_to": ["ground", "rock", "water"],
    },
    "water": {
        "strong_against": ["ground", "rock", "fire"],
        "weak_against": ["water", "grass", "dragon"],
        "resistant_to": ["steel", "fire", "water", "ice"],
        "vulnerable_to": ["grass", "electric"],
    },
    "grass": {
        "strong_against": ["ground", "rock", "water"],
        "weak_against": ["flying", "poison", "bug", "steel", "fire", "grass", "dragon"],
        "resistant_to": ["ground", "water", "grass", "electric"],
        "vulnerable_to": ["flying", "poison", "bug", "fire", "ice"],
    },
    "electric": {
        "strong_against": ["flying", "water"],
        "weak_against": ["ground", "grass", "electric", "dragon"],
        "resistant_to": ["flying", "steel", "electric"],
        "vulnerable_to": ["ground"],
    },
    "psychic": {
        "strong_against": ["fighting", "poison"],
        "weak_against": ["steel", "psychic", "dark"],
        "resistant_to": ["fighting", "psychic"],
        "vulnerable_to": ["bug", "ghost", "dark"],
    },
    "ice": {
        "strong_against": ["flying", "ground", "grass", "dragon"],
        "weak_against": ["steel", "fire", "water", "ice"],
        "resistant_to": ["ice"],
        "vulnerable_to": ["fighting", "rock", "steel", "fire"],
    },
    "dragon": {
        "strong_against": ["dragon"],
        "weak_against": ["steel", "fairy"],
        "resistant_to": ["fire", "water", "grass", "electric"],
        "vulnerable_to": ["ice", "dragon", "fairy"],
    },
    "fairy": {
        "strong_against": ["fighting", "dragon", "dark"],
        "weak_against": ["poison", "steel", "fire"],
        "resistant_to": ["fighting", "bug", "dragon", "dark"],
        "vulnerable_to": ["steel"],
    },
    "dark": {
        "strong_against": ["ghost", "psychic"],
        "weak_against": ["fighting", "dark", "fairy"],
        "resistant_to": ["ghost", "psychic", "dark"],
        "vulnerable_to": ["fighting", "bug", "fairy"],
    },
}


'''
inicia el de mayor velocidad 
misma velocidad, se usa prioridad de ataque
volado si todo es igual
cantidad de daño dependiendo tabla de tipos
'''

# {'nuestro_pokemon': {
#     'sprite_back': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/back/112.png', 
#     'sprite_front': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/112.png', 
#     'sprite_name': 'rhydon', 
#     'sprite_hp': 105, 
#     'sprite_attack': 130, 
#     'sprite_defense': 120, 
#     'sprite_speed': 40, 
#     'sprite_type': 'ground'}, 

def atacante(pokemon,pokemon_combatiente) :
    if pokemon["sprite_speed"] > pokemon_combatiente["sprite_speed"]  :
        # Empieza nuestro pokemon
        primer = pokemon
        segundo = pokemon_combatiente
    else :
        # Empieza el otro pokemon
        segundo = pokemon
        primer = pokemon_combatiente
    print(primer)
    print(segundo)
    return primer, segundo

def checkHP(hp_pokemon):
    return True if hp_pokemon <= 0 else False

def substractHP(dp_ataca, hp_defiende, def_defiende):
    daño = dp_ataca-(def_defiende/5)
    hp_defiende = hp_defiende - (daño)
    return hp_defiende, daño

def randomize_damage():
    pass

def combate(pokemon, pokemon_combatiente) :
    primero = pokemon
    segundo = pokemon_combatiente
    logs = [] # Logs de combate simulado
    ronda = 1
    hp_primero = primero["sprite_hp"]
    dp_primero = primero["sprite_attack"]
    def_primero = primero["sprite_defense"]
    hp_segundo = segundo["sprite_hp"]
    dp_segundo = segundo["sprite_attack"]
    def_segundo = segundo["sprite_defense"]
    daño = 0
    # Intercambio hasta que hp <= 0
    while True:
        hp_segundo,daño = substractHP(dp_primero, hp_segundo, def_segundo)
        logs.append(
            f"ronda-{ronda}-1 : {primero['sprite_name']} ataca y {segundo['sprite_name']} recibe {daño} de daño!"
            )
        if checkHP(hp_segundo):
            logs.append(
                f"fin-{ronda} : {segundo['sprite_name']} pierde!"
                )
            print(logs)
            return logs
        hp_primero,daño = substractHP(dp_segundo, hp_primero, def_primero)
        logs.append(
            f"ronda-{ronda}-2 : {segundo['sprite_name']} ataca y {primero['sprite_name']} recibe {daño} de daño!"
             )
        if checkHP(hp_primero):
            logs.append(
                f"fin-{ronda} : {primero['sprite_name']} pierde"
                 )
            print(logs)
            return logs
        ronda+=1
    



