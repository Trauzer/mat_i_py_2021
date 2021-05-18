##############################################
# Sprawdzanie, czy liczba jest liczbą pierwszą #
##############################################

def czy_pierwsza(x):
    # sprawdzanie czy liczba jest większa niż 1
    if x > 1:
        # pętla która iteruje od drugiego wyrazu, do określonego w parametrze
        for i in range(2, x):
            # sprawdzanie czy liczba jest podzielna przez każdy możliwa liczbę, jeśli tak to znaczy że nie zwraca false, jeśli nie to zwraca true
            if x % i == 0:
                return False
        return True
    return False

print(czy_pierwsza(7))
###############################################
# Sprawdzanie, czy liczba jest liczbą doskonałą #
###############################################

def czy_doskonala(n):
    s = 1

    # pęlta która iteruje od drugiego wyrazu, do wyrazu określonego w parametrze
    for i in range(2, n):
        # jeśli liczba jest podzielna przez wynik pętli, dodaj jej wynik do zmiennej s
        if n % i == 0:
            s += i

    # sprawdzanie czy liczba s jest równa n oraz czy n nie jest równe 1
    if n == s and n != 1:
        return True
    return False

#########################################
# Rozkładanie liczby na czynniki pierwsze #
#########################################

def czynnik_pierwszy(n):
    k = 2
    # pętla działa jeśli parametr n nie jest jedynką
    while n != 1:
        # pętla działa jeśli n jest podzielne przez 2
        while n % k == 0:
            # dzielenie parametru n przez k
            n //= k
            print(k) # wynik
        #jeśli liczba n nie jest podzielna przez k, dodaj liczbę do k
        k += 1

###############################################################
#Iteracyjna i rekurencyjna realizacja algorytmu Euklidesa + NWW #
###############################################################

# rekurencyjna #

def r_nwd(a, b):
    # sprawdza czy b jest większe od 0
    if b > 0:
        # funkcja odwołuję się do samej, przesyłając w parametrze b resztę z dzielenia
        return r_nwd(b, a % b)
    return a

# Iteracyjna #

def i_nwd(a, b):
    # pętla działa jeśli b jest większe od zera
    while b:
        # nadpisuję a jako b, b przyjmuję resztę z dzielenia a przez b
        a, b = b, a % b
    return a

##################################
# Największa wspólna wielokrotność #
##################################

def nww(a, b):
    #mnoży a przez b i dzieli to przez wynik nwd
    n = a * b // r_nwd(a, b)
    return n

#################################################################
#Iteracyjne i rekurencyjne obliczanie wartości liczb Fibonacciego #
#################################################################

# Iteracyjna #

def i_fibonacci(n):
    a, b = 0, 1
    for i in range(0, n):
        a, b = b, a + b
    return a

# Rekurencyjna #

def r_fibonacci(n):
    if n <= 1:
        return n
    return r_fibonacci(n - 1) + r_fibonacci(n - 2)

###################################
# Wydawanie reszty metodą zachłanną #
###################################

do_wydania = 6
monety = [1, 2, 5]

def wydawanie(do_wydania, monety):
    ilosc = 0
    historia = []

    while do_wydania > 0:
        nominal = 0
        for i in range(len(monety)):
            if do_wydania >= monety[i] > nominal:
                nominal = monety[i]
        do_wydania -= nominal

        historia.append(nominal)
        ilosc += 1

    return ilosc, historia

######################
# Sortowanie bąbelkowe #
######################

def sortowanie_babelkowe(tab):
    for i in range(len(tab)):
        for j in range(len(tab) - i - 1):
            if tab[j] > tab[j + 1]:
                tab[j + 1], tab[j] = tab[j], tab[j + 1]

########################
# Sortowanie przez wybór #
########################

def sortowanie_wybor(tab):
    for i in range(len(tab)):
        mini = i
        for j in range(i+1, len(tab)):
            if tab[mini] > tab[j]:
                mini = j
        tab[i], tab[mini] = tab[mini], tab[i]

######################################
# Sortowanie przez wstawnienie liniowe #
######################################

def wstawienie_sortowanie(a):
    for i in range(1, len(a)):
        liczba = a[i]

        while i > 0 and a[i - 1] > liczba:
            a[i] = a[i - 1]
            i -= 1
        a[i] = liczba

###########################
# Sortowanie przez scalanie #
###########################

def sortowanie_scal(tab):
    if len(tab) < 2:
        return tab

    i = j = k = 0
    mid = len(tab) // 2
    l, r = tab[:mid], tab[mid:]
    sortowanie_scal(l)
    sortowanie_scal(r)

    while i < len(l) and j < len(r):
        if l[i] < r[j]:
            tab[k] = l[i]
            i += 1
        else:
            tab[k] = r[i]
            j += 1
        k += 1

    while i < len(l):
        tab[k] = l[i]
        i += 1
        k += 1

    while j < len(r):
        tab[k] = l[i]
        j += 1
        k += 1

