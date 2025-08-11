

import pygame
import sys, random, time, math


def Main(skip = 0):
    pygame.init()
    screen = pygame.display.set_mode((600, 600))
    screen.fill("skyblue")
    pygame.display.set_caption("¡Conjúgalo!")



    def show():
        pygame.display.update()

    def sleep(secs):
        time.sleep(secs)

    def display_text(fontsize, textstr, location_tuple, color="black", BG_color = None):
        NewFont = pygame.font.Font(None, fontsize)
        NewText = NewFont.render(textstr, 0, color, BG_color)
        TextRect = NewText.get_rect(center=location_tuple)
        screen.blit(NewText, TextRect)
        show()
        return location_tuple[0], location_tuple[1]

    def create_rect(xlen, ylen, x, y, color, width=None):
        NewRect = pygame.Rect(x-50, y-50, xlen, ylen)
        pygame.draw.rect(screen, color, NewRect, width)
        show()

    if skip == 0:
        display_text(40, "By Kailash Shankar | 7/15/25", (300, 50), "black")
        display_text(100, "¡Conjúgalo!", (300, 200), "midnightblue")
        display_text(100, "Start", (300, 400), "white", "black")


        Title = True
        while Title:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    x,y = event.pos
                    if 220<x<380 and 350<y<450:

                        display_text(100, "Start", (300, 400), "yellow", "darkslategrey")
                        Title = False

        sleep(0.1)

    #Mode Select Screen
    BG_color = "bisque"
    Tiempos = ["Presente", "Pretérito", "Imperfecto", "Futuro", "Condicional"]
    Modos = ["Indicativo", "Subjuntivo", "Imperativo", "Progresivo", "Perfecto", "Pronombres de objeto"]
    screen.fill(BG_color)
    show()
    display_text(60, "Select Mode", (300, 60))

    display_text(30, "Tiempos", (110, 120))
    pygame.draw.line(screen, "black", (60,130), (160, 130), 2)
    show()
    for i in range(len(Tiempos)):
        create_rect(20, 20, 100, 200+i*50, "black", 1)
        display_text(30, Tiempos[i], (140, 160+i*50))

    display_text(30, "Modos y Otros", (460, 120))
    pygame.draw.line(screen, "black", (380,130), (540, 130), 2)
    show()
    for i in range(len(Modos)):
        create_rect(20, 20, 400, 200 + i * 50, "black", 1)
        if i==5:
            display_text(25, Modos[i], (470, 160 + i * 50))
            display_text(25, "y Reflexivos", (470, 430))
        else:
            display_text(30, Modos[i], (460, 160 + i * 50))

    display_text(40, "Start Free Play", (175, 550), "black", "aqua")
    display_text(40, "Start Drill Mode", (425, 550), "black", "greenyellow")

    #Tiempos

    PS = True
    PR = False
    IPF = False
    FT = False
    CD = False



    #Modos
    ID = True
    SJ = False
    IT = False
    PGS = False
    PF = False
    OP = False

    create_rect(20, 20, 400, 200, "black", 50) #Fill in Indicative
    create_rect(20, 20, 100, 200, "black", 50) #Fill in Present

    Mode_Select_Screen = True
    global Mode

    while Mode_Select_Screen:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                x,y = event.pos

                if 50<x<80 and 150<y<180:
                    if PS:
                        create_rect(20, 20, 100, 200, BG_color, 50)
                        create_rect(20, 20, 100, 200, "black", 1)
                        PS=False
                    else:
                        create_rect(20, 20, 100, 200, "black", 50)
                        PS = True
                if 50<x<80 and 200<y<230:
                    if PR:
                        create_rect(20, 20, 100, 250, BG_color, 50)
                        create_rect(20, 20, 100, 250, "black", 1)
                        PR = False
                    else:
                        create_rect(20, 20, 100, 250, "black", 50)
                        PR = True
                if 50<x<80 and 250<y<280:
                    if IPF:
                        create_rect(20, 20, 100, 300, BG_color, 50)
                        create_rect(20, 20, 100, 300, "black", 1)
                        IPF = False
                    else:
                        create_rect(20, 20, 100, 300, "black", 50)
                        IPF = True
                if 50<x<80 and 300<y<330:
                    if FT:
                        create_rect(20, 20, 100, 350, BG_color, 50)
                        create_rect(20, 20, 100, 350, "black", 1)
                        FT = False
                    else:
                        create_rect(20, 20, 100, 350, "black", 50)
                        FT = True
                if 50<x<80 and 350<y<380:
                    if CD:
                        create_rect(20, 20, 100, 400, BG_color, 50)
                        create_rect(20, 20, 100, 400, "black", 1)
                        CD = False
                    else:
                        create_rect(20, 20, 100, 400, "black", 50)
                        CD = True



                if 350<x<380 and 150<y<180:
                    if ID:
                        create_rect(20, 20, 400, 200, BG_color, 50)
                        create_rect(20, 20, 400, 200, "black", 1)
                        ID=False
                    else:
                        create_rect(20, 20, 400, 200, "black", 50)
                        ID = True
                if 350<x<380 and 200<y<230:
                    if SJ:
                        create_rect(20, 20, 400, 250, BG_color, 50)
                        create_rect(20, 20, 400, 250, "black", 1)
                        SJ = False
                    else:
                        create_rect(20, 20, 400, 250, "black", 50)
                        SJ = True
                if 350<x<380 and 250<y<280:
                    if IT:
                        create_rect(20, 20, 400, 300, BG_color, 50)
                        create_rect(20, 20, 400, 300, "black", 1)
                        IT = False
                    else:
                        create_rect(20, 20, 400, 300, "black", 50)
                        IT = True
                if 350<x<380 and 300<y<330:
                    if PGS:
                        create_rect(20, 20, 400, 350, BG_color, 50)
                        create_rect(20, 20, 400, 350, "black", 1)
                        PGS = False
                    else:
                        create_rect(20, 20, 400, 350, "black", 50)
                        PGS = True
                if 350<x<380 and 350<y<380:
                    if PF:
                        create_rect(20, 20, 400, 400, BG_color, 50)
                        create_rect(20, 20, 400, 400, "black", 1)
                        PF = False
                    else:
                        create_rect(20, 20, 400, 400, "black", 50)
                        PF = True
                if 350<x<380 and 400<y<430:
                    if OP:
                        create_rect(20, 20, 400, 450, BG_color, 50)
                        create_rect(20, 20, 400, 450, "black", 1)
                        OP = False
                    else:
                        create_rect(20, 20, 400, 450, "black", 50)
                        OP = True



                if 75<x<275 and 525<y<575:
                    if (not PS and not PR and not IPF and not FT and not CD and not ID and not SJ and not IT and not PGS and not PF and not OP):
                        display_text(50, "Please select a valid option!", (300, 500), "darkmagenta")
                    elif not OP and ((not (PS or PR or IPF or FT or CD) and not IT) or not (ID or SJ or IT or PGS or PF or OP)):
                        display_text(50, "Please select a valid option!", (300, 500), "darkmagenta")
                    else:
                        display_text(50, "Please select a valid option!", (300, 500), BG_color)
                        display_text(40, "Start Free Play", (175, 550), "white", "darkslategrey")
                        Mode = "Free"
                        Mode_Select_Screen = False

                if 325 < x < 525 and 525 < y < 575:
                    if not PS and not PR and not IPF and not FT and not CD and not ID and not SJ and not IT and not PGS and not PF and not OP:
                        display_text(50, "Please select a valid option!", (300, 500), "darkmagenta")
                    elif not OP and ((not (PS or PR or IPF or FT or CD) and not IT) or not (ID or SJ or IT or PGS or PF or OP)):
                        display_text(50, "Please select a valid option!", (300, 500), "darkmagenta")
                    else:
                        display_text(50, "Please select a valid option!", (300, 500), BG_color)
                        display_text(40, "Start Drill Mode", (425, 550), "white", "darkolivegreen")
                        Mode = "Drill"
                        Mode_Select_Screen = False

    sleep(0.1)

    def Run_Game():

        global Mode, wins, rounds
    #Instructions Screen
        i = 0 if Mode=="Drill" else 50
        screen.fill("rosybrown") if Mode=="Free" else screen.fill("darkseagreen")
        display_text(75, "Directions", (300, 50))
        pygame.draw.line(screen, "black", (170, 75), (430, 75), 3)
        display_text(35, "Type the correct verb conjugation that fills", (300, 190-(i*1.05)), "darkblue")
        display_text(35, "in the blank in the sentence provided.", (300, 220-(i*1.05)), "darkblue")

        display_text(35, "To add accent marks, press the ' (apostrophe) key", (300, 270-i), "darkgreen")
        display_text(35, "after typing the letter you want to be accented.", (300, 300-i), "darkgreen")

        display_text(40, "Press ENTER to check your answer.", (300, 370), "chocolate") if Mode=="Drill" else display_text(40, "Press ENTER to check your answer.", (300, 325), "sienna")

        if Mode=="Free":
            display_text(40, "Click \"End Game\" to see your results.", (300, 390), "gold")
        else:
            display_text(35, "Answer as many questions as you can", (300, 110 ), "yellow")
            display_text(35, "before the time runs out!", (300, 140), "yellow")

        display_text(50, "Good Luck!", (300, 455+0.1*i), "darkred")
        time.sleep(0.5)
        display_text(55, "Press ENTER to begin.", (300, 535), "indigo")
        show()


        Instructions_Screen = True
        while Instructions_Screen:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        Instructions_Screen = False

        if Mode=="Drill":
            Countdown_Screen = True
            nums = ["3", "2", "1", "GO!"]
            colors = ["red", "purple", "blue", "darkgreen"]
            for i in range(3):
                screen.fill(colors[i])
                display_text(250, nums[i], (300, 300), "white")
                sleep(0.75)
                display_text(250, nums[i], (300, 300), colors[i])
                sleep(0.25)
            screen.fill(colors[3])
            display_text(300, nums[3], (300, 300), "gold")
            sleep(0.5)
            Countdown_Screen = False

            while Countdown_Screen:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()



        #Game Screen
        global BG_COLORS_LIST
        BG_COLORS_LIST = ["aquamarine", "lightgreen", "greenyellow", "lightyellow", "lemonchiffon", "moccasin", "lightsalmon"]

        global K_count, string, Continue
        K_count = 0
        string = ""
        Continue = False
        wins = 0
        rounds = 0
        BG_color = "grey" if Mode=="Free" else BG_COLORS_LIST[wins//5]


        def print_letters(k):
            global K_count, string, BG_color
            BG_color = BG_COLORS_LIST[wins//5] if Mode == "Drill" else "grey"
            if k == "DEL":
                if K_count > 0:
                    K_count -= 1
                    display_text(50, string[-1], ((K_count) * 25 + 110, 500), BG_color)
                    string = string[0:-1]
                    pygame.draw.line(screen, "black", (100, 520), (500, 520), 2)
            elif k == "CLEAR":
                for i in string:
                    print_letters("DEL")
                pygame.draw.line(screen, "black", (100, 520), (500, 520), 2)
                pygame.draw.line(screen, BG_color, (100, 493), (500, 493), 50)
            elif k == "'":
                if K_count > 0 and string[-1] in "aeioun":
                    NAL = "aeioun"
                    AL = "áéíóúñ"
                    display_text(50, string[-1], ((K_count - 1) * 25 + 110, 500), BG_color)
                    L = NAL.index(string[-1])
                    L = AL[L]
                    display_text(50, L, ((K_count - 1) * 25 + 110, 500), BG_color)
                    string = string[0:-1]
                    display_text(50, L, ((K_count-1) * 25 + 110, 500), "black")
                    string += L
                    pygame.draw.line(screen, "black", (100, 520), (500, 520), 2)
            elif K_count < 16:
                display_text(50, k, (K_count*25+110, 500), "black")
                K_count += 1
                string += k
                pygame.draw.line(screen, "black", (100, 520), (500, 520), 2)
        def rand():
            global r, old_r
            r = random.randrange(0, len(List))
            if old_r == r:
                r = rand()
            return r

        def Win():
            global BG_color, BG_COLORS_LIST, Mode, wins
            BG_color = BG_COLORS_LIST[wins//5] if Mode=="Drill" else "grey"
            if len(List[r]["c"])<=30:
                    create_rect(700, 160, 0, 220, BG_color, 200)


                    display_text(50, List[r]["c"], (300, 250), "darkgreen")

            elif len(List[r]["s"])>=60:
                display_text(50, List[r]["s"][0:30], (300, 250), "darkgreen")
                display_text(50, List[r]["s"][30:58], (300, 300), "darkgreen")
                display_text(50, List[r]["s"][58:], (300, 350), "darkgreen")

            else:

                create_rect(700, 160, 0, 220, BG_color, 200)
                try:
                    if List[r]["c"][30] in [".", "!", "?", "_", ">", "-"] and len(List[r]["c"] == 31):
                        display_text(50, List[r]["c"], (300, 250), "black")
                    else:

                        if List[r]["c"][29] != " " and List[r]["c"][30] not in [" ", ","]:
                            display_text(50, List[r]["c"][0:30]+"-", (300, 250), "darkgreen")
                        else:
                            display_text(50, List[r]["c"][0:30], (300, 250), "darkgreen")
                        display_text(50, List[r]["c"][30:], (300, 300), "darkgreen")
                except:
                    display_text(50, List[r]["c"][0:30], (300, 250), "darkgreen")
                    display_text(50, List[r]["c"][30:], (300, 300), "darkgreen")


            display_text(50, "Correct!", (300, 375), "darkgoldenrod")

            wins += 1

        def Lose():
            global BG_color, wins, Mode, BG_COLORS_LIST
            BG_color = BG_COLORS_LIST[wins // 5] if Mode == "Drill" else "grey"
            if len(List[r]["c"]) <= 30:
                create_rect(700, 160, 0, 220, BG_color, 200)

                display_text(50, List[r]["c"], (300, 250), "darkred")

            elif len(List[r]["s"])>=60:
                display_text(50, List[r]["s"][0:30], (300, 250), "darkred")
                display_text(50, List[r]["s"][30:58], (300, 300), "darkred")
                display_text(50, List[r]["s"][58:], (300, 350), "darkred")

            else:
                create_rect(700, 160, 0, 220, BG_color, 200)
                try:
                    if List[r]["c"][30] in [".", "!", "?", "_", ">", "-"] and len(List[r]["c"] == 31):
                        display_text(50, List[r]["c"], (300, 250), "black")
                    else:

                        if List[r]["c"][29] != " " and List[r]["c"][30] not in [" ", ","]:
                            display_text(50, List[r]["c"][0:30] + "-", (300, 250), "darkred")
                        else:
                            display_text(50, List[r]["c"][0:30], (300, 250), "darkred")
                        display_text(50, List[r]["c"][30:], (300, 300), "darkred")
                except:
                    display_text(50, List[r]["c"][0:30], (300, 250), "darkred")
                    display_text(50, List[r]["c"][30:], (300, 300), "darkred")

                    # display_text(50, List[r]["c"], (300, 250), "darkred")


            display_text(50, "Incorrect.", (300, 375), "indigo")
            display_text(35, f"Answer: {List[r]["a"]}", (300, 420), "crimson")

        def Transition():
            global K_count, string
            pygame.draw.line(screen, "black", ((K_count - 1) * 25 + 100, 520), ((K_count - 1) * 25 + 125, 520), 2)
            sleep(0.5) if Mode=="Free" else sleep(0.25)
            display_text(40, "Press ENTER to continue.", (300, 560), "darkcyan")
            K_count, string = 0, ""
            global Continue, rounds
            Continue = True
            rounds +=1



        #LIST-FREE------------------------------------------
        List = []
        Present= [
            {"v":"tener", "a":"tengo", "s": "Yo _____ quince años.", "c":"Yo tengo quince años.", "m":"to have"},
            {"v":"tener", "a":"tiene", "s": "Usted _____ una camisa roja.", "c":"Usted tiene una camisa roja.", "m":"to have"},
            {"v":"tener", "a":"tienen", "s": "Ellas ______ sus libros abiertos.", "c":"Ellas tienen sus libros abiertos.", "m":"to have"},

            {"v":"venir", "a":"vengo", "s": "Yo _____ del parque.", "c":"Yo vengo del parque.", "m":"to come"},
            {"v":"venir", "a":"viene", "s": "Ella _____ de España.", "c":"Ella viene de España.", "m":"to come"},
            {"v":"venir", "a":"venemos", "s": "Nosotros _______ a la fiesta aquí.", "c":"Nosotros venemos a la fiesta aquí.", "m":"to come"},
            {"v":"venir", "a":"vienen", "s": "Ustedes ______ a mi casa esta noche.", "c":"Ustedes vienen a mi casa esta noche.", "m":"to come"},

            {"v":"poder", "a":"puedo", "s": "Yo _____ ir a la cena ahora.", "c":"Yo puedo ir a la cena ahora.", "m":"to be able to"},
            {"v":"poder", "a":"puedes", "s": "Tú ______ dibujar muy bien.", "c":"Tú puedes dibujar muy bien.", "m":"to be able to"},
            {"v":"poder", "a":"puede", "s": "Él no _____ conducir el carro.", "c":"Él no puede conducir el carro.", "m":"to be able to"},
            {"v":"poder", "a":"podemos", "s": "Nosotros _______ aprender mucho en la clase del español.", "c":"Nosotros podemos aprender mucho en la clase del español.", "m":"to be able to"},
            {"v":"poder", "a":"pueden", "s": "Ellos ______ comprar una nueva casa porque son ricos.", "c":"Ellos pueden comprar una nueva casa porque son ricos.", "m":"to be able to"},

            {"v":"hacer", "a":"hago", "s": "Yo ____ mi tarea de ciencia.", "c":"Yo hago mi tarea de ciencia.", "m":"to do/make"},
            {"v":"hacer", "a":"haces", "s": "Tú _____ tu cama cada mañana.", "c":"Tú haces tu cama cada mañana.", "m":"to do/make"},
            {"v":"hacer", "a":"hacemos", "s": "Nosotros no _______ panqueques buenos.", "c":"Nosotros no hacemos panqueques buenos", "m":"to do/make"},

            {"v":"ser/estar", "a":"estás", "s": "Tú _____ en el aeropuerto.", "c":"Tú estás en el aeropuerto.", "m":"to be"},
            {"v":"ser/estar", "a":"soy", "s": "Yo ___ un estudiante.", "c":"Yo soy un estudiante.", "m":"to be"},
            {"v":"ser/estar", "a":"es", "s": "(el tiempo) __ la una y media de la tarde.", "c":"(el tiempo) es la una y media de la tarde.", "m":"to be"},
            {"v":"ser/estar", "a":"están", "s": "Ellos _____ nerviosos para su examen hoy.", "c":"Ellos están nerviosos para su examen hoy.", "m":"to be"},
            {"v":"ser/estar", "a":"somos", "s": "Nosotras _____ de Guatemala.", "c":"Nosotras somos de Guatemala.", "m":"to be"},
            {"v":"ser/estar", "a":"es", "s": "Ella __ alta y simpática.", "c":"Ella es alta y simpática.", "m":"to be"},
            {"v":"ser/estar", "a":"son", "s": "(el tiempo) ___ las doce en punto.", "c":"(el tiempo) son las doce en punto.", "m":"to be"},
            {"v":"ser/estar", "a":"eres", "s": "Tú ____ una doctora.", "c":"Tú eres una doctora.", "m":"to be"},
            {"v":"ser/estar", "a":"está", "s": "Hoy la playa ____ muy sucia", "c":"Hoy la playa está muy sucia.", "m":"to be"},


            {"v":"hablar", "a":"hablamos", "s":"Siempre ________ en español.", "c":"Siempre hablamos en español.", "p":"nosotros", "m":"to talk"},
            {"v":"ir", "a":"van", "s":"Rodrigo y María ___ a la piscina para nadar.", "c":"Rodrigo y Isabela van a la piscina para nadar.", "m":"to go"},
            {"v":"cantar", "a":"canta", "s":"El chico _____ durante la clase de coro.", "c":"El chico canta durante la clase de coro.", "m":"to sing"},
            {"v":"seguir", "a":"sigo", "s":"Yo ____ las dirrecciones...usualmente.", "c":"Yo sigo las dirrecciones...usualmente.", "m":"to follow"},
            {"v":"caminar", "a":"caminamos", "s":"Nosotros _________ en el sendero.", "c":"Nosotros caminamos en el sendero.", "m":"to walk"},
            {"v":"escribir", "a":"escribe", "s":"Lucía _______ un ensayo para la clase de Inglés.", "c":"Lucía escribe un ensayo para la clase de Inglés.", "m":"to write"},
            {"v":"leer", "a":"lees", "s":"Hoy tú ____ mucho en la biblioteca.", "c":"Hoy tú lees mucho en la biblioteca.", "m":"to read"},
            {"v":"pensar", "a":"pienso", "s":"Yo _____ en mis acciones ayer.", "c":"Yo pienso en mis acciones ayer.", "m":"to think"},



            #ChatGPT generated data:

            {"v": "comer", "a": "como", "s": "Yo ____ una manzana cada mañana.",
             "c": "Yo como una manzana cada mañana.", "m": "to eat"},
            {"v": "vivir", "a": "vives", "s": "¿Dónde _____ tú?", "c": "¿Dónde vives tú?", "m": "to live"},
            {"v": "leer", "a": "lee", "s": "Él ___ el periódico todos los días.",
             "c": "Él lee el periódico todos los días.", "m": "to read"},
            {"v": "estudiar", "a": "estudiamos", "s": "Nosotros _________ para el examen de matemáticas.",
             "c": "Nosotros estudiamos para el examen de matemáticas.", "m": "to study"},
            {"v": "trabajar", "a": "trabajan", "s": "Ellos _______ en una oficina en el centro.",
             "c": "Ellos trabajan en una oficina en el centro.", "m": "to work"},
            {"v": "caminar", "a": "camina", "s": "Mi abuela ______ al parque cada tarde.",
             "c": "Mi abuela camina al parque cada tarde.", "m": "to walk"},
            {"v": "ver", "a": "vemos", "s": "Nosotros _____ una película los viernes.",
             "c": "Nosotros vemos una película los viernes.", "m": "to see"},
            {"v": "hacer", "a": "hago", "s": "Yo ____ mi tarea después de cenar.",
             "c": "Yo hago mi tarea después de cenar.", "m": "to do"},
            {"v": "decir", "a": "dice", "s": "Ella siempre _____ la verdad.", "c": "Ella siempre dice la verdad.",
             "m": "to say"},
            {"v": "jugar", "a": "juegas", "s": "¿Tú ______ al fútbol?", "c": "¿Tú juegas al fútbol?", "m": "to play"},
            {"v": "conocer", "a": "conozco", "s": "Yo _______ a muchos artistas.", "c": "Yo conozco a muchos artistas.",
             "m": "to know (people, places)"},
            {"v": "parecer", "a": "pareces", "s": "Tú _______ cansado hoy.", "c": "Tú pareces cansado hoy.",
             "m": "to seem"},
            {"v": "obedecer", "a": "obedece", "s": "El niño _______ a sus padres.",
             "c": "El niño obedece a sus padres.", "m": "to obey"},
            {"v": "traducir", "a": "traducimos", "s": "Nosotros _________ textos del inglés al español.",
             "c": "Nosotros traducimos textos del inglés al español.", "m": "to translate"},
            {"v": "conducir", "a": "conducen", "s": "Ellos _______ por la ciudad todos los días.",
             "c": "Ellos conducen por la ciudad todos los días.", "m": "to drive"},
            {"v": "reconocer", "a": "reconozco", "s": "Yo _______ la voz de mi amigo.",
             "c": "Yo reconozco la voz de mi amigo.", "m": "to recognize"},
            {"v": "proteger", "a": "proteges", "s": "Tú _______ a tu hermana menor.",
             "c": "Tú proteges a tu hermana menor.", "m": "to protect"},
            {"v": "exigir", "a": "exige", "s": "El jefe _____ resultados rápidos.",
             "c": "El jefe exige resultados rápidos.", "m": "to demand"},
            {"v": "escoger", "a": "escogemos", "s": "Nosotros _________ la mejor respuesta.",
             "c": "Nosotros escogemos la mejor respuesta.", "m": "to choose"},
            {"v": "recoger", "a": "recogen", "s": "Los estudiantes _______ la basura después del picnic.",
             "c": "Los estudiantes recogen la basura después del picnic.", "m": "to pick up"},
            {"v": "ir", "a": "vamos", "s": "_____ al cine esta noche.", "c": "Vamos al cine esta noche.",
             "p": "nosotros", "m": "to go"},
            {"v": "venir", "a": "vienes", "s": "¿De dónde ______ tú?", "c": "¿De dónde vienes tú?", "m": "to come"},
            {"v": "hacer", "a": "hace", "s": "Ella ____ la tarea después de cenar.",
             "c": "Ella hace la tarea después de cenar.", "m": "to do"},
            {"v": "decir", "a": "dices", "s": "¿Qué me _____ tú?", "c": "¿Qué me dices tú?", "m": "to say"},
            {"v": "tener", "a": "tenemos", "s": "Nosotros _______ que estudiar mucho.",
             "c": "Nosotros tenemos que estudiar mucho.", "p": "nosotros", "m": "to have"},
            {"v": "oír", "a": "oye", "s": "Él no ___ bien sin sus audífonos.", "c": "Él no oye bien sin sus audífonos.",
             "m": "to hear"},
            {"v": "ver", "a": "vemos", "s": "_____ la película juntos.", "c": "Vemos la película juntos.",
             "p": "nosotros", "m": "to see"},
            {"v": "dar", "a": "dan", "s": "Los profesores ___ muchos exámenes.",
             "c": "Los profesores dan muchos exámenes.", "m": "to give"},
            {"v": "salir", "a": "salgo", "s": "Yo _____ de casa a las ocho.", "c": "Yo salgo de casa a las ocho.",
             "m": "to leave"},
            {"v": "estar", "a": "estás", "s": "¿Cómo ____ tú hoy?", "c": "¿Cómo estás tú hoy?", "m": "to be"},
            {"v": "comer", "a": "comemos", "s": "_______ pizza todos los viernes.",
             "c": "Comemos pizza todos los viernes.", "p": "nosotros", "m": "to eat"},
            {"v": "vivir", "a": "viven", "s": "_____ en una ciudad muy grande.", "c": "Viven en una ciudad muy grande.",
             "p": "ellos", "m": "to live"},
            {"v": "leer", "a": "lees", "s": "¿____ libros en inglés o en español?",
             "c": "¿Lees libros en inglés o en español?", "p": "tú", "m": "to read"},
            {"v": "escribir", "a": "escribo", "s": "______ correos electrónicos todos los días.",
             "c": "Escribo correos electrónicos todos los días.", "p": "yo", "m": "to write"},
            {"v": "hacer", "a": "hacemos", "s": "_______ la tarea antes de cenar.",
             "c": "Hacemos la tarea antes de cenar.", "p": "nosotros", "m": "to do / to make"},
            {"v": "beber", "a": "bebo", "s": "____ café por la mañana.", "c": "Bebo café por la mañana.", "p": "yo",
             "m": "to drink"},
            {"v": "trabajar", "a": "trabajas", "s": "¿_______ los fines de semana?",
             "c": "¿Trabajas los fines de semana?", "p": "tú", "m": "to work"},
            {"v": "ver", "a": "vemos", "s": "_____ una película esta noche.", "c": "Vemos una película esta noche.",
             "p": "nosotros", "m": "to watch / to see"},
            {"v": "cerrar", "a": "cierro", "s": "Yo _____ la puerta con cuidado.",
             "c": "Yo cierro la puerta con cuidado.", "m": "to close"},
            {"v": "leer", "a": "leen", "s": "Ellos ____ libros de historia.", "c": "Ellos leen libros de historia.",
             "m": "to read"},
            {"v": "vivir", "a": "vivimos", "s": "_______ en una casa cerca del mar.",
             "c": "Vivimos en una casa cerca del mar.", "p": "nosotros", "m": "to live"},
            {"v": "comprar", "a": "compra", "s": "Mi madre ______ frutas en el mercado.",
             "c": "Mi madre compra frutas en el mercado.", "m": "to buy"},
            {"v": "beber", "a": "bebo", "s": "Siempre ____ agua después de correr.",
             "c": "Siempre bebo agua después de correr.", "p": "yo", "m": "to drink"},
            {"v": "correr", "a": "corres", "s": "¿_____ en el parque todos los días?",
             "c": "¿Corres en el parque todos los días?", "p": "tú", "m": "to run"},
            {"v": "subir", "a": "subimos", "s": "_______ las escaleras rápidamente.",
             "c": "Subimos las escaleras rápidamente.", "p": "nosotros", "m": "to go up"},
            {"v": "nadar", "a": "nadan", "s": "Los niños _____ en la piscina.", "c": "Los niños nadan en la piscina.",
             "m": "to swim"},
            {"v": "cocinar", "a": "cocino", "s": "Yo ______ pasta los domingos.", "c": "Yo cocino pasta los domingos.",
             "m": "to cook"},
            {"v": "bailar", "a": "baila", "s": "Ella _____ muy bien salsa.", "c": "Ella baila muy bien salsa.",
             "m": "to dance"},
            {"v": "limpiar", "a": "limpiamos", "s": "_________ la casa cada sábado.",
             "c": "Limpiamos la casa cada sábado.", "p": "nosotros", "m": "to clean"},
            {"v": "usar", "a": "usas", "s": "¿____ esta computadora para estudiar?",
             "c": "¿Usas esta computadora para estudiar?", "p": "tú", "m": "to use"},
            {"v": "cambiar", "a": "cambian", "s": "Ellos _______ la decoración cada año.",
             "c": "Ellos cambian la decoración cada año.", "m": "to change"},
            {"v": "encontrar", "a": "encuentro", "s": "Yo _________ mis llaves en la mochila.",
             "c": "Yo encuentro mis llaves en la mochila.", "m": "to find"},
            {"v": "entender", "a": "entiendes", "s": "¿_______ la explicación del profesor?",
             "c": "¿Entiendes la explicación del profesor?", "p": "tú", "m": "to understand"},
            {"v": "escuchar", "a": "escucha", "s": "El niño _______ a su madre.", "c": "El niño escucha a su madre.",
             "m": "to listen"},
            {"v": "esperar", "a": "esperamos", "s": "_______ el autobús en la parada.",
             "c": "Esperamos el autobús en la parada.", "p": "nosotros", "m": "to wait"},
            {"v": "lavar", "a": "lavan", "s": "Mis hermanos _____ los platos.", "c": "Mis hermanos lavan los platos.",
             "m": "to wash"},
            {"v": "llamar", "a": "llamo", "s": "Yo _____ a mis abuelos todos los días.",
             "c": "Yo llamo a mis abuelos todos los días.", "m": "to call"},
            {"v": "mirar", "a": "miras", "s": "¿_____ películas los fines de semana?",
             "c": "¿Miras películas los fines de semana?", "p": "tú", "m": "to watch"},
            {"v": "necesitar", "a": "necesita", "s": "El estudiante _________ ayuda con la tarea.",
             "c": "El estudiante necesita ayuda con la tarea.", "m": "to need"},
            {"v": "pagar", "a": "pagamos", "s": "_______ la cuenta después de cenar.",
             "c": "Pagamos la cuenta después de cenar.", "p": "nosotros", "m": "to pay"},
            {"v": "preguntar", "a": "preguntan", "s": "Los alumnos _________ muchas cosas.",
             "c": "Los alumnos preguntan muchas cosas.", "m": "to ask"},
            {"v": "trabajar", "a": "trabajo", "s": "Yo ______ en una tienda de ropa.",
             "c": "Yo trabajo en una tienda de ropa.", "m": "to work"},
            {"v": "viajar", "a": "viajas", "s": "¿______ mucho por el país?", "c": "¿Viajas mucho por el país?",
             "p": "tú", "m": "to travel"},
            {"v": "vender", "a": "vende", "s": "El mercado _____ frutas y verduras.",
             "c": "El mercado vende frutas y verduras.", "m": "to sell"},
            {"v": "visitar", "a": "visitamos", "s": "_________ a nuestros primos en verano.",
             "c": "Visitamos a nuestros primos en verano.", "p": "nosotros", "m": "to visit"},
            {"v": "saltar", "a": "saltan", "s": "Los niños _____ en el trampolín.",
             "c": "Los niños saltan en el trampolín.", "m": "to jump"}
                ]


        Preterite = [
            {"v":"pensar", "a":"pensé", "s":"Ayer, yo _____ que hoy sería bueno.", "c":"yo pensé que hoy sería bueno.", "m":"to think", "t":"pretérito"},

            {"v": "hablar", "a": "hablé", "s": "Yo ______ con mi abuela ayer.", "c": "Yo hablé con mi abuela ayer.",
             "p": "yo", "m": "to talk", "t": "pretérito"},
            {"v": "comer", "a": "comiste", "s": "¿Qué ______ tú en la cena anoche?",
             "c": "¿Qué comiste tú en la cena anoche?", "p": "tú", "m": "to eat", "t": "pretérito"},
            {"v": "vivir", "a": "vivió", "s": "Ella ______ en México por dos años.",
             "c": "Ella vivió en México por dos años.", "p": "ella", "m": "to live", "t": "pretérito"},
            {"v": "trabajar", "a": "trabajamos", "s": "Nosotros ______ todo el día.",
             "c": "Nosotros trabajamos todo el día.", "p": "nosotros", "m": "to work", "t": "pretérito"},

            {"v": "escribir", "a": "escribieron", "s": "Ellos ______ muchas cartas el mes pasado.",
             "c": "Ellos escribieron muchas cartas el mes pasado.", "p": "ellos", "m": "to write",
             "t": "pretérito"},
            {"v": "beber", "a": "bebí", "s": "Yo ______ mucho café esta mañana.",
             "c": "Yo bebí mucho café esta mañana.", "p": "yo", "m": "to drink", "t": "pretérito"},
            {"v": "abrir", "a": "abriste", "s": "Tú ______ la ventana antes de salir.",
             "c": "Tú abriste la ventana antes de salir.", "p": "tú", "m": "to open", "t": "pretérito"},
            {"v": "bailar", "a": "bailó", "s": "María ______ toda la noche.", "c": "María bailó toda la noche.",
             "p": "ella", "m": "to dance", "t": "pretérito"},
            {"v": "correr", "a": "corrimos", "s": "Nosotros ______ cinco kilómetros ayer.",
             "c": "Nosotros corrimos cinco kilómetros ayer.", "p": "nosotros", "m": "to run", "t": "pretérito"},


            {"v": "comer", "a": "comí", "s": "Ayer _______ pizza con mis amigos.",
             "c": "Ayer comí pizza con mis amigos.", "p": "yo", "m": "to eat", "t": "pretérito"},
            {"v": "vivir", "a": "viviste", "s": "¿Dónde _______ el año pasado?", "c": "¿Dónde viviste el año pasado?",
             "p": "tú", "m": "to live", "t": "pretérito"},
            {"v": "bailar", "a": "bailó", "s": "María _______ toda la noche en la fiesta.",
             "c": "María bailó toda la noche en la fiesta.", "p": "ella", "m": "to dance", "t": "pretérito"},
            {"v": "leer", "a": "leímos", "s": "Nosotros _______ el libro en una semana.",
             "c": "Nosotros leímos el libro en una semana.", "p": "nosotros", "m": "to read", "t": "pretérito"},
            {"v": "escribir", "a": "escribieron", "s": "Los estudiantes _______ sus ensayos anoche.",
             "c": "Los estudiantes escribieron sus ensayos anoche.", "p": "ellos", "m": "to write", "t": "pretérito"},
            {"v": "beber", "a": "bebí", "s": "Esta mañana _______ jugo de naranja.",
             "c": "Esta mañana bebí jugo de naranja.", "p": "yo", "m": "to drink", "t": "pretérito"},
            {"v": "aprender", "a": "aprendiste", "s": "¿Qué _______ en la clase de historia?",
             "c": "¿Qué aprendiste en la clase de historia?", "p": "tú", "m": "to learn", "t": "pretérito"},
            {"v": "correr", "a": "corrió", "s": "Mi hermano _______ cinco kilómetros ayer.",
             "c": "Mi hermano corrió cinco kilómetros ayer.", "p": "él", "m": "to run", "t": "pretérito"},
            {"v": "abrir", "a": "abrimos", "s": "_______ todos los regalos juntos.",
             "c": "Abrimos todos los regalos juntos.", "p": "nosotros", "m": "to open", "t": "pretérito"},
            {"v": "subir", "a": "subieron", "s": "Los turistas _______ la montaña temprano.",
             "c": "Los turistas subieron la montaña temprano.", "p": "ellos", "m": "to climb", "t": "pretérito"},

            {"v": "ir", "a": "fui", "s": "Ayer _______ al cine con Clara.", "c": "Ayer fui al cine con Clara.",
             "p": "yo", "m": "to go", "t": "pretérito"},
            {"v": "ser", "a": "fuiste", "s": "Tú _______ muy amable en la reunión.",
             "c": "Tú fuiste muy amable en la reunión.", "p": "tú", "m": "to be", "t": "pretérito"},
            {"v": "tener", "a": "tuvo", "s": "Ella _______ un accidente menor.", "c": "Ella tuvo un accidente menor.",
             "p": "ella", "m": "to have", "t": "pretérito"},
            {"v": "estar", "a": "estuvimos", "s": "_______ en casa todo el día.", "c": "Estuvimos en casa todo el día.",
             "p": "nosotros", "m": "to be", "t": "pretérito"},
            {"v": "hacer", "a": "hicieron", "s": "Ellos _______ la tarea antes de salir.",
             "c": "Ellos hicieron la tarea antes de salir.", "p": "ellos", "m": "to do", "t": "pretérito"},
            {"v": "decir", "a": "dije", "s": "Yo _______ la verdad en todo momento.",
             "c": "Yo dije la verdad en todo momento.", "p": "yo", "m": "to say", "t": "pretérito"},
            {"v": "traer", "a": "trajiste", "s": "¿_______ el postre para la cena?",
             "c": "¿Trajiste el postre para la cena?", "p": "tú", "m": "to bring", "t": "pretérito"},
            {"v": "ver", "a": "vio", "s": "Mi madre _______ una película interesante.",
             "c": "Mi madre vio una película interesante.", "p": "ella", "m": "to see", "t": "pretérito"},
            {"v": "dar", "a": "dimos", "s": "_______ un paseo por la playa.", "c": "Dimos un paseo por la playa.",
             "p": "nosotros", "m": "to give", "t": "pretérito"},
            {"v": "saber", "a": "supieron", "s": "Ellos no _______ nada del examen.",
             "c": "Ellos no supieron nada del examen.", "p": "ellos", "m": "to know", "t": "pretérito"},

            {"v": "cantar", "a": "canté", "s": "Anoche _______ en el karaoke.", "c": "Anoche canté en el karaoke.",
             "p": "yo", "m": "to sing", "t": "pretérito"},
            {"v": "caminar", "a": "caminaste", "s": "¿Por qué _______ tanto hoy?", "c": "¿Por qué caminaste tanto hoy?",
             "p": "tú", "m": "to walk", "t": "pretérito"},
            {"v": "trabajar", "a": "trabajó", "s": "Mi tío _______ en esa empresa.",
             "c": "Mi tío trabajó en esa empresa.", "p": "él", "m": "to work", "t": "pretérito"},
            {"v": "estudiar", "a": "estudiamos", "s": "Nosotros _______ para el examen.",
             "c": "Nosotros estudiamos para el examen.", "p": "nosotros", "m": "to study", "t": "pretérito"},
            {"v": "viajar", "a": "viajaron", "s": "Mis padres _______ a Europa.", "c": "Mis padres viajaron a Europa.",
             "p": "ellos", "m": "to travel", "t": "pretérito"},
            {"v": "comprar", "a": "compré", "s": "Yo _______ una chaqueta nueva.", "c": "Yo compré una chaqueta nueva.",
             "p": "yo", "m": "to buy", "t": "pretérito"},
            {"v": "llamar", "a": "llamaste", "s": "¿_______ a tu abuela ayer?", "c": "¿Llamaste a tu abuela ayer?",
             "p": "tú", "m": "to call", "t": "pretérito"},
            {"v": "cocinar", "a": "cocinó", "s": "Ella _______ arroz con pollo.", "c": "Ella cocinó arroz con pollo.",
             "p": "ella", "m": "to cook", "t": "pretérito"},
            {"v": "limpiar", "a": "limpiamos", "s": "_______ toda la casa.", "c": "Limpiamos toda la casa.",
             "p": "nosotros", "m": "to clean", "t": "pretérito"},
            {"v": "mirar", "a": "miraron", "s": "Los niños _______ dibujos animados.",
             "c": "Los niños miraron dibujos animados.", "p": "ellos", "m": "to watch", "t": "pretérito"},

            {"v": "sentir", "a": "sentí", "s": "Yo _______ un poco de nostalgia.",
             "c": "Yo sentí un poco de nostalgia.", "p": "yo", "m": "to feel", "t": "pretérito"},
            {"v": "pedir", "a": "pediste", "s": "¿Qué _______ para cenar?", "c": "¿Qué pediste para cenar?", "p": "tú",
             "m": "to order", "t": "pretérito"},
            {"v": "dormir", "a": "durmió", "s": "Mi gato _______ toda la tarde.", "c": "Mi gato durmió toda la tarde.",
             "p": "él", "m": "to sleep", "t": "pretérito"},
            {"v": "mentir", "a": "mentimos", "s": "Lo siento, _______ sobre eso.",
             "c": "Lo siento, mentimos sobre eso.", "p": "nosotros", "m": "to lie", "t": "pretérito"},
            {"v": "preferir", "a": "prefirieron", "s": "Los clientes _______ otro plato.",
             "c": "Los clientes prefirieron otro plato.", "p": "ellos", "m": "to prefer", "t": "pretérito"},
            {"v": "conducir", "a": "conduje", "s": "Yo _______ todo el camino.", "c": "Yo conduje todo el camino.",
             "p": "yo", "m": "to drive", "t": "pretérito"},
            {"v": "producir", "a": "produjiste", "s": "¿_______ esa película?", "c": "¿Produjiste esa película?",
             "p": "tú", "m": "to produce", "t": "pretérito"},
            {"v": "traducir", "a": "tradujo", "s": "El profesor _______ el texto.",
             "c": "El profesor tradujo el texto.", "p": "él", "m": "to translate", "t": "pretérito"},
            {"v": "introducir", "a": "introdujimos", "s": "_______ los datos en el sistema.",
             "c": "Introdujimos los datos en el sistema.", "p": "nosotros", "m": "to insert", "t": "pretérito"},
            {"v": "construir", "a": "construyeron", "s": "Ellos _______ una casa nueva.",
             "c": "Ellos construyeron una casa nueva.", "p": "ellos", "m": "to build", "t": "pretérito"},

            {"v": "realizar", "a": "realicé", "s": "Finalmente _______ mi sueño de viajar.",
             "c": "Finalmente realicé mi sueño de viajar.", "p": "yo", "m": "to carry out / to realize",
             "t": "pretérito"},
            {"v": "convencer", "a": "convenciste", "s": "Tú me _______ de intentarlo.",
             "c": "Tú me convenciste de intentarlo.", "p": "tú", "m": "to convince", "t": "pretérito"},
            {"v": "investigar", "a": "investigó", "s": "La periodista _______ el caso a fondo.",
             "c": "La periodista investigó el caso a fondo.", "p": "ella", "m": "to investigate", "t": "pretérito"},
            {"v": "establecer", "a": "establecimos", "s": "Nosotros _______ nuevas reglas en la reunión.",
             "c": "Nosotros establecimos nuevas reglas en la reunión.", "p": "nosotros", "m": "to establish",
             "t": "pretérito"},
            {"v": "concluir", "a": "concluyeron", "s": "Los expertos _______ que era un error humano.",
             "c": "Los expertos concluyeron que era un error humano.", "p": "ellos", "m": "to conclude",
             "t": "pretérito"},
            {"v": "superar", "a": "superé", "s": "Yo _______ muchos obstáculos ese año.",
             "c": "Yo superé muchos obstáculos ese año.", "p": "yo", "m": "to overcome", "t": "pretérito"},
            {"v": "defender", "a": "defendiste", "s": "¿_______ tu punto de vista?",
             "c": "¿Defendiste tu punto de vista?", "p": "tú", "m": "to defend", "t": "pretérito"},
            {"v": "detener", "a": "detuvo", "s": "La policía _______ al sospechoso.",
             "c": "La policía detuvo al sospechoso.", "p": "ella", "m": "to detain / to stop", "t": "pretérito"},
            {"v": "sugerir", "a": "sugerimos", "s": "_______ una alternativa más rápida.",
             "c": "Sugerimos una alternativa más rápida.", "p": "nosotros", "m": "to suggest", "t": "pretérito"},
            {"v": "afirmar", "a": "afirmaron", "s": "Los científicos _______ su hipótesis.",
             "c": "Los científicos afirmaron su hipótesis.", "p": "ellos", "m": "to affirm / to assert",
             "t": "pretérito"},


        ]


        Imperfect = [
            {"v":"ser", "a":"era", "s":"Ayer, el mar ___ muy azul y linda.", "c":"Ayer, el mar era muy azul y linda.", "m":"to be"},


            {"v": "hablar", "a": "hablaba", "s": "Cuando era niño, yo _______ mucho con mis amigos.",
             "c": "Cuando era niño, yo hablaba mucho con mis amigos.", "t": "imperfecto", "m": "to talk"},
            {"v": "comer", "a": "comía", "s": "Ella siempre _______ antes de ir al colegio.",
             "c": "Ella siempre comía antes de ir al colegio.", "t": "imperfecto", "m": "to eat"},
            {"v": "vivir", "a": "vivíamos", "s": "Nosotros _______ en una casa pequeña cuando éramos jóvenes.",
             "c": "Nosotros vivíamos en una casa pequeña cuando éramos jóvenes.", "t": "imperfecto",
             "m": "to live"},
            {"v": "ser", "a": "era", "s": "Cuando era joven, _______ muy tímido.",
             "c": "Cuando era joven, era muy tímido.", "t": "imperfecto", "m": "to be"},
            {"v": "ir", "a": "iba", "s": "Tú _______ al parque cada domingo.",
             "c": "Tú ibas al parque cada domingo.", "t": "imperfecto", "m": "to go"},
            {"v": "hacer", "a": "hacía", "s": "El profesor _______ ejercicios de práctica en clase.",
             "c": "El profesor hacía ejercicios de práctica en clase.", "t": "imperfecto", "m": "to do/make"},
            {"v": "tener", "a": "tenía", "s": "Nosotros _______ un perro cuando éramos niños.",
             "c": "Nosotros teníamos un perro cuando éramos niños.", "t": "imperfecto", "m": "to have"},
            {"v": "ver", "a": "veía", "s": "Yo siempre _______ la televisión antes de acostarme.",
             "c": "Yo siempre veía la televisión antes de acostarme.", "t": "imperfecto", "m": "to see"},
            {"v": "decir", "a": "decía", "s": "Mi mamá siempre me _______ que estudiara más.",
             "c": "Mi mamá siempre me decía que estudiara más.", "t": "imperfecto", "m": "to say"},
            {"v": "dar", "a": "daba", "s": "Mi abuelo _______ regalos a los niños en Navidad.",
             "c": "Mi abuelo daba regalos a los niños en Navidad.", "t": "imperfecto", "m": "to give"},
            {"v": "saber", "a": "sabía", "s": "Él no _______ la respuesta a la pregunta.",
             "c": "Él no sabía la respuesta a la pregunta.", "t": "imperfecto", "m": "to know"},
            {"v": "venir", "a": "venía", "s": "Siempre _______ tarde a las reuniones.",
             "c": "Siempre venía tarde a las reuniones.", "t": "imperfecto", "m": "to come"},
            {"v": "querer", "a": "quería", "s": "Yo _______ viajar a muchos países cuando era joven.",
             "c": "Yo quería viajar a muchos países cuando era joven.", "t": "imperfecto", "m": "to want"},
            {"v": "poner", "a": "ponía", "s": "Nosotros _______ las sillas en círculo para jugar.",
             "c": "Nosotros poníamos las sillas en círculo para jugar.", "t": "imperfecto", "m": "to put"},
            {"v": "sentir", "a": "sentía", "s": "Yo _______ mucho miedo cuando estaba solo en la casa.",
             "c": "Yo sentía mucho miedo cuando estaba solo en la casa.", "t": "imperfecto", "m": "to feel"},
            {"v": "andar", "a": "andaba", "s": "Él _______ por el parque todas las mañanas.",
             "c": "Él andaba por el parque todas las mañanas.", "t": "imperfecto", "m": "to walk"},
            {"v": "leer", "a": "leía", "s": "Yo _______ libros de aventuras cuando era niño.",
             "c": "Yo leía libros de aventuras cuando era niño.", "t": "imperfecto", "m": "to read"},
            {"v": "escribir", "a": "escribía", "s": "Nosotros _______ cartas a nuestros amigos por correo.",
             "c": "Nosotros escribíamos cartas a nuestros amigos por correo.", "t": "imperfecto", "m": "to write"},
            {"v": "correr", "a": "corría", "s": "Ella _______ todos los días para mantenerse en forma.",
             "c": "Ella corría todos los días para mantenerse en forma.", "t": "imperfecto", "m": "to run"},
            {"v": "jugar", "a": "jugaba", "s": "Cuando era pequeño, yo _______ con mis amigos en la calle.",
             "c": "Cuando era pequeño, yo jugaba con mis amigos en la calle.", "t": "imperfecto", "m": "to play"},
            {"v": "vivir", "a": "vivía", "s": "Nosotros _______ en una ciudad pequeña antes de mudarnos aquí.",
             "c": "Nosotros vivíamos en una ciudad pequeña antes de mudarnos aquí.", "t": "imperfecto",
             "m": "to live"},
            {"v": "trabajar", "a": "trabajaba", "s": "Él _______ mucho para ganar suficiente dinero.",
             "c": "Él trabajaba mucho para ganar suficiente dinero.", "t": "imperfecto", "m": "to work"},
            {"v": "encontrar", "a": "encontraba", "s": "Yo _______ monedas antiguas en el jardín cuando era niño.",
             "c": "Yo encontraba monedas antiguas en el jardín cuando era niño.", "t": "imperfecto",
             "m": "to find"},
            {"v": "reír", "a": "reía", "s": "Nosotros siempre _______ mucho durante las fiestas.",
             "c": "Nosotros siempre reíamos mucho durante las fiestas.", "t": "imperfecto", "m": "to laugh"},
            {"v": "necesitar", "a": "necesitaba", "s": "Yo _______ ayuda para resolver el problema.",
             "c": "Yo necesitaba ayuda para resolver el problema.", "t": "imperfecto", "m": "to need"},
            {"v": "decidir", "a": "decidía", "s": "Siempre _______ lo que quería hacer en vacaciones.",
             "c": "Siempre decidía lo que quería hacer en vacaciones.", "t": "imperfecto", "m": "to decide"},
            {"v": "llevar", "a": "llevaba", "s": "Yo _______ un abrigo todos los inviernos.",
             "c": "Yo llevaba un abrigo todos los inviernos.", "t": "imperfecto", "m": "to wear/carry"},
            {"v": "estudiar", "a": "estudiaba", "s": "Nosotros _______ todas las tardes para los exámenes.",
             "c": "Nosotros estudiábamos todas las tardes para los exámenes.", "t": "imperfecto", "m": "to study"},
            {"v": "caminar", "a": "caminaba", "s": "Yo _______ por el parque mientras pensaba en mi día.",
             "c": "Yo caminaba por el parque mientras pensaba en mi día.", "t": "imperfecto", "m": "to walk"},
            {"v": "esperar", "a": "esperábamos", "s": "Nosotros _______ el autobús cuando empezó a llover.",
             "c": "Nosotros esperábamos el autobús cuando empezó a llover.", "t": "imperfecto", "m": "to wait"},


            {"v": "hablar", "a": "hablaba", "s": "Yo ______ con mis amigos todos los días.",
             "c": "Yo hablaba con mis amigos todos los días.", "t": "imperfecto", "m": "to talk"},
            {"v": "comer", "a": "comía", "s": "Él ______ muchas frutas cuando era niño.",
             "c": "Él comía muchas frutas cuando era niño.", "t": "imperfecto", "m": "to eat"},
            {"v": "vivir", "a": "vivía", "s": "Nosotros ______ en una casa grande.",
             "c": "Nosotros vivíamos en una casa grande.", "t": "imperfecto", "m": "to live"},
            {"v": "ser", "a": "era", "s": "Yo ______ muy feliz cuando era niño.",
             "c": "Yo era muy feliz cuando era niño.", "t": "imperfecto", "m": "to be"},
            {"v": "ir", "a": "iba", "s": "Tú ______ al colegio todos los días.",
             "c": "Tú ibas al colegio todos los días.", "t": "imperfecto", "m": "to go"},
            {"v": "hacer", "a": "hacía", "s": "Ella ______ los deberes después de la escuela.",
             "c": "Ella hacía los deberes después de la escuela.", "t": "imperfecto", "m": "to do/make"},
            {"v": "tener", "a": "tenía", "s": "Yo ______ un perro cuando era pequeño.",
             "c": "Yo tenía un perro cuando era pequeño.", "t": "imperfecto", "m": "to have"},
            {"v": "ver", "a": "veía", "s": "Nosotros ______ la televisión por la tarde.",
             "c": "Nosotros veíamos la televisión por la tarde.", "t": "imperfecto", "m": "to see"},
            {"v": "decir", "a": "decía", "s": "Mi madre siempre me ______ que estudiara más.",
             "c": "Mi madre siempre me decía que estudiara más.", "t": "imperfecto", "m": "to say"},
            {"v": "dar", "a": "daba", "s": "El profesor _______ mucha tarea.", "c": "El profesor daba mucha tarea.",
             "t": "imperfecto", "m": "to give"},
            {"v": "saber", "a": "sabía", "s": "Yo no _______ cómo hacerlo.", "c": "Yo no sabía cómo hacerlo.",
             "t": "imperfecto", "m": "to know"},
            {"v": "venir", "a": "venía", "s": "Ellos _______ de la tienda.", "c": "Ellos venían de la tienda.",
             "t": "imperfecto", "m": "to come"},
            {"v": "querer", "a": "quería", "s": "Nosotros _______ viajar a la playa cada verano.",
             "c": "Nosotros queríamos viajar a la playa cada verano.", "t": "imperfecto", "m": "to want"},
            {"v": "poner", "a": "ponía", "s": "Yo _______ la mesa para la cena.",
             "c": "Yo ponía la mesa para la cena.", "t": "imperfecto", "m": "to put"},
            {"v": "sentir", "a": "sentía", "s": "Yo _______ miedo cuando escuchaba ruidos extraños.",
             "c": "Yo sentía miedo cuando escuchaba ruidos extraños.", "t": "imperfecto", "m": "to feel"},
            {"v": "andar", "a": "andaba", "s": "Mi abuelo _______ por el parque todos los días.",
             "c": "Mi abuelo andaba por el parque todos los días.", "t": "imperfecto", "m": "to walk"},
            {"v": "leer", "a": "leía", "s": "Yo _______ muchos libros cuando era niño.",
             "c": "Yo leía muchos libros cuando era niño.", "t": "imperfecto", "m": "to read"},
            {"v": "escribir", "a": "escribía", "s": "Nosotros _______ cartas a nuestros amigos.",
             "c": "Nosotros escribíamos cartas a nuestros amigos.", "t": "imperfecto", "m": "to write"},
            {"v": "correr", "a": "corría", "s": "Ella _______ cada mañana en el parque.",
             "c": "Ella corría cada mañana en el parque.", "t": "imperfecto", "m": "to run"},
            {"v": "jugar", "a": "jugaba", "s": "Yo _______ con mis juguetes todas las tardes.",
             "c": "Yo jugaba con mis juguetes todas las tardes.", "t": "imperfecto", "m": "to play"},
            {"v": "trabajar", "a": "trabajaba", "s": "Él _______ en una oficina en el centro.",
             "c": "Él trabajaba en una oficina en el centro.", "t": "imperfecto", "m": "to work"},


            {"v": "ser", "a": "era", "s": "Cuando era niño, yo ______ muy tímido.",
             "c": "Cuando era niño, yo era muy tímido.", "t": "imperfecto", "m": "to be"},
            {"v": "ir", "a": "iba", "s": "Nosotros ______ a la playa cada verano.",
             "c": "Nosotros íbamos a la playa cada verano.", "t": "imperfecto", "m": "to go"},
            {"v": "ver", "a": "veía", "s": "Ella siempre ______ películas en la tarde.",
             "c": "Ella siempre veía películas en la tarde.", "t": "imperfecto", "m": "to see"},
            {"v": "tener", "a": "tenía", "s": "Yo ______ un perro cuando era pequeño.",
             "c": "Yo tenía un perro cuando era pequeño.", "t": "imperfecto", "m": "to have"},
            {"v": "hacer", "a": "hacía", "s": "Ellos ______ mucho ruido durante la fiesta.",
             "c": "Ellos hacían mucho ruido durante la fiesta.", "t": "imperfecto", "m": "to do/make"},
            {"v": "decir", "a": "decía", "s": "Mi madre siempre me ______ que no hablara tanto.",
             "c": "Mi madre siempre me decía que no hablara tanto.", "t": "imperfecto", "m": "to say"},
            {"v": "estar", "a": "estaba", "s": "Yo ______ en casa todo el día.",
             "c": "Yo estaba en casa todo el día.", "t": "imperfecto", "m": "to be"},
            {"v": "venir", "a": "venía", "s": "Nosotros ______ de un viaje largo.",
             "c": "Nosotros veníamos de un viaje largo.", "t": "imperfecto", "m": "to come"},
            {"v": "querer", "a": "quería", "s": "Yo ______ estudiar más para los exámenes.",
             "c": "Yo quería estudiar más para los exámenes.", "t": "imperfecto", "m": "to want"},
            {"v": "poder", "a": "podía", "s": "Él ______ correr muy rápido cuando era joven.",
             "c": "Él podía correr muy rápido cuando era joven.", "t": "imperfecto", "m": "to be able to"}


        ]
        Future = [
            {"v":"hablar", "a":"hablaré", "s":"Mañana, yo _______ con mis amigos", "c":"Mañana, yo hablaré con mis amigos.", "m":"to talk"},
            {"v":"contar", "a":"contará", "s":"Mañana ella _______ sus libros en su biblioteca", "c":"Mañana ella contará sus libros en su biblioteca", "m":"to count"},
            {"v":"decir", "a":"dirás", "s":"Tú _____ la verdad la próxima semana.", "c":"Tú dirás la verdad la próxima semana.", "m":"to say"},


            {"v": "leer", "a": "leeré", "s": "Yo ______ este libro mañana.", "c": "Yo leeré este libro mañana.",
             "p": "yo", "t": "futuro", "m": "to read"},
            {"v": "comer", "a": "comerán", "s": "Ellos ______ en casa de su abuela el domingo.",
             "c": "Ellos comerán en casa de su abuela el domingo.", "p": "ellos", "t": "futuro", "m": "to eat"},
            {"v": "vivir", "a": "viviremos", "s": "Nosotros ______ en otra ciudad el próximo año.",
             "c": "Nosotros viviremos en otra ciudad el próximo año.", "p": "nosotros", "t": "futuro",
             "m": "to live"},
            {"v": "asistir", "a": "asistirá", "s": "Mi hermano ______ a la universidad en otoño.",
             "c": "Mi hermano asistirá a la universidad en otoño.", "p": "él", "t": "futuro", "m": "to attend"},
            {"v": "aprender", "a": "aprenderé", "s": "Yo ______ a tocar el piano este año.",
             "c": "Yo aprenderé a tocar el piano este año.", "p": "yo", "t": "futuro", "m": "to learn"},
            {"v": "construir", "a": "construirán", "s": "Ellos ______ una casa nueva pronto.",
             "c": "Ellos construirán una casa nueva pronto.", "p": "ellos", "t": "futuro", "m": "to build"},
            {"v": "viajar", "a": "viajarás", "s": "¿Tú ______ a otro país este verano?",
             "c": "¿Tú viajarás a otro país este verano?", "p": "tú", "t": "futuro", "m": "to travel"},
            {"v": "enseñar", "a": "enseñará", "s": "La profesora ______ historia el próximo semestre.",
             "c": "La profesora enseñará historia el próximo semestre.", "p": "ella", "t": "futuro",
             "m": "to teach"},
            {"v": "abrir", "a": "abriremos", "s": "Nosotros ______ la tienda a las ocho.",
             "c": "Nosotros abriremos la tienda a las ocho.", "p": "nosotros", "t": "futuro", "m": "to open"},
            {"v": "cantar", "a": "cantaré", "s": "Yo ______ en el concierto mañana.",
             "c": "Yo cantaré en el concierto mañana.", "p": "yo", "t": "futuro", "m": "to sing"},
            {"v": "nadar", "a": "nadarán", "s": "Los niños ______ en la piscina este fin de semana.",
             "c": "Los niños nadarán en la piscina este fin de semana.", "p": "ellos", "t": "futuro",
             "m": "to swim"},
            {"v": "buscar", "a": "buscarás", "s": "¿Tú ______ otro trabajo pronto?",
             "c": "¿Tú buscarás otro trabajo pronto?", "p": "tú", "t": "futuro", "m": "to look for"},
            {"v": "limpiar", "a": "limpiará", "s": "Ella ______ su habitación más tarde.",
             "c": "Ella limpiará su habitación más tarde.", "p": "ella", "t": "futuro", "m": "to clean"},
            {"v": "preparar", "a": "prepararemos", "s": "Nosotros ______ la cena para la familia.",
             "c": "Nosotros prepararemos la cena para la familia.", "p": "nosotros", "t": "futuro",
             "m": "to prepare"},
            {"v": "subir", "a": "subiré", "s": "Yo ______ la montaña este verano.",
             "c": "Yo subiré la montaña este verano.", "p": "yo", "t": "futuro", "m": "to climb"},
            {"v": "descansar", "a": "descansarán", "s": "Ellas ______ después del viaje largo.",
             "c": "Ellas descansarán después del viaje largo.", "p": "ellas", "t": "futuro", "m": "to rest"},
            {"v": "creer", "a": "creerás", "s": "¿Tú ______ en mí algún día?", "c": "¿Tú creerás en mí algún día?",
             "p": "tú", "t": "futuro", "m": "to believe"},
            {"v": "terminar", "a": "terminará", "s": "El proyecto ______ mañana sin falta.",
             "c": "El proyecto terminará mañana sin falta.", "p": "él", "t": "futuro", "m": "to finish"},
            {"v": "responder", "a": "responderemos", "s": "Nosotros ______ todas las preguntas.",
             "c": "Nosotros responderemos todas las preguntas.", "p": "nosotros", "t": "futuro", "m": "to answer"},
            {"v": "mirar", "a": "miraré", "s": "Yo ______ esa película el sábado.",
             "c": "Yo miraré esa película el sábado.", "p": "yo", "t": "futuro", "m": "to watch"},
            {"v": "explicar", "a": "explicará", "s": "El maestro ______ el problema otra vez.",
             "c": "El maestro explicará el problema otra vez.", "p": "él", "t": "futuro", "m": "to explain"},
            {"v": "pintar", "a": "pintarás", "s": "¿Tú ______ el cuadro esta semana?",
             "c": "¿Tú pintarás el cuadro esta semana?", "p": "tú", "t": "futuro", "m": "to paint"},
            {"v": "gastar", "a": "gastarán", "s": "Mis amigos ______ todo su dinero en ropa.",
             "c": "Mis amigos gastarán todo su dinero en ropa.", "p": "ellos", "t": "futuro", "m": "to spend"},
            {"v": "cocinar", "a": "cocinaremos", "s": "Nosotros ______ algo especial esta noche.",
             "c": "Nosotros cocinaremos algo especial esta noche.", "p": "nosotros", "t": "futuro", "m": "to cook"},
            {"v": "caminar", "a": "caminaré", "s": "Yo ______ por el parque por la mañana.",
             "c": "Yo caminaré por el parque por la mañana.", "p": "yo", "t": "futuro", "m": "to walk"},
            {"v": "beber", "a": "beberás", "s": "¿Tú ______ café mañana?", "c": "¿Tú beberás café mañana?",
             "p": "tú", "t": "futuro", "m": "to drink"},
            {"v": "esperar", "a": "esperará", "s": "Mi mamá ______ en la estación.",
             "c": "Mi mamá esperará en la estación.", "p": "ella", "t": "futuro", "m": "to wait"},
            {"v": "romper", "a": "romperán", "s": "Ellos ______ el récord este año.",
             "c": "Ellos romperán el récord este año.", "p": "ellos", "t": "futuro", "m": "to break"},
            {"v": "llegar", "a": "llegaremos", "s": "Nosotros ______ temprano a la reunión.",
             "c": "Nosotros llegaremos temprano a la reunión.", "p": "nosotros", "t": "futuro", "m": "to arrive"},
            {"v": "dibujar", "a": "dibujaré", "s": "Yo ______ un retrato para mi amigo.",
             "c": "Yo dibujaré un retrato para mi amigo.", "p": "yo", "t": "futuro", "m": "to draw"},
            {"v": "olvidar", "a": "olvidará", "s": "Él nunca ______ ese día.", "c": "Él nunca olvidará ese día.",
             "p": "él", "t": "futuro", "m": "to forget"},
            {"v": "seguir", "a": "seguirás", "s": "¿Tú ______ estudiando medicina?",
             "c": "¿Tú seguirás estudiando medicina?", "p": "tú", "t": "futuro", "m": "to follow"},
            {"v": "mandar", "a": "mandaremos", "s": "Nosotros ______ la carta por correo.",
             "c": "Nosotros mandaremos la carta por correo.", "p": "nosotros", "t": "futuro", "m": "to send"},
            {"v": "crecer", "a": "crecerá", "s": "El árbol ______ mucho en primavera.",
             "c": "El árbol crecerá mucho en primavera.", "p": "él", "t": "futuro", "m": "to grow"},
            {"v": "necesitar", "a": "necesitaré", "s": "Yo ______ ayuda para este proyecto.",
             "c": "Yo necesitaré ayuda para este proyecto.", "p": "yo", "t": "futuro", "m": "to need"},
            {"v": "revisar", "a": "revisarás", "s": "¿Tú ______ el documento antes de enviarlo?",
             "c": "¿Tú revisarás el documento antes de enviarlo?", "p": "tú", "t": "futuro",
             "m": "to check/review"},
            {"v": "sacar", "a": "sacarán", "s": "Ellos ______ buenas notas en el examen.",
             "c": "Ellos sacarán buenas notas en el examen.", "p": "ellos", "t": "futuro", "m": "to get/take out"},



            {"v": "componer", "a": "compondré", "s": "Yo ______ una canción para el festival.",
             "c": "Yo compondré una canción para el festival.", "t": "futuro", "m": "to compose"},
            {"v": "distraer", "a": "distraerás", "s": "Tú ______ a todos con tu historia interesante.",
             "c": "Tú distraerás a todos con tu historia interesante.", "t": "futuro", "m": "to distract"},
            {"v": "reponer", "a": "repondré", "s": "Yo ______ las bebidas que se acabaron.",
             "c": "Yo repondré las bebidas que se acabaron.", "t": "futuro", "m": "to replace"},
            {"v": "deshacer", "a": "desharé", "s": "Yo ______ todo lo que construíste ayer.",
             "c": "Yo desharé todo lo que construíste ayer.", "t": "futuro", "m": "to undo"},
            {"v": "contener", "a": "contendrán", "s": "Ellos ______ la sorpresa hasta el último momento.",
             "c": "Ellos contendrán la sorpresa hasta el último momento.", "t": "futuro", "m": "to contain"},
            {"v": "proponer", "a": "propondremos", "s": "Nosotros ______ una nueva idea para el proyecto.",
             "c": "Nosotros propondremos una nueva idea para el proyecto.", "t": "futuro", "m": "to propose"},
            {"v": "reducir", "a": "reducirá", "s": "La empresa ______ sus costos el próximo año.",
             "c": "La empresa reducirá sus costos el próximo año.", "t": "futuro", "m": "to reduce"},
            {"v": "suponer", "a": "supondrás", "s": "Tú ______ que yo no sabía de este problema.",
             "c": "Tú supondrás que yo no sabía de este problema.", "t": "futuro", "m": "to suppose"},
            {"v": "predecir", "a": "predecirá", "s": "El científico ______ el cambio climático con precisión.",
             "c": "El científico predecirá el cambio climático con precisión.", "t": "futuro", "m": "to predict"},
            {"v": "contradecir", "a": "contradiré", "s": "Yo ______ lo que dijiste en tu presentación.",
             "c": "Yo contradiré lo que dijiste en tu presentación.", "t": "futuro", "m": "to contradict"},

            {"v": "tener", "a": "tendré", "s": "Yo ______ más tiempo mañana.", "c": "Yo tendré más tiempo mañana.",
             "p": "yo", "t": "futuro", "m": "to have"},
            {"v": "hacer", "a": "harás", "s": "¿Tú ______ la tarea esta noche?", "c": "¿Tú harás la tarea esta noche?",
             "p": "tú", "t": "futuro", "m": "to do/make"},
            {"v": "poder", "a": "podrá", "s": "Él ______ resolver el problema.", "c": "Él podrá resolver el problema.",
             "p": "él", "t": "futuro", "m": "to be able to"},
            {"v": "decir", "a": "diremos", "s": "Nosotros te ______ la verdad.", "c": "Nosotros te diremos la verdad.",
             "p": "nosotros", "t": "futuro", "m": "to say"},
            {"v": "salir", "a": "saldrán", "s": "Ellos ______ temprano por la mañana.",
             "c": "Ellos saldrán temprano por la mañana.", "p": "ellos", "t": "futuro", "m": "to go out"},
            {"v": "venir", "a": "vendrá", "s": "Mi hermana ______ con nosotros a la fiesta.",
             "c": "Mi hermana vendrá con nosotros a la fiesta.", "p": "ella", "t": "futuro", "m": "to come"},
            {"v": "poner", "a": "pondrás", "s": "Tú ______ la mesa para la cena.",
             "c": "Tú pondrás la mesa para la cena.", "p": "tú", "t": "futuro", "m": "to put"},
            {"v": "querer", "a": "querremos", "s": "Nosotros ______ aprender más.",
             "c": "Nosotros querremos aprender más.", "p": "nosotros", "t": "futuro", "m": "to want"},
            {"v": "saber", "a": "sabré", "s": "Yo ______ la respuesta después del examen.",
             "c": "Yo sabré la respuesta después del examen.", "p": "yo", "t": "futuro", "m": "to know"},
            {"v": "haber", "a": "habrá", "s": "________ una reunión mañana por la tarde.",
             "c": "Habrá una reunión mañana por la tarde.", "p": "impersonal", "t": "futuro",
             "m": "to have (auxiliary)"}
        ]

        Conditional = [
        {"v":"ser", "a":"sería", "s":"Yo _____ muy feliz si tuviera un millón de dolares", "c":"Yo sería muy feliz si tuviera un millón de dolares.", "m":"to be", "t":"condicional"},


        {"v": "viajar", "a": "viajaría", "s": "Yo _______ a Europa si tuviera el dinero.",
         "c": "Yo viajaría a Europa si tuviera el dinero.", "t": "condicional", "m": "to travel"},
        {"v": "comer", "a": "comerías", "s": "¿Tú _______ sushi en Japón?", "c": "¿Tú comerías sushi en Japón?",
         "t": "condicional", "m": "to eat"},
        {"v": "vivir", "a": "viviríamos", "s": "Nosotros _______ en el campo si fuera más tranquilo.",
         "c": "Nosotros viviríamos en el campo si fuera más tranquilo.", "t": "condicional", "m": "to live"},
        {"v": "leer", "a": "leerían", "s": "Los niños _______ más si tuvieran libros interesantes.",
         "c": "Los niños leerían más si tuvieran libros interesantes.", "t": "condicional", "m": "to read"},
        {"v": "trabajar", "a": "trabajaría", "s": "Él _______ en una empresa internacional.",
         "c": "Él trabajaría en una empresa internacional.", "t": "condicional", "m": "to work"},
        {"v": "llamar", "a": "llamarías", "s": "¿_______ tú a tu abuela más seguido?",
         "c": "¿Llamarías tú a tu abuela más seguido?", "t": "condicional", "m": "to call"},
        {"v": "comprar", "a": "compraríamos", "s": "Nosotros _______ esa casa si costara menos.",
         "c": "Nosotros compraríamos esa casa si costara menos.", "t": "condicional", "m": "to buy"},
        {"v": "mirar", "a": "miraría", "s": "Yo _______ la película si tuviera tiempo.",
         "c": "Yo miraría la película si tuviera tiempo.", "t": "condicional", "m": "to watch"},
        {"v": "ayudar", "a": "ayudarían", "s": "Mis amigos _______ si les pido ayuda.",
         "c": "Mis amigos ayudarían si les pido ayuda.", "t": "condicional", "m": "to help"},
        {"v": "escuchar", "a": "escucharías", "s": "¿Tú _______ música clásica si te la recomiendo?",
         "c": "¿Tú escucharías música clásica si te la recomiendo?", "t": "condicional", "m": "to listen"},
        {"v": "explicar", "a": "explicaría", "s": "La profesora _______ el tema otra vez si fuera necesario.",
         "c": "La profesora explicaría el tema otra vez si fuera necesario.", "t": "condicional",
         "m": "to explain"},
        {"v": "bailar", "a": "bailaríamos", "s": "Nosotros _______ en la fiesta si pusieran música buena.",
         "c": "Nosotros bailaríamos en la fiesta si pusieran música buena.", "t": "condicional", "m": "to dance"},
        {"v": "correr", "a": "correrían", "s": "Los atletas _______ más rápido con mejor entrenamiento.",
         "c": "Los atletas correrían más rápido con mejor entrenamiento.", "t": "condicional", "m": "to run"},
        {"v": "enseñar", "a": "enseñaría", "s": "Yo _______ español si viviera en el extranjero.",
         "c": "Yo enseñaría español si viviera en el extranjero.", "t": "condicional", "m": "to teach"},
        {"v": "usar", "a": "usarías", "s": "¿Tú _______ esta herramienta para arreglarlo?",
         "c": "¿Tú usarías esta herramienta para arreglarlo?", "t": "condicional", "m": "to use"},
        {"v": "pintar", "a": "pintaríamos", "s": "Nosotros _______ la casa de azul.",
         "c": "Nosotros pintaríamos la casa de azul.", "t": "condicional", "m": "to paint"},
        {"v": "conducir", "a": "conduciría", "s": "Él _______ hasta la playa.",
         "c": "Él conduciría hasta la playa.", "t": "condicional", "m": "to drive"},
        {"v": "contestar", "a": "contestarías", "s": "¿Tú _______ el teléfono si sabías quién era?",
         "c": "¿Tú contestarías el teléfono si sabías quién era?", "t": "condicional", "m": "to answer"},
        {"v": "lavar", "a": "lavarían", "s": "Los chicos _______ los platos después de cenar.",
         "c": "Los chicos lavarían los platos después de cenar.", "t": "condicional", "m": "to wash"},
        {"v": "abrazar", "a": "abrazaría", "s": "Yo _______ a mi perro si estuviera aquí.",
         "c": "Yo abrazaría a mi perro si estuviera aquí.", "t": "condicional", "m": "to hug"},
        {"v": "esperar", "a": "esperaríamos", "s": "Nosotros _______ el autobús aunque estuviera retrasado.",
         "c": "Nosotros esperaríamos el autobús aunque estuviera retrasado.", "t": "condicional", "m": "to wait"},
        {"v": "visitar", "a": "visitarías", "s": "¿Tú _______ a tu familia durante las vacaciones?",
         "c": "¿Tú visitarías a tu familia durante las vacaciones?", "t": "condicional", "m": "to visit"},
        {"v": "beber", "a": "beberían", "s": "Ellos _______ jugo si tuvieran sed.",
         "c": "Ellos beberían jugo si tuvieran sed.", "t": "condicional", "m": "to drink"},
        {"v": "preparar", "a": "prepararía", "s": "La madre _______ la cena temprano.",
         "c": "La madre prepararía la cena temprano.", "t": "condicional", "m": "to prepare"},
        {"v": "aceptar", "a": "aceptaríamos", "s": "Nosotros _______ la invitación si pudiéramos ir.",
         "c": "Nosotros aceptaríamos la invitación si pudiéramos ir.", "t": "condicional", "m": "to accept"},
        {"v": "recordar", "a": "recordarías", "s": "¿Tú _______ el nombre de la canción?",
         "c": "¿Tú recordarías el nombre de la canción?", "t": "condicional", "m": "to remember"},
        {"v": "aprender", "a": "aprenderían", "s": "Los estudiantes _______ más con buenos profesores.",
         "c": "Los estudiantes aprenderían más con buenos profesores.", "t": "condicional", "m": "to learn"},
        {"v": "saltar", "a": "saltaría", "s": "El niño _______ de alegría.", "c": "El niño saltaría de alegría.",
         "t": "condicional", "m": "to jump"},
        {"v": "olvidar", "a": "olvidarías", "s": "¿Tú _______ esa experiencia alguna vez?",
         "c": "¿Tú olvidarías esa experiencia alguna vez?", "t": "condicional", "m": "to forget"},
        {"v": "decidir", "a": "decidiríamos", "s": "Nosotros _______ juntos qué película ver.",
         "c": "Nosotros decidiríamos juntos qué película ver.", "t": "condicional", "m": "to decide"},

        {"v": "cantar", "a": "cantaría", "s": "Yo _______ en el coro si tuviera tiempo.",
         "c": "Yo cantaría en el coro si tuviera tiempo.", "t": "condicional", "p": "yo", "m": "to sing"},
        {"v": "salir", "a": "saldríamos", "s": "Nosotros _______ más si no lloviera tanto.",
         "c": "Nosotros saldríamos más si no lloviera tanto.", "t": "condicional", "p": "nosotros",
         "m": "to go out"},
        {"v": "comer", "a": "comerías", "s": "¿Tú _______ insectos si estuvieras en un país exótico?",
         "c": "¿Tú comerías insectos si estuvieras en un país exótico?", "t": "condicional", "p": "tú",
         "m": "to eat"},
        {"v": "leer", "a": "leerían", "s": "Ellos _______ más libros si tuvieran una biblioteca cerca.",
         "c": "Ellos leerían más libros si tuvieran una biblioteca cerca.", "t": "condicional", "p": "ellos",
         "m": "to read"},
        {"v": "vivir", "a": "viviría", "s": "Ella _______ en la costa si pudiera.",
         "c": "Ella viviría en la costa si pudiera.", "t": "condicional", "p": "ella", "m": "to live"},
        {"v": "hacer", "a": "harías", "s": "¿Qué _______ tú en mi lugar?", "c": "¿Qué harías tú en mi lugar?",
         "t": "condicional", "p": "tú", "m": "to do"},
        {"v": "decidir", "a": "decidiríamos", "s": "Nosotros _______ juntos si habláramos más.",
         "c": "Nosotros decidiríamos juntos si habláramos más.", "t": "condicional", "p": "nosotros",
         "m": "to decide"},
        {"v": "pensar", "a": "pensarían", "s": "Los niños _______ más si tuvieran tiempo.",
         "c": "Los niños pensarían más si tuvieran tiempo.", "t": "condicional", "p": "ellos", "m": "to think"},
        {"v": "visitar", "a": "visitarías", "s": "¿Tú _______ Machu Picchu algún día?",
         "c": "¿Tú visitarías Machu Picchu algún día?", "t": "condicional", "p": "tú", "m": "to visit"},
        {"v": "beber", "a": "beberíamos", "s": "Nosotros _______ jugo natural si tuviéramos frutas.",
         "c": "Nosotros beberíamos jugo natural si tuviéramos frutas.", "t": "condicional", "p": "nosotros",
         "m": "to drink"},
        {"v": "trabajar", "a": "trabajaría", "s": "Yo _______ en otro país si pudiera.",
         "c": "Yo trabajaría en otro país si pudiera.", "t": "condicional", "p": "yo", "m": "to work"},
        {"v": "conducir", "a": "conducirías", "s": "¿Tú _______ hasta la playa si tuvieras coche?",
         "c": "¿Tú conducirías hasta la playa si tuvieras coche?", "t": "condicional", "p": "tú", "m": "to drive"},
        {"v": "nadar", "a": "nadarían", "s": "Ellos _______ si la piscina estuviera abierta.",
         "c": "Ellos nadarían si la piscina estuviera abierta.", "t": "condicional", "p": "ellos", "m": "to swim"},
        {"v": "comprar", "a": "compraría", "s": "Él _______ un coche nuevo si ganara la lotería.",
         "c": "Él compraría un coche nuevo si ganara la lotería.", "t": "condicional", "p": "él", "m": "to buy"},
        {"v": "pedir", "a": "pediríamos", "s": "¿Nosotros _______ ayuda si la necesitaremos?",
         "c": "¿Nosotros pediríamos ayuda si la necesitaremos?", "t": "condicional", "p": "nosotros",
         "m": "to ask for"},
        {"v": "bailar", "a": "bailaría", "s": "Yo _______ en la fiesta si pusieran música salsa.",
         "c": "Yo bailaría en la fiesta si pusieran música salsa.", "t": "condicional", "p": "yo", "m": "to dance"},
        {"v": "ayudar", "a": "ayudarías", "s": "¿Tú me _______ con la mudanza?",
         "c": "¿Tú me ayudarías con la mudanza?", "t": "condicional", "p": "tú", "m": "to help"},
        {"v": "enseñar", "a": "enseñarían",
         "s": "Los profesores _______ más si los estudiantes prestaran atención.",
         "c": "Los profesores enseñarían más si los estudiantes prestaran atención.", "t": "condicional",
         "p": "ellos", "m": "to teach"},
        {"v": "viajar", "a": "viajaríamos", "s": "Nosotros _______ a Europa si tuviéramos más dinero.",
         "c": "Nosotros viajaríamos a Europa si tuviéramos más dinero.", "t": "condicional", "p": "nosotros",
         "m": "to travel"},
        {"v": "creer", "a": "creería", "s": "Yo te _______ si me mostraras pruebas.",
         "c": "Yo te creería si me mostraras pruebas.", "t": "condicional", "p": "yo", "m": "to believe"},
        {"v": "dormir", "a": "dormirías", "s": "¿Tú _______ más si no tuvieras tareas?",
         "c": "¿Tú dormirías más si no tuvieras tareas?", "t": "condicional", "p": "tú", "m": "to sleep"},
        {"v": "romper", "a": "romperíamos", "s": "Nosotros _______ el récord si entrenáramos más.",
         "c": "Nosotros romperíamos el récord si entrenáramos más.", "t": "condicional", "p": "nosotros",
         "m": "to break"},
        {"v": "correr", "a": "correrían", "s": "Los atletas _______ más rápido con buen clima.",
         "c": "Los atletas correrían más rápido con buen clima.", "t": "condicional", "p": "ellos", "m": "to run"},
        {"v": "saltar", "a": "saltarías", "s": "¿Tú _______ del avión con paracaídas?",
         "c": "¿Tú saltarías del avión con paracaídas?", "t": "condicional", "p": "tú", "m": "to jump"},
        {"v": "repetir", "a": "repetiríamos", "s": "Nosotros _______ el experimento si fallara.",
         "c": "Nosotros repetiríamos el experimento si fallara.", "t": "condicional", "p": "nosotros",
         "m": "to repeat"},
        {"v": "gastar", "a": "gastarían", "s": "Ellos _______ menos dinero si planearan mejor.",
         "c": "Ellos gastarían menos dinero si planearan mejor.", "t": "condicional", "p": "ellos",
         "m": "to spend"},
        {"v": "usar", "a": "usarías", "s": "¿Tú _______ una bicicleta eléctrica si te la prestaran?",
         "c": "¿Tú usarías una bicicleta eléctrica si te la prestaran?", "t": "condicional", "p": "tú",
         "m": "to use"},
        {"v": "esperar", "a": "esperaría", "s": "Yo _______ aquí si tú llegaras tarde.",
         "c": "Yo esperaría aquí si tú llegaras tarde.", "t": "condicional", "p": "yo", "m": "to wait"},

        {"v": "tener", "a": "tendrías", "s": "¿Tú ________ tiempo para ayudarme mañana?",
         "c": "¿Tú tendrías tiempo para ayudarme mañana?", "p": "tú", "t": "condicional", "m": "to have"},
        {"v": "hacer", "a": "haría", "s": "Mi hermano ________ el trabajo si pudiera.",
         "c": "Mi hermano haría el trabajo si pudiera.", "p": "él", "t": "condicional", "m": "to do"},
        {"v": "decir", "a": "diríamos", "s": "Nosotros te ________ la verdad si la supiéramos.",
         "c": "Nosotros te diríamos la verdad si la supiéramos.", "p": "nosotros", "t": "condicional",
         "m": "to say"},
        {"v": "salir", "a": "saldrían", "s": "Ellos ________ más si tuvieran coche.",
         "c": "Ellos saldrían más si tuvieran coche.", "p": "ellos", "t": "condicional", "m": "to go out"},
        {"v": "venir", "a": "vendría", "s": "Ella ________ a la fiesta si no estuviera enferma.",
         "c": "Ella vendría a la fiesta si no estuviera enferma.", "p": "ella", "t": "condicional", "m": "to come"},
        {"v": "poner", "a": "pondríamos", "s": "Nosotros ________ más atención si fuera interesante.",
         "c": "Nosotros pondríamos más atención si fuera interesante.", "p": "nosotros", "t": "condicional",
         "m": "to put"},
        {"v": "poder", "a": "podrías", "s": "¿Tú ________ ayudarme con este problema?",
         "c": "¿Tú podrías ayudarme con este problema?", "p": "tú", "t": "condicional", "m": "to be able to"},
        {"v": "saber", "a": "sabría", "s": "Yo no ________ qué hacer sin tu ayuda.",
         "c": "Yo no sabría qué hacer sin tu ayuda.", "p": "yo", "t": "condicional", "m": "to know"},
        {"v": "haber", "a": "habría", "s": "No ________ tanto ruido si todos hablaran bajo.",
         "c": "No habría tanto ruido si todos hablaran bajo.", "p": "impersonal", "t": "condicional",
         "m": "to have (auxiliary)"},
        {"v": "querer", "a": "querríamos", "s": "Nosotros ________ vivir en otro país algún día.",
         "c": "Nosotros querríamos vivir en otro país algún día.", "p": "nosotros", "t": "condicional",
         "m": "to want"},
        {"v": "hacer", "a": "harías", "s": "¿Qué ________ tú en mi lugar?", "c": "¿Qué harías tú en mi lugar?",
         "p": "tú", "t": "condicional", "m": "to do"},
        {"v": "tener", "a": "tendría", "s": "Yo ________ más cuidado con ese tema.",
         "c": "Yo tendría más cuidado con ese tema.", "p": "yo", "t": "condicional", "m": "to have"},
        {"v": "venir", "a": "vendrías", "s": "¿Tú ________ conmigo al médico si te lo pido?",
         "c": "¿Tú vendrías conmigo al médico si te lo pido?", "p": "tú", "t": "condicional", "m": "to come"},
        {"v": "salir", "a": "saldría", "s": "Mi amiga ________ contigo si la invitas.",
         "c": "Mi amiga saldría contigo si la invitas.", "p": "ella", "t": "condicional", "m": "to go out"},
        {"v": "decir", "a": "dirían", "s": "Ellos no ________ nada sin permiso.",
         "c": "Ellos no dirían nada sin permiso.", "p": "ellos", "t": "condicional", "m": "to say"}



        ]

        #Modes

        Subjunctive_Present = [
            {"v": "ser", "a": "seas", "s": "Espero que tú _____ feliz con tu decisión.",
             "c": "Espero que tú seas feliz con tu decisión.", "p": "tú", "m": "to be", "t": "subjuntivo presente"},
            {"v": "tener", "a": "tengan", "s": "Dudo que ellos _____ suficiente dinero.",
             "c": "Dudo que ellos tengan suficiente dinero.", "p": "ellos", "m": "to have", "t": "subjuntivo presente"},
            {"v": "comer", "a": "comamos", "s": "Es importante que nosotros _____ bien antes del viaje.",
             "c": "Es importante que nosotros comamos bien antes del viaje.", "p": "nosotros", "m": "to eat",
             "t": "subjuntivo presente"},
            {"v": "vivir", "a": "viva", "s": "Busco una persona que _____ cerca de aquí.",
             "c": "Busco una persona que viva cerca de aquí.", "p": "él/ella", "m": "to live",
             "t": "subjuntivo presente"},
            {"v": "ir", "a": "vaya", "s": "No creo que él _____ al concierto esta noche.",
             "c": "No creo que él vaya al concierto esta noche.", "p": "él", "m": "to go", "t": "subjuntivo presente"},
            {"v": "decir", "a": "digas", "s": "Es necesario que tú me _____ la verdad.",
             "c": "Es necesario que tú me digas la verdad.", "p": "tú", "m": "to say", "t": "subjuntivo presente"},
            {"v": "hacer", "a": "hagan", "s": "Ojalá que ellos _____ su tarea a tiempo.",
             "c": "Ojalá que ellos hagan su tarea a tiempo.", "p": "ellos", "m": "to do", "t": "subjuntivo presente"},
            {"v": "poder", "a": "pueda", "s": "Tal vez ella no _____ ayudarte hoy.",
             "c": "Tal vez ella no pueda ayudarte hoy.", "p": "ella", "m": "to be able to", "t": "subjuntivo presente"},
            {"v": "ver", "a": "veamos", "s": "Quiero que nosotros _____ una película juntos.",
             "c": "Quiero que nosotros veamos una película juntos.", "p": "nosotros", "m": "to see",
             "t": "subjuntivo presente"},
            {"v": "salir", "a": "salgas", "s": "No permito que tú _____ sin abrigo.",
             "c": "No permito que tú salgas sin abrigo.", "p": "tú", "m": "to leave", "t": "subjuntivo presente"},
            {"v": "venir", "a": "venga", "s": "Es posible que ella _____ a la fiesta.",
             "c": "Es posible que ella venga a la fiesta.", "p": "ella", "m": "to come", "t": "subjuntivo presente"},
            {"v": "poner", "a": "ponga", "s": "Dudo que él _____ atención en clase.",
             "c": "Dudo que él ponga atención en clase.", "p": "él", "m": "to put", "t": "subjuntivo presente"},
            {"v": "conducir", "a": "conduzcas", "s": "No quiero que tú _____ tan rápido.",
             "c": "No quiero que tú conduzcas tan rápido.", "p": "tú", "m": "to drive", "t": "subjuntivo presente"},
            {"v": "leer", "a": "lean", "s": "Recomiendo que ellos _____ este libro.",
             "c": "Recomiendo que ellos lean este libro.", "p": "ellos", "m": "to read", "t": "subjuntivo presente"},
            {"v": "escribir", "a": "escribamos", "s": "Sugiero que nosotros _____ una carta al director.",
             "c": "Sugiero que nosotros escribamos una carta al director.", "p": "nosotros", "m": "to write",
             "t": "subjuntivo presente"},
            {"v": "buscar", "a": "busques", "s": "Es importante que tú _____ ayuda si la necesitas.",
             "c": "Es importante que tú busques ayuda si la necesitas.", "p": "tú", "m": "to search",
             "t": "subjuntivo presente"},
            {"v": "llegar", "a": "llegue", "s": "Espero que él _____ a tiempo.", "c": "Espero que él llegue a tiempo.",
             "p": "él", "m": "to arrive", "t": "subjuntivo presente"},
            {"v": "empezar", "a": "empiece", "s": "Es probable que la clase _____ pronto.",
             "c": "Es probable que la clase empiece pronto.", "p": "ella", "m": "to start", "t": "subjuntivo presente"},
            {"v": "sentir", "a": "sientan", "s": "Es triste que ellos no _____ lo mismo.",
             "c": "Es triste que ellos no sientan lo mismo.", "p": "ellos", "m": "to feel", "t": "subjuntivo presente"},
            {"v": "dormir", "a": "duermas", "s": "Prefiero que tú _____ en tu cama.",
             "c": "Prefiero que tú duermas en tu cama.", "p": "tú", "m": "to sleep", "t": "subjuntivo presente"},
            {"v": "pedir", "a": "pidas", "s": "Te sugiero que _____ permiso antes.",
             "c": "Te sugiero que pidas permiso antes.", "p": "tú", "m": "to ask for", "t": "subjuntivo presente"},
            {"v": "jugar", "a": "juguemos", "s": "Propongo que _____ fútbol después de clase.",
             "c": "Propongo que juguemos fútbol después de clase.", "p": "nosotros", "m": "to play",
             "t": "subjuntivo presente"},
            {"v": "seguir", "a": "sigas", "s": "Insisto en que tú _____ las instrucciones.",
             "c": "Insisto en que tú sigas las instrucciones.", "p": "tú", "m": "to follow",
             "t": "subjuntivo presente"},
            {"v": "conocer", "a": "conozca", "s": "Es raro que nadie lo _____.", "c": "Es raro que nadie lo conozca.",
             "p": "él/ella", "m": "to know (a person)", "t": "subjuntivo presente"},
            {"v": "morir", "a": "muera", "s": "Temo que el pez _____ sin agua.", "c": "Temo que el pez muera sin agua.",
             "p": "él", "m": "to die", "t": "subjuntivo presente"},
            {"v": "recordar", "a": "recuerde", "s": "Ojalá que ella _____ el número.",
             "c": "Ojalá que ella recuerde el número.", "p": "ella", "m": "to remember", "t": "subjuntivo presente"},
            {"v": "costar", "a": "cueste", "s": "No creo que eso _____ mucho.", "c": "No creo que eso cueste mucho.",
             "p": "él/ella", "m": "to cost", "t": "subjuntivo presente"},
            {"v": "servir", "a": "sirvan", "s": "Es necesario que los meseros _____ la comida caliente.",
             "c": "Es necesario que los meseros sirvan la comida caliente.", "p": "ellos", "m": "to serve",
             "t": "subjuntivo presente"},
            {"v": "sentarse", "a": "se sienten", "s": "Prefiero que ellos _____ en el frente.",
             "c": "Prefiero que ellos se sienten en el frente.", "p": "ellos", "m": "to sit",
             "t": "subjuntivo presente"},
            {"v": "oír", "a": "oigas", "s": "No quiero que tú me _____ llorar.",
             "c": "No quiero que tú me oigas llorar.", "p": "tú", "m": "to hear", "t": "subjuntivo presente"},
            {"v": "valer", "a": "valga", "s": "Dudo que esa pintura _____ tanto dinero.",
             "c": "Dudo que esa pintura valga tanto dinero.", "p": "ella", "m": "to be worth",
             "t": "subjuntivo presente"},
            {"v": "traducir", "a": "traduzcas", "s": "Es necesario que tú _____ el texto correctamente.",
             "c": "Es necesario que tú traduzcas el texto correctamente.", "p": "tú", "m": "to translate",
             "t": "subjuntivo presente"},
            {"v": "caer", "a": "caigas", "s": "Cuidado para que no _____ al bajar.",
             "c": "Cuidado para que no caigas al bajar.", "p": "tú", "m": "to fall", "t": "subjuntivo presente"},
            {"v": "huir", "a": "huyan", "s": "Es posible que ellos _____ del país.",
             "c": "Es posible que ellos huyan del país.", "p": "ellos", "m": "to flee", "t": "subjuntivo presente"},
            {"v": "construir", "a": "construya", "s": "Es importante que el ingeniero _____ bien el puente.",
             "c": "Es importante que el ingeniero construya bien el puente.", "p": "él", "m": "to build",
             "t": "subjuntivo presente"},
            {"v": "reír", "a": "rían", "s": "Me encanta que todos _____ juntos.",
             "c": "Me encanta que todos rían juntos.", "p": "ellos", "m": "to laugh", "t": "subjuntivo presente"},
            {"v": "elegir", "a": "elijamos", "s": "Propongo que _____ un nuevo representante.",
             "c": "Propongo que elijamos un nuevo representante.", "p": "nosotros", "m": "to choose",
             "t": "subjuntivo presente"},
            {"v": "caber", "a": "quepas", "s": "No creo que tú _____ en ese asiento.",
             "c": "No creo que tú quepas en ese asiento.", "p": "tú", "m": "to fit", "t": "subjuntivo presente"},
            {"v": "aparcar", "a": "aparque", "s": "Es necesario que ella _____ el coche correctamente.",
             "c": "Es necesario que ella aparque el coche correctamente.", "p": "ella", "m": "to park",
             "t": "subjuntivo presente"},
            {"v": "nevar", "a": "nieve", "s": "Es posible que _____ mañana.", "c": "Es posible que nieve mañana.",
             "p": "él/ella", "m": "to snow", "t": "subjuntivo presente"},
            {"v": "llover", "a": "llueva", "s": "Espero que no _____ durante el evento.",
             "c": "Espero que no llueva durante el evento.", "p": "él/ella", "m": "to rain",
             "t": "subjuntivo presente"},
            {"v": "repetir", "a": "repitas", "s": "Es mejor que no _____ el error.",
             "c": "Es mejor que no repitas el error.", "p": "tú", "m": "to repeat", "t": "subjuntivo presente"},
            {"v": "mentir", "a": "mienta", "s": "No creo que ella _____ sobre eso.",
             "c": "No creo que ella mienta sobre eso.", "p": "ella", "m": "to lie", "t": "subjuntivo presente"},
            {"v": "mostrar", "a": "muestres", "s": "Es bueno que tú _____ interés en la clase.",
             "c": "Es bueno que tú muestres interés en la clase.", "p": "tú", "m": "to show",
             "t": "subjuntivo presente"},
            {"v": "tocar", "a": "toque", "s": "No quiero que nadie _____ mis cosas.",
             "c": "No quiero que nadie toque mis cosas.", "p": "él/ella", "m": "to touch", "t": "subjuntivo presente"},
            {"v": "almorzar", "a": "almuerce", "s": "Es raro que él no _____ con nosotros.",
             "c": "Es raro que él no almuerce con nosotros.", "p": "él", "m": "to have lunch",
             "t": "subjuntivo presente"},
            {"v": "cerrar", "a": "cierres", "s": "Te pido que _____ la ventana.",
             "c": "Te pido que cierres la ventana.", "p": "tú", "m": "to close", "t": "subjuntivo presente"},
            {"v": "perder", "a": "pierda", "s": "Es malo que ella _____ tantas cosas.",
             "c": "Es malo que ella pierda tantas cosas.", "p": "ella", "m": "to lose", "t": "subjuntivo presente"},
            {"v": "entender", "a": "entiendan", "s": "No creo que ellos _____ las instrucciones.",
             "c": "No creo que ellos entiendan las instrucciones.", "p": "ellos", "m": "to understand",
             "t": "subjuntivo presente"},

            {"v": "ser", "a": "sea", "s": "Es importante que yo _____ honesto.",
             "c": "Es importante que yo sea honesto.", "p": "yo", "t": "subjuntivo presente", "m": "to be"},
            {"v": "ir", "a": "vayas", "s": "No creo que tú _____ al cine hoy.",
             "c": "No creo que tú vayas al cine hoy.", "p": "tú", "t": "subjuntivo presente", "m": "to go"},
            {"v": "estar", "a": "esté", "s": "Dudo que ella _____ contenta con los resultados.",
             "c": "Dudo que ella esté contenta con los resultados.", "p": "ella", "t": "subjuntivo presente",
             "m": "to be"},
            {"v": "tener", "a": "tengamos", "s": "Es probable que nosotros _____ un examen mañana.",
             "c": "Es probable que nosotros tengamos un examen mañana.", "p": "nosotros", "t": "subjuntivo presente",
             "m": "to have"},
            {"v": "hacer", "a": "hagan", "s": "Espero que ellos _____ la tarea.",
             "c": "Espero que ellos hagan la tarea.", "p": "ellos", "t": "subjuntivo presente", "m": "to do"},
            {"v": "decir", "a": "diga", "s": "Quiero que yo le _____ la verdad.",
             "c": "Quiero que yo le diga la verdad.", "p": "yo", "t": "subjuntivo presente", "m": "to say"},
            {"v": "ver", "a": "veas", "s": "Ojalá que tú _____ la película pronto.",
             "c": "Ojalá que tú veas la película pronto.", "p": "tú", "t": "subjuntivo presente", "m": "to see"},
            {"v": "poner", "a": "ponga", "s": "Es mejor que él _____ atención.", "c": "Es mejor que él ponga atención.",
             "p": "él", "t": "subjuntivo presente", "m": "to put"},
            {"v": "salir", "a": "salgamos", "s": "Tal vez _____ más temprano hoy.",
             "c": "Tal vez salgamos más temprano hoy.", "p": "nosotros", "t": "subjuntivo presente", "m": "to leave"},
            {"v": "venir", "a": "vengan", "s": "Quiero que ellos _____ a la fiesta.",
             "c": "Quiero que ellos vengan a la fiesta.", "p": "ellos", "t": "subjuntivo presente", "m": "to come"},
            {"v": "traer", "a": "traiga", "s": "Es bueno que yo _____ comida.", "c": "Es bueno que yo traiga comida.",
             "p": "yo", "t": "subjuntivo presente", "m": "to bring"},
            {"v": "oír", "a": "oigas", "s": "Dudo que tú me _____ bien.", "c": "Dudo que tú me oigas bien.", "p": "tú",
             "t": "subjuntivo presente", "m": "to hear"},
            {"v": "conducir", "a": "conduzca", "s": "Es necesario que él _____ con cuidado.",
             "c": "Es necesario que él conduzca con cuidado.", "p": "él", "t": "subjuntivo presente", "m": "to drive"},
            {"v": "conocer", "a": "conozcamos", "s": "Es raro que nosotros no _____ a sus padres.",
             "c": "Es raro que nosotros no conozcamos a sus padres.", "p": "nosotros", "t": "subjuntivo presente",
             "m": "to know"},
            {"v": "dar", "a": "den", "s": "Espero que ellos me _____ una respuesta pronto.",
             "c": "Espero que ellos me den una respuesta pronto.", "p": "ellos", "t": "subjuntivo presente",
             "m": "to give"},
            {"v": "haber", "a": "haya", "s": "Dudo que _____ tiempo suficiente.",
             "c": "Dudo que haya tiempo suficiente.", "p": "impersonal", "t": "subjuntivo presente",
             "m": "to have (auxiliary)"},
            {"v": "valer", "a": "valga", "s": "Es posible que el coche no _____ tanto.",
             "c": "Es posible que el coche no valga tanto.", "p": "él", "t": "subjuntivo presente", "m": "to be worth"},
            {"v": "traducir", "a": "traduzcas", "s": "Quiero que tú _____ el documento.",
             "c": "Quiero que tú traduzcas el documento.", "p": "tú", "t": "subjuntivo presente", "m": "to translate"},
            {"v": "proteger", "a": "proteja", "s": "Es esencial que ella _____ el medio ambiente.",
             "c": "Es esencial que ella proteja el medio ambiente.", "p": "ella", "t": "subjuntivo presente",
             "m": "to protect"},
            {"v": "caber", "a": "quepa", "s": "Es improbable que todo _____ en esa caja.",
             "c": "Es improbable que todo quepa en esa caja.", "p": "él", "t": "subjuntivo presente", "m": "to fit"},

            {"v": "ser", "a": "seas", "s": "Espero que tú ______ más amable con ella.",
             "c": "Espero que tú seas más amable con ella.", "p": "tú", "t": "subjuntivo presente", "m": "to be"},
            {"v": "ir", "a": "vayan", "s": "Es probable que ellos no ______ a la fiesta.",
             "c": "Es probable que ellos no vayan a la fiesta.", "p": "ellos", "t": "subjuntivo presente",
             "m": "to go"},
            {"v": "tener", "a": "tengamos", "s": "Ojalá que nosotros ______ suficiente tiempo.",
             "c": "Ojalá que nosotros tengamos suficiente tiempo.", "p": "nosotros", "t": "subjuntivo presente",
             "m": "to have"},
            {"v": "estar", "a": "esté", "s": "No creo que él ______ en casa ahora.",
             "c": "No creo que él esté en casa ahora.", "p": "él", "t": "subjuntivo presente", "m": "to be"},
            {"v": "saber", "a": "sepas", "s": "Dudo que tú ______ la respuesta correcta.",
             "c": "Dudo que tú sepas la respuesta correcta.", "p": "tú", "t": "subjuntivo presente", "m": "to know"},
            {"v": "haber", "a": "haya", "s": "Es necesario que ______ más opciones disponibles.",
             "c": "Es necesario que haya más opciones disponibles.", "p": "impersonal", "t": "subjuntivo presente",
             "m": "to have (auxiliary)"},
            {"v": "dar", "a": "dé", "s": "Es bueno que ella te ______ otra oportunidad.",
             "c": "Es bueno que ella te dé otra oportunidad.", "p": "ella", "t": "subjuntivo presente", "m": "to give"},
            {"v": "decir", "a": "diga", "s": "Es posible que él no ______ la verdad.",
             "c": "Es posible que él no diga la verdad.", "p": "él", "t": "subjuntivo presente", "m": "to say"},
            {"v": "hacer", "a": "hagan", "s": "Dudo que ellos ______ todo el trabajo hoy.",
             "c": "Dudo que ellos hagan todo el trabajo hoy.", "p": "ellos", "t": "subjuntivo presente",
             "m": "to do/make"},
            {"v": "oir", "a": "oigas", "s": "No creo que tú ______ ese ruido.", "c": "No creo que tú oigas ese ruido.",
             "p": "tú", "t": "subjuntivo presente", "m": "to hear"},
            {"v": "venir", "a": "vengamos", "s": "Es mejor que nosotros ______ temprano.",
             "c": "Es mejor que nosotros vengamos temprano.", "p": "nosotros", "t": "subjuntivo presente",
             "m": "to come"},
            {"v": "ver", "a": "vea", "s": "No creo que ella ______ el problema todavía.",
             "c": "No creo que ella vea el problema todavía.", "p": "ella", "t": "subjuntivo presente", "m": "to see"},
            {"v": "conocer", "a": "conozca", "s": "Es importante que él ______ bien la ciudad.",
             "c": "Es importante que él conozca bien la ciudad.", "p": "él", "t": "subjuntivo presente",
             "m": "to know (a person/place)"},
            {"v": "conducir", "a": "conduzcan", "s": "Es posible que ellos no ______ en la noche.",
             "c": "Es posible que ellos no conduzcan en la noche.", "p": "ellos", "t": "subjuntivo presente",
             "m": "to drive"},
            {"v": "traducir", "a": "traduzcas", "s": "Quiero que tú ______ esta carta al inglés.",
             "c": "Quiero que tú traduzcas esta carta al inglés.", "p": "tú", "t": "subjuntivo presente",
             "m": "to translate"},
            {"v": "salir", "a": "salga", "s": "Es raro que ella ______ tan temprano.",
             "c": "Es raro que ella salga tan temprano.", "p": "ella", "t": "subjuntivo presente", "m": "to leave"},
            {"v": "traer", "a": "traigamos", "s": "Es necesario que nosotros ______ los documentos.",
             "c": "Es necesario que nosotros traigamos los documentos.", "p": "nosotros", "t": "subjuntivo presente",
             "m": "to bring"},
            {"v": "poner", "a": "pongan", "s": "No quiero que ellos ______ eso en la mesa.",
             "c": "No quiero que ellos pongan eso en la mesa.", "p": "ellos", "t": "subjuntivo presente",
             "m": "to put"},
            {"v": "valer", "a": "valga", "s": "Dudo que eso ______ tanto dinero.",
             "c": "Dudo que eso valga tanto dinero.", "p": "ello", "t": "subjuntivo presente", "m": "to be worth"},
            {"v": "caer", "a": "caigas", "s": "Es probable que tú te ______ si corres así.",
             "c": "Es probable que tú te caigas si corres así.", "p": "tú", "t": "subjuntivo presente", "m": "to fall"}

        ]

        Subjunctive_Past = [

            {"v": "hablar", "a": "hablara", "s": "No creía que él ______ en serio.",
             "c": "No creía que él hablara en serio.", "t": "subjuntivo pasado", "m": "to talk"},
            {"v": "comer", "a": "comieras", "s": "Me sorprendió que tú no _______ nada en la cena.",
             "c": "Me sorprendió que tú no comieras nada en la cena.", "t": "subjuntivo pasado", "m": "to eat"},
            {"v": "vivir", "a": "viviéramos", "s": "Era importante que nosotros _______ cerca del trabajo.",
             "c": "Era importante que nosotros viviéramos cerca del trabajo.", "t": "subjuntivo pasado",
             "m": "to live"},
            {"v": "tener", "a": "tuviera", "s": "No pensaba que ella _______ suficiente dinero.",
             "c": "No pensaba que ella tuviera suficiente dinero.", "t": "subjuntivo pasado", "m": "to have"},
            {"v": "poder", "a": "pudieras", "s": "Dudaba que tú _______ resolver el problema.",
             "c": "Dudaba que tú pudieras resolver el problema.", "t": "subjuntivo pasado", "m": "to be able to"},
            {"v": "ir", "a": "fuéramos", "s": "Era necesario que nosotros _______ al médico.",
             "c": "Era necesario que nosotros fuéramos al médico.", "t": "subjuntivo pasado", "m": "to go"},
            {"v": "hacer", "a": "hiciera", "s": "No parecía que él _______ el trabajo.",
             "c": "No parecía que él hiciera el trabajo.", "t": "subjuntivo pasado", "m": "to do"},
            {"v": "decir", "a": "dijeras", "s": "Esperaba que tú me _______ la verdad.",
             "c": "Esperaba que tú me dijeras la verdad.", "t": "subjuntivo pasado", "m": "to say"},
            {"v": "traer", "a": "trajera", "s": "Me sorprendió que ella no _______ los documentos.",
             "c": "Me sorprendió que ella no trajera los documentos.", "t": "subjuntivo pasado", "m": "to bring"},
            {"v": "ver", "a": "viera", "s": "No creí que él me _______ en la tienda.",
             "c": "No creí que él me viera en la tienda.", "t": "subjuntivo pasado", "m": "to see"},
            {"v": "leer", "a": "leyéramos", "s": "Fue bueno que nosotros _______ ese libro.",
             "c": "Fue bueno que nosotros leyéramos ese libro.", "t": "subjuntivo pasado", "m": "to read"},
            {"v": "poner", "a": "pusiera", "s": "No sabías que yo _______ la mesa.",
             "c": "No sabías que yo pusiera la mesa.", "t": "subjuntivo pasado", "m": "to put"},
            {"v": "saber", "a": "supiéramos", "s": "Era necesario que nosotros _______ la respuesta.",
             "c": "Era necesario que nosotros supiéramos la respuesta.", "t": "subjuntivo pasado", "m": "to know"},
            {"v": "andar", "a": "anduvieras", "s": "Me molestó que tú no _______ más despacio.",
             "c": "Me molestó que tú no anduvieras más despacio.", "t": "subjuntivo pasado", "m": "to walk"},
            {"v": "caber", "a": "cupiera", "s": "No creí que ese mueble _______ en la sala.",
             "c": "No creí que ese mueble cupiera en la sala.", "t": "subjuntivo pasado", "m": "to fit"},
            {"v": "dar", "a": "diera", "s": "Era bueno que ella me _______ una oportunidad.",
             "c": "Era bueno que ella me diera una oportunidad.", "t": "subjuntivo pasado", "m": "to give"},
            {"v": "venir", "a": "vinieras", "s": "No esperaba que tú _______ a la fiesta.",
             "c": "No esperaba que tú vinieras a la fiesta.", "t": "subjuntivo pasado", "m": "to come"},
            {"v": "ser", "a": "fuera", "s": "No creía que él _______ tan amable.",
             "c": "No creía que él fuera tan amable.", "t": "subjuntivo pasado", "m": "to be"},
            {"v": "estar", "a": "estuvieran", "s": "Era raro que ellos _______ tan callados.",
             "c": "Era raro que ellos estuvieran tan callados.", "t": "subjuntivo pasado", "m": "to be"},
            {"v": "conducir", "a": "condujera", "s": "No quería que ella _______ de noche.",
             "c": "No quería que ella condujera de noche.", "t": "subjuntivo pasado", "m": "to drive"},
            {"v": "construir", "a": "construyeras", "s": "Era impresionante que tú _______ eso solo.",
             "c": "Era impresionante que tú construyeras eso solo.", "t": "subjuntivo pasado", "m": "to build"},
            {"v": "traducir", "a": "tradujera", "s": "No creí que él _______ el texto completo.",
             "c": "No creí que él tradujera el texto completo.", "t": "subjuntivo pasado", "m": "to translate"},
            {"v": "pedir", "a": "pidiéramos", "s": "Era lógico que nosotros _______ ayuda.",
             "c": "Era lógico que nosotros pidiéramos ayuda.", "t": "subjuntivo pasado", "m": "to ask for"},
            {"v": "dormir", "a": "durmiera", "s": "No sabías que ella _______ tan poco.",
             "c": "No sabías que ella durmiera tan poco.", "t": "subjuntivo pasado", "m": "to sleep"},
            {"v": "repetir", "a": "repitieras", "s": "No querían que tú _______ la historia.",
             "c": "No querían que tú repitieras la historia.", "t": "subjuntivo pasado", "m": "to repeat"},
            {"v": "servir", "a": "sirviera", "s": "Era necesario que ella me _______ el café.",
             "c": "Era necesario que ella me sirviera el café.", "t": "subjuntivo pasado", "m": "to serve"},
            {"v": "morir", "a": "muriera", "s": "No creían que el pez _______ por eso.",
             "c": "No creían que el pez muriera por eso.", "t": "subjuntivo pasado", "m": "to die"},
            {"v": "sentir", "a": "sintiera", "s": "Me alegró que él no _______ dolor.",
             "c": "Me alegró que él no sintiera dolor.", "t": "subjuntivo pasado", "m": "to feel"},
            {"v": "mentir", "a": "mintieras", "s": "No creía que tú me _______.",
             "c": "No creía que tú me mintieras.", "t": "subjuntivo pasado", "m": "to lie"},
            {"v": "preferir", "a": "prefiriera", "s": "Me gustó que ella _______ quedarse en casa.",
             "c": "Me gustó que ella prefiriera quedarse en casa.", "t": "subjuntivo pasado", "m": "to prefer"},
            {"v": "seguir", "a": "siguiera", "s": "Era raro que él _______ con el plan.",
             "c": "Era raro que él siguiera con el plan.", "t": "subjuntivo pasado", "m": "to continue"},
            {"v": "sentarse", "a": "se sentara", "s": "Era mejor que él _______ en la sombra.",
             "c": "Era mejor que él se sentara en la sombra.", "t": "subjuntivo pasado", "m": "to sit down"},
            {"v": "despertarse", "a": "te despertaras", "s": "Me alegró que tú _______ temprano.",
             "c": "Me alegró que tú te despertaras temprano.", "t": "subjuntivo pasado", "m": "to wake up"},
            {"v": "acostarse", "a": "nos acostáramos", "s": "Era bueno que nosotros _______ temprano.",
             "c": "Era bueno que nosotros nos acostáramos temprano.", "t": "subjuntivo pasado",
             "m": "to go to bed"},
            {"v": "sentirse", "a": "se sintiera", "s": "Era probable que ella no _______ bien.",
             "c": "Era probable que ella no se sintiera bien.", "t": "subjuntivo pasado", "m": "to feel (oneself)"},
            {"v": "caerse", "a": "me cayera", "s": "No pensaba que yo _______ tan fácilmente.",
             "c": "No pensaba que yo me cayera tan fácilmente.", "t": "subjuntivo pasado",
             "m": "to fall (oneself)"},
            {"v": "divertirse", "a": "nos divirtiéramos", "s": "Me gustó que nosotros _______ en el viaje.",
             "c": "Me gustó que nosotros nos divirtiéramos en el viaje.", "t": "subjuntivo pasado",
             "m": "to have fun"},
            {"v": "reírse", "a": "se riera", "s": "Fue lindo que ella _______ de la broma.",
             "c": "Fue lindo que ella se riera de la broma.", "t": "subjuntivo pasado", "m": "to laugh"},
            {"v": "quedarse", "a": "se quedara", "s": "No era bueno que él _______ solo.",
             "c": "No era bueno que él se quedara solo.", "t": "subjuntivo pasado", "m": "to stay"},



            {"v": "tener", "a": "tuviera", "s": "Si yo _______ más tiempo, viajaría por el mundo.",
             "c": "Si yo tuviera más tiempo, viajaría por el mundo.", "p": "yo", "t": "subjuntivo pasado",
             "m": "to have"},
            {"v": "ir", "a": "fuera", "s": "No creía que él _______ a la fiesta.",
             "c": "No creía que él fuera a la fiesta.", "p": "él", "t": "subjuntivo pasado", "m": "to go"},
            {"v": "decir", "a": "dijeras", "s": "Era importante que tú _______ la verdad.",
             "c": "Era importante que tú dijeras la verdad.", "p": "tú", "t": "subjuntivo pasado", "m": "to say"},
            {"v": "ser", "a": "fuéramos", "s": "Si _______ más responsables, esto no habría pasado.",
             "c": "Si fuéramos más responsables, esto no habría pasado.", "p": "nosotros", "t": "subjuntivo pasado",
             "m": "to be"},
            {"v": "estar", "a": "estuviera", "s": "Ojalá él _______ más feliz en su trabajo.",
             "c": "Ojalá él estuviera más feliz en su trabajo.", "p": "él", "t": "subjuntivo pasado", "m": "to be"},
            {"v": "poder", "a": "pudieras", "s": "Si tú _______ venir, sería genial.",
             "c": "Si tú pudieras venir, sería genial.", "p": "tú", "t": "subjuntivo pasado", "m": "to be able to"},
            {"v": "poner", "a": "pusiera", "s": "Era necesario que ella _______ atención en clase.",
             "c": "Era necesario que ella pusiera atención en clase.", "p": "ella", "t": "subjuntivo pasado",
             "m": "to put"},
            {"v": "hacer", "a": "hiciéramos", "s": "Si _______ más ejercicio, estaríamos en forma.",
             "c": "Si hiciéramos más ejercicio, estaríamos en forma.", "p": "nosotros", "t": "subjuntivo pasado",
             "m": "to do/make"},
            {"v": "venir", "a": "viniera", "s": "Dudaba que él _______ a tiempo.",
             "c": "Dudaba que él viniera a tiempo.", "p": "él", "t": "subjuntivo pasado", "m": "to come"},
            {"v": "traer", "a": "trajera", "s": "Era mejor que ella _______ su propio almuerzo.",
             "c": "Era mejor que ella trajera su propio almuerzo.", "p": "ella", "t": "subjuntivo pasado",
             "m": "to bring"},
            {"v": "querer", "a": "quisieras", "s": "Si tú _______ ayudarme, sería estupendo.",
             "c": "Si tú quisieras ayudarme, sería estupendo.", "p": "tú", "t": "subjuntivo pasado", "m": "to want"},
            {"v": "dar", "a": "dieran", "s": "No creía que ellos me _______ una oportunidad.",
             "c": "No creía que ellos me dieran una oportunidad.", "p": "ellos", "t": "subjuntivo pasado",
             "m": "to give"},
            {"v": "saber", "a": "supiera", "s": "Si yo lo _______ antes, habría actuado diferente.",
             "c": "Si yo lo supiera antes, habría actuado diferente.", "p": "yo", "t": "subjuntivo pasado",
             "m": "to know"},
            {"v": "andar", "a": "anduviera", "s": "No pensaba que él _______ tanto ayer.",
             "c": "No pensaba que él anduviera tanto ayer.", "p": "él", "t": "subjuntivo pasado", "m": "to walk"},
            {"v": "leer", "a": "leyera", "s": "Era importante que ella _______ el artículo completo.",
             "c": "Era importante que ella leyera el artículo completo.", "p": "ella", "t": "subjuntivo pasado",
             "m": "to read"},
            {"v": "conducir", "a": "condujera", "s": "Si tú _______ con más cuidado, no habría accidente.",
             "c": "Si tú condujeras con más cuidado, no habría accidente.", "p": "tú", "t": "subjuntivo pasado",
             "m": "to drive"},
            {"v": "producir", "a": "produjeran", "s": "No pensaban que ellos _______ tanto ruido.",
             "c": "No pensaban que ellos produjeran tanto ruido.", "p": "ellos", "t": "subjuntivo pasado",
             "m": "to produce"},
            {"v": "traducir", "a": "tradujera", "s": "Era necesario que él _______ el documento.",
             "c": "Era necesario que él tradujera el documento.", "p": "él", "t": "subjuntivo pasado",
             "m": "to translate"},
            {"v": "haber", "a": "hubiera", "s": "Ojalá no _______ tanto tráfico esta mañana.",
             "c": "Ojalá no hubiera tanto tráfico esta mañana.", "p": "él", "t": "subjuntivo pasado",
             "m": "to have (auxiliary)"},
            {"v": "ver", "a": "viera", "s": "Si yo te _______ ayer, te habría saludado.",
             "c": "Si yo te viera ayer, te habría saludado.", "p": "yo", "t": "subjuntivo pasado", "m": "to see"}

        ]

        Subjunctive_Future = [
            {"v": "ser", "a": "fuere", "s": "El que ______ culpable, pagará las consecuencias.",
             "c": "El que fuere culpable, pagará las consecuencias.", "p": "él", "t": "subjuntivo futuro",
             "m": "to be"},
            {"v": "estar", "a": "estuviere", "s": "Quien ______ presente, deberá firmar.",
             "c": "Quien estuviere presente, deberá firmar.", "p": "él/ella", "t": "subjuntivo futuro", "m": "to be"},
            {"v": "haber", "a": "hubiere", "s": "Si alguien ______ cometido un error, se corregirá.",
             "c": "Si alguien hubiere cometido un error, se corregirá.", "p": "él/ella", "t": "subjuntivo futuro",
             "m": "to have (auxiliary)"},
            {"v": "tener", "a": "tuviere", "s": "Aquel que ______ pruebas, que las presente.",
             "c": "Aquel que tuviere pruebas, que las presente.", "p": "él", "t": "subjuntivo futuro", "m": "to have"},
            {"v": "decir", "a": "dijere", "s": "El que ______ la verdad, será protegido.",
             "c": "El que dijere la verdad, será protegido.", "p": "él", "t": "subjuntivo futuro", "m": "to say"},
            {"v": "poder", "a": "pudiere", "s": "Cualquiera que ______ ayudar, será bienvenido.",
             "c": "Cualquiera que pudiere ayudar, será bienvenido.", "p": "él/ella", "t": "subjuntivo futuro",
             "m": "to be able to"},
            {"v": "ir", "a": "fuere", "s": "Donde tú ______, te seguiré.", "c": "Donde tú fuere, te seguiré.",
             "p": "tú", "t": "subjuntivo futuro", "m": "to go"},
            {"v": "saber", "a": "supiéremos", "s": "Si nosotros lo ______ antes, habríamos intervenido.",
             "c": "Si nosotros lo supiéremos antes, habríamos intervenido.", "p": "nosotros", "t": "subjuntivo futuro",
             "m": "to know"},
            {"v": "hacer", "a": "hiciere", "s": "El estudiante que mejor lo ______, recibirá un premio.",
             "c": "El estudiante que mejor lo hiciere, recibirá un premio.", "p": "él", "t": "subjuntivo futuro",
             "m": "to do/make"},
            {"v": "querer", "a": "quisiere", "s": "Si alguien ______ unirse, puede hacerlo ahora.",
             "c": "Si alguien quisiere unirse, puede hacerlo ahora.", "p": "él/ella", "t": "subjuntivo futuro",
             "m": "to want"},
            {"v": "venir", "a": "viniere", "s": "El que ______ tarde no será admitido.",
             "c": "El que viniere tarde no será admitido.", "p": "él", "t": "subjuntivo futuro", "m": "to come"},
            {"v": "conocer", "a": "conociere", "s": "Cualquiera que ______ la verdad debe hablar.",
             "c": "Cualquiera que conociere la verdad debe hablar.", "p": "él/ella", "t": "subjuntivo futuro",
             "m": "to know (a person/place)"},
            {"v": "cumplir", "a": "cumpliere", "s": "Quien no ______ con el deber será sancionado.",
             "c": "Quien no cumpliere con el deber será sancionado.", "p": "él/ella", "t": "subjuntivo futuro",
             "m": "to fulfill"},
            {"v": "leer", "a": "leyere", "s": "El que ______ este mensaje, actúe con urgencia.",
             "c": "El que leyere este mensaje, actúe con urgencia.", "p": "él", "t": "subjuntivo futuro",
             "m": "to read"},
            {"v": "pedir", "a": "pidiere", "s": "Si alguien ______ ayuda, se le dará.",
             "c": "Si alguien pidiere ayuda, se le dará.", "p": "él/ella", "t": "subjuntivo futuro", "m": "to ask for"},
            {"v": "traer", "a": "trajere", "s": "El empleado que ______ el informe, preséntelo ahora.",
             "c": "El empleado que trajere el informe, preséntelo ahora.", "p": "él", "t": "subjuntivo futuro",
             "m": "to bring"},
            {"v": "dormir", "a": "durmiere", "s": "El bebé que ______ temprano, descansará mejor.",
             "c": "El bebé que durmiere temprano, descansará mejor.", "p": "él", "t": "subjuntivo futuro",
             "m": "to sleep"},
            {"v": "reír", "a": "riére", "s": "Quien ______ durante la ceremonia será retirado.",
             "c": "Quien riére durante la ceremonia será retirado.", "p": "él", "t": "subjuntivo futuro",
             "m": "to laugh"},
            {"v": "caer", "a": "cayere", "s": "Si uno ______, los demás lo ayudarán.",
             "c": "Si uno cayere, los demás lo ayudarán.", "p": "él", "t": "subjuntivo futuro", "m": "to fall"},
            {"v": "salir", "a": "saliere", "s": "Quien ______ del edificio sin permiso será sancionado.",
             "c": "Quien saliere del edificio sin permiso será sancionado.", "p": "él/ella", "t": "subjuntivo futuro",
             "m": "to leave"}
        ]

        Subjunctive_Conditional = [
            {"v": "comer", "a": "comiera", "s": "Si yo _______ menos azúcar, estaría más sano.",
             "c": "Si yo comiera menos azúcar, estaría más sano.", "p": "yo", "m": "to eat",
             "t": "subjuntivo condicional"},
            {"v": "vivir", "a": "vivieras", "s": "Si tú _______ en España, hablarías mejor español.",
             "c": "Si tú vivieras en España, hablarías mejor español.", "p": "tú", "m": "to live",
             "t": "subjuntivo condicional"},
            {"v": "estudiar", "a": "estudiáramos", "s": "Si nosotros _______ más, sacaríamos mejores notas.",
             "c": "Si nosotros estudiáramos más, sacaríamos mejores notas.", "p": "nosotros", "m": "to study",
             "t": "subjuntivo condicional"},
            {"v": "viajar", "a": "viajaran", "s": "Si ellos _______ más, conocerían otras culturas.",
             "c": "Si ellos viajaran más, conocerían otras culturas.", "p": "ellos", "m": "to travel",
             "t": "subjuntivo condicional"},
            {"v": "leer", "a": "leyera", "s": "Si él _______ el manual, entendería mejor el aparato.",
             "c": "Si él leyera el manual, entendería mejor el aparato.", "p": "él", "m": "to read",
             "t": "subjuntivo condicional"},
            {"v": "beber", "a": "bebieras", "s": "Si tú no _______ tanto café, dormirías mejor.",
             "c": "Si tú no bebieras tanto café, dormirías mejor.", "p": "tú", "m": "to drink",
             "t": "subjuntivo condicional"},
            {"v": "limpiar", "a": "limpiáramos", "s": "Si nosotros _______ el garaje, podríamos usarlo.",
             "c": "Si nosotros limpiáramos el garaje, podríamos usarlo.", "p": "nosotros", "m": "to clean",
             "t": "subjuntivo condicional"},
            {"v": "bailar", "a": "bailaras", "s": "Si tú _______ con ella, se alegraría mucho.",
             "c": "Si tú bailaras con ella, se alegraría mucho.", "p": "tú", "m": "to dance",
             "t": "subjuntivo condicional"},
            {"v": "aprender", "a": "aprendiera", "s": "Si ella _______ a cocinar, comería más sano.",
             "c": "Si ella aprendiera a cocinar, comería más sano.", "p": "ella", "m": "to learn",
             "t": "subjuntivo condicional"},
            {"v": "comprar", "a": "compraran", "s": "Si ellos _______ ese coche, gastarían menos gasolina.",
             "c": "Si ellos compraran ese coche, gastarían menos gasolina.", "p": "ellos", "m": "to buy",
             "t": "subjuntivo condicional"},
            {"v": "mirar", "a": "miraras", "s": "Si tú _______ el cielo, verías la luna.",
             "c": "Si tú miraras el cielo, verías la luna.", "p": "tú", "m": "to look", "t": "subjuntivo condicional"},
            {"v": "pintar", "a": "pintáramos", "s": "Si nosotros _______ la casa, se vería mejor.",
             "c": "Si nosotros pintáramos la casa, se vería mejor.", "p": "nosotros", "m": "to paint",
             "t": "subjuntivo condicional"},
            {"v": "cantar", "a": "cantara", "s": "Si ella _______ bien, podría participar en el coro.",
             "c": "Si ella cantara bien, podría participar en el coro.", "p": "ella", "m": "to sing",
             "t": "subjuntivo condicional"},
            {"v": "subir", "a": "subieras", "s": "Si tú _______ la montaña, tendrías una vista increíble.",
             "c": "Si tú subieras la montaña, tendrías una vista increíble.", "p": "tú", "m": "to climb",
             "t": "subjuntivo condicional"},
            {"v": "correr", "a": "corriéramos", "s": "Si nosotros _______ cada mañana, estaríamos en forma.",
             "c": "Si nosotros corriéramos cada mañana, estaríamos en forma.", "p": "nosotros", "m": "to run",
             "t": "subjuntivo condicional"},
            {"v": "descansar", "a": "descansaras", "s": "Si tú _______ más, rendirías mejor.",
             "c": "Si tú descansaras más, rendirías mejor.", "p": "tú", "m": "to rest", "t": "subjuntivo condicional"},
            {"v": "enseñar", "a": "enseñaran", "s": "Si los profesores _______ con más ejemplos, entenderíamos más.",
             "c": "Si los profesores enseñaran con más ejemplos, entenderíamos más.", "p": "ellos", "m": "to teach",
             "t": "subjuntivo condicional"},
            {"v": "practicar", "a": "practicáramos", "s": "Si _______ más, tocaríamos la canción perfecta.",
             "c": "Si practicáramos más, tocaríamos la canción perfecta.", "p": "nosotros", "m": "to practice",
             "t": "subjuntivo condicional"},
            {"v": "conversar", "a": "conversaras", "s": "Si tú _______ con ellos, te comprenderían mejor.",
             "c": "Si tú conversaras con ellos, te comprenderían mejor.", "p": "tú", "m": "to talk",
             "t": "subjuntivo condicional"},
            {"v": "lavar", "a": "lavara", "s": "Si él _______ el auto, se vería como nuevo.",
             "c": "Si él lavara el auto, se vería como nuevo.", "p": "él", "m": "to wash",
             "t": "subjuntivo condicional"},
            {"v": "cocinar", "a": "cocináramos", "s": "Si nosotros _______ juntos, sería divertido.",
             "c": "Si nosotros cocináramos juntos, sería divertido.", "p": "nosotros", "m": "to cook",
             "t": "subjuntivo condicional"},
            {"v": "dibujar", "a": "dibujaras", "s": "Si tú _______ mejor, ganarías el concurso.",
             "c": "Si tú dibujaras mejor, ganarías el concurso.", "p": "tú", "m": "to draw",
             "t": "subjuntivo condicional"}

        ]

        Imperative = [
            {"v": "seguir", "a": "siga", "s": "¡____ los señales de tráfico en la carretera!",
             "c": "¡Siga los señales de tráfico en la carretera!", "p": "usted", "m": "to continue/follow",
             "t": "imperativo"},

            {"v": "venir", "a": "vengas", "s": "¡No ______ aquí ahora!",
             "c": "¡No vengas aquí ahora!", "p": "tú", "m": "to come", "t": "imperativo"},

            {"v": "comer", "a": "coma", "s": "¡____ más verduras todos los días!",
             "c": "¡Coma más verduras todos los días!", "p": "usted", "m": "to eat", "t": "imperativo"},

            {"v": "hablar", "a": "hables", "s": "¡No ______ tan alto en la biblioteca!",
             "c": "¡No hables tan alto en la biblioteca!", "p": "tú", "m": "to talk", "t": "imperativo"},

            {"v": "esperar", "a": "esperemos", "s": "¡____ a que lleguen todos antes de empezar!",
             "c": "¡Esperemos a que lleguen todos antes de empezar!", "p": "nosotros", "m": "to wait",
             "t": "imperativo"},

            {"v": "salir", "a": "salgan", "s": "¡____ por la puerta trasera, por favor!",
             "c": "¡Salgan por la puerta trasera, por favor!", "p": "ustedes", "m": "to leave", "t": "imperativo"},

            {"v": "mirar", "a": "mires", "s": "¡No ______ tu celular durante la clase!",
             "c": "¡No mires tu celular durante la clase!", "p": "tú", "m": "to look", "t": "imperativo"},

            {"v": "leer", "a": "lea", "s": "¡____ el capítulo antes de la reunión!",
             "c": "¡Lea el capítulo antes de la reunión!", "p": "usted", "m": "to read", "t": "imperativo"},

            {"v": "cerrar", "a": "cerremos", "s": "¡____ la puerta al salir!",
             "c": "¡Cerremos la puerta al salir!", "p": "nosotros", "m": "to close", "t": "imperativo"},

            {"v": "poner", "a": "pongas", "s": "¡No ______ los pies sobre la mesa!",
             "c": "¡No pongas los pies sobre la mesa!", "p": "tú", "m": "to put", "t": "imperativo"},

            {"v": "tomar", "a": "tomen", "s": "¡____ asiento, por favor!",
             "c": "¡Tomen asiento, por favor!", "p": "ustedes", "m": "to take", "t": "imperativo"},

            {"v": "beber", "a": "bebas", "s": "¡No ______ tanta soda!",
             "c": "¡No bebas tanta soda!", "p": "tú", "m": "to drink", "t": "imperativo"},

            {"v": "hacer", "a": "haga", "s": "¡____ su tarea antes de salir!",
             "c": "¡Haga su tarea antes de salir!", "p": "usted", "m": "to do", "t": "imperativo"},

            {"v": "olvidar", "a": "olvidemos", "s": "¡____ el pasado y sigamos adelante!",
             "c": "¡Olvidemos el pasado y sigamos adelante!", "p": "nosotros", "m": "to forget", "t": "imperativo"},

            {"v": "tocar", "a": "toques", "s": "¡No ______ mis cosas sin permiso!",
             "c": "¡No toques mis cosas sin permiso!", "p": "tú", "m": "to touch", "t": "imperativo"},

            {"v": "ayudar", "a": "ayude", "s": "¡____ a los niños con la tarea, por favor!",
             "c": "¡Ayude a los niños con la tarea, por favor!", "p": "usted", "m": "to help", "t": "imperativo"},

            {"v": "abrir", "a": "abramos", "s": "¡____ el paquete juntos!",
             "c": "¡Abramos el paquete juntos!", "p": "nosotros", "m": "to open", "t": "imperativo"},

            {"v": "gritar", "a": "grites", "s": "¡No ______, estoy justo aquí!",
             "c": "¡No grites, estoy justo aquí!", "p": "tú", "m": "to yell", "t": "imperativo"},

            {"v": "pensar", "a": "piense", "s": "¡____ bien antes de tomar una decisión!",
             "c": "¡Piense bien antes de tomar una decisión!", "p": "usted", "m": "to think", "t": "imperativo"},

            {"v": "jugar", "a": "jueguen", "s": "¡____ con respeto y sigan las reglas!",
             "c": "¡Jueguen con respeto y sigan las reglas!", "p": "ustedes", "m": "to play", "t": "imperativo"},

            {"v": "decir", "a": "digas", "s": "¡No ______ mentiras a tus padres!",
             "c": "¡No digas mentiras a tus padres!", "p": "tú", "m": "to say", "t": "imperativo"},

            {"v": "escribir", "a": "escriba", "s": "¡____ su nombre completo aquí!",
             "c": "¡Escriba su nombre completo aquí!", "p": "usted", "m": "to write", "t": "imperativo"},

            {"v": "traer", "a": "traigamos", "s": "¡____ nuestras ideas a la reunión!",
             "c": "¡Traigamos nuestras ideas a la reunión!", "p": "nosotros", "m": "to bring", "t": "imperativo"},

            {"v": "abrir", "a": "abras", "s": "¡No ______ esa caja todavía!",
             "c": "¡No abras esa caja todavía!", "p": "tú", "m": "to open", "t": "imperativo"},

            {"v": "ver", "a": "vean", "s": "¡____ este documental, por favor!",
             "c": "¡Vean este documental, por favor!", "p": "ustedes", "m": "to see", "t": "imperativo"},

            {"v": "escuchar", "a": "escuches", "s": "¡No ______ música en clase!",
             "c": "¡No escuches música en clase!", "p": "tú", "m": "to listen", "t": "imperativo"},

            {"v": "conducir", "a": "conduzca", "s": "¡____ con cuidado en la autopista!",
             "c": "¡Conduzca con cuidado en la autopista!", "p": "usted", "m": "to drive", "t": "imperativo"},

            {"v": "dar", "a": "den", "s": "¡____ las gracias al conductor!",
             "c": "¡Den las gracias al conductor!", "p": "ustedes", "m": "to give", "t": "imperativo"},

            {"v": "comprar", "a": "compremos", "s": "¡____ los boletos antes del viernes!",
             "c": "¡Compremos los boletos antes del viernes!", "p": "nosotros", "m": "to buy", "t": "imperativo"},

            {"v": "llegar", "a": "llegues", "s": "¡No ______ tarde otra vez!",
             "c": "¡No llegues tarde otra vez!", "p": "tú", "m": "to arrive", "t": "imperativo"},

            {"v": "caer", "a": "caiga", "s": "¡____ bien a tus compañeros!",
             "c": "¡Caiga bien a tus compañeros!", "p": "usted", "m": "to fall / to be liked", "t": "imperativo"},

            {"v": "recordar", "a": "recuerda", "s": "¡____ apagar las luces!",
             "c": "¡Recuerda apagar las luces!", "p": "tú", "m": "to remember", "t": "imperativo"},

            {"v": "tocar", "a": "toque", "s": "¡____ el timbre antes de entrar!",
             "c": "¡Toque el timbre antes de entrar!", "p": "usted", "m": "to knock / to play (instrument)",
             "t": "imperativo"},

            {"v": "probar", "a": "prueben", "s": "¡____ esta salsa picante!",
             "c": "¡Prueben esta salsa picante!", "p": "ustedes", "m": "to try", "t": "imperativo"},

            {"v": "ser", "a": "seamos", "s": "¡____ honestos con nosotros mismos!",
             "c": "¡Seamos honestos con nosotros mismos!", "p": "nosotros", "m": "to be", "t": "imperativo"},

            {"v": "llevar", "a": "lleves", "s": "¡No ______ tanto peso solo!",
             "c": "¡No lleves tanto peso solo!", "p": "tú", "m": "to carry", "t": "imperativo"},


            {"v": "buscar", "a": "busquemos", "s": "¡____ soluciones juntos!",
             "c": "¡Busquemos soluciones juntos!", "p": "nosotros", "m": "to search", "t": "imperativo"},

            {"v": "estar", "a": "estés", "s": "¡No ______ nervioso durante el examen!",
             "c": "¡No estés nervioso durante el examen!", "p": "tú", "m": "to be (feeling)", "t": "imperativo"},

            {"v": "tener", "a": "ten", "s": "¡____ cuidado al cruzar la calle!",
             "c": "¡Ten cuidado al cruzar la calle!", "p": "tú", "m": "to have", "t": "imperativo"},

            {"v": "ir", "a": "vayas", "s": "¡No ______ solo por ese camino!",
             "c": "¡No vayas solo por ese camino!", "p": "tú", "m": "to go", "t": "imperativo"},

            {"v": "venir", "a": "venga", "s": "¡____ a mi oficina inmediatamente!",
             "c": "¡Venga a mi oficina inmediatamente!", "p": "usted", "m": "to come", "t": "imperativo"},

            {"v": "hacer", "a": "hagamos", "s": "¡____ una pausa para descansar!",
             "c": "¡Hagamos una pausa para descansar!", "p": "nosotros", "m": "to do/make", "t": "imperativo"},

            {"v": "poner", "a": "pongan", "s": "¡____ atención a las instrucciones!",
             "c": "¡Pongan atención a las instrucciones!", "p": "ustedes", "m": "to put/place", "t": "imperativo"},

            {"v": "decir", "a": "di", "s": "¡____ la verdad!",
             "c": "¡Di la verdad!", "p": "tú", "m": "to say/tell", "t": "imperativo"},

            {"v": "salir", "a": "salga", "s": "¡____ de la sala ahora mismo!",
             "c": "¡Salga de la sala ahora mismo!", "p": "usted", "m": "to leave/go out", "t": "imperativo"},

            {"v": "ser", "a": "sean", "s": "¡____ respetuosos con los demás!",
             "c": "¡Sean respetuosos con los demás!", "p": "ustedes", "m": "to be", "t": "imperativo"},

            {"v": "saber", "a": "sepas", "s": "¡No ______ todo mejor que los demás!",
             "c": "¡No sepas todo mejor que los demás!", "p": "tú", "m": "to know (a fact)", "t": "imperativo"},

            {"v": "estar", "a": "estemos", "s": "¡____ listos para comenzar!",
             "c": "¡Estemos listos para comenzar!", "p": "nosotros", "m": "to be", "t": "imperativo"},

            {"v": "oir", "a": "oiga", "s": "¡____ lo que le estoy diciendo!",
             "c": "¡Oiga lo que le estoy diciendo!", "p": "usted", "m": "to hear", "t": "imperativo"},

            {"v": "traer", "a": "traigan", "s": "¡____ sus materiales mañana!",
             "c": "¡Traigan sus materiales mañana!", "p": "ustedes", "m": "to bring", "t": "imperativo"},

            {"v": "conducir", "a": "conduce", "s": "¡____ con cuidado en la lluvia!",
             "c": "¡Conduce con cuidado en la lluvia!", "p": "tú", "m": "to drive", "t": "imperativo"},

            {"v": "dar", "a": "dé", "s": "¡____ su opinión honestamente!",
             "c": "¡Dé su opinión honestamente!", "p": "usted", "m": "to give", "t": "imperativo"},

            {"v": "ir", "a": "vamos", "s": "¡____ al cine esta noche!",
             "c": "¡Vamos al cine esta noche!", "p": "nosotros", "m": "to go", "t": "imperativo"},

            {"v": "tener", "a": "tengan", "s": "¡____ paciencia con el proceso!",
             "c": "¡Tengan paciencia con el proceso!", "p": "ustedes", "m": "to have", "t": "imperativo"},

            {"v": "decir", "a": "digas", "s": "¡No ______ eso en clase!",
             "c": "¡No digas eso en clase!", "p": "tú", "m": "to say/tell", "t": "imperativo"},

            {"v": "ser", "a": "sé", "s": "¡____ valiente en cada decisión!",
             "c": "¡Sé valiente en cada decisión!", "p": "tú", "m": "to be", "t": "imperativo"},

            {"v": "hacer", "a": "hagan", "s": "¡____ su tarea antes de jugar!",
             "c": "¡Hagan su tarea antes de jugar!", "p": "ustedes", "m": "to do/make", "t": "imperativo"},

            {"v": "poner", "a": "pongas", "s": "¡No ______ excusas por tu error!",
             "c": "¡No pongas excusas por tu error!", "p": "tú", "m": "to put/place", "t": "imperativo"},

            {"v": "estudiar", "a": "estudia", "s": "¡____ para el examen del lunes!",
             "c": "¡Estudia para el examen del lunes!", "p": "tú", "m": "to study", "t": "imperativo"},

            {"v": "trabajar", "a": "trabajen", "s": "¡____ en silencio, por favor!",
             "c": "¡Trabajen en silencio, por favor!", "p": "ustedes", "m": "to work", "t": "imperativo"},

            {"v": "leer", "a": "lea", "s": "¡____ el capítulo antes de la clase!",
             "c": "¡Lea el capítulo antes de la clase!", "p": "usted", "m": "to read", "t": "imperativo"},

            {"v": "comer", "a": "comamos", "s": "¡____ juntos en el parque!",
             "c": "¡Comamos juntos en el parque!", "p": "nosotros", "m": "to eat", "t": "imperativo"},

            {"v": "abrir", "a": "abre", "s": "¡____ la ventana, hace calor aquí!",
             "c": "¡Abre la ventana, hace calor aquí!", "p": "tú", "m": "to open", "t": "imperativo"},

            {"v": "viajar", "a": "viaje", "s": "¡____ con cuidado por las montañas!",
             "c": "¡Viaje con cuidado por las montañas!", "p": "usted", "m": "to travel", "t": "imperativo"},

            {"v": "correr", "a": "corramos", "s": "¡____ una milla antes de descansar!",
             "c": "¡Corramos una milla antes de descansar!", "p": "nosotros", "m": "to run", "t": "imperativo"},

            {"v": "preparar", "a": "preparen", "s": "¡____ todo antes de que lleguen los invitados!",
             "c": "¡Preparen todo antes de que lleguen los invitados!", "p": "ustedes", "m": "to prepare",
             "t": "imperativo"},

            {"v": "vivir", "a": "vive", "s": "¡____ el momento sin preocupaciones!",
             "c": "¡Vive el momento sin preocupaciones!", "p": "tú", "m": "to live", "t": "imperativo"},

            {"v": "organizar", "a": "organicemos", "s": "¡____ una reunión pronto!",
             "c": "¡Organicemos una reunión pronto!", "p": "nosotros", "m": "to organize", "t": "imperativo"},

            {"v": "comprar", "a": "compre", "s": "¡____ los boletos en línea!",
             "c": "¡Compre los boletos en línea!", "p": "usted", "m": "to buy", "t": "imperativo"},

            {"v": "descansar", "a": "descansa", "s": "¡____ un poco después del trabajo!",
             "c": "¡Descansa un poco después del trabajo!", "p": "tú", "m": "to rest", "t": "imperativo"},

            {"v": "escuchar", "a": "escuchen", "s": "¡____ con atención las instrucciones!",
             "c": "¡Escuchen con atención las instrucciones!", "p": "ustedes", "m": "to listen", "t": "imperativo"},

            {"v": "llamar", "a": "llame", "s": "¡____ al médico si el dolor continúa!",
             "c": "¡Llame al médico si el dolor continúa!", "p": "usted", "m": "to call", "t": "imperativo"},

            {"v": "escribir", "a": "escribamos", "s": "¡____ una carta de agradecimiento!",
             "c": "¡Escribamos una carta de agradecimiento!", "p": "nosotros", "m": "to write", "t": "imperativo"},

            {"v": "ayudar", "a": "ayuda", "s": "¡____ a tu hermano con la tarea!",
             "c": "¡Ayuda a tu hermano con la tarea!", "p": "tú", "m": "to help", "t": "imperativo"},

            {"v": "nadar", "a": "naden", "s": "¡____ con cuidado en el río!",
             "c": "¡Naden con cuidado en el río!", "p": "ustedes", "m": "to swim", "t": "imperativo"},

            {"v": "limpiar", "a": "limpie", "s": "¡____ su escritorio antes de salir!",
             "c": "¡Limpie su escritorio antes de salir!", "p": "usted", "m": "to clean", "t": "imperativo"},

            {"v": "caminar", "a": "caminemos", "s": "¡____ por la playa al atardecer!",
             "c": "¡Caminemos por la playa al atardecer!", "p": "nosotros", "m": "to walk", "t": "imperativo"},

            {"v": "bailar", "a": "baila", "s": "¡____ con alegría en la fiesta!",
             "c": "¡Baila con alegría en la fiesta!", "p": "tú", "m": "to dance", "t": "imperativo"}

        ]

        Progressive_Present = [
            {"v": "crecer", "a": "estoy creciendo", "s": "Yo _____ _________ rápidamente.",
             "c": "Yo estoy creciendo rápidamente.", "p": "yo", "m": "to grow", "t": "presente progresivo"},
            {"v": "tejer", "a": "estás tejiendo", "s": "Tú _____ _________ una bufanda.",
             "c": "Tú estás tejiendo una bufanda.", "p": "tú", "m": "to knit", "t": "presente progresivo"},
            {"v": "bailar", "a": "estoy bailando", "s": "Yo _____ _________ en la fiesta.",
             "c": "Yo estoy bailando en la fiesta.", "p": "yo", "m": "to dance", "t": "presente progresivo"},
            {"v": "esquiar", "a": "estás esquiando", "s": "Tú _____ __________ en los Alpes.",
             "c": "Tú estás esquiando en los Alpes.", "p": "tú", "m": "to ski", "t": "presente progresivo"},
            {"v": "cazar", "a": "están cazando", "s": "Ellos _____ __________ en el bosque.",
             "c": "Ellos están cazando en el bosque.", "p": "ellos", "m": "to hunt", "t": "presente progresivo"},
            {"v": "teclear", "a": "estoy tecleando", "s": "Yo _____ __________ un informe.",
             "c": "Yo estoy tecleando un informe.", "p": "yo", "m": "to type", "t": "presente progresivo"},
            {"v": "navegar", "a": "están navegando", "s": "Ellos _____ __________ por el mar.",
             "c": "Ellos están navegando por el mar.", "p": "ellos", "m": "to sail", "t": "presente progresivo"},
            {"v": "ensayar", "a": "estoy ensayando", "s": "Yo _____ __________ para la obra.",
             "c": "Nosotros estamos ensayando para la obra.", "p": "nosotros", "m": "to rehearse",
             "t": "presente progresivo"},
            {"v": "volar", "a": "está volando", "s": "El pájaro _____ __________ alto.",
             "c": "El pájaro está volando alto.", "p": "él", "m": "to fly", "t": "presente progresivo"},
            {"v": "patear", "a": "estás pateando", "s": "Tú _____ __________ la pelota.",
             "c": "Tú estás pateando la pelota.", "p": "tú", "m": "to kick", "t": "presente progresivo"},
            {"v": "tocar", "a": "estoy tocando", "s": "Yo _____ __________ la guitarra.",
             "c": "Yo estoy tocando la guitarra.", "p": "yo", "m": "to play (instrument)", "t": "presente progresivo"},
            {"v": "reír", "a": "estoy riendo", "s": "Yo ______ ______ de la película.",
             "c": "Yo estoy riendo de la película.", "p": "yo", "m": "to laugh", "t": "presente progresivo"},
            {"v": "crear", "a": "estás creando", "s": "Tú ______ ______ una nueva historia.",
             "c": "Tú estás creando una nueva historia.", "p": "tú", "m": "to create", "t": "presente progresivo"},
            {"v": "dar", "a": "está dando", "s": "Ella ______ ______ una conferencia.",
             "c": "Ella está dando una conferencia.", "p": "ella", "m": "to give", "t": "presente progresivo"},
            {"v": "leer", "a": "estamos leyendo", "s": "Nosotros ______ ______ el informe.",
             "c": "Nosotros estamos leyendo el informe.", "p": "nosotros", "m": "to read", "t": "presente progresivo"},
            {"v": "ir", "a": "están yendo", "s": "Ellos ______ ______ al cine.", "c": "Ellos están yendo al cine.",
             "p": "ellos", "m": "to go", "t": "presente progresivo"},
            {"v": "ver", "a": "estás viendo", "s": "Tú ______ ______ la televisión.",
             "c": "Tú estás viendo la televisión.", "p": "tú", "m": "to see", "t": "presente progresivo"},
            {"v": "caer", "a": "está cayendo", "s": "La taza ______ ______ de la mesa.",
             "c": "La taza está cayendo de la mesa.", "p": "ella", "m": "to fall", "t": "presente progresivo"},
            {"v": "oir", "a": "estoy oyendo", "s": "Yo ______ ______ la música.", "c": "Yo estoy oyendo la música.",
             "p": "yo", "m": "to hear", "t": "presente progresivo"},
            {"v": "huir", "a": "están huyendo", "s": "Los ladrones ______ ______ rápidamente.",
             "c": "Los ladrones están huyendo rápidamente.", "p": "ellos", "m": "to flee", "t": "presente progresivo"},
            {"v": "usar", "a": "estamos usando", "s": "Nosotros ______ ______ computadoras nuevas.",
             "c": "Nosotros estamos usando computadoras nuevas.", "p": "nosotros", "m": "to use", "t": "presente progresivo"}
        ]

        Progressive_Preterite = [
            {"v": "dar", "a": "estuve dando", "s": "Yo ______ ______ una presentación.",
             "c": "Yo estuve dando una presentación.", "p": "yo", "m": "to give", "t": "pretérito progresivo"},
            {"v": "ver", "a": "estuviste viendo", "s": "Tú ______ ______ una película.",
             "c": "Tú estuviste viendo una película.", "p": "tú", "m": "to see", "t": "pretérito progresivo"},
            {"v": "leer", "a": "estuvo leyendo", "s": "Ella ______ ______ un libro largo.",
             "c": "Ella estuvo leyendo un libro largo.", "p": "ella", "m": "to read", "t": "pretérito progresivo"},
            {"v": "ir", "a": "estuvimos yendo", "s": "Nosotros ______ ______ al mercado cada día.",
             "c": "Nosotros estuvimos yendo al mercado cada día.", "p": "nosotros", "m": "to go",
             "t": "pretérito progresivo"},
            {"v": "dar", "a": "estuvieron dando", "s": "Ellos ______ ______ regalos a los niños.",
             "c": "Ellos estuvieron dando regalos a los niños.", "p": "ellos", "m": "to give",
             "t": "pretérito progresivo"},
            {"v": "crear", "a": "estuve creando", "s": "Yo ______ ______ un nuevo personaje.",
             "c": "Yo estuve creando un nuevo personaje.", "p": "yo", "m": "to create", "t": "pretérito progresivo"},
            {"v": "reír", "a": "estuviste riendo", "s": "Tú ______ ______ mucho durante la obra.",
             "c": "Tú estuviste riendo mucho durante la obra.", "p": "tú", "m": "to laugh",
             "t": "pretérito progresivo"},
            {"v": "ver", "a": "estuvo viendo", "s": "Él ______ ______ las noticias.",
             "c": "Él estuvo viendo las noticias.", "p": "él", "m": "to see", "t": "pretérito progresivo"},
            {"v": "usar", "a": "estuvimos usando", "s": "Nosotros ______ ______ el nuevo software.",
             "c": "Nosotros estuvimos usando el nuevo software.", "p": "nosotros", "m": "to use",
             "t": "pretérito progresivo"},
            {"v": "leer", "a": "estuvo leyendo", "s": "Ella ______ ______ el informe médico.",
             "c": "Ella estuvo leyendo el informe médico.", "p": "ella", "m": "to read",
             "t": "pretérito progresivo"},
            {"v": "vivir", "a": "estuve viviendo", "s": "Yo ______ ______ en España por un mes.",
             "c": "Yo estuve viviendo en España por un mes.", "p": "yo", "m": "to live", "t": "pretérito progresivo"},
            {"v": "correr", "a": "estuve corriendo", "s": "Yo  ______ ______ en el parque.",
             "c": "Yo estuve corriendo en el parque.", "p": "yo", "m": "to run", "t": "pretérito progresivo"},
            {"v": "reír", "a": "estuvo riendo", "s": "Ella ______ ______ durante toda la película.",
             "c": "Ella estuvo riendo durante toda la película.", "p": "ella", "m": "to laugh",
             "t": "pretérito progresivo"},
            {"v": "dar", "a": "estuvimos dando", "s": "Nosotros ______ ______ explicaciones.",
             "c": "Nosotros estuvimos dando explicaciones.", "p": "nosotros", "m": "to give",
             "t": "pretérito progresivo"},
            {"v": "ir", "a": "estuvieron yendo", "s": "Ellos ______ ______ al gimnasio todos los días.",
             "c": "Ellos estuvieron yendo al gimnasio todos los días.", "p": "ellos", "m": "to go",
             "t": "pretérito progresivo"}
        ]

        Progressive_Imperfect = [
            {"v": "dar", "a": "estaba dando", "s": "Yo ______ ______ una explicación clara.",
             "c": "Yo estaba dando una explicación clara.", "p": "yo", "m": "to give", "t": "progresivo imperfecto"},
            {"v": "leer", "a": "estabas leyendo", "s": "Tú ______ ______ una novela romántica.",
             "c": "Tú estabas leyendo una novela romántica.", "p": "tú", "m": "to read", "t": "progresivo imperfecto"},
            {"v": "ver", "a": "estaba viendo", "s": "Él ______ ______ la televisión.",
             "c": "Él estaba viendo la televisión.", "p": "él", "m": "to see", "t": "progresivo imperfecto"},
            {"v": "ir", "a": "estábamos yendo", "s": "Nosotros ______ ______ al teatro cada semana.",
             "c": "Nosotros estábamos yendo al teatro cada semana.", "p": "nosotros", "m": "to go",
             "t": "progresivo imperfecto"},
            {"v": "reír", "a": "estaban riendo", "s": "Ellos ______ ______ durante la obra.",
             "c": "Ellos estaban riendo durante la obra.", "p": "ellos", "m": "to laugh", "t": "progresivo imperfecto"},
            {"v": "crear", "a": "estaba creando", "s": "Yo ______ ______ un nuevo diseño.",
             "c": "Yo estaba creando un nuevo diseño.", "p": "yo", "m": "to create", "t": "progresivo imperfecto"},
            {"v": "vivir", "a": "estabas viviendo", "s": "Tú ______ ______ con tus abuelos.",
             "c": "Tú estabas viviendo con tus abuelos.", "p": "tú", "m": "to live", "t": "progresivo imperfecto"},
            {"v": "usar", "a": "estaba usando", "s": "Ella ______ ______ el diccionario.",
             "c": "Ella estaba usando el diccionario.", "p": "ella", "m": "to use", "t": "progresivo imperfecto"},
            {"v": "leer", "a": "estaba leyendo", "s": "Yo ______ ______ sobre historia.",
             "c": "Yo estaba leyendo sobre historia.", "p": "yo", "m": "to read",
             "t": "progresivo imperfecto"},
            {"v": "ver", "a": "estaban viendo", "s": "Ellos ______ ______ los resultados.",
             "c": "Ellos estaban viendo los resultados.", "p": "ellos", "m": "to see", "t": "progresivo imperfecto"},
            {"v": "dar", "a": "estaba dando", "s": "Yo ______ ______ una clase.", "c": "Yo estaba dando una clase.",
             "p": "yo", "m": "to give", "t": "progresivo imperfecto"},
            {"v": "ir", "a": "estabas yendo", "s": "Tú ______ ______ al médico.", "c": "Tú estabas yendo al médico.",
             "p": "tú", "m": "to go", "t": "progresivo imperfecto"},
            {"v": "reír", "a": "estaba riendo", "s": "Él ______ ______ sin parar.", "c": "Él estaba riendo sin parar.",
             "p": "él", "m": "to laugh", "t": "progresivo imperfecto"},
            {"v": "correr", "a": "estaba corriendo", "s": "Ella ______ ______ en la pista.",
             "c": "Ella estaba corriendo en la pista.", "p": "ella", "m": "to run",
             "t": "progresivo imperfecto"},
            {"v": "usar", "a": "estaban usando", "s": "Ellos ______ ______ el programa nuevo.",
             "c": "Ellos estaban usando el programa nuevo.", "p": "ellos", "m": "to use", "t": "progresivo imperfecto"}
        ]

        Progressive_Future = [
            {"v": "leer", "a": "estaré leyendo", "s": "Yo ______ ______ cuando llegues.",
             "c": "Yo estaré leyendo cuando llegues.", "p": "yo", "m": "to read", "t": "progresivo futuro"},
            {"v": "ver", "a": "estarás viendo", "s": "Tú ______ ______ la película esta noche.",
             "c": "Tú estarás viendo la película esta noche.", "p": "tú", "m": "to see", "t": "progresivo futuro"},
            {"v": "dar", "a": "estará dando", "s": "Él ______ ______ un discurso importante.",
             "c": "Él estará dando un discurso importante.", "p": "él", "m": "to give", "t": "progresivo futuro"},
            {"v": "usar", "a": "estaremos usando", "s": "Nosotros ______ ______ el nuevo software.",
             "c": "Nosotros estaremos usando el nuevo software.", "p": "nosotros", "m": "to use",
             "t": "progresivo futuro"},
            {"v": "ver", "a": "estarán viendo", "s": "Ellos ______ ______ la presentación.",
             "c": "Ellos estarán viendo la presentación.", "p": "ellos", "m": "to see", "t": "progresivo futuro"},
            {"v": "ir", "a": "estaré yendo", "s": "Yo ______ ______ al médico a esa hora.",
             "c": "Yo estaré yendo al médico a esa hora.", "p": "yo", "m": "to go", "t": "progresivo futuro"},
            {"v": "leer", "a": "estarás leyendo", "s": "Tú ______ ______ el informe final.",
             "c": "Tú estarás leyendo el informe final.", "p": "tú", "m": "to read", "t": "progresivo futuro"},
            {"v": "crear", "a": "estará creando", "s": "Ella ______ ______ un nuevo diseño.",
             "c": "Ella estará creando un nuevo diseño.", "p": "ella", "m": "to create", "t": "progresivo futuro"},
            {"v": "vivir", "a": "estaré viviendo", "s": "Yo ______ ______ en España.",
             "c": "Yo estaré viviendo en España.", "p": "yo", "m": "to live", "t": "progresivo futuro"},
            {"v": "usar", "a": "estarán usando", "s": "Ellas ______ ______ los datos nuevos.",
             "c": "Ellas estarán usando los datos nuevos.", "p": "ellas", "m": "to use", "t": "progresivo futuro"},
            {"v": "dar", "a": "estaré dando", "s": "Yo ______ ______ clases de cocina.",
             "c": "Yo estaré dando clases de cocina.", "p": "yo", "m": "to give", "t": "progresivo futuro"},
            {"v": "ir", "a": "estarás yendo", "s": "Tú ______ ______ a la conferencia.",
             "c": "Tú estarás yendo a la conferencia.", "p": "tú", "m": "to go", "t": "progresivo futuro"},
            {"v": "ver", "a": "estará viendo", "s": "Él ______ ______ el partido final.",
             "c": "Él estará viendo el partido final.", "p": "él", "m": "to see", "t": "progresivo futuro"},
            {"v": "correr", "a": "estará corriendo", "s": "Ella ______ ______ por el parque.",
             "c": "Ella estará corriendo por el parque.", "p": "ella", "m": "to run",
             "t": "progresivo futuro"},
            {"v": "reír", "a": "estarán riendo", "s": "Ellos ______ ______ toda la noche.",
             "c": "Ellos estarán riendo toda la noche.", "p": "ellos", "m": "to laugh", "t": "progresivo futuro"}
        ]

        Progressive_Conditional = [
            {"v": "leer", "a": "estaría leyendo", "s": "Yo ______ ______ el libro si tuviera tiempo.",
             "c": "Yo estaría leyendo el libro si tuviera tiempo.", "p": "yo", "m": "to read",
             "t": "progresivo condicional"},
            {"v": "ver", "a": "estarías viendo", "s": "Tú ______ ______ una película ahora.",
             "c": "Tú estarías viendo una película ahora.", "p": "tú", "m": "to watch", "t": "progresivo condicional"},
            {"v": "ir", "a": "estaría yendo", "s": "Él ______ ______ al médico si pudiera.",
             "c": "Él estaría yendo al médico si pudiera.", "p": "él", "m": "to go", "t": "progresivo condicional"},
            {"v": "dar", "a": "estaríamos dando", "s": "Nosotros ______ ______ una presentación hoy.",
             "c": "Nosotros estaríamos dando una presentación hoy.", "p": "nosotros", "m": "to give",
             "t": "progresivo condicional"},
            {"v": "ver", "a": "estarían viendo", "s": "Ellos ______ ______ la obra de teatro.",
             "c": "Ellos estarían viendo la obra de teatro.", "p": "ellos", "m": "to see",
             "t": "progresivo condicional"},
            {"v": "leer", "a": "estarías leyendo", "s": "Tú ______ ______ más si tuvieras tiempo.",
             "c": "Tú estarías leyendo más si tuvieras tiempo.", "p": "tú", "m": "to read",
             "t": "progresivo condicional"},
            {"v": "ir", "a": "estarían yendo", "s": "Ustedes ______ ______ al evento.",
             "c": "Ustedes estarían yendo al evento.", "p": "ustedes", "m": "to go", "t": "progresivo condicional"},
            {"v": "dar", "a": "estaría dando", "s": "Yo ______ ______ más si me lo pidieras.",
             "c": "Yo estaría dando más si me lo pidieras.", "p": "yo", "m": "to give", "t": "progresivo condicional"},
            {"v": "usar", "a": "estarían usando", "s": "Ellos ______ ______ el programa nuevo.",
             "c": "Ellos estarían usando el programa nuevo.", "p": "ellos", "m": "to use",
             "t": "progresivo condicional"},
            {"v": "ver", "a": "estarías viendo", "s": "Tú ______ ______ el documental.",
             "c": "Tú estarías viendo el documental.", "p": "tú", "m": "to see", "t": "progresivo condicional"},
            {"v": "leer", "a": "estarían leyendo", "s": "Ellas ______ ______ el informe.",
             "c": "Ellas estarían leyendo el informe.", "p": "ellas", "m": "to read", "t": "progresivo condicional"},
            {"v": "ir", "a": "estaría yendo", "s": "Yo ______ ______ a la fiesta.",
             "c": "Yo estaría yendo a la fiesta.", "p": "yo", "m": "to go",
             "t": "progresivo condicional"},
            {"v": "reír", "a": "estarían riendo", "s": "Ellos ______ ______ si entendieran la broma.",
             "c": "Ellos estarían riendo si entendieran la broma.", "p": "ellos", "m": "to laugh",
             "t": "progresivo condicional"},
            {"v": "dar", "a": "estarías dando", "s": "Tú ______ ______ una opinión clara.",
             "c": "Tú estarías dando una opinión clara.", "p": "tú", "m": "to give", "t": "progresivo condicional"},
            {"v": "ver", "a": "estaría viendo", "s": "Él ______ ______ el video contigo.",
             "c": "Él estaría viendo el video contigo.", "p": "él", "m": "to see", "t": "progresivo condicional"},
            {"v": "leer", "a": "estarías leyendo", "s": "Tú ______ ______ en voz alta.",
             "c": "Tú estarías leyendo en voz alta.", "p": "tú", "m": "to read",
             "t": "progresivo condicional"},
            {"v": "ir", "a": "estaría yendo", "s": "Ella ______ ______ contigo si pudiera.",
             "c": "Ella estaría yendo contigo si pudiera.", "p": "ella", "m": "to go", "t": "progresivo condicional"},
            {"v": "ver", "a": "estarían viendo", "s": "Ustedes ______ ______ el partido.",
             "c": "Ustedes estarían viendo el partido.", "p": "ustedes", "m": "to watch",
             "t": "progresivo condicional"},
            {"v": "dar", "a": "estaríamos dando", "s": "Nosotros ______ ______ más ayuda.",
             "c": "Nosotros estaríamos dando más ayuda.", "p": "nosotros", "m": "to give",
             "t": "progresivo condicional"},
            {"v": "reír", "a": "estaría riendo", "s": "Yo ______ ______ de tu chiste.",
             "c": "Yo estaría riendo de tu chiste.", "p": "yo", "m": "to laugh", "t": "progresivo condicional"}
        ]


        Perfect_Present = [
            {"v": "seguir", "a": "he seguido", "s": "Yo _____ ______ las instrucciones.",
             "c": "Yo he seguido las instrucciones.", "p": "yo", "m": "to follow", "t": "presente perfecto"},
            {"v": "doblar", "a": "has doblado", "s": "Tú ______ ______ la esquina equivocada.",
             "c": "Tú has doblado la esquina equivocada.", "p": "tú", "m": "to turn", "t": "presente perfecto"},
            {"v": "vivir", "a": "ha vivido", "s": "Ella ______ ______ en tres países.",
             "c": "Ella ha vivido en tres países.", "p": "ella", "m": "to live", "t": "presente perfecto"},
            {"v": "abrir", "a": "hemos abierto", "s": "Nosotros ______ ______ la tienda temprano.",
             "c": "Nosotros hemos abierto la tienda temprano.", "p": "nosotros", "m": "to open",
             "t": "presente perfecto"},
            {"v": "pintar", "a": "han pintado", "s": "Ellos ______ ______ toda la casa.",
             "c": "Ellos han pintado toda la casa.", "p": "ellos", "m": "to paint", "t": "presente perfecto"},
            {"v": "completar", "a": "he completado", "s": "Yo ______ ______ el formulario.",
             "c": "Yo he completado el formulario.", "p": "yo", "m": "to complete", "t": "presente perfecto"},
            {"v": "subir", "a": "has subido", "s": "Tú ______ ______ la montaña dos veces.",
             "c": "Tú has subido la montaña dos veces.", "p": "tú", "m": "to climb", "t": "presente perfecto"},
            {"v": "decidir", "a": "ha decidido", "s": "Él ______ ______ no ir al viaje.",
             "c": "Él ha decidido no ir al viaje.", "p": "él", "m": "to decide", "t": "presente perfecto"},
            {"v": "organizar", "a": "hemos organizado", "s": "Nosotros ______ ______ la reunión.",
             "c": "Nosotros hemos organizado la reunión.", "p": "nosotros", "m": "to organize",
             "t": "presente perfecto"},
            {"v": "romper", "a": "han roto", "s": "Ellas ______ ______ el vaso sin querer.",
             "c": "Ellas han roto el vaso sin querer.", "p": "ellas", "m": "to break", "t": "presente perfecto"},
            {"v": "crear", "a": "he creado", "s": "Yo ______ ______ una nueva cuenta.",
             "c": "Yo he creado una nueva cuenta.", "p": "yo", "m": "to create", "t": "presente perfecto"},
            {"v": "esconder", "a": "has escondido", "s": "Tú ______ ______ el regalo muy bien.",
             "c": "Tú has escondido el regalo muy bien.", "p": "tú", "m": "to hide", "t": "presente perfecto"},
            {"v": "leer", "a": "ha leído", "s": "Mi hermana ______ ______ todos los libros.",
             "c": "Mi hermana ha leído todos los libros.", "p": "ella", "m": "to read", "t": "presente perfecto"},
            {"v": "terminar", "a": "hemos terminado", "s": "Nosotros ______ ______ el proyecto.",
             "c": "Nosotros hemos terminado el proyecto.", "p": "nosotros", "m": "to finish",
             "t": "presente perfecto"},
            {"v": "visitar", "a": "han visitado", "s": "Mis padres ______ ______ muchas ciudades.",
             "c": "Mis padres han visitado muchas ciudades.", "p": "ellos", "m": "to visit", "t": "presente perfecto"},
            {"v": "proponer", "a": "he propuesto", "s": "Yo ______ ______ una solución diferente.",
             "c": "Yo he propuesto una solución diferente.", "p": "yo", "m": "to propose", "t": "presente perfecto"},
            {"v": "resolver", "a": "has resuelto", "s": "¿Tú ______ ______ el problema de matemáticas?",
             "c": "¿Tú has resuelto el problema de matemáticas?", "p": "tú", "m": "to resolve",
             "t": "presente perfecto"},
            {"v": "exigir", "a": "ha exigido", "s": "El cliente ______ ______ un reembolso inmediato.",
             "c": "El cliente ha exigido un reembolso inmediato.", "p": "él", "m": "to demand",
             "t": "presente perfecto"},
            {"v": "traducir", "a": "hemos traducido", "s": "Nosotros ______ ______ el artículo al inglés.",
             "c": "Nosotros hemos traducido el artículo al inglés.", "p": "nosotros", "m": "to translate",
             "t": "presente perfecto"},
            {"v": "mentir", "a": "han mentido", "s": "Ellos ______ ______ sobre lo que ocurrió.",
             "c": "Ellos han mentido sobre lo que ocurrió.", "p": "ellos", "m": "to lie", "t": "presente perfecto"},
            {"v": "incluir", "a": "he incluido", "s": "Yo ______ ______ todos los datos necesarios.",
             "c": "Yo he incluido todos los datos necesarios.", "p": "yo", "m": "to include", "t": "presente perfecto"},
            {"v": "cubrir", "a": "has cubierto", "s": "Tú ______ ______ todos los temas del curso.",
             "c": "Tú has cubierto todos los temas del curso.", "p": "tú", "m": "to cover", "t": "presente perfecto"},
            {"v": "predecir", "a": "ha predicho", "s": "El científico ______ ______ el resultado correctamente.",
             "c": "El científico ha predicho el resultado correctamente.", "p": "él", "m": "to predict",
             "t": "presente perfecto"},
            {"v": "elegir", "a": "hemos elegido", "s": "Nosotros ______ ______ al mejor candidato.",
             "c": "Nosotros hemos elegido al mejor candidato.", "p": "nosotros", "m": "to choose",
             "t": "presente perfecto"},
            {"v": "advertir", "a": "han advertido", "s": "Los expertos ______ ______ del riesgo.",
             "c": "Los expertos han advertido del riesgo.", "p": "ellos", "m": "to warn", "t": "presente perfecto"},
            {"v": "sugerir", "a": "he sugerido", "s": "Yo ______ ______ cambiar la estrategia.",
             "c": "Yo he sugerido cambiar la estrategia.", "p": "yo", "m": "to suggest", "t": "presente perfecto"},
            {"v": "invertir", "a": "has invertido", "s": "¿Tú ______ ______ en criptomonedas?",
             "c": "¿Tú has invertido en criptomonedas?", "p": "tú", "m": "to invest", "t": "presente perfecto"},
            {"v": "construir", "a": "ha construido", "s": "La empresa ______ ______ varios puentes nuevos.",
             "c": "La empresa ha construido varios puentes nuevos.", "p": "ella", "m": "to build",
             "t": "presente perfecto"},
            {"v": "prevenir", "a": "hemos prevenido", "s": "Nosotros ______ ______ un accidente grave.",
             "c": "Nosotros hemos prevenido un accidente grave.", "p": "nosotros", "m": "to prevent",
             "t": "presente perfecto"},
            {"v": "apoyar", "a": "han apoyado", "s": "Los ciudadanos ______ ______ la nueva ley.",
             "c": "Los ciudadanos han apoyado la nueva ley.", "p": "ellos", "m": "to support", "t": "presente perfecto"},
            {"v": "viajar", "a": "he viajado", "s": "Yo ______ ______ a muchos países.",
             "c": "Yo he viajado a muchos países.", "p": "yo", "m": "to travel", "t": "presente perfecto"},
            {"v": "ver", "a": "has visto", "s": "Tú ______ ______ esa película antes.",
             "c": "Tú has visto esa película antes.", "p": "tú", "m": "to see", "t": "presente perfecto"},
            {"v": "trabajar", "a": "ha trabajado", "s": "Mi madre ______ ______ en esa empresa por años.",
             "c": "Mi madre ha trabajado en esa empresa por años.", "p": "ella", "m": "to work",
             "t": "presente perfecto"},
            {"v": "descubrir", "a": "han descubierto", "s": "Ellas ______ ______ un nuevo restaurante.",
             "c": "Ellas han descubierto un nuevo restaurante.", "p": "ellas", "m": "to discover",
             "t": "presente perfecto"},
            {"v": "escribir", "a": "han escrito", "s": "Ellos ______ ______ muchos artículos.",
             "c": "Ellos han escrito muchos artículos.", "p": "ellos", "m": "to write", "t": "presente perfecto"},
            {"v": "cerrar", "a": "he cerrado", "s": "Yo ______ ______ la puerta con llave.",
             "c": "Yo he cerrado la puerta con llave.", "p": "yo", "m": "to close", "t": "presente perfecto"},
            {"v": "comer", "a": "has comido", "s": "¿Tú ______ ______ ya?", "c": "¿Tú has comido ya?", "p": "tú",
             "m": "to eat", "t": "presente perfecto"},
            {"v": "lograr", "a": "ha logrado", "s": "Ella ______ ______ terminar el proyecto a tiempo.",
             "c": "Ella ha logrado terminar el proyecto a tiempo.", "p": "ella", "m": "to achieve",
             "t": "presente perfecto"},
            {"v": "llenar", "a": "hemos llenado", "s": "Nosotros ______ ______ todos los formularios.",
             "c": "Nosotros hemos llenado todos los formularios.", "p": "nosotros", "m": "to fill out",
             "t": "presente perfecto"},
            {"v": "romper", "a": "han roto", "s": "Mis primos ______ ______ el florero.",
             "c": "Mis primos han roto el florero.", "p": "ellos", "m": "to break", "t": "presente perfecto"},
            {"v": "asistir", "a": "he asistido", "s": "Yo ______ ______ a todas las clases.",
             "c": "Yo he asistido a todas las clases.", "p": "yo", "m": "to attend", "t": "presente perfecto"},
            {"v": "leer", "a": "has leído", "s": "Tú ______ ______ el capítulo cinco, ¿verdad?",
             "c": "Tú has leído el capítulo cinco, ¿verdad?", "p": "tú", "m": "to read", "t": "presente perfecto"},
            {"v": "abrir", "a": "ha abierto", "s": "Él ______ ______ la tienda temprano hoy.",
             "c": "Él ha abierto la tienda temprano hoy.", "p": "él", "m": "to open", "t": "presente perfecto"},
            {"v": "cambiar", "a": "hemos cambiado", "s": "Nosotros ______ ______ de planes.",
             "c": "Nosotros hemos cambiado de planes.", "p": "nosotros", "m": "to change", "t": "presente perfecto"},
            {"v": "vender", "a": "han vendido", "s": "Ellos ______ ______ su coche viejo.",
             "c": "Ellos han vendido su coche viejo.", "p": "ellos", "m": "to sell", "t": "presente perfecto"},
            {"v": "suponer", "a": "he supuesto", "s": "Yo ______ ______ que llegarías tarde.",
             "c": "Yo he supuesto que llegarías tarde.", "p": "yo", "m": "to suppose", "t": "presente perfecto"},
            {"v": "entregar", "a": "has entregado", "s": "¿Tú ______ ______ el informe al jefe?",
             "c": "¿Tú has entregado el informe al jefe?", "p": "tú", "m": "to turn in", "t": "presente perfecto"},
            {"v": "bautizar", "a": "ha bautizado", "s": "El sacerdote ______ ______ al niño esta mañana.",
             "c": "El sacerdote ha bautizado al niño esta mañana.", "p": "él", "m": "to baptize",
             "t": "presente perfecto"},
            {"v": "imprimir", "a": "hemos impreso", "s": "Nosotros ______ ______ las copias necesarias.",
             "c": "Nosotros hemos impreso las copias necesarias.", "p": "nosotros", "m": "to print",
             "t": "presente perfecto"},
            {"v": "temer", "a": "han temido", "s": "Ellos ______ ______ lo peor durante la tormenta.",
             "c": "Ellos han temido lo peor durante la tormenta.", "p": "ellos", "m": "to fear",
             "t": "presente perfecto"},
            {"v": "detener", "a": "he detenido", "s": "Yo ______ ______ el experimento a tiempo.",
             "c": "Yo he detenido el experimento a tiempo.", "p": "yo", "m": "to stop/arrest",
             "t": "presente perfecto"},
            {"v": "grabar", "a": "has grabado", "s": "¿Tú ______ ______ la canción ya?",
             "c": "¿Tú has grabado la canción ya?", "p": "tú", "m": "to record", "t": "presente perfecto"},
            {"v": "proteger", "a": "ha protegido", "s": "El guardia ______ ______ al presidente.",
             "c": "El guardia ha protegido al presidente.", "p": "él", "m": "to protect", "t": "presente perfecto"},
            {"v": "cultivar", "a": "hemos cultivado", "s": "Nosotros ______ ______ tomates orgánicos.",
             "c": "Nosotros hemos cultivado tomates orgánicos.", "p": "nosotros", "m": "to cultivate",
             "t": "presente perfecto"},
            {"v": "ocultar", "a": "han ocultado", "s": "Ellos ______ ______ la evidencia del crimen.",
             "c": "Ellos han ocultado la evidencia del crimen.", "p": "ellos", "m": "to hide",
             "t": "presente perfecto"},
            {"v": "romper", "a": "he roto", "s": "Yo ______ ______ la lámpara por accidente.",
             "c": "Yo he roto la lámpara por accidente.", "p": "yo", "m": "to break", "t": "presente perfecto"},
            {"v": "explorar", "a": "has explorado", "s": "¿Tú ______ ______ el bosque esta semana?",
             "c": "¿Tú has explorado el bosque esta semana?", "p": "tú", "m": "to explore", "t": "presente perfecto"},
            {"v": "adivinar", "a": "ha adivinado", "s": "Ella ______ ______ la respuesta correcta.",
             "c": "Ella ha adivinado la respuesta correcta.", "p": "ella", "m": "to guess", "t": "presente perfecto"},
            {"v": "hundir", "a": "hemos hundido", "s": "Nosotros ______ ______ el barco enemigo.",
             "c": "Nosotros hemos hundido el barco enemigo.", "p": "nosotros", "m": "to sink",
             "t": "presente perfecto"},
            {"v": "envejecer", "a": "han envejecido", "s": "Ellos ______ ______ con gracia.",
             "c": "Ellos han envejecido con gracia.", "p": "ellos", "m": "to age", "t": "presente perfecto"},
            {"v": "hacer", "a": "he hecho", "s": "Yo ______ ______ todo lo que pude.",
             "c": "Yo he hecho todo lo que pude.", "p": "yo", "m": "to do/make", "t": "presente perfecto"},
            {"v": "abrir", "a": "has abierto", "s": "¿Tú ______ ______ la ventana?", "c": "¿Tú has abierto la ventana?",
             "p": "tú", "m": "to open", "t": "presente perfecto"},
            {"v": "escribir", "a": "ha escrito", "s": "Él ______ ______ una carta larga.",
             "c": "Él ha escrito una carta larga.", "p": "él", "m": "to write", "t": "presente perfecto"},
            {"v": "morir", "a": "ha muerto", "s": "La planta ______ ______ por falta de agua.",
             "c": "La planta ha muerto por falta de agua.", "p": "ella", "m": "to die", "t": "presente perfecto"},
            {"v": "romper", "a": "hemos roto", "s": "Nosotros ______ ______ el espejo accidentalmente.",
             "c": "Nosotros hemos roto el espejo accidentalmente.", "p": "nosotros", "m": "to break",
             "t": "presente perfecto"},
            {"v": "volver", "a": "han vuelto", "s": "Ellos ______ ______ tarde del trabajo.",
             "c": "Ellos han vuelto tarde del trabajo.", "p": "ellos", "m": "to return", "t": "presente perfecto"},
            {"v": "resolver", "a": "he resuelto", "s": "Yo ______ ______ el problema de matemáticas.",
             "c": "Yo he resuelto el problema de matemáticas.", "p": "yo", "m": "to resolve", "t": "presente perfecto"},
            {"v": "ver", "a": "has visto", "s": "¿Tú ______ ______ esa película?", "c": "¿Tú has visto esa película?",
             "p": "tú", "m": "to see", "t": "presente perfecto"},
            {"v": "decir", "a": "ha dicho", "s": "Mi hermana ______ ______ la verdad.",
             "c": "Mi hermana ha dicho la verdad.", "p": "ella", "m": "to say", "t": "presente perfecto"},
            {"v": "poner", "a": "hemos puesto", "s": "Nosotros ______ ______ la mesa.",
             "c": "Nosotros hemos puesto la mesa.", "p": "nosotros", "m": "to put/place", "t": "presente perfecto"},
            {"v": "cubrir", "a": "han cubierto", "s": "Ellos ______ ______ el pastel con glaseado.",
             "c": "Ellos han cubierto el pastel con glaseado.", "p": "ellos", "m": "to cover",
             "t": "presente perfecto"},
            {"v": "devolver", "a": "he devuelto", "s": "Yo ______ ______ el libro a la biblioteca.",
             "c": "Yo he devuelto el libro a la biblioteca.", "p": "yo", "m": "to return (something)",
             "t": "presente perfecto"},
            {"v": "freír", "a": "has frito", "s": "¿Tú ______ ______ los huevos ya?",
             "c": "¿Tú has frito los huevos ya?", "p": "tú", "m": "to fry", "t": "presente perfecto"},
            {"v": "descubrir", "a": "ha descubierto", "s": "El científico ______ ______ una nueva fórmula.",
             "c": "El científico ha descubierto una nueva fórmula.", "p": "él", "m": "to discover",
             "t": "presente perfecto"},
            {"v": "imprimir", "a": "hemos impreso", "s": "Nosotros ______ ______ las invitaciones.",
             "c": "Nosotros hemos impreso las invitaciones.", "p": "nosotros", "m": "to print",
             "t": "presente perfecto"},
            {"v": "componer", "a": "han compuesto", "s": "Ellos ______ ______ una canción hermosa.",
             "c": "Ellos han compuesto una canción hermosa.", "p": "ellos", "m": "to compose",
             "t": "presente perfecto"},
            {"v": "prever", "a": "he previsto", "s": "Yo ______ ______ este resultado desde el principio.",
             "c": "Yo he previsto este resultado desde el principio.", "p": "yo", "m": "to foresee",
             "t": "presente perfecto"},
            {"v": "deshacer", "a": "has deshecho", "s": "¿Tú ______ ______ el nudo?", "c": "¿Tú has deshecho el nudo?",
             "p": "tú", "m": "to undo", "t": "presente perfecto"},
            {"v": "suponer", "a": "ha supuesto", "s": "Él ______ ______ que llegaríamos temprano.",
             "c": "Él ha supuesto que llegaríamos temprano.", "p": "él", "m": "to suppose", "t": "presente perfecto"},
            {"v": "posponer", "a": "han pospuesto", "s": "Ellos ______ ______ la reunión hasta mañana.",
             "c": "Ellos han pospuesto la reunión hasta mañana.", "p": "ellos", "m": "to postpone",
             "t": "presente perfecto"}
        ]

        Perfect_Past = [
            {"v": "ver", "a": "había visto", "s": "Él ya ______ ______ la película antes de que llegáramos.",
             "c": "Él ya había visto la película antes de que llegáramos.", "p": "él", "m": "to see",
             "t": "pasado perfecto"},
            {"v": "decidir", "a": "habían decidido", "s": "Ellos ______ ______ irse temprano.",
             "c": "Ellos habían decidido irse temprano.", "p": "ellos", "m": "to decide",
             "t": "pasado perfecto"},
            {"v": "terminar", "a": "habías terminado", "s": "¿Tú ______ ______ la tarea antes de salir?",
             "c": "¿Tú habías terminado la tarea antes de salir?", "p": "tú", "m": "to finish", "t": "pasado perfecto"},
            {"v": "abrir", "a": "había abierto", "s": "El técnico ya ______ ______ el dispositivo.",
             "c": "El técnico ya había abierto el dispositivo.", "p": "él", "m": "to open", "t": "pasado perfecto"},
            {"v": "leer", "a": "habían leído", "s": "Ellos ______ ______ todos los documentos antes de firmar.",
             "c": "Ellos habían leído todos los documentos antes de firmar.", "p": "ellos", "m": "to read",
             "t": "pasado perfecto"},
            {"v": "vivir", "a": "habías vivido", "s": "Tú ______ ______ en Francia antes de mudarte aquí.",
             "c": "Tú habías vivido en Francia antes de mudarte aquí.", "p": "tú", "m": "to live",
             "t": "pasado perfecto"},
            {"v": "romper", "a": "habíamos roto", "s": "Nosotros ______ ______ la ventana por accidente.",
             "c": "Nosotros habíamos roto la ventana por accidente.", "p": "nosotros", "m": "to break",
             "t": "pasado perfecto"},
            {"v": "construir", "a": "había construido", "s": "Ella ya ______ ______ la casa cuando la visitamos.",
             "c": "Ella ya habían construido la casa cuando la visitamos.", "p": "ella", "m": "to build",
             "t": "pasado perfecto"},
            {"v": "resolver", "a": "había resuelto", "s": "El ingeniero ya ______ ______ el problema técnico.",
             "c": "El ingeniero ya había resuelto el problema técnico.", "p": "él", "m": "to solve",
             "t": "pasado perfecto"},
            {"v": "llegar", "a": "habías llegado", "s": "Tú ya ______ ______ cuando comenzó la reunión.",
             "c": "Tú ya habías llegado cuando comenzó la reunión.", "p": "tú", "m": "to arrive",
             "t": "pasado perfecto"},
            {"v": "poner", "a": "había puesto", "s": "Yo ya ______ ______ la mesa antes de que llegaras.",
             "c": "Yo ya había puesto la mesa antes de que llegaras.", "p": "yo", "m": "to put/place",
             "t": "pasado perfecto"},
            {"v": "escribir", "a": "habíamos escrito", "s": "Nosotros ______ ______ el informe con anticipación.",
             "c": "Nosotros habíamos escrito el informe con anticipación.", "p": "nosotros", "m": "to write",
             "t": "pasado perfecto"},
            {"v": "cubrir", "a": "habían cubierto", "s": "Ellos ______ ______ todos los temas del curso.",
             "c": "Ellos habían cubierto todos los temas del curso.", "p": "ellos", "m": "to cover",
             "t": "pasado perfecto"},
            {"v": "comprar", "a": "había comprado", "s": "Mi madre ya ______ ______ los boletos.",
             "c": "Mi madre ya había comprado los boletos.", "p": "ella", "m": "to buy", "t": "pasado perfecto"},
            {"v": "decir", "a": "habías dicho", "s": "Tú ya me ______ ______ la verdad antes.",
             "c": "Tú ya me habías dicho la verdad antes.", "p": "tú", "m": "to say", "t": "pasado perfecto"},
            {"v": "traer", "a": "habíamos traído", "s": "Nosotros ______ ______ los documentos necesarios.",
             "c": "Nosotros habíamos traído los documentos necesarios.", "p": "nosotros", "m": "to bring",
             "t": "pasado perfecto"},
            {"v": "ver", "a": "habían visto", "s": "Ellos ya ______ ______ esa serie.",
             "c": "Ellos ya habían visto esa serie.", "p": "ellos", "m": "to see", "t": "pasado perfecto"},
            {"v": "servir", "a": "había servido", "s": "El camarero ya ______ ______ el postre.",
             "c": "El camarero ya había servido el postre.", "p": "él", "m": "to serve", "t": "pasado perfecto"},
            {"v": "subir", "a": "habías subido", "s": "¿Tú ya ______ ______ al tren?",
             "c": "¿Tú ya habías subido al tren?", "p": "tú", "m": "to get on/climb", "t": "pasado perfecto"},
            {"v": "cambiar", "a": "había cambiado", "s": "Ella ______ ______ de opinión antes de la reunión.",
             "c": "Ella había cambiado de opinión antes de la reunión.", "p": "ella", "m": "to change",
             "t": "pasado perfecto"}
        ]

        Perfect_Future = [
            {"v": "hacer", "a": "habré hecho", "s": "Yo ______ ______ mi tarea antes de salir.",
             "c": "Yo habré hecho mi tarea antes de salir.", "p": "yo", "m": "to do/make", "t": "futuro perfecto"},
            {"v": "ver", "a": "habrás visto", "s": "Tú ______ ______ la película para entonces.",
             "c": "Tú habrás visto la película para entonces.", "p": "tú", "m": "to see", "t": "futuro perfecto"},
            {"v": "leer", "a": "habrá leído", "s": "Él ______ ______ el libro antes de la clase.",
             "c": "Él habrá leído el libro antes de la clase.", "p": "él", "m": "to read", "t": "futuro perfecto"},
            {"v": "romper", "a": "habremos roto", "s": "Nosotros ______ ______ el récord.",
             "c": "Nosotros habremos roto el récord.", "p": "nosotros", "m": "to break", "t": "futuro perfecto"},
            {"v": "decir", "a": "habrán dicho", "s": "Ellos ______ ______ la verdad.",
             "c": "Ellos habrán dicho la verdad.", "p": "ellos", "m": "to say", "t": "futuro perfecto"},
            {"v": "poner", "a": "habré puesto", "s": "Yo ______ ______ la mesa antes de comer.",
             "c": "Yo habré puesto la mesa antes de comer.", "p": "yo", "m": "to put", "t": "futuro perfecto"},
            {"v": "abrir", "a": "habrás abierto", "s": "Tú ______ ______ el correo electrónico.",
             "c": "Tú habrás abierto el correo electrónico.", "p": "tú", "m": "to open", "t": "futuro perfecto"},
            {"v": "volver", "a": "habrá vuelto", "s": "Ella ______ ______ de su viaje.",
             "c": "Ella habrá vuelto de su viaje.", "p": "ella", "m": "to return", "t": "futuro perfecto"},
            {"v": "cubrir", "a": "habrán cubierto", "s": "Ellas ______ ______ todos los temas.",
             "c": "Ellas habremos cubierto todos los temas.", "p": "ellas", "m": "to cover",
             "t": "futuro perfecto"},
            {"v": "morir", "a": "habrán muerto", "s": "Las flores ______ ______ por el frío.",
             "c": "Las flores habrán muerto por el frío.", "p": "ellas", "m": "to die", "t": "futuro perfecto"},
            {"v": "resolver", "a": "habré resuelto", "s": "Yo ______ ______ el problema antes de irme.",
             "c": "Yo habré resuelto el problema antes de irme.", "p": "yo", "m": "to solve", "t": "futuro perfecto"},
            {"v": "traer", "a": "habrás traído", "s": "Tú ______ ______ el regalo a la fiesta.",
             "c": "Tú habrás traído el regalo a la fiesta.", "p": "tú", "m": "to bring", "t": "futuro perfecto"},
            {"v": "comprar", "a": "habrá comprado", "s": "Usted ______ ______ un coche nuevo.",
             "c": "Usted habrá comprado un coche nuevo.", "p": "usted", "m": "to buy", "t": "futuro perfecto"},
            {"v": "subir", "a": "habremos subido", "s": "Nosotros ______ ______ al tren a tiempo.",
             "c": "Nosotros habremos subido al tren a tiempo.", "p": "nosotros", "m": "to go up",
             "t": "futuro perfecto"},
            {"v": "bailar", "a": "habrán bailado", "s": "Ellos ______ ______ toda la noche.",
             "c": "Ellos habrán bailado toda la noche.", "p": "ellos", "m": "to dance", "t": "futuro perfecto"},
            {"v": "correr", "a": "habré corrido", "s": "Yo ______ ______ cinco kilómetros.",
             "c": "Yo habré corrido cinco kilómetros.", "p": "yo", "m": "to run", "t": "futuro perfecto"},
            {"v": "aprender", "a": "habrás aprendido", "s": "Tú ______ ______ mucho en el curso.",
             "c": "Tú habrás aprendido mucho en el curso.", "p": "tú", "m": "to learn", "t": "futuro perfecto"},
            {"v": "viajar", "a": "habrá viajado", "s": "Ella ______ ______ por todo el mundo.",
             "c": "Ella habrá viajado por todo el mundo.", "p": "ella", "m": "to travel", "t": "futuro perfecto"},
            {"v": "pintar", "a": "habremos pintado", "s": "Nosotros ______ ______ la casa para entonces.",
             "c": "Nosotros habremos pintado la casa para entonces.", "p": "nosotros", "m": "to paint",
             "t": "futuro perfecto"},
            {"v": "comer", "a": "habrán comido", "s": "Ellos ______ ______ antes de llegar.",
             "c": "Ellos habrán comido antes de llegar.", "p": "ellos", "m": "to eat", "t": "futuro perfecto"}

        ]

        Perfect_Conditional = [
            {"v": "hacer", "a": "habría hecho", "s": "Yo ______ ______ el trabajo.", "c": "Yo habría hecho el trabajo.",
             "p": "yo", "m": "to do/make", "t": "condicional perfecto"},
            {"v": "ver", "a": "habrías visto", "s": "Tú ______ ______ el error.", "c": "Tú habrías visto el error.",
             "p": "tú", "m": "to see", "t": "condicional perfecto"},
            {"v": "romper", "a": "habríamos roto", "s": "Nosotros ______ ______ el vaso.", "c": "Nosotros habríamos roto el vaso.",
             "p": "nosotros", "m": "to break", "t": "condicional perfecto"},
            {"v": "leer", "a": "habría leído", "s": "Ella ______ ______ el libro.", "c": "Ella habría leído el libro.",
             "p": "ella", "m": "to read", "t": "condicional perfecto"},
            {"v": "decir", "a": "habrías dicho", "s": "Tú ______ ______ la verdad.", "c": "Tú habrías dicho la verdad.",
             "p": "tú", "m": "to say", "t": "condicional perfecto"},
            {"v": "poner", "a": "habríamos puesto", "s": "Nosotros ______ ______ la mesa.", "c": "Nosotros habríamos puesto la mesa.",
             "p": "nosotros", "m": "to put", "t": "condicional perfecto"},

            {"v": "volver", "a": "habrían vuelto", "s": "Ellos ______ ______ pronto.",
             "c": "Ellos habrían vuelto pronto.", "p": "ellos", "m": "to return", "t": "condicional perfecto"},
            {"v": "cubrir", "a": "habrían cubierto", "s": "Ellas ______ ______ la mesa.",
             "c": "Ellas habrían cubierto la mesa.", "p": "ellas", "m": "to cover", "t": "condicional perfecto"},
            {"v": "morir", "a": "habría muerto", "s": "Yo ______ ______ de risa.", "c": "Yo habría muerto de risa.",
             "p": "yo", "m": "to die", "t": "condicional perfecto"},
            {"v": "resolver", "a": "habrías resuelto", "s": "Tú ______ ______ el caso.",
             "c": "Tú habrías resuelto el caso.", "p": "tú", "m": "to solve", "t": "condicional perfecto"},
            {"v": "traer", "a": "habría traído", "s": "Ella ______ ______ el libro.",
             "c": "Ella habría traído el libro.", "p": "ella", "m": "to bring", "t": "condicional perfecto"},

            {"v": "subir", "a": "habrían subido", "s": "Ellos ______ ______ la colina.",
             "c": "Ellos habrían subido la colina.", "p": "ellos", "m": "to go up", "t": "condicional perfecto"},
            {"v": "bailar", "a": "habrían bailado", "s": "Ellas ______ ______ en la fiesta.",
             "c": "Ellas habrían bailado en la fiesta.", "p": "ellas", "m": "to dance", "t": "condicional perfecto"},
            {"v": "correr", "a": "habría corrido", "s": "Yo ______ ______ más rápido.",
             "c": "Yo habría corrido más rápido.", "p": "yo", "m": "to run", "t": "condicional perfecto"},
            {"v": "ser", "a": "habrías sido", "s": "Tú ______ ______ feliz allí.", "c": "Tú habrías sido feliz allí.",
             "p": "tú", "m": "to be", "t": "condicional perfecto"},
            {"v": "viajar", "a": "habrían viajado", "s": "Ellos ______ ______ a España.",
             "c": "Ellos habrían viajado a España.", "p": "ellos", "m": "to travel", "t": "condicional perfecto"},
            {"v": "dar", "a": "habríamos dado", "s": "Nosotros ______ ______ ayuda.",
             "c": "Nosotros habríamos dado ayuda.", "p": "nosotros", "m": "to give", "t": "condicional perfecto"},
            {"v": "comer", "a": "habrían comido", "s": "Ellas ______ ______ antes.", "c": "Ellas habrían comido antes.",
             "p": "ellas", "m": "to eat", "t": "condicional perfecto"}

        ]

        Perfect_Subjunctive_Present = [
            {"v": "trabajar", "a": "haya trabajado", "s": "Es posible que ella ______ ______ mucho hoy.",
             "c": "Es posible que ella haya trabajado mucho hoy.", "p": "ella", "m": "to work",
             "t": "presente subjuntivo perfecto"},
            {"v": "leer", "a": "hayas leído", "s": "Dudo que tú ______ ______ el informe.",
             "c": "Dudo que tú hayas leído el informe.", "p": "tú", "m": "to read",
             "t": "presente subjuntivo perfecto"},
            {"v": "comer", "a": "haya comido", "s": "No creo que él ______ ______ toda la pizza.",
             "c": "No creo que él haya comido toda la pizza.", "p": "él", "m": "to eat",
             "t": "presente subjuntivo perfecto"},
            {"v": "vivir", "a": "hayamos vivido", "s": "Es bueno que nosotros ______ ______ aquí tanto tiempo.",
             "c": "Es bueno que nosotros hayamos vivido aquí tanto tiempo.", "p": "nosotros", "m": "to live",
             "t": "presente subjuntivo perfecto"},
            {"v": "viajar", "a": "hayan viajado", "s": "Me alegra que ellos ______ ______ a Europa.",
             "c": "Me alegra que ellos hayan viajado a Europa.", "p": "ellos", "m": "to travel",
             "t": "presente subjuntivo perfecto"},
            {"v": "decidir", "a": "haya decidido", "s": "No pienso que ella ______ ______ todavía.",
             "c": "No pienso que ella haya decidido todavía.", "p": "ella", "m": "to decide",
             "t": "presente subjuntivo perfecto"},
            {"v": "hacer", "a": "haya hecho", "s": "Dudo que él ______ ______ su parte.",
             "c": "Dudo que él haya hecho su parte.", "p": "él", "m": "to do/make",
             "t": "presente subjuntivo perfecto"},
            {"v": "preparar", "a": "hayas preparado", "s": "Es probable que tú ______ ______ el desayuno.",
             "c": "Es probable que tú hayas preparado el desayuno.", "p": "tú", "m": "to prepare",
             "t": "presente subjuntivo perfecto"},
            {"v": "ver", "a": "hayan visto", "s": "No creo que ellos ______ ______ el accidente.",
             "c": "No creo que ellos hayan visto el accidente.", "p": "ellos", "m": "to see",
             "t": "presente subjuntivo perfecto"},
            {"v": "comprar", "a": "hayamos comprado", "s": "Me alegra que nosotros ______ ______ lo necesario.",
             "c": "Me alegra que nosotros hayamos comprado lo necesario.", "p": "nosotros", "m": "to buy",
             "t": "presente subjuntivo perfecto"},
            {"v": "recibir", "a": "haya recibido", "s": "Es bueno que él ______ ______ el premio.",
             "c": "Es bueno que él haya recibido el premio.", "p": "él", "m": "to receive",
             "t": "presente subjuntivo perfecto"},
            {"v": "abrir", "a": "hayas abierto", "s": "No pienso que tú ______ ______ el sobre.",
             "c": "No pienso que tú hayas abierto el sobre.", "p": "tú", "m": "to open",
             "t": "presente subjuntivo perfecto"},
            {"v": "llamar", "a": "haya llamado", "s": "Dudo que ella ______ ______ a tiempo.",
             "c": "Dudo que ella haya llamado a tiempo.", "p": "ella", "m": "to call",
             "t": "presente subjuntivo perfecto"},
            {"v": "pintar", "a": "hayamos pintado", "s": "Me alegra que nosotros ______ ______ la casa.",
             "c": "Me alegra que nosotros hayamos pintado la casa.", "p": "nosotros", "m": "to paint",
             "t": "presente subjuntivo perfecto"},
            {"v": "romper", "a": "hayan roto", "s": "Es posible que ellos ______ ______ el cristal.",
             "c": "Es posible que ellos hayan roto el cristal.", "p": "ellos", "m": "to break",
             "t": "presente subjuntivo perfecto"}

        ]

        Perfect_Subjunctive_Past = [
            {"v": "ver", "a": "hubiera visto", "s": "Si él ______ ______ el error, lo habría corregido.",
             "c": "Si él hubiera visto el error, lo habría corregido.", "p": "él", "m": "to see",
             "t": "pasado subjuntivo perfecto"},

            {"v": "dar", "a": "hubiéramos dado", "s": "Si nosotros ______ ______ más tiempo, habríamos ganado.",
             "c": "Si nosotros hubiéramos dado más tiempo, habríamos ganado.", "p": "nosotros", "m": "to give",
             "t": "pasado subjuntivo perfecto"},
            {"v": "hacer", "a": "hubieran hecho", "s": "Si ellos ______ ______ su tarea, tendrían buena nota.",
             "c": "Si ellos hubieran hecho su tarea, tendrían buena nota.", "p": "ellos", "m": "to do",
             "t": "pasado subjuntivo perfecto"},
            {"v": "leer", "a": "hubiera leído", "s": "Si ella ______ ______ el libro, sabría la historia.",
             "c": "Si ella hubiera leído el libro, sabría la historia.", "p": "ella", "m": "to read",
             "t": "pasado subjuntivo perfecto"},
            {"v": "romper", "a": "hubiéramos roto", "s": "Si tú ______ ______ el vidrio, lo sabríamos.",
             "c": "Si tú hubieras roto el vidrio, lo sabríamos.", "p": "tú", "m": "to break",
             "t": "pasado subjuntivo perfecto"},
            {"v": "abrir", "a": "hubiera abierto", "s": "Si él ______ ______ la caja, vería el regalo.",
             "c": "Si él hubiera abierto la caja, vería el regalo.", "p": "él", "m": "to open",
             "t": "pasado subjuntivo perfecto"},
            {"v": "poner", "a": "hubieran puesto", "s": "Si ellos ______ ______ la mesa, comeríamos ya.",
             "c": "Si ellos hubieran puesto la mesa, comeríamos ya.", "p": "ellos", "m": "to put",
             "t": "pasado subjuntivo perfecto"},
            {"v": "salir", "a": "hubiera salido", "s": "Si él ______ ______ antes, habría llegado a tiempo.",
             "c": "Si él hubiera salido antes, habría llegado a tiempo.", "p": "él", "m": "to leave",
             "t": "pasado subjuntivo perfecto"},
            {"v": "decir", "a": "hubieras dicho", "s": "Si tú ______ ______ eso, te habría creído.",
             "c": "Si tú hubieras dicho eso, te habría creído.", "p": "tú", "m": "to say",
             "t": "pasado subjuntivo perfecto"},
            {"v": "vivir", "a": "hubieran vivido", "s": "Si ustedes ______ ______ allí, conoceríamos más.",
             "c": "Si ustedes hubieran vivido allí, conoceríamos más.", "p": "ustedes", "m": "to live",
             "t": "pasado subjuntivo perfecto"},
            {"v": "correr", "a": "hubieran corrido", "s": "Si ellos ______ ______ más rápido, habrían ganado.",
             "c": "Si ellos hubieran corrido más rápido, habrían ganado.", "p": "ellos", "m": "to run",
             "t": "pasado subjuntivo perfecto"},
            {"v": "ir", "a": "hubiéramos ido", "s": "Si nosotros ______ ______ al cine, lo habríamos visto.",
             "c": "Si nosotros hubiéramos ido al cine, lo habrías visto.", "p": "nosotros", "m": "to go",
             "t": "pasado subjuntivo perfecto"},
            {"v": "beber", "a": "hubiera bebido", "s": "Si ella ______ ______ agua, no estaría cansada.",
             "c": "Si ella hubiera bebido agua, no estaría cansada.", "p": "ella", "m": "to drink",
             "t": "pasado subjuntivo perfecto"},
            {"v": "pedir", "a": "hubieras pedido", "s": "Si tú ______ ______ ayuda, te habríamos apoyado.",
             "c": "Si tú hubieras pedido ayuda, te habríamos apoyado.", "p": "tú", "m": "to ask for",
             "t": "pasado subjuntivo perfecto"},
            {"v": "subir", "a": "hubiera subido", "s": "Si él ______ ______ antes, ya estaría arriba.",
             "c": "Si él hubiera subido antes, ya estaría arriba.", "p": "él", "m": "to go up",
             "t": "pasado subjuntivo perfecto"}


        ]

        Perfect_Subjunctive_Future = [
            {"v": "ver", "a": "hubiere visto", "s": "Cuando él ______ ______ el resultado, avisará.",
             "c": "Cuando él hubiere visto el resultado, avisará.", "p": "él", "m": "to see",
             "t": "futuro subjuntivo perfecto"},
            {"v": "ir", "a": "hubieres ido", "s": "Si tú ______ ______ al mercado, ya tendrás lo que buscas.",
             "c": "Si tú hubieres ido al mercado, ya tendrás lo que buscas.", "p": "tú", "m": "to go",
             "t": "futuro subjuntivo perfecto"},
            {"v": "dar", "a": "hubiéremos dado", "s": "Si nosotros ______ ______ el aviso, todo será más fácil.",
             "c": "Si nosotros hubiéremos dado el aviso, todo será más fácil.", "p": "nosotros", "m": "to give",
             "t": "futuro subjuntivo perfecto"},
            {"v": "hacer", "a": "hubieren hecho", "s": "Cuando ellos ______ ______ el trabajo, descansarán.",
             "c": "Cuando ellos hubieren hecho el trabajo, descansarán.", "p": "ellos", "m": "to do",
             "t": "futuro subjuntivo perfecto"},
            {"v": "leer", "a": "hubiéremos leído", "s": "Cuando todos nosotros ______ ______ el libro, lo discutiré.",
             "c": "Cuando todos nosotros hubiéremos leído el libro, lo discutiré.", "p": "nosotros", "m": "to read",
             "t": "futuro subjuntivo perfecto"},
            {"v": "romper", "a": "hubieres roto", "s": "Si tú ______ ______ la regla, recibirás castigo.",
             "c": "Si tú hubieres roto la regla, recibirás castigo.", "p": "tú", "m": "to break",
             "t": "futuro subjuntivo perfecto"},
            {"v": "poner", "a": "hubieren puesto", "s": "Cuando ellos ______ ______ las sillas, empezará el evento.",
             "c": "Cuando ellos hubieren puesto las sillas, empezará el evento.", "p": "ellos", "m": "to put",
             "t": "futuro subjuntivo perfecto"},
            {"v": "salir", "a": "hubiere salido", "s": "Cuando él ______ ______, avisará por mensaje.",
             "c": "Cuando él hubiere salido, avisará por mensaje.", "p": "él", "m": "to leave",
             "t": "futuro subjuntivo perfecto"},
            {"v": "decir", "a": "hubieres dicho", "s": "Si tú ______ ______ la verdad, te creerán.",
             "c": "Si tú hubieres dicho la verdad, te creerán.", "p": "tú", "m": "to say",
             "t": "futuro subjuntivo perfecto"},
            {"v": "correr", "a": "hubieren corrido", "s": "Cuando ellos ______ ______ bastante, descansarán.",
             "c": "Cuando ellos hubieren corrido bastante, descansarán.", "p": "ellos", "m": "to run",
             "t": "futuro subjuntivo perfecto"},
            {"v": "beber", "a": "hubiere bebido", "s": "Cuando ella ______ ______ su café, se irá.",
             "c": "Cuando ella hubiere bebido su café, se irá.", "p": "ella", "m": "to drink",
             "t": "futuro subjuntivo perfecto"},
            {"v": "pedir", "a": "hubieres pedido", "s": "Si tú ______ ______ ayuda, te apoyarán.",
             "c": "Si tú hubieres pedido ayuda, te apoyarán.", "p": "tú", "m": "to ask for",
             "t": "futuro subjuntivo perfecto"},
            {"v": "subir", "a": "hubiere subido", "s": "Cuando él ______ ______, empezará la reunión.",
             "c": "Cuando él hubiere subido, empezará la reunión.", "p": "él", "m": "to go up",
             "t": "futuro subjuntivo perfecto"}
        ]




        Object_Pronouns_and_Reflexives = [
            {"v": "escribir", "a": "lo", "s": "Yo escribo un ensayo. -> Yo __ escribo.", "c": "Yo escribo un ensayo. -> Yo lo escribo.",
              "m": "to write", "t": "pronombres de objeto"},
            {"v": "regalar", "a": "te", "s": "Regalamos un premio a tí. -> __ regalamos un premio.",
             "c": "Regalamos un premio a tí. -> Te regalamos un premio.",
             "m": "to gift/award", "t": "pronombres de objeto"},
            {"v": "regalar", "a": "lo", "s": "Regalamos un premio a tí. -> __ regalamos a tí.",
             "c": "Regalamos un premio a tí. -> Lo regalamos a tí.",
             "m": "to gift/award", "t": "pronombres de objeto"},
            {"v": "dar", "a": "se la", "s": "Carla da una bicicleta a su prima. -> Carla __ __ da.",
             "c": "Carla da una bicicleta a su prima. -> Carla se la da",
             "m": "to give", "t": "pronombres de objeto"},

            {"v": "comprar", "a": "lo", "s": "Él compra un coche. -> Él __ compra.",
             "c": "Él compra un coche. -> Él lo compra.", "m": "to buy", "t": "pronombres de objeto"},
            {"v": "prestar", "a": "me", "s": "Tú prestas dinero a mí. -> Tú __ prestas dinero.",
             "c": "Tú prestas dinero a mí. -> Tú me prestas dinero.", "m": "to lend", "t": "pronombres de objeto"},
            {"v": "mostrar", "a": "te", "s": "Yo muestro el dibujo a ti. -> Yo __ muestro el dibujo.",
             "c": "Yo muestro el dibujo a ti. -> Yo te muestro el dibujo.", "m": "to show",
             "t": "pronombres de objeto"},
            {"v": "vender", "a": "se la", "s": "Luis vende una casa a sus amigos. -> Luis __ __ vende.",
             "c": "Luis vende una casa a sus amigos. -> Luis se la vende.", "m": "to sell",
             "t": "pronombres de objeto"},
            {"v": "decir", "a": "nos", "s": "Ella dice la verdad a nosotros. -> Ella __ dice la verdad.",
             "c": "Ella dice la verdad a nosotros. -> Ella nos dice la verdad.", "m": "to say",
             "t": "pronombres de objeto"},
            {"v": "traer", "a": "te", "s": "Yo traigo comida a ti. -> Yo __ traigo comida.",
             "c": "Yo traigo comida a ti. -> Yo te traigo comida.", "m": "to bring", "t": "pronombres de objeto"},
            {"v": "enviar", "a": "se lo", "s": "Marcos envía un correo a su jefe. -> Marcos __ __ envía.",
             "c": "Marcos envía un correo a su jefe. -> Marcos se lo envía.", "m": "to send",
             "t": "pronombres de objeto"},
            {"v": "explicar", "a": "me",
             "s": "El profesor explica la lección a mí. -> El profesor __ explica la lección.",
             "c": "El profesor explica la lección a mí. -> El profesor me explica la lección.", "m": "to explain",
             "t": "pronombres de objeto"},
            {"v": "entregar", "a": "nos lo", "s": "Tú entregas el informe a nosotros. -> Tú __ __ entregas.",
             "c": "Tú entregas el informe a nosotros. -> Tú nos lo entregas.", "m": "to hand in",
             "t": "pronombres de objeto"},
            {"v": "dar", "a": "te", "s": "Yo doy el libro a ti. -> Yo __ doy el libro.",
             "c": "Yo doy el libro a ti. -> Yo te doy el libro.", "m": "to give", "t": "pronombres de objeto"},
            {"v": "hacer", "a": "lo", "s": "Ellos hacen un favor. -> Ellos __ hacen.",
             "c": "Ellos hacen un favor. -> Ellos lo hacen.", "m": "to do/make", "t": "pronombres de objeto"},
            {"v": "ofrecer", "a": "se lo",
             "s": "El camarero ofrece un menú a la señora. -> El camarero __ __ ofrece.",
             "c": "El camarero ofrece un menú a la señora. -> El camarero se lo ofrece.", "m": "to offer",
             "t": "pronombres de objeto"},
            {"v": "enviar", "a": "te", "s": "Yo envío un mensaje a ti. -> Yo __ envío un mensaje.",
             "c": "Yo envío un mensaje a ti. -> Yo te envío un mensaje.", "m": "to send",
             "t": "pronombres de objeto"},
            {"v": "devolver", "a": "nos",
             "s": "Ellos devuelven el dinero a nosotros. -> Ellos __ devuelven el dinero.",
             "c": "Ellos devuelven el dinero a nosotros. -> Ellos nos devuelven el dinero.",
             "m": "to return (give back)", "t": "pronombres de objeto"},
            {"v": "leer", "a": "se lo", "s": "María lee el libro a su hijo. -> María __ __ lee.",
             "c": "María lee el libro a su hijo. -> María se lo lee.", "m": "to read", "t": "pronombres de objeto"},
            {"v": "mostrar", "a": "le", "s": "Mostramos el mapa al turista. -> __ mostramos el mapa.",
             "c": "Mostramos el mapa al turista. -> Le mostramos el mapa.", "m": "to show",
             "t": "pronombres de objeto"},
            {"v": "mandar", "a": "le", "s": "Mando flores a mi madre. -> __ mando flores.",
             "c": "Mando flores a mi madre. -> Le mando flores.", "m": "to send", "t": "pronombres de objeto"},
            {"v": "explicar", "a": "le", "s": "Explicas el ejercicio a Pedro. -> __ explicas el ejercicio.",
             "c": "Explicas el ejercicio a Pedro. -> Le explicas el ejercicio.", "m": "to explain",
             "t": "pronombres de objeto"},
            {"v": "regalar", "a": "le", "s": "Regalamos un libro a Sofía. -> __ regalamos un libro.",
             "c": "Regalamos un libro a Sofía. -> Le regalamos un libro.", "m": "to give as a gift",
             "t": "pronombres de objeto"},
            {"v": "traer", "a": "le", "s": "Traigo el café a Roberto. -> __ traigo el café.",
             "c": "Traigo el café a Roberto. -> Le traigo el café.", "m": "to bring", "t": "pronombres de objeto"},
            {"v": "ver", "a": "los", "s": "Veo a mis amigos en el parque. -> __ veo en el parque.",
             "c": "Veo a mis amigos en el parque. -> Los veo en el parque.", "m": "to see",
             "t": "pronombres de objeto"},
            {"v": "buscar", "a": "los", "s": "Buscamos los libros perdidos. -> __ buscamos.",
             "c": "Buscamos los libros perdidos. -> Los buscamos.", "m": "to look for", "t": "pronombres de objeto"},
            {"v": "encontrar", "a": "los", "s": "Encuentro los zapatos. -> __ encuentro.",
             "c": "Encuentro los zapatos. -> Los encuentro.", "m": "to find", "t": "pronombres de objeto"},
            {"v": "guardar", "a": "los", "s": "Guarda los papeles en la caja. -> __ guarda en la caja.",
             "c": "Guarda los papeles en la caja. -> Los guarda en la caja.", "m": "to store",
             "t": "pronombres de objeto"},
            {"v": "traer", "a": "los", "s": "Traemos los instrumentos. -> __ traemos.",
             "c": "Traemos los instrumentos. -> Los traemos.", "m": "to bring", "t": "pronombres de objeto"},
            {"v": "ver", "a": "las", "s": "Veo a mis amigas en clase. -> __ veo en clase.",
             "c": "Veo a mis amigas en clase. -> Las veo en clase.", "m": "to see", "t": "pronombres de objeto"},
            {"v": "guardar", "a": "las", "s": "Guardamos las llaves. -> __ guardamos.",
             "c": "Guardamos las llaves. -> Las guardamos.", "m": "to store", "t": "pronombres de objeto"},
            {"v": "traer", "a": "las", "s": "Traemos las mochilas. -> __ traemos.",
             "c": "Traemos las mochilas. -> Las traemos.", "m": "to bring", "t": "pronombres de objeto"},
            {"v": "encontrar", "a": "las", "s": "Encuentro las gafas. -> __ encuentro.",
             "c": "Encuentro las gafas. -> Las encuentro.", "m": "to find", "t": "pronombres de objeto"},
            {"v": "buscar", "a": "las", "s": "Buscas las tareas. -> __ buscas.",
             "c": "Buscas las tareas. -> Las buscas.", "m": "to look for", "t": "pronombres de objeto"},
            {"v": "admirar", "a": "lo", "s": "Admiro el arte moderno. -> __ admiro.",
             "c": "Admiro el arte moderno. -> Lo admiro.", "m": "to admire", "t": "pronombres de objeto"},
            {"v": "proveer", "a": "les", "s": "Proveemos recursos a los estudiantes. -> __ proveemos recursos.",
             "c": "Proveemos recursos a los estudiantes. -> Les proveemos recursos.", "m": "to provide",
             "t": "pronombres de objeto"},
            {"v": "traducir", "a": "la", "s": "Traduzco la carta. -> __ traduzco.",
             "c": "Traduzco la carta. -> La traduzco.", "m": "to translate", "t": "pronombres de objeto"},
            {"v": "recomendar", "a": "te", "s": "Recomiendo un libro a ti. -> __ recomiendo un libro.",
             "c": "Recomiendo un libro a ti. -> Te recomiendo un libro.", "m": "to recommend",
             "t": "pronombres de objeto"},
            {"v": "otorgar", "a": "se lo", "s": "Otorgan el premio a Carla. -> __ __ otorgan.",
             "c": "Otorgan el premio a Carla. -> Se lo otorgan.", "m": "to grant", "t": "pronombres de objeto"},
            {"v": "detallar", "a": "las", "s": "Detallan las instrucciones. -> __ detallan.",
             "c": "Detallan las instrucciones. -> Las detallan.", "m": "to detail", "t": "pronombres de objeto"},
            {"v": "explicar", "a": "le", "s": "Explicamos el concepto a ella. -> __ explicamos el concepto.",
             "c": "Explicamos el concepto a ella. -> Le explicamos el concepto.", "m": "to explain",
             "t": "pronombres de objeto"},
            {"v": "entregar", "a": "se las", "s": "Entregan las llaves a Juan. -> __ __ entregan.",
             "c": "Entregan las llaves a Juan. -> Se las entregan.", "m": "to hand over", "t": "pronombres de objeto"},
            {"v": "confesar", "a": "me", "s": "Confieso mis errores a mí mismo. -> __ confieso mis errores.",
             "c": "Confieso mis errores a mí mismo. -> Me confieso mis errores.", "m": "to confess",
             "t": "pronombres de objeto"},
            {"v": "acercar", "a": "nos", "s": "Acercan los documentos a nosotros. -> __ acercan los documentos.",
             "c": "Acercan los documentos a nosotros. -> Nos acercan los documentos.", "m": "to bring closer",
             "t": "pronombres de objeto"},




            {"v": "mandar", "a": "mándamelo", "s": "¡Manda el libro a mí! -> ¡_________!",
             "c": "¡Manda el libro a mí! -> ¡Mándamelo!", "t": "pronombres de objeto"},
            {"v": "decir", "a": "dígale", "s": "¡Diga la verdad a ella! -> ¡______ la verdad!",
             "c": "¡Diga la verdad a ella! -> ¡Dígale la verdad!", "t": "pronombres de objeto"},
            {"v": "decir", "a": "dígala", "s": "¡Diga la verdad a ella! -> ¡______ a ella!",
             "c": "¡Diga la verdad a ella! -> ¡______ a ella!", "t": "pronombres de objeto"},
            {"v": "dar", "a": "dámelo", "s": "¡Da el libro a mí! -> ¡_________!", "c": "¡Da el libro a mí! -> ¡Dámelo!",
             "t": "pronombres de objeto"},
            {"v": "llevar", "a": "llévaselas", "s": "¡Lleva las llaves a ellas! -> ¡_________!",
             "c": "¡Lleva las llaves a ellas! -> ¡Llévaselas!", "t": "pronombres de objeto"},
            {"v": "traer", "a": "tráemelo", "s": "¡Trae el paquete a mí! -> ¡_________!",
             "c": "¡Trae el paquete a mí! -> ¡Tráemelo!", "t": "pronombres de objeto"},
            {"v": "comprar", "a": "cómpreselo", "s": "¡Compre un regalo para él! -> ¡_________!",
             "c": "¡Compre un regalo para él! -> ¡Cómpreselo!", "t": "pronombres de objeto"},
            {"v": "enviar", "a": "envíamela", "s": "¡Envía la carta a mí! -> ¡_________!",
             "c": "¡Envía la carta a mí! -> ¡Envíamela!", "t": "pronombres de objeto"},
            {"v": "mostrar", "a": "muéstramelo", "s": "¡Muestra el informe a mí! -> ¡_________!",
             "c": "¡Muestra el informe a mí! -> ¡Muéstramelo!", "t": "pronombres de objeto"},
            {"v": "prestar", "a": "préstamelo", "s": "¡Presta el coche a mí! -> ¡_________!",
             "c": "¡Presta el coche a mí! -> ¡Préstamelo!", "t": "pronombres de objeto"},
            {"v": "vender", "a": "véndeselo", "s": "¡Vende el coche a Juan! -> ¡_________!",
             "c": "¡Vende el coche a Juan! -> ¡Véndeselo!", "t": "pronombres de objeto"},
            {"v": "explicar", "a": "explícamelo", "s": "¡Explica el problema a mí! -> ¡_________!",
             "c": "¡Explica el problema a mí! -> ¡Explícamelo!", "t": "pronombres de objeto"},
            {"v": "regalar", "a": "regálamelo", "s": "¡Regala el reloj a mí! -> ¡_________!",
             "c": "¡Regala el reloj a mí! -> ¡Regálamelo!", "t": "pronombres de objeto"},
            {"v": "contar", "a": "cuéntamelo", "s": "¡Cuenta el secreto a mí! -> ¡_________!",
             "c": "¡Cuenta el secreto a mí! -> ¡Cuéntamelo!", "t": "pronombres de objeto"},
            {"v": "dejar", "a": "déjaselo", "s": "¡Deja el documento a él! -> ¡_________!",
             "c": "¡Deja el documento a él! -> ¡Déjaselo!", "t": "pronombres de objeto"},
            {"v": "mandar", "a": "mándaselo", "s": "¡Manda el mensaje a ellos! -> ¡_________!",
             "c": "¡Manda el mensaje a ellos! -> ¡Mándaselo!", "t": "pronombres de objeto"},
            {"v": "entregar", "a": "entrégamela", "s": "¡Entrega la tarea a mí! -> ¡_________!",
             "c": "¡Entrega la tarea a mí! -> ¡Entrégamela!", "t": "pronombres de objeto"},
            {"v": "sacar", "a": "sácala", "s": "¡Saca la basura! -> ¡_________!", "c": "¡Saca la basura! -> ¡Sácala!",
             "t": "pronombres de objeto"},
            {"v": "adjuntar", "a": "adjúntamela", "s": "¡Adjunta la foto a mí! -> ¡_________!",
             "c": "¡Adjunta la foto a mí! -> ¡Adjúntamela!", "t": "pronombres de objeto"},
            {"v": "preparar", "a": "prepáraselo", "s": "¡Prepara el informe para él! -> ¡_________!",
             "c": "¡Prepara el informe para él! -> ¡Prepáraselo!", "t": "pronombres de objeto"},
            {"v": "construir", "a": "constrúyemelo", "s": "¡Construye un puente para mí! -> ¡_________!",
             "c": "¡Construye un puente para mí! -> ¡Constrúyemelo!", "t": "pronombres de objeto"},
            {"v": "entregar", "a": "entrégaselas", "s": "¡Entrega las llaves a ellas! -> ¡_________!",
             "c": "¡Entrega las llaves a ellas! -> ¡Entrégaselas!", "t": "pronombres de objeto"},
            {"v": "confirmar", "a": "confírmamelo", "s": "¡Confirma el dato a mí! -> ¡_________!",
             "c": "¡Confirma el dato a mí! -> ¡Confírmamelo!", "t": "pronombres de objeto"},
            {"v": "recordar", "a": "recuérdaselo", "s": "¡Recuerda el evento a él! -> ¡_________!",
             "c": "¡Recuerda el evento a él! -> ¡Recuérdaselo!", "t": "pronombres de objeto"},
            {"v": "encomendar", "a": "encomiéndamelo", "s": "¡Encomienda el trabajo a mí! -> ¡_________!",
             "c": "¡Encomienda el trabajo a mí! -> ¡Encomiéndamelo!", "t": "pronombres de objeto"},
            {"v": "devolver", "a": "devuélvesela", "s": "¡Devuelve la carta a ella! -> ¡_________!",
             "c": "¡Devuelve la carta a ella! -> ¡Devuélvesela!", "t": "pronombres de objeto"},
            {"v": "comunicar", "a": "comunícamelo", "s": "¡Comunica el mensaje a mí! -> ¡_________!",
             "c": "¡Comunica el mensaje a mí! -> ¡Comunícamelo!", "t": "pronombres de objeto"},
            {"v": "reservar", "a": "resérvamela", "s": "¡Reserva la mesa para mí! -> ¡_________!",
             "c": "¡Reserva la mesa para mí! -> ¡Resérvamela!", "t": "pronombres de objeto"},
            {"v": "mostrar", "a": "muéstraselo", "s": "¡Muestra el documento a él! -> ¡_________!",
             "c": "¡Muestra el documento a él! -> ¡Muéstraselo!", "t": "pronombres de objeto"},
            {"v": "ofrecer", "a": "ofréceselo", "s": "¡Ofrece el asiento a ella! -> ¡_________!",
             "c": "¡Ofrece el asiento a ella! -> ¡Ofréceselo!", "t": "pronombres de objeto"},
            {"v": "aplicar", "a": "aplícalo", "s": "¡Aplica el medicamento! -> ¡_________!",
             "c": "¡Aplica el medicamento! -> ¡Aplícalo!", "t": "pronombres de objeto"},
            {"v": "entregar", "a": "entrégamelo", "s": "¡Entrega el sobre a mí! -> ¡_________!",
             "c": "¡Entrega el sobre a mí! -> ¡Entrégamelo!", "t": "pronombres de objeto"},
            {"v": "expresar", "a": "exprésamelo", "s": "¡Expresa tu opinión a mí! -> ¡_________!",
             "c": "¡Expresa tu opinión a mí! -> ¡Exprésamelo!", "t": "pronombres de objeto"},

            {"v": "levantarse", "a": "me levanto", "s": "Cada mañana, yo __ ______ a las siete.",
             "c": "Cada mañana, yo me levanto a las siete.", "m": "to get up", "t": "reflexivos"},
            {"v": "acostarse", "a": "se acuesta", "s": "Ella __ _______ temprano durante la semana.",
             "c": "Ella se acuesta temprano durante la semana.", "m": "to go to bed", "t": "reflexivos"},

            {"v": "peinarse", "a": "nos peinamos", "s": "Antes de salir, nosotros __ __________ el cabello.",
             "c": "Antes de salir, nosotros nos peinamos el cabello.", "m": "to comb one's hair",
             "t": "reflexivos"},
            {"v": "vestirse", "a": "me visto", "s": "Siempre yo __ ______ antes del desayuno.",
             "c": "Siempre me visto antes del desayuno.", "m": "to get dressed", "t": "reflexivos"},
            {"v": "maquillarse", "a": "se maquilla", "s": "Lucía __ ________ antes de ir a la fiesta.",
             "c": "Lucía se maquilla antes de ir a la fiesta.", "m": "to put on makeup", "t": "reflexivos"},
            {"v": "despertarse", "a": "te despiertas", "s": "Cada día, tú __ __________ a las seis.",
             "c": "Cada día, tú te despiertas a las seis.", "m": "to wake up", "t": "reflexivos"},
            {"v": "ducharse", "a": "nos duchamos", "s": "Después de entrenar, nosotros __ __________.",
             "c": "Después de entrenar, nosotros nos duchamos.", "m": "to take a shower", "t": "reflexivos"},
            {"v": "quitarse", "a": "me quito", "s": "Al llegar a casa, yo __ _____ los zapatos.",
             "c": "Al llegar a casa, yo me quito los zapatos.", "m": "to take off (clothing)", "t": "reflexivos"},
            {"v": "relajarse", "a": "se relajan", "s": "En vacaciones, ellos __ _______ en la playa.",
             "c": "En vacaciones, ellos se relajan en la playa.", "m": "to relax", "t": "reflexivos"},
            {"v": "preocuparse", "a": "te preocupas", "s": "¿Por qué __ __________ tanto tú?",
             "c": "¿Por qué te preocupas tanto tú?", "m": "to worry", "t": "reflexivos"},
            {"v": "irse", "a": "nos vamos", "s": "A las ocho, nosotros __ ______ al trabajo.",
             "c": "A las ocho, nosotros nos vamos al trabajo.", "m": "to leave", "t": "reflexivos"},
            {"v": "sentarse", "a": "se sienta", "s": "Mi abuelo __ ______ en su sillón favorito.",
             "c": "Mi abuelo se sienta en su sillón favorito.", "m": "to sit down", "t": "reflexivos"},
            {"v": "enojarse", "a": "me enojo", "s": "A veces yo __ ______ por cosas pequeñas.",
             "c": "A veces me enojo por cosas pequeñas.", "m": "to get angry", "t": "reflexivos"},
            {"v": "aburrirse", "a": "se aburre", "s": "Durante las reuniones, ella __ ______ fácilmente.",
             "c": "Durante las reuniones, ella se aburre fácilmente.", "m": "to get bored", "t": "reflexivos"},
            {"v": "atreverse", "a": "se atreve", "s": "Él no __ ______ a decir la verdad.",
             "c": "Él no se atreve a decir la verdad.", "m": "to dare", "t": "reflexivos"},
            {"v": "burlarse", "a": "se burla", "s": "Juan siempre __ ______ de sus amigos.",
             "c": "Juan siempre se burla de sus amigos.", "m": "to make fun of", "t": "reflexivos"},
            {"v": "arrepentirse", "a": "te arrepientes", "s": "¿Tú __ __________ de tus errores?",
             "c": "¿Te arrepientes de tus errores?", "m": "to regret", "t": "reflexivos"},

            {"v": "fijarse", "a": "te fijas", "s": "¿No tú __ ______ en los detalles?",
             "c": "¿No te fijas en los detalles?", "m": "to notice", "t": "reflexivos"},
            {"v": "alegrarse", "a": "se alegra", "s": "Ella siempre __ ______ cuando recibe noticias.",
             "c": "Ella siempre se alegra cuando recibe noticias.", "m": "to be glad", "t": "reflexivos"},
            {"v": "enamorarse", "a": "me enamoro", "s": "Yo __ _______ de la ciudad fácilmente.",
             "c": "Yo me enamoro de la ciudad fácilmente.", "m": "to fall in love", "t": "reflexivos"},

            {"v": "olvidarse", "a": "me olvido", "s": "A veces yo __ _______ de mis llaves.",
             "c": "A veces me olvido de mis llaves.", "m": "to forget", "t": "reflexivos"},
            {"v": "defenderse", "a": "se defiende", "s": "El gato __ ________ cuando lo atacan.",
             "c": "El gato se defiende cuando lo atacan.", "m": "to defend oneself", "t": "reflexivos"},
            {"v": "portarse", "a": "te portas", "s": "¿Siempre tú __ _______ bien en clase?",
             "c": "¿Siempre te portas bien en clase?", "m": "to behave", "t": "reflexivos"},

            {"v": "despedirse", "a": "se despiden", "s": "Ellos __ __________ antes de salir.",
             "c": "Ellos se despiden antes de salir.", "m": "to say goodbye", "t": "reflexivos"},

            {"v": "bañarse", "a": "me baño", "s": "Yo __ ____ todos los días.",
             "c": "Yo me baño todos los días.",
             "m": "to bathe oneself", "t": "reflexivos"},
            {"v": "mudarse", "a": "se mudan", "s": "Hoy, mis primos __ _____ a su nueva casa.",
             "c": "Hoy, mis primos se mudan a su nueva casa.",
             "m": "to move oneself", "t": "reflexivos"}

        ]


        #List Setup


        if ID and PS:
            List.extend(Present)
        if ID and PR:
            List.extend(Preterite)
        if ID and FT:
            List.extend(Future)
        if ID and CD:
            List.extend(Conditional)
        if ID and IPF:
            List.extend(Imperfect)

        if SJ and PS:
            List.extend(Subjunctive_Present)
        if SJ and (PR or IPF):
            List.extend(Subjunctive_Past)
        if SJ and FT:
            List.extend(Subjunctive_Future)
        if SJ and CD:
            List.extend(Subjunctive_Conditional)

        if IT:
            List.extend(Imperative)

        if PGS and PS:
            List.extend(Progressive_Present)
        if PGS and PR:
            List.extend(Progressive_Preterite)
        if PGS and IPF:
            List.extend(Progressive_Imperfect)
        if PGS and FT:
            List.extend(Progressive_Future)
        if PGS and CD:
            List.extend(Progressive_Conditional)


        if PF and PS:
            List.extend(Perfect_Present)
        if PF and (PR or IPF):
            List.extend(Perfect_Past)
        if PF and FT:
            List.extend(Perfect_Future)
        if PF and CD:
            List.extend(Perfect_Conditional)
        if PF and PS and SJ:
            List.extend(Perfect_Subjunctive_Present)
        if PF and (PR or IPF) and SJ:
            List.extend(Perfect_Subjunctive_Past)
        if PF and FT and SJ:
            List.extend(Perfect_Subjunctive_Future)




        if OP:
            List.extend(Object_Pronouns_and_Reflexives)



        global r
        r = 0


        # if len(List) < 5:
        #     Main(1)
        #Screen setup
        def setup():

            if Mode=="Drill":
                BG_color = BG_COLORS_LIST[wins//5]
            else:
                BG_color = "grey"
            screen.fill(BG_color)
            pygame.draw.line(screen, "black", (100, 520), (500, 520), 2)
            show()
            global K_count, string
            K_count, string = 0, ""
            global old_r, r

            old_r = r

            r = rand()
            # print(r, " ", old_r)


            display_text(35, "Clues:", (120, 30))
            if len(List[r]["s"])<=30:
                display_text(50, List[r]["s"], (300, 250), "black")
            elif len(List[r]["s"])>=60:
                display_text(50, List[r]["s"][0:30], (300, 250), "black")
                display_text(50, List[r]["s"][30:58], (300, 300), "black")
                display_text(50, List[r]["s"][58:], (300, 350), "black")

            else:
                if List[r]["s"][30] == "_":
                    display_text(50, List[r]["s"][0:30], (300, 250), "black")
                    display_text(50, List[r]["s"][30:], (300, 300), "black")
                else:
                    try:


                        if List[r]["s"][30] in [".", "!", "?", "_", ">", "-"] and len(List[r]["s"] == 31):
                                display_text(50, List[r]["s"], (300, 250), "black")
                        else:
                            if List[r]["s"][29] != " " and List[r]["s"][30] not in [" ", ",", ">", "-", "_"]:


                                display_text(50, List[r]["s"][0:30]+"-", (300, 250), "black")
                            else:
                                display_text(50, List[r]["s"][0:30], (300, 250), "black")
                            display_text(50, List[r]["s"][30:], (300, 300), "black")

                    except:
                        display_text(50, List[r]["s"][0:30], (300, 250), "black")
                        display_text(50, List[r]["s"][30:], (300, 300), "black")
                    # display_text(50, List[r]["s"], (300, 250), "orange")







            display_text(30, f"Round {rounds+1}", (550, 25), "black")
            display_text(25, f"Correct: {wins}", (550, 50), "darkgreen")

            V = List[r].get("v", False)
            T = List[r].get("t", False)
            P = List[r].get("p", False)

            if V:
                display_text(35, f"Verbo: {List[r]["v"]}", (120, 60), "blue")
                display_text(40, f"?", (230, 60), "white", "darkblue")
            if T:
                if List[r]["t"] == "presente progresivo":
                    display_text(35, "Tenso: presente", (120, 120), "red")
                    display_text(35, "progresivo", (120, 150), "red")
                elif List[r]["t"] == "pretérito progresivo":
                    display_text(35, "Tenso: pretérito", (120, 120), "red")
                    display_text(35, "progresivo", (120, 150), "red")
                elif List[r]["t"] == "progresivo imperfecto":
                    display_text(35, "Tenso: progresivo", (120, 120), "red")
                    display_text(35, "imperfecto", (120, 150), "red")
                elif List[r]["t"] == "progresivo futuro":
                    display_text(35, "Tenso: progresivo", (120, 120), "red")
                    display_text(35, "futuro", (120, 150), "red")
                elif List[r]["t"] == "progresivo condicional":
                    display_text(35, "Tenso: progresivo", (120, 120), "red")
                    display_text(35, "condicional", (120, 150), "red")
                elif List[r]["t"] == "presente perfecto":
                    display_text(35, "Tenso: presente", (120, 120), "red")
                    display_text(35, "perfecto", (120, 150), "red")
                elif List[r]["t"] == "pasado perfecto":
                    display_text(35, "Tenso: pasado", (120, 120), "red")
                    display_text(35, "perfecto", (120, 150), "red")
                elif List[r]["t"] == "futuro perfecto":
                    display_text(35, "Tenso: futuro", (120, 120), "red")
                    display_text(35, "perfecto", (120, 150), "red")
                elif List[r]["t"] == "condicional perfecto":
                    display_text(35, "Tenso: condicional", (120, 120), "red")
                    display_text(35, "perfecto", (120, 150), "red")
                elif List[r]["t"] == "presente subjuntivo perfecto":
                    display_text(35, "Tenso: presente", (120, 120), "red")
                    display_text(35, "subj. perf.", (120, 150), "red")
                elif List[r]["t"] == "pasado subjuntivo perfecto":
                    display_text(35, "Tenso: pasado", (120, 120), "red")
                    display_text(35, "subj. perf.", (120, 150), "red")
                elif List[r]["t"] == "futuro subjuntivo perfecto":
                    display_text(35, "Tenso: futuro", (120, 120), "red")
                    display_text(35, "subj. perf.", (120, 150), "red")
                elif List[r]["t"] == "pronombres de objeto":
                    display_text(35, "Tenso: pronombres", (120, 120), "red")
                    display_text(35, "de objeto", (120, 150), "red")



                else:
                    display_text(35, f"Tenso: {List[r]["t"]}", (120, 120), "red")
            if P:
                display_text(35, f"Persona: {List[r]["p"]}", (120, 90), "chocolate")

            if Mode == "Drill":
                display_text(80, str(60-y_num+1), (400, 50), "purple")


            create_rect(104, 35, 545, 120, "darkmagenta", 20) if Mode=="Free" else create_rect(104, 35, 545, 120, "darkred", 20)
            display_text(28, "End Game", (547, 87), "yellow") if Mode=="Free" else  display_text(28, "End Early", (547, 87), "yellow")


        Game = True
        y_num=1
        setup()
        global T

        starttime = time.time()

        while Game:


            x = time.process_time() * 4

        #Timer------------------------------
            y = time.time() - starttime

            if int(y)==y_num:

                if Mode=="Drill":
                    create_rect(100, 100, 400, 50, BG_COLORS_LIST[wins//5], 50)
                    display_text(80, str(60-y_num), (400, 50), "purple")
                y_num+=1
            if int(y)==60 and Mode=="Drill":
                T = 60
                Game = False
        #---------------------------------
            if x % 2 == 1 and K_count<16 and not Continue:
                pygame.draw.line(screen, "white", (K_count*25+100, 520), (K_count*25+125, 520), 2)
                show()
            if x % 2 == 0 and K_count<16 and not Continue:
                pygame.draw.line(screen, "black", (K_count * 25 + 100, 520), (K_count * 25 + 125, 520), 2)
                show()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    x,y = event.pos
                    if 220<x<240 and 50<y<70:
                        display_text(40, f"?", (230, 60), "black", "darkgrey")
                        display_text(30, f"({List[r]["m"]})", (300, 60), "mediumblue")
                    if 492<x<596 and 70<y<105:
                        create_rect(104, 35, 545, 120, "indigo", 20) if Mode=="Free" else create_rect(104, 35, 545, 120, "lightcoral", 20)
                        display_text(28, "End Game", (547, 87), "lemonchiffon") if Mode=="Free" else display_text(28, "End Early", (547, 87), "lemonchiffon")
                        sleep(0.1)
                        T = int(y_num)
                        Game = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_a:
                        print_letters("a")
                    if event.key == pygame.K_b:
                        print_letters("b")
                    if event.key == pygame.K_c:
                        print_letters("c")
                    if event.key == pygame.K_d:
                        print_letters("d")
                    if event.key == pygame.K_e:
                        print_letters("e")
                    if event.key == pygame.K_f:
                        print_letters("f")
                    if event.key == pygame.K_g:
                        print_letters("g")
                    if event.key == pygame.K_h:
                        print_letters("h")
                    if event.key == pygame.K_i:
                        print_letters("i")
                    if event.key == pygame.K_j:
                        print_letters("j")
                    if event.key == pygame.K_k:
                        print_letters("k")
                    if event.key == pygame.K_l:
                        print_letters("l")
                    if event.key == pygame.K_m:
                        print_letters("m")
                    if event.key == pygame.K_n:
                        print_letters("n")
                    if event.key == pygame.K_o:
                        print_letters("o")
                    if event.key == pygame.K_p:
                        print_letters("p")
                    if event.key == pygame.K_q:
                        print_letters("q")
                    if event.key == pygame.K_r:
                        print_letters("r")
                    if event.key == pygame.K_s:
                        print_letters("s")
                    if event.key == pygame.K_t:
                        print_letters("t")
                    if event.key == pygame.K_u:
                        print_letters("u")
                    if event.key == pygame.K_v:
                        print_letters("v")
                    if event.key == pygame.K_w:
                        print_letters("w")
                    if event.key == pygame.K_x:
                        print_letters("x")
                    if event.key == pygame.K_y:
                        print_letters("y")
                    if event.key == pygame.K_z:
                        print_letters("z")
                    if event.key == pygame.K_BACKSPACE:
                        print_letters("DEL")
                    if event.key == pygame.K_SPACE:
                        print_letters(" ")
                    if event.key == pygame.K_DELETE:
                        print_letters("CLEAR")
                    if event.key == pygame.K_RETURN:
                        if Continue:
                            Continue = False
                            setup()
                        else:

                            pygame.draw.line(screen, "black", (180, 520), (430, 520), 2)
                            if string == List[r]["a"]:
                                Win()

                            else:
                                Lose()
                            Transition()
                    if event.key == pygame.K_QUOTE:
                        print_letters("'")
                    x = time.process_time() * 4

        screen.fill("darkseagreen")
        show()
        display_text(80, "Results", (300, 50))
        pygame.draw.line(screen, "black", (170, 75), (430, 75), 3)

        display_text(40, f"Number of Rounds Completed: {rounds} ", (300, 200))
        display_text(40, f"Number of Correct Answers: {wins} ", (300, 250))
        if rounds == 0:
            rounds = 1

        accuracy = round((wins/rounds), 4)*100
        display_text(40, f"Accuracy Rate: {accuracy:.2f}% ", (300, 300))

        if accuracy == 100 and wins >= 10:
            display_text(50, f"Outstanding! Way to go!", (300, 350), "mediumvioletred")

        elif accuracy == 100:
            display_text(50, f"Keep it up!", (300, 350), "mediumpurple")

        elif accuracy >= 95:
            display_text(50, f"Impressive!", (300, 350), "blue")

        elif accuracy >= 90:
            display_text(50, f"Well Done!", (300, 350), "darkgreen")

        elif accuracy >= 80:
            display_text(50, f"Great Work!", (300, 350), "darkgoldenrod")

        elif accuracy >= 70:
            display_text(50, f"Nice Job!", (300, 350), "chocolate")

        elif accuracy >= 60:
            display_text(50, f"Not Bad!", (300, 350), "tomato")

        elif accuracy >= 10:
            display_text(50, f"Keep practicing.", (300, 350), "darkred")

        else:
            pass


        buffer = ""
        time_min = T//3600 * 10 + T//60
        time_sec = (T%60//10)*10 + (T%10)
        if time_sec < 10:
            buffer = "0"

        if Mode=="Free":
            display_text(40, f"Total Time Elapsed: {time_min}:{buffer}{time_sec}", (300, 450), "midnightblue")
        else:
            display_text(40, f"Average Time Taken per Question:" , (300, 450), "black")
            display_text(40, f"{round(T/rounds, 2)} seconds", (300, 480), "teal")

        create_rect(130, 50, 460, 575, "midnightblue", 50)
        display_text(50, "Quit", (475, 550), "white")
        create_rect(130, 50, 110, 575, "darkred", 50)
        display_text(50, "Restart", (125, 550), "white")
        create_rect(140, 50, 280, 575, "darkgreen", 50)
        display_text(30, "Mode Select", (300, 550), "white")
        Results = True



        while Results:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = event.pos
                    if 410<x<540 and 525<y<575:
                        create_rect(130, 50, 460, 575, "blue", 50)
                        display_text(50, "Quit", (475, 550), "black")
                        sleep(0.1)
                        pygame.quit()
                        sys.exit()

                    if 60<x<190 and 525<y<575:
                        create_rect(130, 50, 110, 575, "red", 50)
                        display_text(50, "Restart", (125, 550), "black")
                        sleep(0.1)
                        Run_Game()

                    elif 230<x<370 and 525<y<575:
                        create_rect(140, 50, 280, 575, "green", 50)
                        display_text(30, "Mode Select", (300, 550), "black")
                        sleep(0.1)
                        Main(1)


    Run_Game()


Main()