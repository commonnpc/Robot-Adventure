import pygame, os, pygwidgets, sys
from arkusze_i_animacje import *

wygrana = False
class Sprite():
    def __init__(self, X, Y, IDLE = None, SHOCK = None, WALK = None, JUMP = None, STATE = "IDLE", KIERUNEK = "PRAWO", WODA = 1):
        if WODA != 1:
            self.WODNE_ZYCIA = 2
        self.BEING = True
        self.STATE = STATE
        self.KIERUNEK = KIERUNEK
        self.X = X
        self.Y = Y
        self.czek = 0
        self.STANY = []
        if IDLE != None:
            self.IDLEan = podziel_klatki(IDLE[0], IDLE[1],  2.5 * WODA)
            self.STANY.append(self.IDLEan)
        if SHOCK != None:
            self.SHOCKan = podziel_klatki(SHOCK[0], SHOCK[1],  2.5 * WODA)
            self.STANY.append(self.SHOCKan)
        if WALK != None:
            self.WALKan = podziel_klatki(WALK[0], WALK[1],  2.5 * WODA)
            self.STANY.append(self.WALKan)
        if JUMP != None:
            self.JUMPan = podziel_klatki(JUMP[0], JUMP[1],  2.5 * WODA)
            self.STANY.append(self.JUMPan)
        self.prostokat = self.IDLEan[0].get_rect(topleft=(X, Y))

    def rysuj(self, ANIMACJA, EKRAN, kamera_x, kamera_y):
        if self.KIERUNEK == "PRAWO":
            if self.STATE == "IDLE":
                EKRAN.blit(self.IDLEan[ANIMACJA], (self.X - kamera_x, self.Y - kamera_y))
                self.mask = pygame.mask.from_surface(self.IDLEan[ANIMACJA])
            elif self.STATE == "SHOCK":
                if ANIMACJA % 2 == 0:
                    EKRAN.blit(self.SHOCKan[2 * ANIMACJA], (self.X - kamera_x, self.Y - kamera_y))
                    self.mask = pygame.mask.from_surface(self.SHOCKan[ANIMACJA * 2])
                else:
                    EKRAN.blit(self.SHOCKan[2 * ANIMACJA + 1], (self.X - kamera_x, self.Y - kamera_y))
                    self.mask = pygame.mask.from_surface(self.SHOCKan[2 * ANIMACJA + 1])
            elif self.STATE == "WALK" and self not in wody:
                if ANIMACJA % 2 == 0:
                    EKRAN.blit(self.WALKan[2 * ANIMACJA], (self.X - kamera_x, self.Y - kamera_y))
                    self.mask = pygame.mask.from_surface(self.WALKan[ANIMACJA * 2])
                else:
                    EKRAN.blit(self.WALKan[2 * ANIMACJA + 1], (self.X - kamera_x, self.Y - kamera_y))
                    self.mask = pygame.mask.from_surface(self.WALKan[2 * ANIMACJA + 1])
            elif self.STATE == "WALK":
                EKRAN.blit(self.WALKan[ANIMACJA], (self.X - kamera_x, self.Y - kamera_y))
                self.mask = pygame.mask.from_surface(self.WALKan[ANIMACJA])
            elif self.STATE == "JUMP":
                EKRAN.blit(self.JUMPan[ANIMACJA], (self.X - kamera_x, self.Y - kamera_y))
                self.mask = pygame.mask.from_surface(self.JUMPan[ANIMACJA])
        else:
            if self.STATE == "IDLE":
                EKRAN.blit((pygame.transform.flip(self.IDLEan[ANIMACJA], True, False)), (self.X - kamera_x, self.Y - kamera_y))
                self.mask = pygame.mask.from_surface(pygame.transform.flip(self.IDLEan[ANIMACJA], True, False))
            elif self.STATE == "SHOCK":
                if ANIMACJA % 2 == 0:
                    EKRAN.blit((pygame.transform.flip(self.SHOCKan[2 * ANIMACJA], True, False)), (self.X - kamera_x, self.Y - kamera_y))
                    self.mask = pygame.mask.from_surface(pygame.transform.flip(self.SHOCKan[2 * ANIMACJA], True, False))
                else:
                    EKRAN.blit((pygame.transform.flip(self.WALKan[2 * ANIMACJA + 1], True, False)), (self.X - kamera_x, self.Y - kamera_y))
                    self.mask = pygame.mask.from_surface(pygame.transform.flip(self.WALKan[2 * ANIMACJA + 1], True, False))
            elif self.STATE == "WALK" and self not in wody:
                if ANIMACJA % 2 == 0:
                    EKRAN.blit((pygame.transform.flip(self.WALKan[2 * ANIMACJA], True, False)), (self.X - kamera_x, self.Y - kamera_y))
                    self.mask = pygame.mask.from_surface(pygame.transform.flip(self.WALKan[2 * ANIMACJA], True, False))
                else:
                    EKRAN.blit((pygame.transform.flip(self.WALKan[2 * ANIMACJA + 1], True, False)), (self.X - kamera_x, self.Y - kamera_y))
                    self.mask = pygame.mask.from_surface(pygame.transform.flip(self.WALKan[2 * ANIMACJA + 1], True, False))
            elif self.STATE == "WALK":
                EKRAN.blit((pygame.transform.flip(self.WALKan[ANIMACJA], True, False)), (self.X - kamera_x, self.Y - kamera_y))
                self.mask = pygame.mask.from_surface(pygame.transform.flip(self.WALKan[ANIMACJA], True, False))
            elif self.STATE == "JUMP":
                EKRAN.blit((pygame.transform.flip(self.JUMPan[ANIMACJA], True, False)), (self.X - kamera_x, self.Y - kamera_y))
                self.mask = pygame.mask.from_surface(pygame.transform.flip(self.JUMPan[ANIMACJA], True, False))

    def czy_dotyka_podloza(self):
        hitbox_testowy = self.prostokat.move(0, 1)
        return hitbox_testowy.collidelist(prostokaty_podloza) != -1

    def zsynchronizuj_pozycje(self):
        self.X, self.Y = self.prostokat.topleft

    def zwieksz_lub_zmniejsz(self, zwiekszenie, SZEROKOSCW):
        if zwiekszenie:
            self.prostokat.scale_by_ip(SZEROKOSCW/800)
            self.X = self.X * SZEROKOSCW/800
            self.Y = self.Y * SZEROKOSCW/800
        else:
            self.prostokat.scale_by_ip(800/SZEROKOSCW)
            self.X = self.X * 800/SZEROKOSCW
            self.Y = self.Y * 800/SZEROKOSCW
        for stan in self.STANY:
            for klatka in stan:
                i = stan.index(klatka)
                if zwiekszenie:
                    klatka = pygame.transform.scale_by(klatka, SZEROKOSCW/800)
                else:
                    klatka = pygame.transform.scale_by(klatka, 800/SZEROKOSCW)
                stan[i] = klatka

