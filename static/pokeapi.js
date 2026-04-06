const inputPokepropio= document.querySelector('#inputPokemonPropio');
const btn=document.querySelector('#btn-submit');
const btnSiguiente=document.querySelector('#siguiente');
const btnCombate=document.querySelector('#combate');
const btnReset=document.querySelector('#reset');
const spanCombate=document.querySelectorAll('#logCombatePokemon');
const imgPokemon1=document.querySelector('#imgPokemon1');
const imgPokemon2=document.querySelector('#imgPokemon2');
const atributos_pokemon1 = document.querySelectorAll('#atributoPokemon1')
const atributos_pokemon2 = document.querySelectorAll('#atributoPokemon2')
let pokeArray = [];
let count = 0;

const get_num = ()=>{ return inputPokepropio.value;}
const pokeApiGet = (numPoke) => {return axios.get(`https://pokeapi.co/api/v2/pokemon/${numPoke}`)}
function getRandomInt(min, max) {
    min = Math.ceil(min);
    max = Math.floor(max);
    return Math.floor(Math.random() * (max - min + 1)) + min;
}
const obtener_pokemon = async (pokeNumero)=>{
    try {
        const response = await pokeApiGet(pokeNumero);

        const pokemon = {
        sprite_back : response.data.sprites.back_default,
        sprite_front : response.data.sprites.front_default,
        sprite_name : response.data.name,
        sprite_hp : response.data.stats[0].base_stat,
        sprite_attack : response.data.stats[1].base_stat,
        sprite_defense : response.data.stats[2].base_stat,
        sprite_speed : response.data.stats[5].base_stat,
        sprite_type : response.data.types[0].type.name,
    };
        return pokemon;
    }
    catch(error) {
        console.log(error);
    };
}
const set_atributes = (pokemon, atributoX) => {
    atributoX[0].textContent = `Nombre : ${pokemon.sprite_name}`;
    atributoX[1].textContent = `HP :${pokemon.sprite_hp}`;
    atributoX[2].textContent = `Defensa :${pokemon.sprite_defense}`;
    atributoX[3].textContent = `Ataque : ${pokemon.sprite_attack}`;
    atributoX[4].textContent = `Velocidad :${pokemon.sprite_speed}`;
    atributoX[5].textContent = `Tipo :${pokemon.sprite_type}`;
}
const printImgPokemon = async (num)=>{
    let pokeCombatientes = [];

    for(let i = 0; i < 5; i++){
        pokeCombatientes.push(getRandomInt(1,900));
    };
    console.log(pokeCombatientes);

    const pokemones = await Promise.all([
        obtener_pokemon(num),
        ...pokeCombatientes.map(obtener_pokemon)
    ]);

    console.log(pokemones);
    return pokemones;
}
function postPokemon() {
    axios.post("/guardar_pokemon", 
        {
            nombre: pokeArray[count].sprite_name,
            hp: pokeArray[count].sprite_hp,
            defense : pokeArray[count].sprite_defense,
            ataque : pokeArray[count].sprite_attack,
            velocidad : pokeArray[count].sprite_speed,
            tipo : pokeArray[count].sprite_type
        },
        {
            headers: {
                "Content-Type": "application/json"
            }
        }
    )
        .then(res => console.log(res.data))
        .catch(err => console.log(err));
};
function combatePokemon(numero_combatiente){
    axios.post("/combate", 
        {
            nuestro_pokemon : pokeArray[0],
            su_pokemon : pokeArray[numero_combatiente]
        },
        {
            headers: {
                "Content-Type": "application/json"
            }
        }
    )
        .then(res => {
            console.log(res.data)
            datos = res.data
            console.log(datos.mensaje)
            console.log(datos)
            console.log(datos.logs[0])

            spanCombate[count].textContent = datos.mensaje
            spanCombate[count+1].textContent = datos.logs[0]
        })
        .catch(err => console.log(err));
};
function resetCombate(){
    pokeArray = "";
    count = 0;
};

btn.addEventListener('click', async () => {
    const num = get_num();

    pokeArray = await printImgPokemon(get_num());
    console.log(pokeArray);

    imgPokemon1.setAttribute('src',pokeArray[0].sprite_back);
    imgPokemon2.setAttribute('src',pokeArray[1].sprite_front);
    set_atributes(pokeArray[0],atributos_pokemon1);
    set_atributes(pokeArray[1],atributos_pokemon2);
    postPokemon();
    count++;
    postPokemon();
    count--;
});
btnSiguiente.addEventListener('click',()=>{
    count++;
    imgPokemon2.setAttribute(
        'src', pokeArray[count].sprite_front);
    set_atributes(pokeArray[count],atributos_pokemon2);
    postPokemon();
});
btnCombate.addEventListener('click',()=>{
    combatePokemon(count+1);
});
btnReset.addEventListener('click',()=>{
    resetCombate();
});