####################
# Sortowanie szybkie #
####################

def szybkie_sortowanie(t):
    # jeżeli tablica jest puista lub ma jeden lement, to nie trzeba nic robić, można ją zwrócić
    if len(t) <= 1:
        return t

    # wybierasz pivot (tutaj na końcu)
    pivot = t[-1]
    smaller = []
    greater = []

    # wszystkie mniejsze lub równe wartości od pivota ida do listy smaller a większe do greater
    # len(t) - 1, bo pracujemy na lementach bez ostatniego, którym jest pivot
    for i in range(0, len(t) - 1):
        if t[i] <= pivot:
            smaller.append(t[i])
        else:
            greater.append(t[i])

    # zwraczasz tablicę, gdzie wszystkie mniejsze wartości są po lewej, a więsze po prawej od pivota
    # a pivot trafia na miejsce końcowe w tablicy wyjściowej

    return szybkie_sortowanie(smaller) + [pivot] + szybkie_sortowanie(greater)

######################
# Sortowanie kubełkowe #
######################

def sortowanie_kubelkowe(arr):
    kubelek = [[] for _ in range(len(arr))]
    wynik = []

    for i in range(len(arr)):
        j = int(arr[i] / (max(arr) / len(arr)))
        if j != len(arr):
            kubelek[j].append(arr[i])
        else:
            kubelek[len(arr) - 1].append(arr[i])

    for z in range(len(arr)):
        wstawienie_sortowanie(kubelek[z])

    for x in range(len(arr)):
        wynik += kubelek[x]
    return wynik

###############################
# Szybkie podnoszenie do potęgi #
###############################

