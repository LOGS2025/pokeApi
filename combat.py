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

def atacante(pokemon,pokemon_combatiente) :
    primer = 0
    if pokemon["velocidad"] > pokemon_combatiente["velocidad"] :
        # Empieza nuestro pokemon
        primer = pokemon
    else :
        # Empieza el otro pokemon
        primer = pokemon_combatiente
    return primer

# def combate(pokemon, pokemon_combatiente) :
#
#
#
#
