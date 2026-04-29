from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import random

# Variables globales
pokemona1 = ""
pokemona2 = ""
pokemona3 = ""
nombre = ""
avatar_seleccionado = ""
seleccion_jugador = ""
txt_nombre = ""
pokemona_M1 = ""
pokemona_M2 = ""
pokemona_M3 = ""
avatar_M = ""
pokemon_actualM = 0
indice_pokemon = 0
pokemon_actual = ""
vida_max_jugador=""
contador=0
contadorM=0

#Base de datos para la clase 
pokemons_data = {
    "Salazzle":  {"vida": 68, "defensa": 12, "dano": 22, "ataques": ["Gas venenoso", "Ascuas", "Otra vez"],            "img": "salazzle_pixM.png"},
    "Primarina": {"vida": 70, "defensa": 15, "dano": 18, "ataques": ["Doble bofetón", "Pistola de agua", "Fuerza lunar"], "img": "primarina_pixM.png"},
    "Flabébé":   {"vida": 65, "defensa":  8, "dano": 19, "ataques": ["Hoja mágica", "Fuerza lunar", "Conjuro"],         "img": "flabebe_pixM.png"},
    "Espeon":    {"vida": 64, "defensa": 10, "dano": 20, "ataques": ["Ojitos tiernos", "Sol matinal", "Cambia fuerza"], "img": "espeon_pixM.png"},
    "Dragonite": {"vida": 91, "defensa": 16, "dano": 20, "ataques": ["Furia dragón", "Puño fuego", "Danza dragón"],    "img": "dragonite_pixM.png"},
    "Vespiquen": {"vida": 70, "defensa": 14, "dano": 19, "ataques": ["Aguijón letal", "Contoneo", "Tornado"],           "img": "vespiquen_pixM.png"},
    "Froslass":  {"vida": 70, "defensa": 13, "dano": 20, "ataques": ["Aguijón letal", "Contoneo", "Granizo"],           "img": "froslass_pixM.png"},
    "Gardevoir": {"vida": 68, "defensa": 12, "dano": 21, "ataques": ["Voz cautivadora", "Pulso cura", "Paz mental"],    "img": "gardevoir_pixM.png"},
    "Delphox":   {"vida": 75, "defensa": 13, "dano": 22, "ataques": ["Llama embrujada", "Ascuas", "Aullido"],           "img": "delphox_pixM.png"},
    "Milotic":   {"vida": 95, "defensa": 16, "dano": 17, "ataques": ["Acua aro", "Danza lluvia", "Voz cautivadora"],    "img": "milotic_pixM.png"},
}

#Clase para crear objetos (Pokemons)
class poke_general:
    def __init__(self, nombre, vida, defensa, dano, ataques, img):
        self.__nombre = nombre
        self.__vida = vida
        self.__defensa = defensa
        self.__dano = dano
        self.__ataques = ataques
        self.__img_poke = img

    def get_nombre(self):  return self.__nombre
    def get_vida(self):    return self.__vida
    def get_defensa(self): return self.__defensa
    def get_dano(self):    return self.__dano
    def get_ataques(self): return self.__ataques
    def get_img(self):     return self.__img_poke

    def recibir_dano(self, dano):
        dano_real = max(0, dano - self.__defensa)
        self.__vida -= dano_real
        if self.__vida < 0:
            self.__vida = 0
        return dano_real

    def atacar(self, enemigo, indice):
        ataque = self.__ataques[indice]
        dano = random.randint(int(self.__dano * 0.8), int(self.__dano * 1.2))
        dano_hecho = enemigo.recibir_dano(dano)
        return ataque, dano_hecho

    def esta_vivo(self):
        return self.__vida > 0


def crear_personaje(nombre):
    datos = pokemons_data[nombre]
    return poke_general(
        nombre,
        datos["vida"],
        datos["defensa"],
        datos["dano"],
        datos["ataques"],
        datos["img"]
    )

#Esta función es la encargada de procesar todos los datos del puntaje 
def guardar_puntaje(nombre, puntos, avatar):
    puntajes = []

#El try fue la solución al error de cuando no existía el .txt

    try: 
        archivo = open("puntajes.txt", "r") #Abrir archivo .txt
        for linea in archivo:
            #Verifica que la línea no esté vacía
            if linea.strip():
                partes = linea.strip().split(",")
                #Verifica que la línea tenga exactamente 3 datos
                if len(partes)==3:
                    puntajes.append((partes[0], int(partes[1]), partes[2])) 
        archivo.close()
    except FileNotFoundError:
        pass

    puntajes.append((nombre, puntos, avatar))
    #Ordenar los puntjes
    puntajes.sort(key=lambda x: x[1], reverse=True)

    if len(puntajes) > 10:   #Limitar cuantos puntajes conservar
        puntajes = puntajes[:10]

    archivo = open("puntajes.txt", "w")
    for n, p, av in puntajes:
        archivo.write(f"{n},{p},{av}\n") #Añadir datos al 
    archivo.close()

    return puntajes