def szybkie_potegowanie(a, n):
    if n == 0:
        return 1 * (a != 0)
    # jeżeli wykładnik jest nieparzysty, to zmniejsz o jeden, by stał się parzysty,
    # a następnie oblicz potęgę a do parzystego wykładnika i pomnóż to przez a,
    # aby dostać a * a^parzysty_wykładnik.
    # na przykład: a^5 = a^4 * a
    if n % 2 == 1:
        return szybkie_potegowanie(a, n - 1) * a
    # dla parzystego wykładnika szukamy potęgę z wykładnikiem o połowę mniejszym.
    # robiąc to, można dojść do a^2, co potem się składa na a^4 itd...
    # np. a^4 = a^2 * a^2.
    # kiedy n == 2, to funkcja szuka a^1, bo 2 div 2 == 1.
    # kiedy n == 1, to funkcja szuka a^0 * a, bo 1 jest liczbą nieparzystą, więc trafia do drugiego warunku.
    a = szybkie_potegowanie(a, n // 2)
    return a * a

##################################################################
# Wyznaczanie miejsc zerowych funkcji metodą połowienia - bisekcja #
##################################################################

def f(x): #To jest funkcja liniowa
    return -4 * x + 2

def bisekcja(a, b, precyzja=0.0001):
    if f(a) * f(b) >= 0:
        return
    c = a
    while b - a >= precyzja:
        c = (a + b) / 2
        if f(c) == 0.0:
            break
        if f(c) * f(a) < 0:
            b = c
        else:
            a = c
    return c

###################################################
#Sprwadzanie, czy dany ciąg znaków tworzy palindrom #
# (czyli taki sam wyraz od tyłu np. Anna -> annA)   #
###################################################

def czy_palindrom(string):
    lista = list(string)
    if lista == lista[::-1]:
        return True
    return False

##########################################################################
# Sprawdzanie, czy dany ciąg znaków tworzy anagram #
# (czyli inny wyraz złożony z tych samych liter np. Niedziela -> Dzielenia #
##########################################################################

def czy_anagram(string,string2):
    if sorted(string) == sorted(string2):
        return True
    return False

############################
# Porządkowanie alfabetyczne #
############################

#Bierzemy po prostu sortowanie bąbelkowe, dajemy ciąg znaków przez nie i powinien wyjść wynik


##############################
#Wyszukiwanie wzorca w tekście #
##############################

def wzorzec(tekst, wzor):
    for i in range(len(tekst)):
        j = 0
        while j < len(wzor) and tekst[i + j] == wzor:
            j += 1
        if j > 0 and j == len(wzor):
            return True
    return False

###############
# Alfabet morsa #
###############

#Pierdole to nie chcę mi się, za dużo jebania

###########################################################################################################
# Szyfr AtBash (Jest to monoalfabetyczny szyfr podstawieniowy, ograniczony. Zasada jego działania polega na #
# podstawieniu zamiast danej litery, litery leżącej po drugiej stronie alfabetu w takiej samej odległości.  #
# Np. zamiast litery A powinniśmy podstawić literę Z, za literę C wstawiamy literę X.)                      #
###########################################################################################################

#Z neta i uj
def atbash(txt):
    txt = list(txt)
    for i in range(len(txt)):
        if "A" <= txt[i] <= "Z":  # wielkie litery
            txt[i] = chr(ord("Z") - (ord(txt[i]) - ord("A")))

        if "a" <= txt[i] <= "z":  # małe litery
            txt[i] = chr(ord("z") - (ord(txt[i]) - ord("a")))

        if txt[i] == " ":
            txt[i] = " "

    return "".join(txt)

#################################################################################################
# Transpocyzyjnosć (Szyfry przestawieniowe dokonują przestawienia znaków w tekście.               #
# Tekst zaszyfrowany jest permutacją tekstu jawnego, tzn. zawiera wszystkie znaki tekstu jawnego, #
# jednak ustawione w innej kolejności. Operacja taka nosi nazwę transpozycji.)                    #
#################################################################################################

def przes(tekst, jump):
    tekst = list(tekst)
    for i in range(0, len(tekst)-1, jump):
        tekst[i], tekst[i + 1] = tekst[i + 1], tekst[i]
    return "".join(tekst)


#################################################################################
# Szyfr cezara (Jest to rodzaj szyfru podstawieniowego,                           #
# w którym każda litera tekstu jawnego (niezaszyfrowanego) zastępowana jest inną, #
# oddaloną od niej o stałą liczbę pozycji w alfabecie.                            #
# Jeżeli przesunięcie będzie równie 13, uzyskamy szyfr ROT13.                     #
#################################################################################

def koduj(wiadomosc, klucz):
    wynik = ""
    wiadomosc = wiadomosc.upper().strip().replace(" ", "")
    for i in wiadomosc:
        wynik += chr((ord(i) + klucz - 65) % 26 + 65)
    return wynik

def dekoduj(wiadomosc, klucz):
    klucz *= -1
    return koduj(wiadomosc, klucz)


#################################################################################
#############                                                     ###############
#############             Funkcje wbudowane i metody              ###############
#############                                                     ###############
#################################################################################

###################
# Funkcje wbudowane #
###################


# abs() -> Zwraca wartość bezwględna liczby
# set() -> Zwraca zbiór
# dict() -> Zwraca słownik
# tuple() -> Zwraca krotkę
# frozenset() -> Zwraca zbiór niemożliwy do edycji
# list() -> Zwraca listę
# str() -> Zwraca string
# bool() -> Zwraca prawdę/fałsz
# int() -> Zwraca liczbę całkowitą
# float() -> Zwraca liczbę zmiennoprzecinkową
# min() -> Zwraca minimalna wartość z obiektu
# sum() -> Zwraca sume liczb w obiekcie
# max() -> Zwraca maksymalną liczbę z obiektu
# pow() -> Zwraca potęgę
# hex() -> Zwraca wartość heksadecymalną liczby dzisiętnej
# bin() -> Zwraca wartość binarną liczby dzisiętnej
# oct() -> Zwraca wartość oktalną liczby dzisiętnej
# complex() -> Zwraca liczbę zespoloną
# id() -> Zwraca adres komórki w pamięci zmiennej
# sorted() -> Sortuje listę
# len() -> Zwraca długość obiektu
# input() -> Pobiera wartość na wejściu
# print() -> Wyświetla wartość
# range() -> Zwraca sekwencje liczb
# round() -> Zaokrągla liczbę
# open() -> Podpięcie pliku
# format() -> Formaty stringa
# zip() -> Łączenie obiektów
# map() -> Rzutowanie obiektów
# any() -> Zwraca True, jeżeli któryś element w obiekcie jest prawdą
# all() -> Zwraca True, jeżeli każy element w obiekcie jest prawdą
# ord() -> Zwraca numer reprezentujący znak w tablicy UNICODE
# chr() -> Zwraca znak numeru z tablicy UNICODE
# help() -> System pomocy
# type() -> Zwraca klase zmiennej
# reversed() -> Zwraca odwróconą listę
# eval() -> Jeżeli string w zmiennej jest poprawnym kodem pythona wykonuje go
# iter() -> Tworzy iterator
# next() -> Zwraca kolejny element iteratora
# divmod() -> Zwraca krotke dzielnia i reszte z tego dzielenia
# enumerate(iterable, start=0) -> Zwraca krotke ponumerowanych elementów
# isinstance() -> Zwraca prawde jeżeli dany obiekt jest danego typu
# filter() -> Zwraca iterator funkcji, która zwraca true/false. Jeżeli true filtruje obiekt zgodnie z wartościami z funkcji.
# callable() -> Zwraca prawde jeżeli obiekt jest gotowy do wywołania

##########################################################################################
# STRING                                                                                   #
# Wszystkie metody na napisach zwracają wartości. Nie zmieniają oryginalnego ciągu znaków. #
##########################################################################################


# .capitalize() -> zmienia pierwszy znak na duży
# .lower() -> zmienia ciąg na małe litery
# .upper() -> zmienia ciąg na wielkie litery
# .center(length, char = " ") -> wyśrodkowany string
# .count(value, start = 0, end = -1) -> zwraca ilość wystąpień danego znaku
# .endswith(value, start = 0, end = -1) -> True jeżeli kończy sie podaną wartością
# .find(value, start = 0, end = -1) -> zwraca index pierwszego znaku szukanego ciągu, -1 jeżeli nie ma
# .index() -> To samo co find tylko tutaj zwraca błąd, jeżeli znaku nie ma w stringu
# .isalpha() -> True jeżeli same litery
# .isdecimal() -> True jeżeli same liczby
# .islower() -> True jeżeli same małe znaki
# .isnumeric() -> True jeżeli same liczby ascii
# .isspace() -> True jeżeli same białe znaki
# .istitle() -> True jeżeli pierwsza litera każdego słowa jest wielka
# .isupper() -> True jeżeli same duze litery
# .islower() -> True jeżeli same małe litery
# .title() -> zmienia pierwszy znak każdego słowa na wielki
# .swapcase() -> zamienia małe na wielkie, wielkie na małe litery
# .strip(char) -> usuwa białe znaki z początku i końca lub znaki podane jako argument
# .splitlines(keeplinebreaks = False) -> zwraca liste ciągu znaków odzielonych końcem lini
# .split(separator, maxsplit = -1) -> zwraca liste ciągu znaków odzielonych argumentem
# .replace(x, y, count) -> zamienia x na y
# ".".join(iterable) -> łączy ciągi znaków w tym wypadku kropką

########
# LISTY #
########


# .append() -> Dodaje element na koniec listy
# .clear() -> Czyści liste
# .copy() -> Zwraca płytką kopię listy
# .count(value) -> Zwraca liczbę wystąpień argumentu
# .extend() -> Rozszerza listę
# .index() -> Zwraca index pierwszego napotkanego argumentu
# .insert(pos, elmnt) -> Wstawia element na dany index
# .pop(pos = -1) -> Usuwa element na danym indexie, zwraca go również
# .remove() -> Usuwa pierwszy element o danej wartości
# .reverse() -> Odwraca listę
# .sort(reverse = True | False, key = myFunc) -> Sortuje listę w miejscu

##########
# SŁOWNIKI #
##########


# .clear() -> Czyści słownik
# .copy() -> Plytka kopia
# .get(keyname, value) -> Zwraca wartość danego klucza
# .fromkeys(x, y) -> Zwraca słownik klucza i wartości
# .items() -> Zwraca listę krotek kluczy i wartości
# .keys() -> Zwraca listę kluczy
# .pop(keyname, defaultvalue) -> Usuwa element z danym kluczem, jeżeli nie ma zwraca wartość argumentu "defaultvalue"
# .popitem() -> Usuwa ostatni wstawiony do słownika element
# .update() -> Updates the dictionary with the specified key-value pairs
# .values() -> Zwraca listę wartości

########
# ZBIORY #
########


# .add() -> Dodaje element
# .clear() -> Usuwa wszystkie elementy
# .copy() -> Zwraca kopie
# x.difference(y) -> Zwraca zbiór elementów z x których nie ma w y
# .discard() -> Usuwa dany element, nie zwraca błędu jeżeli go nie ma
# x.intersection(y) -> Zwraca zbiór z wartościami które występują w obu zbiorach
# x.isdisjoint(y) -> Zwraca prawdę, jeżeli nie ma takiego elementu który jest w obu zbiorach
# x.issubset(y) -> Zwraca prawdę, jeżeli wszystkie elementy z x są w y
# .pop() -> Usuwa randomowy element ze zbioru, również go zwraca
# .remove() -> Usuwa dany element ze zbioru
# x.symmetric_difference(y) -> Zwraca elementy które nie są częscią wspólną zbiorów
# .union() -> Zwraca zbiór wszystkich elementów bez powtórzeń

########
# KROTKI #
########

# .count(x) -> Zwraca liczbę powtórzeń wartości
# .index(x) -> Zwraca index wartości i błąd jeżeli wartości nie ma