class Bullet():
    def __init__(self, xgracza, ygracza, wielkosc, kierunek, moc):
        self.moc = moc
        self.x = xgracza
        self.y = ygracza
        self.wielkosc = wielkosc
        self.kierunek = kierunek
        if gracz.KIERUNEK == "LEWO":
            self.x -= 30
        else:
            self.x += 30
        self.obrazek = pygame.transform.scale_by(pygame.image.load(f"assets/BULLET.png"), 0.5 if self.moc < 20 else 0.8)
        self.prostokat = self.obrazek.get_rect(center = (self.x, self.y))
def gra(): 
    global prostokaty_podloza, gracz, wody, wygrana
    wygrana = False
    autorzy = False
    obiekty_podloza = []
    prostokaty_podloza = []
    kolce = []
    energie = []
    monety = []
    gracz = Sprite(100, 100, IDLE = (pygame.image.load(f"assets/gracz/PLAYER-IDLE.png"), 5), SHOCK = (pygame.image.load(f"assets/gracz/PLAYER-SHOCK.png"), 10), WALK = (pygame.image.load(f"assets/gracz/PLAYER-WALK.png"), 10), JUMP = (pygame.image.load(f"assets/gracz/PLAYER-JUMP.png"), 5))
    wody = []
    mapa = open(f"mapa.txt", "r").read()
    x = 0
    linia = 0
    a = 0
    for znak in mapa:
        if znak == "G":
            if mapa[a - len(mapa.splitlines()[0]) - 1] != "G" or x == 0:
                obiekty_podloza.append(Sprite((a - x) * 50, 50 * linia, IDLE = (pygame.image.load(f"assets/budulce/GRASS.png"), 5)))
            else:
                obiekty_podloza.append(Sprite((a - x) * 50, 50 * linia, IDLE = (pygame.image.load(f"assets/budulce/DIRT.png"), 5)))
            prostokaty_podloza.append(obiekty_podloza[-1].prostokat)
        elif znak == "/":
            linia += 1
            x = a + 2
        elif znak == "S":
            obiekty_podloza.append(Sprite((a - x) * 50, 50 * linia, IDLE = (pygame.image.load(f"assets/budulce/STONE.png"), 5)))
            prostokaty_podloza.append(obiekty_podloza[-1].prostokat)
        elif znak == "X":
            kolce.append(Sprite((a - x) * 50, 50 * linia, IDLE = (pygame.image.load(f"assets/SPIKE.png"), 5)))
        elif znak == "E":
            energie.append(Sprite((a - x) * 50, 50 * linia, IDLE = (pygame.image.load(f"assets/ENERGY.png"), 4)))
        elif znak == "M":
            monety.append(Sprite((a - x) * 50, 50 * linia, IDLE = (pygame.image.load(f"assets/monety/MONEY.png"), 4)))
        elif znak == "W":
            wody.append(Sprite((a - x) * 50, 50 * linia, IDLE = (pygame.image.load(f"assets/woda/WATER-IDLE.png"), 2), WALK = (pygame.image.load(f"assets/woda/WATER-WALK.png"), 4), JUMP = (pygame.image.load(f"assets/woda/WATER-JUMP.png"), 3), WODA = 5/4))
        elif znak == "w":
            wody.append(Sprite((a - x) * 50, 50 * linia, IDLE = (pygame.image.load(f"assets/woda/WATER-IDLE.png"), 2), WALK = (pygame.image.load(f"assets/woda/WATER-WALK.png"), 4), JUMP = (pygame.image.load(f"assets/woda/WATER-JUMP.png"), 3), WODA = 5/4, STATE = "WALK"))
        elif znak == "q":
            wody.append(Sprite((a - x) * 50, 50 * linia, IDLE = (pygame.image.load(f"assets/woda/WATER-IDLE.png"), 2), WALK = (pygame.image.load(f"assets/woda/WATER-WALK.png"), 4), JUMP = (pygame.image.load(f"assets/woda/WATER-JUMP.png"), 3), WODA = 5/4, STATE = "JUMP"))
        elif znak == "e":
            koniec = Sprite((a - x) * 50, 50 * linia, IDLE = (pygame.image.load(f"assets/CHARGE-IDLE.png"), 4))
        a += 1
    
    os.environ['SDL_VIDEO_CENTERED'] = '1'
    SZEROKOSC = 800
    WYSOKOSC = 600
    KLATKI_NA_SEKUNDE = 60
    pygame.init()
    pygame.mixer.init()
    pygame.mixer_music.load(f"assets/muzyka i dźwieki/soundtrack.ogg")
    pygame.mixer_music.set_volume(1)
    pygame.mixer_music.play(-1)
    dzw_ladowanie = pygame.mixer.Sound(f"assets/muzyka i dźwieki/reload.wav")
    dzw_ladowanie.set_volume(1)
    dzw_pocisk = pygame.mixer.Sound(f"assets/muzyka i dźwieki/bullet.wav")
    dzw_pocisk.set_volume(1)
    dzw_moneta = pygame.mixer.Sound(f"assets/muzyka i dźwieki/coin.ogg")
    dzw_moneta.set_volume(0.6)
    dzw_koniec = pygame.mixer.Sound(f"assets/muzyka i dźwieki/winning.ogg")
    dzw_koniec.set_volume(1)
    ZEGAR = pygame.Clock()
    EKRAN = pygame.display.set_mode(((SZEROKOSC, WYSOKOSC)), pygame.NOFRAME)
    SCENA = pygame.Surface((SZEROKOSC, WYSOKOSC))
    KLATKA = 0
    ANIMACJA = 0

    Tekst_Autorzy = pygwidgets.DisplayText(SCENA, (162, 120), value = """
        Credits:
        -code and graphics: Bartosz Kujawa, 
        https://bartq11.itch.io
                            
        -sound effects: NOT JAM, 
        https://not-jam.itch.io
                            
        -background music: ARCADEUIFORGE, 
        https://arcadeuiforge.itch.io""", fontSize = 30, width = 468, height = 234)

    Przycisk_Menu = pygwidgets.CustomButton(SCENA, (480, 30), up = f"assets/przyciski/przycisk_menu/PRZYCISK_MENU-IDLE.png", down = f"assets/przyciski/przycisk_menu/PRZYCISK_MENU-KLIKNIETY.png", over = f"assets/przyciski/przycisk_menu/PRZYCISK_MENU-NA_MYSZY.png")
    Przycisk_Ekran = pygwidgets.CustomButton(SCENA, (580, 30), up = f"assets/przyciski/przycisk_ekran/PRZYCISK_EKRAN-IDLE.png", down = f"assets/przyciski/przycisk_ekran/PRZYCISK_EKRAN-KLIKNIETY.png", over = f"assets/przyciski/przycisk_ekran/PRZYCISK_EKRAN-NA_MYSZY.png")
    Przycisk_Ekranik = pygwidgets.CustomButton(SCENA, (580, 30), up = f"assets/przyciski/przycisk_ekranik/PRZYCISK_EKRANIK-IDLE.png", down = f"assets/przyciski/przycisk_ekranik/PRZYCISK_EKRANIK-KLIKNIETY.png", over = f"assets/przyciski/przycisk_ekranik/PRZYCISK_EKRANIK-NA_MYSZY.png")
    Przycisk_Wyjscie = pygwidgets.CustomButton(SCENA, (680, 30), up = f"assets/przyciski/przycisk_wyjscie/PRZYCISK_WYJSCIE-IDLE.png", down = f"assets/przyciski/przycisk_wyjscie/PRZYCISK_WYJSCIE-KLIKNIETY.png", over = f"assets/przyciski/przycisk_wyjscie/PRZYCISK_WYJSCIE-NA_MYSZY.png")
    Przycisk_Menu.show()
    Przycisk_Wyjscie.show()
    predkosc_y = 0
    predkosc_odbicia_x = 0
    SILA_SKOKU = -25
    GRAWITACJA = 1
    MAKS_PREDKOSC_SPADANIA = 20
    fullscreen = False
    Przycisk_Ekran.show()
    Przycisk_Ekranik.hide()
    menu = False
    serca = 3
    ANIMACJA_ENERGIA = 0
    monety_liczba = 0
    SKOK = False
    pociski = []
    przerwa_na_pociski = 20
    pusty_pasek = pygame.image.load(f"assets/paski/PASEK_PUSTY.png")
    moc = 0
    moc_wzrost = False
    jezyk = "ang"
    Przycisk_Jezyk = pygwidgets.CustomButton(SCENA, (162, 120), up = f"assets/przyciski/przycisk_jezyk_en/PRZYCISK_JEZYK-IDLE.png", down = f"assets/przyciski/przycisk_jezyk_en/PRZYCISK_JEZYK-KLIKNIETY.png", over = f"assets/przyciski/przycisk_jezyk_en/PRZYCISK_JEZYK-NA_MYSZY.png")
    Przycisk_Powrot = pygwidgets.CustomButton(SCENA, (162, 372), up = f"assets/przyciski/przycisk_wroc_en/PRZYCISK_WROC-IDLE.png", down = f"assets/przyciski/przycisk_wroc_en/PRZYCISK_WROC-KLIKNIETY.png", over = f"assets/przyciski/przycisk_wroc_en/PRZYCISK_WROC-NA_MYSZY.png")
    Przycisk_Autorzy = pygwidgets.CustomButton(SCENA, (162, 246), up = f"assets/przyciski/przycisk_autorzy_en/PRZYCISK_AUTORZY-IDLE.png", down = f"assets/przyciski/przycisk_autorzy_en/PRZYCISK_AUTORZY-KLIKNIETY.png", over = f"assets/przyciski/przycisk_autorzy_en/PRZYCISK_AUTORZY-NA_MYSZY.png")

    while True:
        if serca <= 0 and gracz.STATE != "SHOCK":
            gracz.STATE = "SHOCK"
            czek_um = 10
        elif serca <= 0:
            if KLATKA % 2 == 0:
                GRAWITACJA += 1
                czek_um -= 1
                if czek_um <= 0:
                    return
            predkosc_y += GRAWITACJA
            gracz.prostokat.topleft = gracz.X, predkosc_y + gracz.Y
        ostatni_czas_na_podlozu = pygame.time.get_ticks() - 101
        szerokosc_swiata = max(p.right for p in prostokaty_podloza)
        kamera_x = max(0, min(gracz.prostokat.centerx - SZEROKOSC // 2, szerokosc_swiata - SZEROKOSC))
        wysokosc_swiata = max(p.bottom for p in prostokaty_podloza)
        kamera_y = min(gracz.prostokat.centery - WYSOKOSC // 2, wysokosc_swiata - WYSOKOSC)
        na_podlozu = gracz.czy_dotyka_podloza()
        if na_podlozu:
            ostatni_czas_na_podlozu = pygame.time.get_ticks()
        for event in pygame.event.get():
            button_event = event
            if hasattr(event, "pos"):
                button_event = pygame.event.Event(event.type, {**event.dict, "pos": (int(event.pos[0] * SZEROKOSC / EKRAN.get_width()), int(event.pos[1] * WYSOKOSC / EKRAN.get_height()))})
            if gracz.STATE != "SHOCK":
                if (event.type == pygame.KEYDOWN and event.key == pygame.K_w and (na_podlozu or (pygame.time.get_ticks() - ostatni_czas_na_podlozu <= 100)) and not menu and not SKOK):
                    ostatni_czas_na_podlozu = pygame.time.get_ticks() - 101
                    predkosc_y = SILA_SKOKU
                    klatki_skoku = 0
                    na_podlozu = False
                    gracz.STATE = "JUMP"
                    SKOK = True
                if event.type == pygame.KEYUP and event.key == pygame.K_SPACE and moc > 0:
                    przerwa_na_pociski = 0
                    pociski.append(Bullet(gracz.prostokat.center[0], gracz.prostokat.center[1], 1, gracz.KIERUNEK, moc))
                    moc_wzrost = False
                    dzw_pocisk.play()
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and przerwa_na_pociski > 20:
                    moc_wzrost = True
                elif event.type == pygame.KEYUP and event.key == pygame.K_w and predkosc_y < 0 and not menu:
                    predkosc_y = int(predkosc_y * 0.45)
            else:
                na_podlozu = False
            if Przycisk_Menu.handleEvent(button_event):
                menu = True
                Przycisk_Jezyk.show()
            elif Przycisk_Wyjscie.handleEvent(button_event):
                pygame.quit()
                sys.exit()
            elif Przycisk_Ekran.handleEvent(button_event):
                fullscreen = True
                szerokosc_pulpitu, wysokosc_pulpitu = pygame.display.get_desktop_sizes()[0]
                maks_szerokosc = szerokosc_pulpitu
                maks_wysokosc = wysokosc_pulpitu
                skala = min(maks_szerokosc / SZEROKOSC, maks_wysokosc / WYSOKOSC)
                EKRAN = pygame.display.set_mode((int(SZEROKOSC * skala), int(WYSOKOSC * skala)), pygame.NOFRAME)
                Przycisk_Ekranik.show()
                Przycisk_Ekran.hide()
            elif Przycisk_Ekranik.handleEvent(button_event):
                fullscreen = False
                EKRAN = pygame.display.set_mode(((SZEROKOSC, WYSOKOSC)), pygame.NOFRAME)
                Przycisk_Ekranik.hide()
                Przycisk_Ekran.show()
            elif Przycisk_Jezyk.handleEvent(button_event):
                if jezyk == "ang":
                    jezyk = "pol"
                    Tekst_Autorzy.setValue("""
        Autorzy:
        -kod i grafika: Bartosz Kujawa, 
        https://bartq11.itch.io
                            
        -efekty dźwiękowe: NOT JAM, 
        https://not-jam.itch.io
                            
        -muzyka: ARCADEUIFORGE, 
        https://arcadeuiforge.itch.io""")
                    Przycisk_Jezyk = pygwidgets.CustomButton(SCENA, (162, 120), up = f"assets/przyciski/przycisk_jezyk_pl/PRZYCISK_JEZYK-IDLE.png", down = f"assets/przyciski/przycisk_jezyk_pl/PRZYCISK_JEZYK-KLIKNIETY.png", over = f"assets/przyciski/przycisk_jezyk_pl/PRZYCISK_JEZYK-NA_MYSZY.png")
                    Przycisk_Powrot = pygwidgets.CustomButton(SCENA, (162, 372), up = f"assets/przyciski/przycisk_wroc_pl/PRZYCISK_WROC-IDLE.png", down = f"assets/przyciski/przycisk_wroc_pl/PRZYCISK_WROC-KLIKNIETY.png", over = f"assets/przyciski/przycisk_wroc_pl/PRZYCISK_WROC-NA_MYSZY.png")
                    Przycisk_Autorzy = pygwidgets.CustomButton(SCENA, (162, 246), up = f"assets/przyciski/przycisk_autorzy_pl/PRZYCISK_AUTORZY-IDLE.png", down = f"assets/przyciski/przycisk_autorzy_pl/PRZYCISK_AUTORZY-KLIKNIETY.png", over = f"assets/przyciski/przycisk_autorzy_pl/PRZYCISK_AUTORZY-NA_MYSZY.png")
                else:
                    Tekst_Autorzy.setValue("""
        Credits:
        -code and graphics: Bartosz Kujawa, 
        https://bartq11.itch.io
                            
        -sound effects: NOT JAM, 
        https://not-jam.itch.io
                            
        -background music: ARCADEUIFORGE, 
        https://arcadeuiforge.itch.io""") #I just found out that you can use setValue() instead of writing again a Name = pygwidgets.class(...) with changed value, I'm not gonna change with buttons tho, bc I'm too lazy
                    Przycisk_Jezyk = pygwidgets.CustomButton(SCENA, (162, 120), up = f"assets/przyciski/przycisk_jezyk_en/PRZYCISK_JEZYK-IDLE.png", down = f"assets/przyciski/przycisk_jezyk_en/PRZYCISK_JEZYK-KLIKNIETY.png", over = f"assets/przyciski/przycisk_jezyk_en/PRZYCISK_JEZYK-NA_MYSZY.png")
                    Przycisk_Powrot = pygwidgets.CustomButton(SCENA, (162, 372), up = f"assets/przyciski/przycisk_wroc_en/PRZYCISK_WROC-IDLE.png", down = f"assets/przyciski/przycisk_wroc_en/PRZYCISK_WROC-KLIKNIETY.png", over = f"assets/przyciski/przycisk_wroc_en/PRZYCISK_WROC-NA_MYSZY.png")
                    Przycisk_Autorzy = pygwidgets.CustomButton(SCENA, (162, 246), up = f"assets/przyciski/przycisk_autorzy_en/PRZYCISK_AUTORZY-IDLE.png", down = f"assets/przyciski/przycisk_autorzy_en/PRZYCISK_AUTORZY-KLIKNIETY.png", over = f"assets/przyciski/przycisk_autorzy_en/PRZYCISK_AUTORZY-NA_MYSZY.png")
                    jezyk = "ang"
            elif Przycisk_Powrot.handleEvent(button_event):
                if not autorzy:
                    menu = False
                else:
                    autorzy = False
            elif Przycisk_Autorzy.handleEvent(button_event):
                autorzy = True

        klawisze = pygame.key.get_pressed()
        ruch_x = 0
        if gracz.STATE != "SHOCK":
            if klawisze[pygame.K_a] and not klawisze[pygame.K_d] and not menu:
                ruch_x = -5
                gracz.KIERUNEK = "LEWO"
            elif klawisze[pygame.K_d] and not klawisze[pygame.K_a] and not menu:
                ruch_x = 5
                gracz.KIERUNEK = "PRAWO"

            ruch_poziomy = ruch_x + predkosc_odbicia_x
            gracz.prostokat.x += ruch_poziomy
            for prostokat_podloza in prostokaty_podloza:
                if gracz.prostokat.colliderect(prostokat_podloza) and serca > 0:
                    if ruch_poziomy > 0:
                        gracz.prostokat.right = prostokat_podloza.left
                    elif ruch_poziomy < 0:
                        gracz.prostokat.left = prostokat_podloza.right
            if gracz.prostokat.right > szerokosc_swiata:
                gracz.prostokat.right = szerokosc_swiata
            elif gracz.prostokat.left < 0:
                gracz.prostokat.left = 0

            if predkosc_odbicia_x > 0:
                predkosc_odbicia_x = max(0, predkosc_odbicia_x - 1)
            elif predkosc_odbicia_x < 0:
                predkosc_odbicia_x = min(0, predkosc_odbicia_x + 1)

            gracz.zsynchronizuj_pozycje()
            predkosc_y = min(predkosc_y + GRAWITACJA, MAKS_PREDKOSC_SPADANIA)
            gracz.prostokat.y += predkosc_y
            for prostokat_podloza in prostokaty_podloza: 
                if gracz.prostokat.colliderect(prostokat_podloza) and serca > 0:
                    if predkosc_y > 0:
                        gracz.prostokat.bottom = prostokat_podloza.top
                        predkosc_y = 0
                    elif predkosc_y < 0:
                        gracz.prostokat.top = prostokat_podloza.bottom
                        predkosc_y = 0
        if not menu:
            for woda in wody:
                if woda.STATE == "WALK" and KLATKA % 15 == 0:
                    if woda.KIERUNEK == "PRAWO":
                        woda.X += 20
                        woda.prostokat.topleft = (woda.X, woda.Y)
                        if woda.prostokat.right > szerokosc_swiata:
                            woda.prostokat.right = szerokosc_swiata
                            woda.KIERUNEK = "LEWO"
                    else:
                        woda.X -= 20
                        woda.prostokat.topleft = (woda.X, woda.Y)
                        if woda.prostokat.left < 0:
                            woda.prostokat.left = 0
                            woda.KIERUNEK = "LEWO"
                    for lista in [obiekty_podloza, kolce]:
                        for obiekt in lista:
                            if obiekt.prostokat.colliderect(woda.prostokat):
                                if woda.KIERUNEK == "PRAWO":
                                    woda.KIERUNEK = "LEWO"
                                    woda.X -= 5
                                else:
                                    woda.KIERUNEK = "PRAWO"
                                    woda.X += 5
                                woda.prostokat.topleft = (woda.X, woda.Y)
                elif woda.STATE == "JUMP":
                    if woda.czy_dotyka_podloza():
                        woda.grawitacja = -20
                        woda.animacja = 1
                        if woda.czek == 0:
                            woda.czek = 5
                        else:
                            woda.czek -= 1
                    elif woda.grawitacja < 0:
                        woda.animacja = 2
                    else:
                        woda.animacja = 0
                    if woda.czek == 0:
                        woda.Y += woda.grawitacja
                        woda.grawitacja += 1
                    woda.prostokat.topleft = (woda.X, woda.Y)

        gracz.zsynchronizuj_pozycje()
        if not gracz.STATE == "SHOCK":
            na_podlozu = gracz.czy_dotyka_podloza()
        if na_podlozu:
            SKOK = False

        if na_podlozu and predkosc_y > 0:
            predkosc_y = 0

        if gracz.STATE != "JUMP" and gracz.STATE != "SHOCK":
            gracz.STATE = "WALK" if ruch_x and na_podlozu else "IDLE"

        SCENA.fill((60, 160, 170))
        koniec.rysuj(ANIMACJA_ENERGIA, SCENA, kamera_x, kamera_y)
        if koniec.prostokat.colliderect(gracz.prostokat):
            wygrana = True
            dzw_koniec.play()
            pygame.time.delay(1000)
            return
        #ZIEMIA
        for obiekt in obiekty_podloza:
            obiekt.rysuj(ANIMACJA, SCENA, kamera_x, kamera_y)
        #ENERGIA
        for energia in energie:
            if energia.BEING:
                energia.rysuj(ANIMACJA_ENERGIA, SCENA, kamera_x, kamera_y)
                if gracz.prostokat.colliderect(energia.prostokat) and serca != 3:
                    energia.BEING = False
                    serca += 1
        #MONETY
        for moneta in monety:
            if moneta.BEING:
                moneta.rysuj(ANIMACJA_ENERGIA, SCENA, kamera_x, kamera_y)
                if gracz.prostokat.colliderect(moneta.prostokat):
                    moneta.BEING = False
                    dzw_moneta.play()
                    monety_liczba += 1
        #GRACZ
        gracz.rysuj(ANIMACJA, SCENA, kamera_x, kamera_y)
        #POCISKI
        pociski_do_usuniecia = []
        for pocisk in pociski:
            if pocisk.kierunek == "PRAWO":
                pocisk.x += 5
            else:
                pocisk.x -= 5
            pocisk.prostokat.center = pocisk.x, pocisk.y
            SCENA.blit(pocisk.obrazek, (pocisk.prostokat.x - kamera_x, pocisk.prostokat.y - kamera_y))
            if pocisk.prostokat.collidelist(prostokaty_podloza ) != -1:
                pociski_do_usuniecia.append(pocisk)
        #WODY
        wody_do_usuniecia = []
        for woda in wody:
            if woda.STATE == "IDLE":
                if ANIMACJA_ENERGIA < 2:
                    woda.rysuj(ANIMACJA_ENERGIA, SCENA, kamera_x, kamera_y)
                else:
                    woda.rysuj(ANIMACJA_ENERGIA - 2, SCENA, kamera_x, kamera_y)
            elif woda.STATE == "WALK":
                woda.rysuj(ANIMACJA_ENERGIA, SCENA, kamera_x, kamera_y)
            elif woda.STATE == "JUMP":
                woda.rysuj(woda.animacja, SCENA, kamera_x, kamera_y)
            for pocisk in pociski:
                if woda.prostokat.colliderect(pocisk.prostokat):
                    if pocisk.moc >= 20:
                        woda.WODNE_ZYCIA -= 2
                    else:
                        woda.WODNE_ZYCIA -= 1
                    if woda.WODNE_ZYCIA <= 0:
                        wody_do_usuniecia.append(woda)
                    pociski_do_usuniecia.append(pocisk)
        wody = list(set(wody).difference(set(wody_do_usuniecia)))
        pociski = list(set(pociski).difference(set(pociski_do_usuniecia)))
        #KOLIZJE WODY I KOLCOW
        invincibility = False
        for lista in [wody, kolce]:
            for obiekt in lista:
                if obiekt in kolce:
                    obiekt.rysuj(ANIMACJA, SCENA, kamera_x, kamera_y)
                if gracz.mask.overlap(obiekt.mask, (gracz.prostokat.x - obiekt.prostokat.x, gracz.prostokat.y - obiekt.prostokat.y)) and not invincibility and serca > 0:
                    if ruch_x > 0:
                        predkosc_odbicia_x = -12
                    elif ruch_x < 0:
                        predkosc_odbicia_x = 12
                    if predkosc_y > 0:
                        gracz.prostokat.bottom = obiekt.prostokat.top
                        predkosc_y = -20
                    elif predkosc_y < 0:
                        gracz.prostokat.top = obiekt.prostokat.bottom
                        predkosc_y = 20
                    gracz.zsynchronizuj_pozycje()
                    serca -= 1
                    invincibility = True
        #INNE
        SCENA.blit(pusty_pasek, (gracz.prostokat.left - kamera_x - 6, gracz.prostokat.y - kamera_y - 20))
        SCENA.blit(pygame.transform.scale_by(pygame.image.load(f"assets/paski/PASEK_ENERGII.png").subsurface(0, 0, przerwa_na_pociski if przerwa_na_pociski < 20 else 20, 3), 3), (gracz.prostokat.left - kamera_x - 3, gracz.prostokat.y - kamera_y - 17))

        SCENA.blit(pusty_pasek, (gracz.prostokat.left - kamera_x - 6, gracz.prostokat.y - kamera_y - 50))
        SCENA.blit(pygame.transform.scale_by(pygame.image.load(f"assets/paski/PASEK_MOCY.png").subsurface(0, 0, moc if moc < 20 else 20, 3), 3), (gracz.prostokat.left - kamera_x - 3, gracz.prostokat.y - kamera_y - 47))

        Tekst_Monety = pygwidgets.DisplayText(SCENA, loc=(80, 110), value = str(monety_liczba), fontName = f"assets/monety/ARCADECLASSIC.TTF", fontSize = 60, textColor=(186, 164, 20))
        Tekst_Monety.show()
        Tekst_Monety.draw()
        SCENA.blit(pygame.transform.scale_by(pygame.image.load(f"assets/monety/MONEY_COUNTER.png"), 2), (20, 120))

        SCENA.blit(pygame.image.load(f"assets/przyciski/RAMA_PRZYCISKOW.png"), (460, 15))
        Przycisk_Menu.draw()
        Przycisk_Wyjscie.draw()
        if fullscreen:
            Przycisk_Ekranik.draw()
        else:
            Przycisk_Ekran.draw()

        for i in range(3):
            SCENA.blit(pygame.transform.scale_by(pygame.image.load(f"assets/serca/SERCE_PUSTE.png"), 1/2), (70*i + 30, 30))
        for i in range(serca):
            SCENA.blit(pygame.transform.scale_by(pygame.image.load(f"assets/serca/SERCE_PELNE.png"), 1/2), (70*i + 30, 30))
        if menu:
            SCENA.blit(pygame.image.load(f"assets/przyciski/MENU_USTAWIEN.png"), (36, 30))
            if autorzy:
                Tekst_Autorzy.draw()
                Przycisk_Jezyk.disable()
                Przycisk_Autorzy.disable()
            else:
                Przycisk_Jezyk.enable()
                Przycisk_Autorzy.enable()
                Przycisk_Jezyk.draw()
                Przycisk_Autorzy.draw()
            pygame.mixer_music.set_volume(0.3)
            dzw_pocisk.set_volume(0.5)
            dzw_pocisk.set_volume(0.5)
            Przycisk_Powrot.draw()
        else:
            pygame.mixer_music.set_volume(0.5)
            dzw_pocisk.set_volume(1)
            dzw_pocisk.set_volume(1)
            

        EKRAN.blit(pygame.transform.scale(SCENA, EKRAN.get_size()), (0, 0))

        if gracz.STATE == "JUMP":
            klatki_skoku += 1
            if klatki_skoku == 16:
                gracz.STATE = "IDLE"

        ZEGAR.tick(KLATKI_NA_SEKUNDE)
        pygame.display.update()

        if KLATKA == 11:
            KLATKA = 0
        else:
            KLATKA += 1
        if KLATKA % 12 == 0:
            if ANIMACJA == 4:
                ANIMACJA = 0
            else:
                ANIMACJA += 1
        if KLATKA % 15 == 0:
            if ANIMACJA_ENERGIA == 3: #to jednak animacja nie tylko dla energii, ale nie chce mi sie już nazwy zmieniać
                ANIMACJA_ENERGIA = 0
            else:
                ANIMACJA_ENERGIA += 1
        if KLATKA % 5 == 0:
            przerwa_na_pociski += 1
        if moc_wzrost and KLATKA % 2 == 0 and moc <= 20:
            moc += 1
            if moc == 20:
                dzw_ladowanie.play()
        elif not moc_wzrost:
            moc = 0
while True:
    if not wygrana:
        gra()
    else:
        pygame.quit()
        sys.exit()