#Es la función encargada de crear la pantalla donde se mostrara el top 10 mejores puntajes.
def pantalla_puntajes(ventana_pelea, puntos_jugador, avatar_jugador):
    puntajes = guardar_puntaje(nombre_jugador, puntos_jugador,avatar_jugador)

    ventana_puntajes = Toplevel()
    ventana_puntajes.title("Mejores puntajes")
    ventana_puntajes.state("zoomed")
    ancho = ventana_puntajes.winfo_screenwidth()
    alto  = ventana_puntajes.winfo_screenheight()

    canvas_puntaje = Canvas(ventana_puntajes, width=ancho, height=alto)
    canvas_puntaje.pack()
    fondo_puntaje = Image.open("fondo_puntaje.png").resize((ancho, alto))
    imagen_fondo_puntaje  = ImageTk.PhotoImage(fondo_puntaje )
    canvas_puntaje.create_image(0, 0, anchor=NW, image=imagen_fondo_puntaje)
    canvas_puntaje.imagen_fondo_puntaje= imagen_fondo_puntaje
    
    referencias_avatares=[] #Lista vacía para llenar después

    y = 280
    #Recorre la lista para ordenarla
    for i, (nombre_p, puntos_p, avatar_p) in enumerate(puntajes):
        #Abrir imágenes del avatar
        img_av = Image.open(imagenes_avatares[avatar_p]).resize((50, 50))
        foto_av = ImageTk.PhotoImage(img_av)
        #Guardar la imágen
        referencias_avatares.append(foto_av)
        canvas_puntaje.foto_avatares = referencias_avatares

        #Poner la imágen del avatar
        canvas_puntaje.create_image(ancho // 2 - 250, y, image=foto_av)
        #Mostar el nombre y puntaje
        canvas_puntaje.create_text(ancho // 2, y,
                            text=f"{i+1}.  {nombre_p}  -  {puntos_p} pts",
                            font=("Pokemon Classic", 18))
        y += 60

    Button(ventana_puntajes, text="Volver al menu", font=("Pokemon Classic", 20),bg="#db83a6", cursor="hand2",command=ventana_puntajes.destroy).place(x=ancho//2 - 150, y=alto - 150)

#Es la función que crea la pantalla donde se desarrolla la pelea
def pantalla_pelea():
    #Llamar variables globales
    global canvas, equipo_jugador, equipo_maquina, pokemon_actual, pokemon_actualM, vida_max_jugador

    ventana_pelea = Toplevel()
    ventana_pelea.title("Batalla")
    ventana_pelea.state("zoomed")
    ancho = ventana_pelea.winfo_screenwidth()
    alto  = ventana_pelea.winfo_screenheight()

    canvas = Canvas(ventana_pelea, width=ancho, height=alto)
    canvas.pack()
    fondo4 = Image.open("fondo_batalla.png").resize((ancho, alto))
    imagen_fondo4 = ImageTk.PhotoImage(fondo4)
    canvas.create_image(0, 0, anchor=NW, image=imagen_fondo4)
    canvas.imagen_fondo4 = imagen_fondo4

    label_mensajes = Label(ventana_pelea, text="", font=("Pokemon Classic", 12), bg="white")
    label_mensajes.place(x=400, y=10)


    #Crear objetos (pokemons)
    p1 = crear_personaje(pokemona1)
    p2 = crear_personaje(pokemona2)
    p3 = crear_personaje(pokemona3)
    m1 = crear_personaje(pokemona_M1)
    m2 = crear_personaje(pokemona_M2)
    m3 = crear_personaje(pokemona_M3)


    #Guadarlos listas de equipos
    equipo_jugador = [p1, p2, p3]
    equipo_maquina = [m1, m2, m3]

    #Declarar el pokemon actual
    pokemon_actual  = equipo_jugador[0]
    pokemon_actualM = equipo_maquina[0]


    #Determinar la vida de cada pokemon
    vida_max_jugador = pokemons_data[pokemon_actual.get_nombre()]["vida"]
    vida_max_maquina = pokemons_data[pokemon_actualM.get_nombre()]["vida"]


    #Parte gráfica de las barras de vida
    barra_fondo_p1 = canvas.create_rectangle(1050, 150, 1350, 180, fill="gray")
    barra_vida_p1  = canvas.create_rectangle(1050, 150, 1350, 180, fill="green")
    barra_fondo_m1 = canvas.create_rectangle(100, 150, 400, 180, fill="gray")
    barra_vida_m1  = canvas.create_rectangle(100, 150, 400, 180, fill="green")

    #Función para actualizar la vida de cada pokemon según el daño recibido
    def actualizar_vida():
        #Calcula el porcentaje de vida que le queda al jugador
        porcentaje_p1 = pokemon_actual.get_vida() / vida_max_jugador
        #Modifica la barra según el daño recibido
        canvas.coords(barra_vida_p1, 1050, 150, 1050 + 300 * porcentaje_p1, 180)
        #Calcula el porcentaje de vida que le queda a la máquina
        porcentaje_m1 = pokemon_actualM.get_vida() / vida_max_maquina
        #Modifica la barra según el daño recibido
        canvas.coords(barra_vida_m1, 100, 150, 100 + 300 * porcentaje_m1, 180)


        #Función para cambiar la barra según la vida 
        def color_barra(p):
            if p > 0.5:   return "green"
            elif p > 0.2: return "yellow"
            else:         return "red"

        #Aplicar el color a la  barra
        canvas.itemconfig(barra_vida_p1, fill=color_barra(porcentaje_p1))
        canvas.itemconfig(barra_vida_m1, fill=color_barra(porcentaje_m1))


    #Función que ejecuta el ataque del jugador
    def ejecutar_turno(idx):
        #Llamar a las variaboles globales
        global pokemon_actual, pokemon_actualM, equipo_jugador, equipo_maquina, vida_max_jugador,contador

        #Ejecuta el ataque 
        ataque, dano = pokemon_actual.atacar(pokemon_actualM, idx)
        #Muestra en la caja de texto los resultados del ataque
        label_mensajes.config(
            text=f"{pokemon_actual.get_nombre()} usó {ataque} e hizo {dano} de daño a {pokemon_actualM.get_nombre()}")
        actualizar_vida()

        #Sprite del ataque
        img_ataque_jugador = Image.open(imagenes_ataques[pokemon_actual.get_nombre()]).resize((450, 450))
        ataque_sprite_jugador = ImageTk.PhotoImage(img_ataque_jugador)
        canvas.ataque_sprite_jugador = ataque_sprite_jugador
        id_jugador = canvas.create_image(350, 500, image=ataque_sprite_jugador)
        ventana_pelea.after(500,  lambda id=id_jugador: canvas.itemconfigure(id, state="hidden")) 
        ventana_pelea.after(800,  lambda id=id_jugador: canvas.itemconfigure(id, state="normal"))
        ventana_pelea.after(1200, lambda id=id_jugador: canvas.itemconfigure(id, state="hidden"))


        #Verifica si el enemigo está vivo
        if not pokemon_actualM.esta_vivo():
            #Si no está vivo
            label_mensajes.config(text=f"¡Has capturado a {pokemon_actualM.get_nombre()}!")
            # Pasar al equipo jugador con vida restaurada
            pokemon_capturado = crear_personaje(pokemon_actualM.get_nombre())
            equipo_jugador.append(pokemon_capturado)
            equipo_maquina.remove(pokemon_actualM)

            #Si el enemigo ya no tiene pokemons
            if not equipo_maquina:
                #Sumar un punto
                contador=contador+1
                num_contador.config(text=str(contador))
                print(contador)
                actualizar_vida()
                #Mostrar imagen YOU WIN!
                label_mensajes.config(text="¡Ganaste la batalla!")
                ganaste = Image.open("ganaste.png").resize((800, 300))
                img_ganaste = ImageTk.PhotoImage(ganaste)
                canvas.img_ganaste = img_ganaste
                canvas.create_image(800, 450, image=img_ganaste)
                #Mostrar pantalla de puntajes
                ventana_pelea.after(2000, lambda: pantalla_puntajes(ventana_pelea, contador, avatar_seleccionado))
                return


            # Siguiente pokemon de la maquina
            pokemon_actualM = equipo_maquina[0]
            vida_max_maquina = pokemons_data[pokemon_actualM.get_nombre()]["vida"]  
            # Actualizar sprite y nombre de la maquina
            img_nueva_m = Image.open(imagenes_pokemonsM_batalla[pokemon_actualM.get_nombre()]).resize((400, 400))
            sprite_nuevo_m = ImageTk.PhotoImage(img_nueva_m)
            canvas.pokemonM1_pelea = sprite_nuevo_m
            canvas.itemconfig(pokemons_pelea_m, image=sprite_nuevo_m)
            nombre_pokemonM1.config(text=pokemon_actualM.get_nombre())
            
            #Sumar un punto al contador
            contador=contador+1
            num_contador.config(text=str(contador))
            print(contador)
            actualizar_vida()
            return

            

        ventana_pelea.after(2000, ataque_maquina)

    def ataque_maquina():
        #Llamra variables globales
        global pokemon_actual, pokemon_actualM, equipo_jugador, equipo_maquina, vida_max_jugador,contadorM
        #Enviar un ataque random
        ataque_idx = random.randint(0, len(pokemon_actualM.get_ataques()) - 1)
        ataqueM, danoM = pokemon_actualM.atacar(pokemon_actual, ataque_idx)
        #Mostrar un mensaje de los resultados del ataque
        label_mensajes.config(text=f"{pokemon_actualM.get_nombre()} usó {ataqueM} e hizo {danoM} de daño a {pokemon_actual.get_nombre()}")
        actualizar_vida()
        
        #Sprite del ataque
        img = Image.open(imagenes_ataques[pokemon_actualM.get_nombre()]).resize((450, 450))
        sprite = ImageTk.PhotoImage(img)
        canvas.sprite_maquina = sprite
        id_maquina = canvas.create_image(1150, 500, image=sprite)
        ventana_pelea.after(500,  lambda id=id_maquina: canvas.itemconfigure(id, state="hidden"))
        ventana_pelea.after(800,  lambda id=id_maquina: canvas.itemconfigure(id, state="normal"))
        ventana_pelea.after(1200, lambda id=id_maquina: canvas.itemconfigure(id, state="hidden"))

        #Verificar que el pokemon del jugador esta vivo
        if not pokemon_actual.esta_vivo():
            label_mensajes.config(text=f"{pokemon_actual.get_nombre()} fue capturada por el enemigo")
            # Pasar al equipo maquina con vida restaurada
            pokemon_perdido = crear_personaje(pokemon_actual.get_nombre())
            equipo_maquina.append(pokemon_perdido)
            equipo_jugador.remove(pokemon_actual)

            if not equipo_jugador:
                #Sumar punto
                contadorM=contadorM+1
                #Mostrar imagen GAME OVER
                num_contadorM.config(text=str(contadorM))
                label_mensajes.config(text="¡Perdiste la batalla!")
                gameover = Image.open("game_over.png").resize((800, 300))
                img_gameover = ImageTk.PhotoImage(gameover)
                canvas.img_gameover = img_gameover
                canvas.create_image(800, 450, image=img_gameover)
                ventana_pelea.after(2000, lambda: pantalla_puntajes(ventana_pelea, contador, avatar_seleccionado))
                return

            # Siguiente pokemon del jugador
            pokemon_actual = equipo_jugador[0]
            vida_max_jugador = pokemons_data[pokemon_actual.get_nombre()]["vida"]
            # Actualizar sprite y nombre del jugador
            img_nueva_j = Image.open(imagenes_pokemons_batalla[pokemon_actual.get_nombre()]).resize((400, 400))
            sprite_nuevo_j = ImageTk.PhotoImage(img_nueva_j)
            canvas.pokemon1_pelea = sprite_nuevo_j
            canvas.itemconfig(pokemons_pelea, image=sprite_nuevo_j)
            nombre_pokemon1.config(text=pokemon_actual.get_nombre())
            # Actualizar botones de ataque
            ataques = pokemon_actual.get_ataques()
            boton_ataque1.config(text=ataques[0], command=lambda: ejecutar_turno(0))
            boton_ataque2.config(text=ataques[1], command=lambda: ejecutar_turno(1))
            boton_ataque3.config(text=ataques[2], command=lambda: ejecutar_turno(2))
            actualizar_vida()
            contadorM=contadorM+1
            num_contadorM.config(text=str(contadorM))
            return

    #Sprites jugador 
    img_pokemon1_pelea = Image.open(imagenes_pokemons_batalla[pokemona1]).resize((400, 400))
    pokemon1_pelea = ImageTk.PhotoImage(img_pokemon1_pelea)
    canvas.pokemon1_pelea = pokemon1_pelea
    pokemons_pelea = canvas.create_image(1150, 500, image=pokemon1_pelea)

    nombre_pokemon1 = Label(ventana_pelea, text=pokemona1, bg="#ffffff", font=("Pokemon Classic", 20))
    nombre_pokemon1.place(x=1050, y=75)

    #Sprites maquina
    img_pokemonM1_pelea = Image.open(imagenes_pokemonsM_batalla[pokemona_M1]).resize((400, 400))
    pokemonM1_pelea = ImageTk.PhotoImage(img_pokemonM1_pelea)
    canvas.pokemonM1_pelea = pokemonM1_pelea
    pokemons_pelea_m = canvas.create_image(350, 500, image=pokemonM1_pelea)

    nombre_pokemonM1 = Label(ventana_pelea, text=pokemona_M1, bg="#ffffff", font=("Pokemon Classic", 20))
    nombre_pokemonM1.place(x=100, y=75)

    #Esta función crea la pantalla para cambiar al pokemon
    def pantalla_cambiar_pokemon():
        ventana_cambiar_pokemon = Toplevel()
        ventana_cambiar_pokemon.title("Cambiar Pokemona")
        ventana_cambiar_pokemon.state("zoomed")
        ancho_c = ventana_cambiar_pokemon.winfo_screenwidth()
        alto_c  = ventana_cambiar_pokemon.winfo_screenheight()

        canvas_c = Canvas(ventana_cambiar_pokemon, width=ancho_c, height=alto_c)
        canvas_c.pack()
        fondo5 = Image.open("fondo_cambiar_pokemon.png").resize((ancho_c, alto_c))
        imagen_fondo5 = ImageTk.PhotoImage(fondo5)
        canvas_c.create_image(0, 0, anchor=NW, image=imagen_fondo5)
        canvas_c.imagen_fondo5 = imagen_fondo5

        #Esta función realiza los cambios y actualizaciones para hacer el cambio de pokemones
        def cambia_pkmn(pokemon):
            #Llamar variables globales
            global pokemon_actual, vida_max_jugador

            #Quitar el pokemon actual y poner el pokemon nuevo
            equipo_jugador.remove(pokemon)
            equipo_jugador.insert(0, pokemon)
            pokemon_actual = equipo_jugador[0]

            #Actualizar sprite
            img_nueva = Image.open(imagenes_pokemons_batalla[pokemon_actual.get_nombre()]).resize((400, 400))
            sprite_nuevo = ImageTk.PhotoImage(img_nueva)
            canvas.pokemon1_pelea = sprite_nuevo
            canvas.itemconfig(pokemons_pelea, image=sprite_nuevo)

            #Actualizar nombre
            nombre_pokemon1.config(text=pokemon_actual.get_nombre())

            #Avtualizar ataques
            ataques = pokemon_actual.get_ataques()
            boton_ataque1.config(text=ataques[0], command=lambda: ejecutar_turno(0))
            boton_ataque2.config(text=ataques[1], command=lambda: ejecutar_turno(1))
            boton_ataque3.config(text=ataques[2], command=lambda: ejecutar_turno(2))

            #Poner vida maxima original
            vida_max_jugador = pokemons_data[pokemon_actual.get_nombre()]["vida"]
            actualizar_vida()

            ventana_cambiar_pokemon.destroy()

        y = 150
        #Botones de los ataques
        for poke in equipo_jugador:
            txt_poke = Label(ventana_cambiar_pokemon, text=poke.get_nombre(),font=("Pokemon Classic", 25), bg="white")
            txt_poke.place(x=215, y=y)
            boton_elegir = Button(ventana_cambiar_pokemon, text="Elegir", bg="#CF70AF", cursor="hand2",font=("Pokemon Classic", 20),command=lambda p=poke: cambia_pkmn(p))
            boton_elegir.place(x=520, y=y)
            y += 125

    #Botones de la batalla
    boton_cambio_pokemon = Button(ventana_pelea, text="Cambiar Pokemona", cursor="hand2",font=("Pokemon Classic", 15), command=pantalla_cambiar_pokemon)
    boton_cambio_pokemon.place(x=1150, y=710)

    boton_ataque1 = Button(ventana_pelea, text=pokemon_actual.get_ataques()[0],command=lambda: ejecutar_turno(0), font=("Pokemon Classic", 16))
    boton_ataque2 = Button(ventana_pelea, text=pokemon_actual.get_ataques()[1],command=lambda: ejecutar_turno(1), font=("Pokemon Classic", 16))
    boton_ataque3 = Button(ventana_pelea, text=pokemon_actual.get_ataques()[2],command=lambda: ejecutar_turno(2), font=("Pokemon Classic", 16))
    boton_ataque1.place(x=200, y=710)
    boton_ataque2.place(x=520, y=710)
    boton_ataque3.place(x=820, y=710)

    txt_contador=Label(ventana_pelea,text="Puntos:",font=("Pokemon Classic", 16))
    txt_contador.place(x=1052,y=195)
    num_contador=Label(ventana_pelea,text=str(contador),font=("Pokemon Classic", 16))
    num_contador.place(x=1252,y=195)

    txt_contadorM=Label(ventana_pelea,text="Puntos:",font=("Pokemon Classic", 16))
    txt_contadorM.place(x=102,y=195)
    num_contadorM=Label(ventana_pelea,text=str(contadorM),font=("Pokemon Classic", 16))
    num_contadorM.place(x=302,y=195)


#Esta función muestra una pantalla antes de la pelea, donde se ven los dos equipos rivales. 
def pantalla_vs():
    global canvas_vs
    ventana_pantallavs = Toplevel()
    ventana_pantallavs.title("Preparando partida")
    ventana_pantallavs.state("zoomed")
    ancho = ventana_pantallavs.winfo_screenwidth()
    alto  = ventana_pantallavs.winfo_screenheight()

    canvas_vs = Canvas(ventana_pantallavs, width=ancho, height=alto)
    canvas_vs.pack(fill="both", expand=True)

    fondo3 = Image.open("fondo_vs.png").resize((ancho, alto))
    imagen_fondo3 = ImageTk.PhotoImage(fondo3)
    canvas_vs.imagen_fondo3 = imagen_fondo3
    canvas_vs.create_image(0, 0, image=imagen_fondo3, anchor="nw")

    #Imagen del avatar del juagdor
    img_jugador_vs = Image.open(imagenes_avatares[avatar_seleccionado]).resize((250, 250))
    jugador_avatar = ImageTk.PhotoImage(img_jugador_vs)
    canvas_vs.jugador_avatar = jugador_avatar
    canvas_vs.create_image(1200, 60, image=jugador_avatar, anchor="nw")

    #Recorrer la lista y poner las imágenes de los pokemons del juagdor 
    canvas_vs.sprites_jugador = []
    x = 930
    for i in [pokemona1, pokemona2, pokemona3]:
        img_J = Image.open(imagenes_pokemons[i]).resize((200, 200))
        sprite_J = ImageTk.PhotoImage(img_J)
        canvas_vs.sprites_jugador.append(sprite_J)
        canvas_vs.create_image(x, 400, image=sprite_J, anchor="nw")
        x += 190

    #Nombre del jugador
    canvas_vs.create_text(1000, 170, text=nombre_jugador, font=("Pokemon Classic", 35), fill="black")

    #Imagen del avatar de la máquina
    img_maquina_vs = Image.open(imagenes_avatares[avatar_M]).resize((250, 250))
    maquina_avatar = ImageTk.PhotoImage(img_maquina_vs)
    canvas_vs.maquina_avatar = maquina_avatar
    canvas_vs.create_image(60, 100, image=maquina_avatar, anchor="nw")


    #Recorres la lista y poner las imágenes de los pokemons de la máquina 
    canvas_vs.sprites_maquina = []
    x = 75
    for i in [pokemona_M1, pokemona_M2, pokemona_M3]:
        img_M = Image.open(imagenes_pokemons[i]).resize((200, 200))
        sprite_M = ImageTk.PhotoImage(img_M)
        canvas_vs.sprites_maquina.append(sprite_M)
        canvas_vs.create_image(x, 400, image=sprite_M, anchor="nw")
        x += 200

    canvas_vs.create_text(500, 170, text="Máquina", font=("Pokemon Classic", 40), fill="black")

    ventana_pantallavs.after(3000, pantalla_pelea)

#Esta función crea la pantalla del menú principal, dondel el jugador seleccionará su equipo. 
def menu_principal():
    ventana_menu_principal = Toplevel()
    ventana_menu_principal.title("Menú principal")
    ventana_menu_principal.state("zoomed")
    global lista_Pokemons

    ancho = ventana_menu_principal.winfo_screenwidth()
    alto  = ventana_menu_principal.winfo_screenheight()
    fondo_menu = Image.open("fondo2.jpg").resize((ancho, alto))
    imagen_fondo2 = ImageTk.PhotoImage(fondo_menu)
    lab_fondo2 = Label(ventana_menu_principal, image=imagen_fondo2)
    lab_fondo2.image = imagen_fondo2
    lab_fondo2.place(x=0, y=0, relwidth=1, relheight=1)

    #Creación del treeview para los pokemones
    style = ttk.Style()
    style.configure("Treeview", background="white", foreground="black",rowheight=100, font=("Pokemon Classic", 20))
    style.configure("Treeview.Heading", font=("Pokemon Classic", 20, "bold"))

    lista_Pokemons = ttk.Treeview(ventana_menu_principal, selectmode="none")
    lista_Pokemons.place(x=80, y=200, width=500, height=500)


    #Labels para ir mostrando la información 
    label_jugador = Label(ventana_menu_principal, text="Jugador: ",       font=("Pokemon Classic", 12))
    label_poke1   = Label(ventana_menu_principal, text="Pokemona 1: ---", font=("Pokemon Classic", 12))
    label_poke2   = Label(ventana_menu_principal, text="Pokemona 2: ---", font=("Pokemon Classic", 12))
    label_poke3   = Label(ventana_menu_principal, text="Pokemona 3: ---", font=("Pokemon Classic", 12))
    label_avatar  = Label(ventana_menu_principal, text="Avatar: ---",     font=("Pokemon Classic", 12))
    label_jugador.place(x=1150, y=200)
    label_poke1.place(x=1150, y=240)
    label_poke2.place(x=1150, y=280)
    label_poke3.place(x=1150, y=320)
    label_avatar.place(x=1150, y=360)

    #Muestra e los labels anteriormente creados la información del jugador
    def mostrar_seleccion():
        seleccionados = lista_Pokemons.selection()
        avatar = lista_Avatares.selection()
        textos = ["---", "---", "---"]
        for i in range(len(seleccionados)):
            textos[i] = lista_Pokemons.item(seleccionados[i], "text")
        label_poke1.config(text=f"Pokemona 1: {textos[0]}")
        label_poke2.config(text=f"Pokemona 2: {textos[1]}")
        label_poke3.config(text=f"Pokemona 3: {textos[2]}")
        if avatar:
            label_avatar.config(text=f"Avatar: {lista_Avatares.item(avatar[0], 'text')}")
        else:
            label_avatar.config(text="Avatar: ---")
        label_jugador.config(text=f"Jugador: {txt_nombre.get()}")


    #Función auxiliar creada para no tener que dejar apretada ctrl para seleccionar los pokemones. 
    def seleccion_sinctrl(event):
        item = lista_Pokemons.identify_row(event.y)
        if not item:
            return
        seleccionados = lista_Pokemons.selection()
        if item in seleccionados:
            lista_Pokemons.selection_remove(item)
        else:
            if len(seleccionados) < 3:
                lista_Pokemons.selection_add(item)
        mostrar_seleccion()
        return "break"

    #La máquina selecciona de forma aleatoria un avatar y 3 pokemonas
    def seleccion_maquina():
        global pokemona_M1, pokemona_M2, pokemona_M3, avatar_M
        disponibles = [i for i in todos_Pokemons if i not in seleccion_jugador]
        seleccion_pokemonM = random.sample(disponibles, 3)
        pokemona_M1 = seleccion_pokemonM[0]
        pokemona_M2 = seleccion_pokemonM[1]
        pokemona_M3 = seleccion_pokemonM[2]
        avatar_M = random.choice(todos_Avatares)


    #Función para el botón guardar datos
    def guardar_datosmenu():
        global nombre_jugador, avatar_seleccionado, seleccion_jugador, pokemona1, pokemona2, pokemona3

        #Obtener datos
        nombre_jugador    = txt_nombre.get()
        seleccion_jugador = lista_Pokemons.selection()
        avatar_jugador    = lista_Avatares.selection()

        #Comprobar que toda la información esté completa

        if len(seleccion_jugador) != 3:
            messagebox.showerror("Error", "Debes seleccionar 3 Pokémon")
            return
        if len(avatar_jugador) != 1:
            messagebox.showerror("Error", "Debes seleccionar 1 avatar")
            return
        if nombre_jugador == "":
            messagebox.showerror("Error", "Debes ingresar tu nombre")
            return

        #Guarda los datos del treeview en variabes
        pokemona1 = lista_Pokemons.item(seleccion_jugador[0], "text")
        pokemona2 = lista_Pokemons.item(seleccion_jugador[1], "text")
        pokemona3 = lista_Pokemons.item(seleccion_jugador[2], "text")
        avatar_seleccionado = lista_Avatares.item(avatar_jugador[0], "text")
        seleccion_maquina()

        #Una vez guardados los datos no se pueden cambiar, desactiva todo
        txt_nombre.config(state="disabled")
        lista_Pokemons.unbind("<Button-1>")
        lista_Avatares.unbind("<<TreeviewSelect>>")
        boton_guardar_datosmenu.config(state="disabled")

    lista_Pokemons.bind("<Button-1>", seleccion_sinctrl)

    #Etiquetas y demás de la interfaz
    lab_nombre = Label(ventana_menu_principal, text="Ingrese su nombre",font=("Pokemon Classic", 18), background="white")
    lab_nombre.place(x=80, y=40)
    txt_nombre = Entry(ventana_menu_principal, font=("Pokemon Classic", 18), width=12)
    txt_nombre.place(x=480, y=40)
    txt_nombre.bind("<KeyRelease>", lambda e: mostrar_seleccion())

    lab_equipo = Label(ventana_menu_principal, text="Equipo",font=("Pokemon Classic", 18), background="white")
    lab_equipo.place(x=1150, y=140)

    txt_listaPokemons = Label(ventana_menu_principal, text="Escoja 3 pokemonas",font=("Pokemon Classic", 15), background="white")
    txt_listaPokemons.place(x=80, y=140)

    # Guardar referencias de imágenes de pokemoms
    lista_Pokemons.referencias_img = {}
    for nombre_p, archivo_p in imagenes_pokemons.items():
        img = Image.open(archivo_p).resize((80, 80))
        spr = ImageTk.PhotoImage(img)
        lista_Pokemons.referencias_img[nombre_p] = spr
        lista_Pokemons.insert("", "end", text=nombre_p, image=spr)

    txt_listaAvatares = Label(ventana_menu_principal, text="Escoja su avatar",font=("Pokemon Classic", 15), background="white")
    txt_listaAvatares.place(x=600, y=140)

    style.configure("Treeview", rowheight=115)
    lista_Avatares = ttk.Treeview(ventana_menu_principal, selectmode="browse")
    lista_Avatares.place(x=600, y=200, width=500, height=500)
    lista_Avatares.bind("<<TreeviewSelect>>", lambda e: mostrar_seleccion())

    # Guardar referencias de imágenes de avatares 
    lista_Avatares.referencias_img = {}
    for nombre_av, archivo_av in imagenes_avatares.items():
        img_av = Image.open(archivo_av).resize((80, 100))
        spr_av = ImageTk.PhotoImage(img_av)
        lista_Avatares.referencias_img[nombre_av] = spr_av
        lista_Avatares.insert("", "end", text=nombre_av, image=spr_av)

    boton_guardar_datosmenu = Button(ventana_menu_principal, text="Guardar datos", cursor="hand2",font=("Pokemon Classic", 15), width=25, command=guardar_datosmenu)
    boton_guardar_datosmenu.place(x=330, y=720)

    boton_comenzar_partida = Button(ventana_menu_principal, text="Comenzar partida", cursor="hand2", font=("Pokemon Classic", 15), width=15, command=pantalla_vs)
    boton_comenzar_partida.place(x=1150, y=600)

    ventana_menu_principal.mainloop()


#Ventana principal
ventana_principal = Tk()
ventana_principal.title("Pokemonas")
ventana_principal.state("zoomed")
ancho = ventana_principal.winfo_screenwidth()
alto  = ventana_principal.winfo_screenheight()

fondo_ventana_principal = Image.open("fondo1.png").resize((ancho, alto))
imagen_fondo1 = ImageTk.PhotoImage(fondo_ventana_principal)
lab_fondo1 = Label(ventana_principal, image=imagen_fondo1)
lab_fondo1.place(x=0, y=0, relwidth=1, relheight=1)

boton_jugar = Button(text="Jugar", cursor="hand2", font=("Pokemon Classic", 30), command=menu_principal, bg="#db83a6")
boton_jugar.place(x=655, y=480)

# Diccionarios de imágenes
imagenes_pokemons = {
    "Flabébé": "flabebe.png",   "Primarina": "primarina.png", "Salazzle": "salazzle.png",
    "Delphox": "delphox.png",   "Espeon": "espeon.png",       "Dragonite": "dragonite.png",
    "Milotic": "milotic.png",   "Vespiquen": "vespiquen.png", "Gardevoir": "gardevoir.png",
    "Froslass": "froslass.png",
}
imagenes_avatares = {
    "Alexia": "alexia.webp", "Fariathna": "fariathna.png",
    "Eliza": "eliza.webp",   "Misty": "misty.webp", "Lucy": "lucy.webp",
}
imagenes_pokemons_batalla = {
    "Flabébé": "flabebe_pix.png",   "Primarina": "primarina_pix.png", "Salazzle": "salazzle_pix.png",
    "Delphox": "delphox_pix.png",   "Espeon": "espeon_pix.png",       "Dragonite": "dragonite_pix.png",
    "Milotic": "milotic_pix.png",   "Vespiquen": "vespiquen_pix.png", "Gardevoir": "gardevoir_pix.png",
    "Froslass": "froslass_pix.png",
}
imagenes_pokemonsM_batalla = {
    "Flabébé": "flabebe_pixM.png",   "Primarina": "primarina_pixM.png", "Salazzle": "salazzle_pixM.png",
    "Delphox": "delphox_pixM.png",   "Espeon": "espeon_pixM.png",       "Dragonite": "dragonite_pixM.png",
    "Milotic": "milotic_pixM.png",   "Vespiquen": "vespiquen_pixM.png", "Gardevoir": "gardevoir_pixM.png",
    "Froslass": "froslass_pixM.png",
}
imagenes_ataques = {
    "Flabébé": "ataque_flabebe.png",   "Primarina": "ataque_primarina.png", "Salazzle": "ataque_salazzle.png",
    "Delphox": "ataque_dragonite.png", "Espeon": "ataque_espeon.png",       "Dragonite": "ataque_dragonite.png",
    "Milotic": "ataque_primarina.png", "Vespiquen": "ataque_vespiquen.png", "Gardevoir": "ataque_gardevoir.png",
    "Froslass": "ataque_froslass.png",
}

todos_Pokemons = ["Flabébé", "Primarina", "Salazzle", "Delphox", "Espeon",
                  "Dragonite", "Milotic", "Vespiquen", "Gardevoir", "Froslass"]
todos_Avatares = ("Alexia", "Fariathna", "Eliza", "Misty", "Lucy")

ventana_principal.mainloop()