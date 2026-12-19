"""The guides in Polish: guides/en.py's, translated; the syntax is there."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Jak zainstalować tarczę na zegarku Garmin · Glean",
        "h1": "Jak zainstalować tarczę na zegarku Garmin",
        "description": "Zainstaluj tarczę Connect IQ z telefonu w minutę, przełączaj tarcze na zegarku, zmieniaj "
                       "ich ustawienia i usuwaj te, których już nie używasz.",
        "text": """
Każdy zegarek Garmin z Connect IQ może nosić tarczę zrobioną przez kogoś innego niż Garmin: fēnix, epix, Forerunner, Venu, vívoactive, Instinct, Enduro, MARQ i inne. Instaluje się ją z telefonu, przez aplikację Connect IQ Store, a zegarek zachowuje ją na stałe.

## Zainstaluj tarczę z telefonu

1. Zainstaluj aplikację Connect IQ Store z App Store lub Google Play i zaloguj się kontem Garmin: tym samym, którego używa Garmin Connect.
2. Sprawdź, czy u góry aplikacji wybrany jest Twój zegarek. Jeśli masz kilka urządzeń Garmin, sklep pokazuje tylko tarcze działające na wybranym.
3. Znajdź tarczę: po nazwie w wyszukiwarce sklepu albo z jej strony tutaj, bo każda strona tarczy ma przycisk otwierający ją w sklepie.
4. Wybierz Zainstaluj. Płatna tarcza najpierw prosi o zapłatę, jednorazową, przez Garmin.
5. Trzymaj zegarek blisko telefonu podczas synchronizacji. Tarcza pojawi się na zegarku, gdy pobieranie się zakończy.

## Przełączaj tarcze na zegarku

Na tarczy przytrzymaj przycisk Menu i wybierz tarczę zegarka; na dotykowym Venu lub vívoactive możesz też dotknąć tarczy i przytrzymać. Przewiń zainstalowane tarcze i wybierz jedną, by ją nosić. Tarcze Garmina zostają na liście, więc zawsze możesz wrócić.

## Zmień to, co pokazuje tarcza

Ustawienia tarczy zmienia się w telefonie, nie na zegarku. W aplikacji Connect IQ Store otwórz zainstalowane tarcze swojego zegarka, wybierz tarczę, a potem Ustawienia. Zapisz, a zegarek przyjmie zmianę przy następnej synchronizacji. [[customize-garmin-watch-face|Jak zmienić to, co pokazuje tarcza]] omawia, co można wybrać.

## Usuń tarczę

Na tej samej liście zainstalowanych tarcz w aplikacji wybierz tarczę i usuń ją. Zegarek ma miejsce na ograniczoną liczbę tarcz i aplikacji, więc warto usuwać te, których już nie nosisz. Kupioną tarczę możesz zainstalować ponownie w każdej chwili, bez ponownej zapłaty.

## Wypróbuj, zanim zapłacisz

[[siffra]], [[kol]], [[gitter]], [[flyg]] i [[glob]] mają w sklepie darmowe wersje próbne: zainstaluj ją jak każdą inną tarczę, a cała tarcza działa przez dwa dni, zanim zdecydujesz. Aby ją zachować, kup tarczę w sklepie albo [[unlock|kod odblokowujący]] tutaj.

[[cards:siffra,kol,glob]]

## Gdy coś pokazuje --

Tarcza pokazuje -- tam, gdzie nie ma jeszcze nic prawdziwego do pokazania: pogodę, dopóki zegarek nie dostanie prognozy przez Garmin Connect w telefonie, wschód i zachód słońca, dopóki zegarek nie wie, gdzie jesteś. [[help|Strona pomocy]] (po angielsku) wyjaśnia każdy przypadek.

## Gdy tarcza nie chce się zainstalować

Tarcza, która zostaje w kolejce albo nigdy nie pojawia się na liście w zegarku, jeszcze do niego nie dotarła: [[garmin-watch-face-not-showing|tarcza, która nie chce się zainstalować ani pokazać]] omawia rozwiązania.
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Jak zmienić to, co pokazuje tarcza zegarka Garmin · Glean",
        "h1": "Jak zmienić to, co pokazuje tarcza zegarka Garmin",
        "description": "Wybierz odczyty, kolory i format godziny tarczy Connect IQ: tętno, Body Battery, pogodę, "
                       "wschód słońca, 12 lub 24 godziny i ustawienia, które warto znać.",
        "text": """
Większość tarcz Connect IQ zostawia wybór Tobie: które odczyty gdzie stoją, jakie kolory, czy widać sekundy. Garmin trzyma te wybory w telefonie, dzięki czemu sama tarcza pozostaje prosta.

## Gdzie są ustawienia

1. Otwórz w telefonie aplikację Connect IQ Store, z Twoim zegarkiem wybranym u góry.
2. Otwórz zainstalowane tarcze zegarka i wybierz tarczę.
3. Wybierz Ustawienia, zmień, co chcesz, i zapisz.
4. Trzymaj zegarek blisko telefonu: przyjmie zmianę przy następnej synchronizacji.

## Co możesz wybrać

Na tarczy Glean każde miejsce na odczyt może pokazać jedno z nawet dwudziestu źródeł albo zostać puste:

- Tętno, kroki, kalorie, dystans, piętra i minuty intensywności
- Body Battery, stres, oddech i Pulse Ox
- Pogodę z najwyższą i najniższą temperaturą dnia, wschód i zachód słońca
- Ciśnienie barometryczne i wysokość
- Czas regeneracji, a na nowszych zegarkach VO2 max i wynik snu
- Powiadomienia i baterię zegarka

Wskaźniki, pierścienie i łuki przyjmują źródło z celem lub pełną skalą: kroki, Body Battery, stres, piętra, minuty intensywności albo baterię.

## Kolory, zegar i sekundy

Większość tarcz ma motywy lub warianty kolorystyczne do wyboru. Płatne tarcze, które piszą godzinę cyframi, trzymają się ustawienia 12 lub 24 godzin zegarka albo tego, które wybierzesz; płatne tarcze pokazują temperaturę w °C lub °F tak, jak ustawiony jest zegarek, albo jak wybierzesz; a każda płatna tarcza ma ustawienie Sekundy, domyślnie włączone.

## Przytrzymaj odczyt, by go otworzyć

Na zegarku z ekranem dotykowym i aktualnym oprogramowaniem dotknij i przytrzymaj odczyt na płatnej tarczy Glean: zegarek otworzy własny podgląd tego odczytu, ten, do którego doszedłbyś przewijając, ze wszystkimi szczegółami. Przytrzymaj datę, by otworzyć kalendarz.

## Tarcze z największym wyborem

[[datum]] ma sześć odczytów i dwa wskaźniki na obrzeżu; [[lage]] sześć, z których każdy mówi, czy jesteś na dobrej drodze, nad wykresem ostatnich godzin; [[knut]] sześć z dwoma wskaźnikami celu; a [[ruta]] pięć, na wyrazistych kolorowych kafelkach. Wszystkie [[data|nasze tarcze z danymi]] działają tak samo.

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Tarcze do Garmin Instinct 3, Instinct E i Instinct 2 · Glean",
        "h1": "Tarcze do zegarka Garmin Instinct",
        "description": "Tarcze Connect IQ zrobione dla czarno-białego ekranu Instincta i jego okrągłego okienka: "
                       "które działają na Instinct 3 Solar, Instinct E i Instinct 2 i jak je wypróbować za darmo.",
        "text": """
Ekran Instincta nie przypomina żadnego innego Garmina: czarno-biały, w kształcie półośmiokąta, z małym okrągłym okienkiem w prawym górnym rogu. Tarcza zrobiona dla okrągłych kolorowych ekranów do niego nie pasuje, dlatego tak niewiele tarcz Connect IQ w ogóle działa na Instinkcie. [[kol]], [[gitter]] i [[flyg]] zostały dla niego narysowane: każda układa swoją tarczę wokół okienka i z niego korzysta, a każda ma wersję jasną na czarnym i ciemną na jasnym.

[[cards:kol,gitter,flyg]]

## Kol: duża godzina i Twoje dane

[[kol]] to tarcza taktyczna: pas karbonowego splotu, godzina tak duża, jak pozwala panel, z sekundami, pasek kroków i trzy odczyty z podpisami. Okrągłe okienko trzyma tętno na pierścieniu, a obok datę i pasek Body Battery.

## Gitter: szwajcarska siatka

[[gitter]] stawia godziny nad minutami bardzo grubym groteskiem, minuty wycięte z czarnego bloku, sekundy z okrągłego okienka, a trzy odczyty w komórkach siatki.

## Flyg: wysokościomierz pilota

[[flyg]] stawia obok okienka lotniczy wysokościomierz z szerokimi wskazówkami godzin i minut, a z okienka robi bęben wysokości: Twoja wysokość, odczytana jak przez pilota.

## Które Instincty

- Instinct 3 Solar 45 mm i 50 mm, Instinct E 40 mm i 45 mm: sklep Garmina sprzedaje wszystkie trzy tarcze i ich darmowe wersje próbne.
- Instinct 2, Instinct 2S, Instinct 2X Solar i Descent G1: Garmin nie sprzedaje na nie płatnych tarcz, więc drogą jest darmowa wersja próbna. Zainstaluj ją ze sklepu, a gdy miną jej dwa dni, [[unlock|kod odblokowujący]] z tej strony zostawi ją na zegarku na dobre.

Instinct Crossover, po którego ekranie przesuwają się prawdziwe wskazówki, i kolorowy Instinct 3 AMOLED nie są jeszcze na liście.

## Także na okrągłych zegarkach

Wszystkie trzy tarcze działają też na okrągłych, kolorowych zegarkach Garmin, od fēnixa i Forerunnera po Venu, więc tarcza może pójść z Tobą na następny zegarek. [[instinct|Strona Instinct]] pokazuje je razem, a [[install-garmin-watch-face|jak zainstalować tarczę]] przeprowadza przez kolejne kroki.
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Tarcze do Garmin fēnix 8: AMOLED, Solar i Pro · Glean",
        "h1": "Tarcze do zegarka Garmin fēnix 8",
        "description": "Tarcze Connect IQ do każdego fēnixa 8: co pasuje do AMOLED, do ekranu memory-in-pixel "
                       "wersji Solar i do Pro, i co tarcza potrafi na nim, czego nie potrafią starsze zegarki.",
        "text": """
Każda tarcza Glean działa na każdym fēnixie 8: AMOLED 43, 47 i 51 mm, Solar 47 i 51 mm oraz fēnix 8 Pro, także MicroLED, razem z tactix 8 i quatix 8, które mają te same ekrany. Która tarcza pasuje do Twojego, zależy przede wszystkim od ekranu.

## Na AMOLED

AMOLED pokazuje głęboką czerń i pełną gamę kolorów, więc tarcze zbudowane na obrazie wyglądają na nim najlepiej: zorza [[norrsken]], żarzące się fraktalne drzewo [[gren]], choinka [[julnatt]] na zaśnieżonym placu. Gdy zegarek odpoczywa, tryb zawsze włączony pomija obraz i zostawia oszczędną, przyciemnioną wersję tarczy, więc ekran zużywa mało.

[[cards:norrsken,gren,julnatt]]

## Na Solar

Ekran memory-in-pixel wersji Solar jest zawsze włączony, najlepiej czyta się go w pełnym słońcu i ma 64 kolory. Pasują do niego tarcze z dużymi cyframi i wyraźnym kontrastem: [[klar]] rysuje tam ciemną godzinę na jasnym tle, [[stor]] ma motyw Paper, a [[siffra]] stawia godziny nad minutami tak duże, jak pozwala ekran. Na tym ekranie sekundy tykają dalej, gdy zegarek odpoczywa.

[[cards:klar,stor,siffra]]

## Co dodaje fēnix 8

- Dotyk: przytrzymaj odczyt na płatnej tarczy Glean, a zegarek otworzy własny podgląd tego odczytu; przytrzymaj datę, by otworzyć kalendarz.
- VO2 max i wynik snu, odczyty, których starsze zegarki nie dają tarczy.
- Pamięć, która mieści wygenerowany obraz pod tarczą, dlatego nasze tarcze z obrazem działają tylko na nowszych zegarkach.

## Dane na szlak

fēnix to zegarek na długie dni w terenie, a tarcza z danymi stawia wszystko, co sprawdzasz, na jednym ekranie: [[karta]] kładzie siedem odczytów na ciemnej mapie topograficznej, [[knut]] sześć z dwoma wskaźnikami celu, a [[lage]] sześć, z których każdy mówi, czy jesteś przed planem czy za nim, z wykresem ostatnich godzin. [[flyg]] odczytuje Twoją wysokość jak wysokościomierz pilota.

[[cards:karta,knut,lage]]

Strona każdej tarczy podaje zegarki, na których działa, a [[install-garmin-watch-face|jak zainstalować tarczę]] przeprowadza przez kolejne kroki.
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "Tarcze zegarka Garmin, które pokazują Body Battery · Glean",
        "h1": "Tarcze zegarka Garmin, które pokazują Body Battery",
        "description": "Tarcze, które pokazują Twoje Body Battery: jako liczbę, wskaźnik, wykres ostatnich godzin "
                       "albo obraz, który się z nim zmienia, od spadających liści po odpływ.",
        "text": """
Body Battery to szacunek Garmina, ile energii masz w zapasie, od 0 do 100: ładuje się, gdy śpisz i odpoczywasz, a rozładowuje przez aktywność i stres. Tarcze Garmina chowają je w małym polu, jeśli w ogóle. Te tarcze stawiają je tam, gdzie widzisz je jednym spojrzeniem.

## Obraz, który jest Twoim Body Battery

Na tych tarczach sam obraz mówi, ile Ci zostało:

- [[lov]]: wypoczęty, masz na gałęzi wszystkie osiemnaście liści w czerwieni, pomarańczy i złocie; gdy dzień zużywa energię, opadają na wzgórze poniżej.
- [[blom]]: po dobrej nocy każdy kwiat wiśni jest otwarty, a potem zamykają się jeden po drugim.
- [[eng]]: pole lawendy kwitnące aż po horyzont, które wraca do pąków.
- [[hav]]: rano przypływ sięga stóp wydmy, a w ciągu dnia woda się cofa.
- [[fjaril]]: witrażowy motyl, którego szybki ciemnieją od końców skrzydeł w dół. Jest darmowy.

[[cards:lov,hav,fjaril]]

## Wykres ostatnich godzin

[[kurva]] rysuje Body Battery obok tętna, stresu, ciśnienia lub wysokości, nawet dwanaście godzin wstecz, z najwyższą i najniższą wartością okresu. [[lage]] rysuje pod godziną wykres ostatnich 4, 12 lub 24 godzin, a [[logg]] daje mu własną linię z paskiem dziesięciu komórek.

## Wskaźnik lub pierścień

[[kol]] zaczyna z Body Battery na jednym z dwóch łuków na obrzeżu, [[datum]] może je postawić na wskaźniku na obrzeżu, a [[ringar]] na jednym z trzech pierścieni celu.

[[cards:kurva,kol,ringar]]

## Dowolne pole, na każdej tarczy

Na każdej tarczy Glean z odczytami każde pole może pokazać Body Battery: wybierz je w ustawieniach tarczy w aplikacji Connect IQ Store. [[customize-garmin-watch-face|Jak zmienić to, co pokazuje tarcza]] omawia to krok po kroku. Tarcza pokazuje je na każdym zegarku, który mierzy Body Battery.
""",
    },
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "title": "Tarcze do Garmin Forerunner 255, 265, 955 i każdego modelu · Glean",
        "updated": "2026-12-11",
        "h1": "Tarcze do zegarka Garmin Forerunner",
        "description": "Tarcze Connect IQ do każdego Forerunnera: co pasuje do AMOLED w modelach 165, 265, 570, 965 "
                       "i 970, co do 255 i 955 w ostrym słońcu i które tarcze działają na starszych 245 i 945.",
        "text": """
Forerunner to zegarek do treningu, a jego tarcza to to, na co patrzysz między biegami: godzina, regeneracja, ile energii zostało na resztę dnia. Każda tarcza Glean działa na Forerunnerach 70, 165, 170, 255, 265, 570, 955, 965 i 970, w każdym rozmiarze i wersji Music. To, która pasuje do Twojego, zależy przede wszystkim od ekranu.

## Na Forerunnerach z AMOLED

Forerunnery 70, 165, 170, 265, 570, 965 i 970 mają ekrany AMOLED: głęboką czerń i pełną gamę kolorów, więc tarcze zbudowane na obrazie wyglądają na nich najlepiej. [[norrsken]] stawia godzinę nad zorzą polarną, [[gren]] obok fraktalnego drzewa z żarzącego się światła, [[dyning]] obok załamującej się fali. Gdy zegarek odpoczywa, tryb always-on pomija obraz i zostawia oszczędną, przygaszoną wersję tarczy.

[[cards:norrsken,gren,dyning]]

## Na 255 i 955

Forerunnery 255 i 955 mają ekran memory-in-pixel: zawsze włączony, najczytelniejszy w ostrym słońcu, z 64 kolorami. Pasują do niego tarcze z dużymi cyframi i wyraźnym kontrastem: [[klar]] rysuje tam ciemną godzinę na jasnym tle, [[stor]] ma motyw Papier, a [[tavla]] stawia pod godziną cztery odczyty dużym krojem. Na tym ekranie sekundy tykają dalej, gdy zegarek odpoczywa.

[[cards:klar,stor,tavla]]

## Dane na dni treningowe

Tarcza z danymi zbiera na jednym ekranie to, co sprawdza biegacz. [[lage]] daje czternaście odczytów wokół dużej godziny, a każdy mówi, czy jesteś przed swoim tempem, czy za nim. [[kurva]] rysuje wykresy ostatnich godzin tętna, Body Battery i stresu. [[ruta]] kładzie każdy odczyt na wyrazistym kolorowym kafelku, czytelnym z odległości wyciągniętej ręki. Na każdej z nich pole może pokazać czas regeneracji, a na nowszych Forerunnerach także VO2 max i ocenę snu.

[[cards:lage,kurva,ruta]]

## Co dają nowsze Forerunnery

- Dotyk: na Forerunnerze z ekranem dotykowym przytrzymaj odczyt na płatnej tarczy Glean, a zegarek otworzy dla niego swój własny skrót; przytrzymaj datę, by otworzyć kalendarz.
- VO2 max i ocenę snu, odczyty, których starsze zegarki nie dają tarczy.
- Pamięć na wygenerowany obraz za tarczą, dlatego nasze tarcze z obrazem wymagają nowszego zegarka.

## Forerunner 245, 645, 745 i 945

Garmin nie sprzedaje na nie płatnych tarcz, więc naszych płatnych tarcz nie ma dla nich w sklepie. Są za to darmowe: [[vila]], [[fjaril]] i [[lykt]]. Są też darmowe wersje próbne tarcz [[siffra]], [[kol]], [[gitter]] i [[flyg]]: zainstaluj jedną ze sklepu, a gdy minie jej okres dwóch dni, [[unlock|kod odblokowujący]] z tej strony zostawi ją na Twoim zegarku na stałe.

[[cards:siffra,kol,vila]]

Strona każdej tarczy wymienia zegarki, na których działa, a [[install-garmin-watch-face|jak zainstalować tarczę]] przeprowadza przez kolejne kroki.
""",
    },
    {
        "slug": "garmin-weather-watch-face",
        "date": "2026-12-07",
        "title": "Tarcze zegarka Garmin z pogodą i prognozą · Glean",
        "h1": "Tarcze zegarka Garmin z pogodą",
        "description": "Tarcze, które pokazują pogodę: temperaturę, najwyższą i najniższą temperaturę dnia, prognozę "
                       "narysowaną jako krajobraz, wschód i zachód słońca, i dlaczego tarcza czasem pokazuje --.",
        "text": """
Zegarek Garmin dostaje pogodę z telefonu: Garmin Connect pobiera prognozę dla miejsca, w którym jesteś, i przekazuje ją zegarkowi przy synchronizacji. Tarcza może pokazać z tego wszystko, od temperatury teraz po najbliższe dwanaście godzin.

## Prognoza jako obraz

W [[prognos]] krajobraz jest prognozą: wzgórze, którego grzbiet to temperatura na najbliższe dwanaście godzin, najcieplejsza godzina najwyżej, ze smugami deszczu nad godzinami, w które może padać, a pod nim temperatura za trzy, sześć i dziewięć godzin. [[dygn]] rysuje Twój dzień jako 24-godzinny pierścień oświetlony od wschodu do zachodu słońca, pod niebem w kolorze tej godziny, z pogodą oraz najwyższą i najniższą temperaturą dnia. [[karta]] daje osiem odczytów na ciemnej mapie topograficznej, a wśród nich pogodę.

[[cards:prognos,dygn,karta]]

## Pogoda na swoim miejscu

Niektóre tarcze mają stałe miejsce na pogodę obok godziny. [[klar]] pokazuje ją u dołu swojej ogromnej godziny, obok daty; [[tavla]] zaczyna z nią na jednym z czterech dużych kafelków; [[dag]] pokazuje ją pod dniem tygodnia.

[[cards:klar,tavla,dag]]

## W dowolnym polu

Na każdej tarczy Glean z odczytami pole może pokazać:

- Pogodę: temperaturę teraz, z ikoną nieba
- Prognozę najwyższej i najniższej temperatury dnia, jako 19°/9°
- Najbliższy wschód albo zachód słońca

Wybierasz je w ustawieniach tarczy; [[customize-garmin-watch-face|Jak zmienić to, co pokazuje tarcza]] omawia to krok po kroku. Temperatury idą za jednostką Twojego zegarka, a płatne tarcze pozwalają wybrać °C lub °F dla samej tarczy.

## Niebo, które idzie za słońcem

Na [[fjell]], [[hav]], [[eng]], [[blom]] i [[lov]] samo niebo mówi, jaka jest pora dnia: przechodzi od świtu przez dzień i zmierzch do nocy zgodnie z tym, gdzie naprawdę jest słońce, wyliczonym z Twojej lokalizacji.

[[cards:fjell,hav,eng]]

## Gdy pogoda pokazuje --

Tarcza pokazuje -- tam, gdzie nie ma nic prawdziwego do pokazania, nigdy nie zgaduje. Pogoda pojawi się, gdy zegarek otrzyma prognozę: trzymaj telefon połączony i Garmin Connect uruchomiony, i sprawdź, czy pokazuje ją własny skrót pogody na zegarku. Wschód i zachód słońca wymagają wiedzy, gdzie jesteś: z lokalizacji pogody albo z ostatniej aktywności z GPS. [[help|Strona pomocy]] wyjaśnia każdy przypadek.
""",
    },
    {
        "slug": "garmin-moon-phase-watch-face",
        "date": "2026-12-07",
        "title": "Tarcze zegarka Garmin z fazą księżyca · Glean",
        "h1": "Tarcze zegarka Garmin z fazą księżyca",
        "description": "Tarcze, które pokazują księżyc w dzisiejszej prawdziwej fazie, wyliczonej na zegarku: w okienku "
                       "na szóstej, obok daty, nad cmentarzem, polem dyń albo morzem.",
        "text": """
Niewiele tarcz pokazuje księżyc takim, jaki naprawdę jest dziś wieczorem. Te tak: każda wylicza fazę na zegarku, z samej daty, i rysuje księżyc od cienkiego sierpa przez pełnię i z powrotem. Nie potrzebuje telefonu ani połączenia, więc zgadza się na szlaku i na morzu.

## W okienku

[[natt]] to gotycka tarcza analogowa: wskazówki w kolorze kości na ciemnej płycie, a na szóstej półokrągłe okienko na nocne niebo z księżycem w prawdziwej fazie. [[stjarna]] rozświetla Twój gwiazdozbiór zodiaku prawdziwymi gwiazdami według Body Battery i stawia księżyc obok daty; always-on zachowuje jego oświetloną krawędź.

[[cards:natt,stjarna,raket]]

[[raket]] prowadzi rakietę wokół tarczy od Ziemi do Księżyca, gdy chodzisz, i ląduje obok księżyca, w dzisiejszej fazie, gdy osiągniesz cel kroków.

## W krajobrazie

- [[hav]]: po zmroku niebo zmienia się w Måne, księżyc nad wodą w prawdziwej fazie, ze świetlistą ścieżką na morzu.
- [[dimma]]: cmentarz na wzgórzu pod księżycem, mgła podnosi się, gdy Twoje Body Battery się napełnia. Jest darmowa.
- [[pumpa]]: pole dyń pod księżycem żniwiarzy, którego lampiony zapalają się, gdy chodzisz. Też jest darmowa.

[[cards:hav,dimma,pumpa]]

## Po co księżyc

Pełnia oświetla nocny bieg albo późny powrót do domu; nów daje najciemniejsze niebo do oglądania gwiazd. Wędkarze, fotografowie i ogrodnicy planują według niego, a niektórzy po prostu lubią wiedzieć. Strona każdej tarczy wymienia zegarki, na których działa, a [[install-garmin-watch-face|jak zainstalować tarczę]] przeprowadza przez kolejne kroki.
""",
    },
    {
        "slug": "easy-to-read-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Czytelne tarcze zegarka Garmin: duże cyfry, bez okularów · Glean",
        "h1": "Czytelne tarcze zegarka Garmin",
        "description": "Tarcze, które odczytasz bez okularów, w ostrym słońcu albo w półśnie: duże cyfry, wysoki "
                       "kontrast, jasne motywy i zegar dnia, który mówi, jaki jest dzień.",
        "text": """
Ekran zegarka jest mały, a wiele tarcz wypełnia go drobnym drukiem. Te są zrobione do czytania z odległości wyciągniętej ręki, jednym spojrzeniem, bez okularów: duże cyfry, proste kształty i mocny kontrast, i nic na tarczy, czego nie potrzebujesz.

## Największe cyfry

[[stor]] stawia godziny nad minutami, każde prawie na jedną trzecią wysokości ekranu: odczytasz ją z drugiego końca pokoju. [[klar]] też układa je jedne nad drugimi, dwa razy wyżej, niż pozwala jedna linia, z odczytem po każdej stronie. [[siffra]] robi cyfry tak duże, jak mieści okrągły ekran, ze wskaźnikiem po każdej stronie, i ma darmową wersję próbną.

[[cards:stor,klar,siffra]]

## Duże cyfry i Twoje dane

[[tavla]] stawia godzinę w jednej linii cyframi jak ze znaków drogowych, a pod nią cztery odczyty dużym krojem na kafelkach, z dziennym celem na obwodzie. [[rad]] ma te same cyfry z dwoma odczytami w zaokrąglonych polach. [[ruta]] daje każdemu odczytowi wyrazisty kolorowy kafelek, a każdą liczbę tak dużą, jak pozwala kafelek.

[[cards:tavla,rad,ruta]]

## Analogowo, bez okularów

[[visare]] ma dwanaście dużych cyfr wokół tarczy i dwie wskazówki, których nie pomylisz: krótką, szeroką białą godzinową i długą minutową w kolorze. Gdzie wskazówka przecina odczyt, otwiera się w kontur, więc nic nie znika.

## Zegar dnia

[[dag]] mówi, jaki jest dzień: ŚRODA w pełnym brzmieniu przez cały ekran, a pod nią RANO, POPOŁUDNIE, WIECZÓR albo NOC, z godziną i datą. Jest dla każdego, kto lubi znać dzień jednym spojrzeniem, i dla każdego, kto ustawia zegarek rodzicowi albo dziadkom.

[[cards:visare,dag]]

## Jasna czy ciemna

Tavla, Rad, Stor, Visare i Dag mają motyw Papier: ciemne cyfry na jasnym tle, dla tych, którym tak czyta się lepiej. Na ekranie memory-in-pixel, jak w fēnixie Solar, Forerunnerze 255 czy Instinkcie, jasne tło jest najczytelniejsze w ostrym słońcu. Na ekranie AMOLED jasne cyfry na czerni czyta się najlepiej w nocy.

## Każdą tarczę można uprościć

Mniej znaczy szybciej. W ustawieniach każdej tarczy wyłącz odczyty, których nie potrzebujesz, ukryj sekundy i wybierz 12 lub 24 godziny; [[customize-garmin-watch-face|Jak zmienić to, co pokazuje tarcza]] omawia to krok po kroku. [[big-numbers|Strona z dużymi cyframi]] pokazuje wszystkie tarcze z dużymi cyframi.
""",
    },
    {
        "slug": "garmin-watch-face-battery-life",
        "date": "2026-12-07",
        "title": "Czy tarcza rozładowuje baterię zegarka Garmin? Always-on i bateria · Glean",
        "h1": "Tarcze a bateria Twojego zegarka Garmin",
        "description": "Ile baterii kosztuje tarcza Connect IQ, ile kosztuje tryb always-on na zegarku Garmin z AMOLED "
                       "i które ustawienia wydłużają pracę zegarka.",
        "text": """
Tarcza ze sklepu Connect IQ działa na zegarku tak jak tarcze Garmina: jest rysowana raz na minutę i śpi pomiędzy. O baterii decyduje głównie ekran i czujniki, nie tarcza. Ale na zegarku z AMOLED jedno ustawienie liczy się bardziej niż wszystkie inne, a tarcza może sprawić, że będzie tańsze.

## Na zegarku z AMOLED najważniejszy jest always-on

Venu, vívoactive 5 lub 6, Forerunner 165, 265, 570, 965 lub 970, fēnix 8 AMOLED czy epix same świecą każdym pikselem ekranu. Z trybem always-on część z nich świeci cały dzień i całą noc, a własne dane Garmina o baterii tych zegarków wyraźnie spadają, gdy jest włączony. Przełączasz go w ustawieniach wyświetlacza zegarka. Gdy jest wyłączony, ekran budzi się, gdy podnosisz nadgarstek, i gaśnie, gdy go opuszczasz.

## Co tarcza rysuje, gdy zegarek odpoczywa

Jeśli zostawiasz always-on, to tarcza decyduje, ile ekranu świeci. Każda tarcza Glean rysuje do tego osobną tarczę always-on, zaprojektowaną, a nie przyciemnioną: bez obrazu, godzina cienkim krojem, kilka znaczników. Każda świeci mniej niż jedną dziesiątą pikseli ekranu, a wiele znacznie mniej: [[atelier]] zostawia wskazówki i cztery indeksy w konturze przy 1%, [[artefact]] cyfry jak cienki drut przy 1%, [[fjell]] panoramę gór i godzinę przy 3%, [[klar]] swoją piętrową godzinę przy 4%.

[[cards:atelier,artefact,klar]]

## Ciemne tarcze na AMOLED

Na ekranie AMOLED czarny piksel jest wyłączony, więc ciemna tarcza zużywa mniej niż jasna, nawet gdy ekran jest aktywny. Jasne motywy, jak nasze motywy Papier, zostaw dla ekranów memory-in-pixel i ostrego słońca, a na zegarku z AMOLED wybierz ciemny motyw.

## Na zegarku memory-in-pixel

fēnix Solar, Forerunner 255 lub 955, Instinct czy Enduro mają ekran, który jest zawsze włączony i prawie nic nie kosztuje, więc always-on nie jest tam problemem. Tarcza, która pokazuje sekundy, budzi się co sekundę, by przerysować małe pole: Garmin daje jej na to ścisły budżet energii i zatrzymuje sekundy, jeśli tarcza go przekroczy. Wyłącz sekundy w ustawieniach tarczy, by zaoszczędzić i to.

## Co jeszcze czyta tarcza

Tarcze Glean czytają to, co zegarek już ma: pogodę najwyżej raz na minutę, wykresy z własnej historii zegarka po trochu. Żadna nie prosi o Twoją lokalizację, więc żadna nie włącza GPS.

## Ustawienia, które oszczędzają najwięcej

- Na AMOLED: always-on wyłączony albo włączony z tarczą o oszczędnej tarczy always-on.
- Na AMOLED: ciemny motyw.
- Sekundy wyłączone, na każdym ekranie.
- Niższa jasność ekranu, w ustawieniach zegarka.
- Pulse Ox przez cały dzień, w ustawieniach zdrowia zegarka, kosztuje więcej niż jakakolwiek tarcza: przełącz go na czas snu albo wyłącz.

[[customize-garmin-watch-face|Jak zmienić to, co pokazuje tarcza]] omawia ustawienia tarczy.
""",
    },
    {
        "slug": "garmin-watch-face-icons-explained",
        "date": "2026-12-11",
        "title": "Ikony i symbole na tarczy zegarka Garmin: co oznaczają · Glean",
        "h1": "Ikony i symbole na tarczy zegarka Garmin: co oznaczają",
        "description": "Co oznaczają małe obrazki na tarczy zegarka Garmin: serce, ślady stóp, płomień, błyskawica, "
                       "schody, telefon, dzwonek i księżyc, i dlaczego odczyt pokazuje --.",
        "text": """
Na tarczy jest miejsce na liczbę, ale nie na słowo, które mówi, czym ona jest. Dlatego tarcze oznaczają każdy odczyt małym obrazkiem: serce przy tętnie, ślady stóp przy krokach. Większość tarcz, także tarcze Garmina, używa podobnych obrazków dla tych samych rzeczy, choć każda rysuje je po swojemu. Oto, co oznaczają, tak jak rysują je nasze tarcze.

## Odczyty

- Serce: Twoje tętno teraz, w uderzeniach na minutę.
- Ślady stóp: dzisiejsze kroki.
- Płomień: kalorie spalone dzisiaj.
- Kręta trasa: dzisiejszy dystans, w kilometrach lub milach, zależnie od ustawień zegarka.
- Schody: piętra pokonane dzisiaj.
- Stoper: minuty intensywności w tym tygodniu, czyli minuty umiarkowanej lub intensywnej aktywności, które Garmin liczy do tygodniowego celu.
- Błyskawica: Body Battery, szacunek Garmina, ile energii masz w zapasie, od 0 do 100.
- Głowa z zębatką: stres, od 0 do 100; poniżej 25 to odpoczynek.
- Góry: wysokość, w metrach lub stopach.
- Wskaźnik ze skalą: ciśnienie barometryczne.
- Płuca: oddech, liczba oddechów na minutę.
- Kropla z napisem O2: Pulse Ox, natlenienie krwi.
- Klepsydra: czas regeneracji, czyli godziny do chwili, gdy znów jesteś gotowy na ciężki trening.
- Serce przecięte pasami: VO2 max, miara Twojej wydolności według Garmina.
- Sierp księżyca: wynik snu z ostatniej nocy, na 100.

## Pogoda i słońce

- Słońce, chmury, deszcz, śnieg, burza lub mgła: pogoda teraz, z temperaturą obok.
- Termometr: prognoza najwyższej i najniższej temperatury dnia, zapisana jako 19°/9°.
- Słońce na horyzoncie: najbliższy wschód słońca, z promieniami, albo najbliższy zachód, połowa słońca chowająca się pod linię.

## Symbole u góry

Niektóre symbole to nie odczyty, lecz stan zegarka, a dobrze zrobiona tarcza pokazuje je tylko wtedy, gdy mają coś do powiedzenia:

- Bateria: naładowanie zegarka, jako wypełnienie, często z procentem.
- Przekreślony symbol Bluetooth albo telefon: telefon nie jest połączony, więc nie przychodzą powiadomienia ani pogoda.
- Dzwonek, często z liczbą: czekające powiadomienia.
- Koło z poziomą kreską, a na wielu tarczach sierp księżyca: włączony tryb Nie przeszkadzać.
- Budzik: ustawiony alarm.

Na naszych tarczach księżyc zawsze oznacza wynik snu, a tryb Nie przeszkadzać zawsze koło z kreską, więc tych dwóch nie da się pomylić.

## Skróty zamiast obrazków

Kilka tarcz oznacza odczyty krótkimi słowami, jak terminal albo przyrząd pomiarowy: HR to tętno, STP kroki, CAL kalorie, FLR piętra, BOD Body Battery, STR stres, ELV wysokość, PRS ciśnienie, TMP temperatura, SUN wschód lub zachód słońca, REC regeneracja, SLP wynik snu. [[logg]] czyta się jak terminal; [[blackline]] oznacza każde ze swoich sześciu pól ikoną nad odczytem w kroju szablonowym.

[[cards:datum,blackline,matare]]

## Gdy odczyt pokazuje --

Dwie kreski znaczą, że tarcza nie ma jeszcze nic prawdziwego do pokazania i nie będzie zgadywać: pogody, dopóki zegarek nie dostanie prognozy z telefonu, wschodu i zachodu słońca, dopóki nie wie, gdzie jesteś, VO2 max, dopóki nie przebiegniesz lub nie przejdziesz na zewnątrz dość, by Garmin mógł go wyliczyć. [[help|Strona pomocy]] wyjaśnia każdy przypadek.

## Wybierz, co pokazuje każde miejsce

Na każdej tarczy Glean z odczytami każde miejsce może pokazać jeden z nawet dwudziestu odczytów albo zostać puste, a jego obrazek zmienia się zgodnie z Twoim wyborem: [[customize-garmin-watch-face|jak zmienić to, co pokazuje tarcza]] omawia to krok po kroku. Ikony stanu na tarczach Garmina opisuje instrukcja Twojego zegarka.
""",
    },
    {
        "slug": "garmin-fenix-9-watch-faces",
        "date": "2026-12-11",
        "title": "Tarcze do Garmin fēnix 9, fēnix 9 Pro i Pro Solar · Glean",
        "h1": "Tarcze do zegarka Garmin fēnix 9",
        "description": "Tarcze Connect IQ do każdego fēnixa 9: AMOLED 43, 47 i 51 mm, Pro z ekranem 51 mm, "
                       "ekran memory-in-pixel wersji Pro Solar i jak zmienić tarczę.",
        "text": """
Każda tarcza Glean działa na każdym fēnixie 9: fēnix 9 w rozmiarach 43, 47 i 51 mm, fēnix 9 Pro w 43, 47 i 51 mm oraz fēnix 9 Pro Solar w 47 i 51 mm. Mają między sobą cztery ekrany, a każda tarcza jest narysowana dla każdego z nich, z krojem i cyframi zrobionymi pod ten rozmiar, a nie rozciągniętymi z innego.

## Jaki ekran ma Twój fēnix 9

- fēnix 9 i fēnix 9 Pro, 43 mm: AMOLED, 416 na 416 pikseli.
- fēnix 9 47 i 51 mm oraz fēnix 9 Pro 47 mm: AMOLED, 454 na 454.
- fēnix 9 Pro 51 mm: AMOLED, 466 na 466, największy ekran ze wszystkich zegarków, na których działają nasze tarcze.
- fēnix 9 Pro Solar 47 i 51 mm: memory-in-pixel, 260 i 280 pikseli, zawsze włączony i najczytelniejszy w ostrym słońcu.

## Zmień tarczę na fēnixie 9

1. Zainstaluj tarczę z aplikacji Connect IQ Store w telefonie, z fēnixem 9 wybranym u góry: [[install-garmin-watch-face|jak zainstalować tarczę]] omawia to krok po kroku.
2. Na zegarku, na tarczy, przytrzymaj przycisk MENU (środkowy po lewej) i wybierz tarczę zegarka.
3. Przewiń do tarczy i wybierz ją. Jej ustawienia są w telefonie, w aplikacji Connect IQ Store.

## Na AMOLED

Tarcze zbudowane na obrazie najlepiej wyglądają na głębokiej czerni AMOLED: zorza [[norrsken]] nad zaśnieżonymi górami, fraktalne drzewo z żarzącego się światła [[gren]], załamująca się fala [[dyning]]. Gdy zegarek odpoczywa, tryb always-on pomija obraz i zostawia oszczędną tarczę, co ma znaczenie na zegarku noszonym przez kilka dni w górach: [[garmin-watch-face-battery-life|ile baterii kosztuje tarcza]] to wyjaśnia.

[[cards:norrsken,gren,dyning]]

## Na Pro Solar

Ekran memory-in-pixel wersji Pro Solar pokazuje 64 kolory i potrzebuje światła, zamiast je zużywać. Najczytelniejsze są na nim tarcze z dużymi cyframi i mocnym kontrastem: [[klar]], [[stor]] z motywem Papier i [[kol]], taktyczny panel na tkanym karbonie. Tutaj sekundy tykają dalej, gdy opuścisz nadgarstek.

[[cards:klar,stor,kol]]

## Dane na długie dni w terenie

fēnix to zegarek na dni w górach, a tarcza z danymi stawia wszystko, co sprawdzasz, na jednym ekranie. [[karta]] kładzie odczyty i wskaźnik na obrzeżu na ciemnej mapie topograficznej; [[lage]] daje każdemu odczytowi werdykt, przed planem czy za nim; [[blackline]] ma u góry taśmę kierunku na żywo, kompas na samej tarczy; a [[flyg]] odczytuje Twoją wysokość jak wysokościomierz pilota.

[[cards:karta,lage,blackline]]

## Co dodaje fēnix 9

- Dotyk: przytrzymaj odczyt na płatnej tarczy Glean, a zegarek otworzy własny podgląd tego odczytu; przytrzymaj datę, by otworzyć kalendarz.
- VO2 max i wynik snu jako odczyty, obok tętna, Body Battery, stresu i reszty: [[garmin-watch-face-icons-explained|co oznacza każda ikona]].
- Pamięć, która mieści wygenerowany obraz pod tarczą.

Przesiadasz się z fēnixa 8? [[garmin-fenix-8-watch-faces|Tarcze do fēnixa 8]] pokazują, co do niego pasuje; kupiona tarcza działa też na nowym zegarku, bez ponownej zapłaty.
""",
    },
    {
        "slug": "garmin-venu-watch-faces",
        "date": "2026-12-11",
        "title": "Tarcze do Garmin Venu 4, Venu 3 i Venu 2 · Glean",
        "h1": "Tarcze do zegarka Garmin Venu",
        "description": "Tarcze Connect IQ do Venu 4, Venu 3, 3S, Venu 2, 2S i 2 Plus: jak zmienić tarczę, które "
                       "tarcze pasują do ekranu AMOLED i ile kosztuje tryb always-on.",
        "text": """
Venu to codzienny smartwatch Garmina z jasnym ekranem AMOLED, na którym tarcza wygląda najlepiej. Każda tarcza Glean działa na Venu 4 41 i 45 mm, Venu 3 i 3S oraz Venu 2, 2S i 2 Plus, narysowana dla rozmiaru każdego ekranu.

## Zmień tarczę na Venu

1. Zainstaluj tarczę z aplikacji Connect IQ Store w telefonie, z Venu wybranym u góry: [[install-garmin-watch-face|jak zainstalować tarczę]] omawia to krok po kroku.
2. Na zegarku dotknij tarczy i przytrzymaj albo otwórz ustawienia zegarka i wybierz tarczę zegarka.
3. Przesuń do tarczy i wybierz ją. Jej ustawienia są w telefonie, w aplikacji Connect IQ Store.

## Tarcze zrobione dla AMOLED

Ekran Venu pokazuje głęboką czerń i pełną gamę kolorów. [[norrsken]] stawia duże cyfry nad zorzą polarną; [[blom]] gałąź wiśni, której kwiaty są Twoim Body Battery, pod niebem, które idzie za słońcem; [[glimt]] delikatne powitanie w gradiencie błękitu, fioletu i różu.

[[cards:norrsken,blom,glimt]]

## Eleganckie tarcze dla mniejszego Venu

Na Venu 4 41 mm, Venu 3S i Venu 2S tarcza z drobnymi detalami wygląda jak biżuteria. [[parla]] ma tarczę z masy perłowej, wskazówki w kolorze różowego złota i szlifowane kamienie przy godzinach; [[krans]] wieniec róż, który otwiera kwiat za każdą dwunastą część celu kroków; [[stjarna]] Twój gwiazdozbiór zodiaku w prawdziwych gwiazdach, z księżycem w prawdziwej fazie.

[[cards:parla,krans,stjarna]]

## Always-on na Venu

Z trybem always-on Venu trzyma część ekranu podświetloną, gdy nie patrzysz, a bateria wyczerpuje się wyraźnie szybciej. Każda tarcza Glean rysuje własną oszczędną tarczę always-on, która świeci mniej niż jedną dziesiątą pikseli ekranu, i pomija obraz. Wyłącz always-on, a tarcza obudzi się, gdy podniesiesz nadgarstek. [[garmin-watch-face-battery-life|Tarcze a bateria Twojego zegarka Garmin]] omawia to dokładnie.

## Dotknij i przytrzymaj

Na Venu 3 lub 4 dotknij i przytrzymaj odczyt na płatnej tarczy Glean, a zegarek otworzy własny podgląd tego odczytu ze wszystkimi szczegółami; przytrzymaj datę, by otworzyć kalendarz. Venu 3 i 4 dają też tarczy wynik snu i VO2 max.

## Które Venu

Pierwsze Venu obsługuje tylko darmowe tarcze i darmowe wersje próbne, bo Garmin nie sprzedaje na nie płatnych tarcz. Venu Sq i Venu X1 mają prostokątne ekrany, a nasze tarcze są rysowane dla okrągłych.

Gdy coś nie wyświetla się tak, jak powinno, [[garmin-watch-face-not-showing|tarcza, która nie chce się zainstalować ani pokazać]] podaje rozwiązania.
""",
    },
    {
        "slug": "garmin-vivoactive-watch-faces",
        "date": "2026-12-11",
        "title": "Tarcze do Garmin vívoactive 6 i vívoactive 5 · Glean",
        "h1": "Tarcze do zegarka Garmin vívoactive",
        "description": "Tarcze Connect IQ do vívoactive 6 i vívoactive 5: jak zmienić tarczę, tarcze pasujące "
                       "do jasnego ekranu AMOLED i które działają na vívoactive 4.",
        "text": """
vívoactive 5 i 6 mają ten sam ekran: jasny, okrągły AMOLED 390 na 390 pikseli, z dotykiem i dwoma przyciskami. Każda tarcza Glean działa na obu, narysowana dla tego ekranu.

## Zmień tarczę na vívoactive 5 lub 6

1. Zainstaluj tarczę z aplikacji Connect IQ Store w telefonie, z vívoactive wybranym u góry: [[install-garmin-watch-face|jak zainstalować tarczę]] omawia to krok po kroku.
2. Na zegarku dotknij tarczy i przytrzymaj albo otwórz ustawienia zegarka i wybierz tarczę zegarka.
3. Przesuń do tarczy i wybierz ją. Jej ustawienia są w telefonie, w aplikacji Connect IQ Store.

Jeśli tarcza nie chce się zmienić albo nowej tarczy nie ma na liście, instalacja zwykle jeszcze nie dotarła do zegarka: [[garmin-watch-face-not-showing|tarcza, która nie chce się zainstalować ani pokazać]] podaje rozwiązania.

## Tarcze na jasny ekran

AMOLED vívoactive sprawia, że kolory świecą. [[lov]] to gałąź klonu, której jesienne liście są Twoim Body Battery i opadają, gdy dzień zużywa energię; [[raket]] prowadzi rakietę wokół tarczy na Księżyc, gdy chodzisz; [[kompis]] to mały zwierzak, którego nastrój idzie za Twoim Body Battery.

[[cards:lov,raket,kompis]]

## Na każdy dzień i każdy trening

vívoactive nosi się do wszystkiego, a te tarcze pokazują cały dzień jednym spojrzeniem: [[ringar]] stawia trzy pierścienie celów wokół dużej, spokojnej godziny; [[ruta]] kładzie odczyty na wyrazistych kolorowych kafelkach, czytelnych z odległości wyciągniętej ręki; [[vecka]] rysuje Twój tydzień jako siedem słupków na tle celu.

[[cards:ringar,ruta,vecka]]

## Dotknij i przytrzymaj

Dotknij i przytrzymaj odczyt na płatnej tarczy Glean, a zegarek otworzy własny podgląd tego odczytu ze wszystkimi szczegółami; przytrzymaj datę, by otworzyć kalendarz.

## Bateria

Na vívoactive z AMOLED o baterii decyduje tryb always-on, bardziej niż jakakolwiek tarcza. Każda tarcza Glean rysuje własną oszczędną tarczę always-on; gdy always-on jest wyłączony, tarcza budzi się, gdy podnosisz nadgarstek. [[garmin-watch-face-battery-life|Tarcze a bateria Twojego zegarka Garmin]] to wyjaśnia.

## vívoactive 4, 4S i 3 Music

Garmin nie sprzedaje na nie płatnych tarcz, więc naszych płatnych tarcz nie ma dla nich w sklepie. Są za to darmowe tarcze, [[vila]], [[fjaril]] i [[lykt]], a także darmowe wersje próbne tarcz [[siffra]], [[kol]], [[gitter]] i [[flyg]]: gdy miną dwa dni próby, [[unlock|kod odblokowujący]] z tej strony zostawi tarczę na zegarku.
""",
    },
    {
        "slug": "garmin-forerunner-165-watch-faces",
        "date": "2026-12-11",
        "title": "Tarcze do Garmin Forerunner 165, 170 i 70 · Glean",
        "h1": "Tarcze do zegarka Garmin Forerunner 165",
        "description": "Tarcze Connect IQ do Forerunnera 165 i 165 Music oraz 170 i 70 z tym samym ekranem: "
                       "jak zmienić tarczę i które pasują do biegowego zegarka z AMOLED.",
        "text": """
Forerunner 165 wprowadził ekran AMOLED do najtańszego biegowego zegarka Garmina: 390 na 390 pikseli, jasny i ostry. Forerunnery 170 i 70 mają ten sam ekran, a każda tarcza Glean działa na wszystkich trzech, także w wersjach Music, narysowana dla tego rozmiaru.

## Zmień tarczę na Forerunnerze 165

1. Zainstaluj tarczę z aplikacji Connect IQ Store w telefonie, z Forerunnerem wybranym u góry: [[install-garmin-watch-face|jak zainstalować tarczę]] omawia to krok po kroku.
2. Na zegarku, na tarczy, przytrzymaj przycisk UP (ma też napis MENU) i wybierz tarczę zegarka.
3. Przewiń do tarczy i wybierz ją. Jej ustawienia są w telefonie, w aplikacji Connect IQ Store.

## Duże i czytelne między biegami

Na zegarku tej wielkości tarcza, którą odczytasz jednym spojrzeniem w biegu, jest warta wiele. [[tavla]] stawia godzinę cyframi jak ze znaków drogowych, a pod nią cztery odczyty dużym krojem; [[siffra]] robi cyfry tak duże, jak mieści okrągły ekran, i ma darmową wersję próbną; [[klar]] stawia godziny nad minutami.

[[cards:tavla,siffra,klar]]

## Dane treningowe na tarczy

Ustaw pole na czas regeneracji, a zobaczysz, kiedy znów jesteś gotowy na ciężki trening; tętno, Body Battery i stres pokazują, jak idzie dzień. [[lage]] daje każdemu odczytowi werdykt, przed planem czy za nim; [[kurva]] rysuje wykresy ostatnich godzin tętna, Body Battery i stresu; [[vecka]] rysuje Twój tydzień jako siedem słupków na tle celu. Więcej w przewodniku [[garmin-running-watch-face|tarcze dla biegaczy]].

[[cards:lage,kurva,vecka]]

## Obraz na AMOLED

Ekran 165 dobrze oddaje też kolor: zorza polarna [[norrsken]], fraktalne drzewo z żarzącego się światła [[gren]], neonowy zachód słońca nad morzem [[kust]].

[[cards:norrsken,gren,kust]]

## Dotyk i bateria

Forerunner 165 ma ekran dotykowy: przytrzymaj odczyt na płatnej tarczy Glean, a zegarek otworzy własny podgląd tego odczytu; przytrzymaj datę, by otworzyć kalendarz. Z trybem always-on bateria wyczerpuje się szybciej; każda tarcza Glean rysuje własną oszczędną tarczę always-on, a [[garmin-watch-face-battery-life|tarcze a bateria Twojego zegarka Garmin]] wyjaśnia ten wybór.

[[garmin-forerunner-watch-faces|Przewodnik po Forerunnerach]] obejmuje wszystkie pozostałe Forerunnery, a [[garmin-forerunner-970-watch-faces|przewodnik po Forerunnerze 970]] flagowy model.
""",
    },
    {
        "slug": "garmin-forerunner-970-watch-faces",
        "date": "2026-12-11",
        "title": "Tarcze do Garmin Forerunner 970, 965 i 570 · Glean",
        "h1": "Tarcze do zegarka Garmin Forerunner 970",
        "description": "Tarcze Connect IQ do Forerunnera 970 oraz 965 i 570 47 mm z tym samym ekranem: jak zmienić "
                       "tarczę, tarcze z danymi do treningu i obrazy na AMOLED.",
        "text": """
Forerunner 970 to flagowy biegowy zegarek Garmina z ekranem AMOLED 454 na 454 piksele; Forerunner 965 i 570 47 mm mają ten sam, a 570 42 mm ma ekran 390 pikseli. Każda tarcza Glean działa na nich wszystkich, narysowana dla każdego rozmiaru.

## Zmień tarczę na Forerunnerze 970

1. Zainstaluj tarczę z aplikacji Connect IQ Store w telefonie, z Forerunnerem wybranym u góry: [[install-garmin-watch-face|jak zainstalować tarczę]] omawia to krok po kroku.
2. Na zegarku, na tarczy, przytrzymaj przycisk UP (ma też napis MENU) i wybierz tarczę zegarka; albo dotknij samej tarczy i przytrzymaj.
3. Przewiń do tarczy i wybierz ją. Jej ustawienia są w telefonie, w aplikacji Connect IQ Store.

## Dane na blok treningowy

Zegarek do poważnego treningu zasługuje na tarczę, która pokazuje, gdzie jesteś. [[lage]] daje każdemu odczytowi wokół dużej godziny werdykt: przed Twoim tempem czy za nim, w górę czy w dół. [[knut]] ma sześć odczytów, dwa wskaźniki celu oraz wczoraj, dziś i jutro wewnątrz plecionego sznura. [[logg]] pokazuje siedem linii danych, każdą z paskiem do celu albo dwugodzinnym minywykresem.

[[cards:lage,knut,logg]]

Każde pole może pokazać czas regeneracji, VO2 max albo wynik snu, odczyty, które 970 daje tarczy, a starsze zegarki nie: [[garmin-watch-face-icons-explained|co oznacza każda ikona]]. Więcej w przewodniku [[garmin-running-watch-face|tarcze dla biegaczy]].

## Obraz na dużym AMOLED

Ekran 970 jest dość duży i ostry na tarczę zbudowaną na obrazie: zorza [[norrsken]], załamująca się fala turkusowego światła [[dyning]], fraktalna paproć [[ormbunke]].

[[cards:norrsken,dyning,ormbunke]]

## Dotyk i bateria

Przytrzymaj odczyt na płatnej tarczy Glean, a zegarek otworzy własny podgląd tego odczytu; przytrzymaj datę, by otworzyć kalendarz. Z trybem always-on bateria wyczerpuje się szybciej, dlatego każda tarcza Glean rysuje własną oszczędną tarczę always-on: [[garmin-watch-face-battery-life|tarcze a bateria Twojego zegarka Garmin]] to wyjaśnia.

[[garmin-forerunner-watch-faces|Przewodnik po Forerunnerach]] obejmuje wszystkie pozostałe Forerunnery, a [[garmin-forerunner-165-watch-faces|przewodnik po Forerunnerze 165]] mniejszy AMOLED.
""",
    },
    {
        "slug": "garmin-fenix-7-epix-watch-faces",
        "date": "2026-12-11",
        "title": "Tarcze do Garmin fēnix 7 i epix (Gen 2, Pro) · Glean",
        "h1": "Tarcze do zegarka Garmin fēnix 7 i epix",
        "description": "Tarcze Connect IQ do fēnixa 7, 7S, 7X i Pro oraz epix Gen 2 i epix Pro: jak zmienić tarczę, "
                       "co pasuje do memory-in-pixel i AMOLED i jakie dane na niej pokazać.",
        "text": """
fēnix 7 i epix (Gen 2) to ten sam zegarek z dwoma rodzajami ekranu: fēnix 7 ma ekran memory-in-pixel, zawsze włączony i najczytelniejszy w słońcu, a epix AMOLED. Każda tarcza Glean działa na nich wszystkich, od fēnixa 7S po epix Pro 51 mm, narysowana dla każdego ekranu.

## Jaki ekran ma Twój zegarek

- fēnix 7S i 7S Pro: memory-in-pixel, 240 pikseli.
- fēnix 7 i 7 Pro: memory-in-pixel, 260 pikseli.
- fēnix 7X i 7X Pro, a także Enduro 2 i tactix 7: memory-in-pixel, 280 pikseli.
- epix Pro 42 mm: AMOLED, 390 pikseli. epix (Gen 2) i epix Pro 47 mm: 416. epix Pro 51 mm: 454.

## Zmień tarczę

1. Zainstaluj tarczę z aplikacji Connect IQ Store w telefonie, z Twoim zegarkiem wybranym u góry: [[install-garmin-watch-face|jak zainstalować tarczę]] omawia to krok po kroku.
2. Na zegarku, na tarczy, przytrzymaj przycisk MENU (środkowy po lewej) i wybierz tarczę zegarka.
3. Przewiń do tarczy i wybierz ją. Jej ustawienia są w telefonie, w aplikacji Connect IQ Store.

## Na fēnixie 7

Memory-in-pixel pokazuje 64 kolory i najlepiej czyta się go w jasnym świetle, więc pasują do niego tarcze z dużymi cyframi i mocnym kontrastem, a sekundy tykają dalej, gdy opuścisz nadgarstek. [[klar]] rysuje ciemną godzinę na jasnym tle; [[blackline]] to taktyczny przyrząd z taśmą kierunku na żywo, czyli kompasem u góry tarczy; [[fjell]] to góra, która pokrywa się śniegiem, gdy się ruszasz, pod niebem, które idzie za słońcem.

[[cards:klar,blackline,fjell]]

## Na epixie

AMOLED epixa sprawia, że obraz świeci: zorza polarna [[norrsken]], gotycka tarcza [[natt]] z księżycem w prawdziwej fazie, fraktalne drzewo z żarzącego się światła [[gren]]. Gdy zegarek odpoczywa, tryb always-on zostawia oszczędną tarczę i pomija obraz: [[garmin-watch-face-battery-life|ile baterii kosztuje tarcza]] to wyjaśnia.

[[cards:norrsken,natt,gren]]

## Pola danych

fēnix pokazuje dużo, a tarcza z danymi układa to tak, żeby dało się to odczytać: [[datum]] stawia odczyty wokół dużej, czytelnej godziny; [[karta]] kładzie odczyty i wskaźnik na obrzeżu na ciemnej mapie topograficznej; [[kol]] daje bardzo dużą godzinę, dwa łukowe wskaźniki i pięć odczytów na tkanym karbonie. Każdy odczyt jest oznaczony ikoną: [[garmin-watch-face-icons-explained|co oznacza każda ikona]].

[[cards:datum,karta,kol]]

## Dotyk na fēnixie 7 i epixie

Oba mają ekran dotykowy: przytrzymaj odczyt na płatnej tarczy Glean, a zegarek otworzy własny podgląd tego odczytu; przytrzymaj datę, by otworzyć kalendarz. Przesiądziesz się później na fēnixa 8 lub 9? Kupiona tarcza pójdzie z Tobą: zobacz [[garmin-fenix-8-watch-faces|fēnix 8]] i [[garmin-fenix-9-watch-faces|fēnix 9]].
""",
    },
    {
        "slug": "garmin-watch-face-not-showing",
        "date": "2026-12-11",
        "title": "Tarcza Garmin nie instaluje się, nie pokazuje lub czeka w kolejce · Glean",
        "h1": "Gdy tarcza zegarka Garmin nie chce się zainstalować, pokazać ani zmienić",
        "description": "Co zrobić, gdy tarcza Connect IQ utknęła w kolejce, nie instaluje się, nie ma jej na liście "
                       "w zegarku, nie chce się zmienić, pokazuje -- albo symbol IQ.",
        "text": """
Instalacja tarczy biegnie z aplikacji Connect IQ Store, przez Garmin Connect i Bluetooth, do zegarka. Gdy tarcza się nie pojawia, któryś z tych kroków jeszcze się nie odbył. Oto najczęstsze przyczyny, w kolejności, w jakiej warto je sprawdzać.

## Utknęła w kolejce albo się nie instaluje

Tarcza, która jest w kolejce, czeka na synchronizację zegarka. Trafi na niego przy następnej synchronizacji z Garmin Connect w telefonie.

1. Trzymaj zegarek blisko telefonu, z włączonym Bluetooth.
2. Otwórz Garmin Connect w telefonie i zsynchronizuj zegarek ręcznie: przeciągnij w dół na ekranie głównym albo użyj przycisku synchronizacji na stronie urządzenia.
3. Nie zamykaj Garmin Connect, dopóki synchronizacja się nie skończy; tarcza zajmuje minutę lub dwie.
4. Wciąż w kolejce? Uruchom ponownie zegarek i telefon, a potem zsynchronizuj jeszcze raz.

Obie aplikacje powinny być aktualne, oprogramowanie zegarka też: starsza wersja aplikacji Connect IQ Store albo oprogramowania to częsta przyczyna.

## Tarczy nie ma na liście w zegarku

Na tarczy otwórz listę tarcz (przytrzymaj MENU lub UP i wybierz tarczę zegarka albo, na zegarku dotykowym, dotknij tarczy i przytrzymaj). Jeśli nowej tarczy tam nie ma, instalacja nie dotarła do zegarka: zsynchronizuj jak wyżej. Sprawdź też, czy urządzenie wybrane u góry aplikacji Connect IQ Store to zegarek, który masz na ręce: gdy masz kilka urządzeń Garmin, tarcza może trafić na inne.

## Zegarek jest pełny

Zegarek mieści ograniczoną liczbę tarcz, aplikacji i widżetów. Gdy jest pełny, nowa już się nie zmieści. W aplikacji Connect IQ Store otwórz zainstalowane tarcze zegarka i usuń te, których już nie nosisz, a potem zsynchronizuj. Kupioną tarczę możesz zainstalować ponownie w każdej chwili, bez ponownej zapłaty.

## Tarcza nie chce się zmienić

Tarcza wybrana na zegarku to ta, którą zegarek nosi. Jeśli wraca poprzednia albo lista się nie przesuwa, uruchom zegarek ponownie. Na zegarku dotykowym sprawdź, czy ekran dotykowy nie jest zablokowany.

## Ustawienia, które nie działają

Ustawienia tarczy zapisuje się w telefonie, a na zegarek trafiają przy następnej synchronizacji. Zapisz je w aplikacji Connect IQ Store, trzymaj zegarek blisko i zsynchronizuj. Jeśli dalej ich nie widać, przełącz na inną tarczę i z powrotem, a tarcza wczyta ustawienia od nowa.

## Tarcza zamarła albo pokazuje symbol IQ

Tarcza, która stanęła, albo litery IQ z wykrzyknikiem tam, gdzie powinna być tarcza, znaczą, że tarcza napotkała błąd. Najpierw uruchom zegarek ponownie. Jeśli to się powtórzy, sprawdź w sklepie, czy jest aktualizacja tarczy, a jeśli nie ma, napisz do jej twórcy przez kontakt na jej stronie w sklepie, jak wyjaśnia [[help#contact|strona pomocy]]: naprawiamy to, co zostanie zgłoszone.

## Odczyt pokazuje --

To znak, że tarcza jest uczciwa, a nie zepsuta: nie ma jeszcze nic prawdziwego do pokazania. Pogoda pojawi się, gdy zegarek dostanie prognozę z telefonu; wschód i zachód słońca, gdy będzie wiedział, gdzie jesteś. [[help|Strona pomocy]] wyjaśnia każdy przypadek, a [[garmin-watch-face-icons-explained|co oznacza każda ikona]] resztę tarczy.

## Wersja próbna pokazuje „Koniec okresu próbnego”

Darmowa wersja próbna uruchamia całą tarczę na dwa dni, potem się blokuje i pokazuje kod QR. Aby zachować tarczę, kup ją w sklepie albo zdobądź [[unlock|kod odblokowujący]] tutaj.
""",
    },
    {
        "slug": "garmin-sunrise-sunset-watch-face",
        "date": "2026-12-11",
        "title": "Tarcze zegarka Garmin z godziną wschodu i zachodu słońca · Glean",
        "h1": "Tarcze zegarka Garmin ze wschodem i zachodem słońca",
        "description": "Tarcze, które pokazują wschód i zachód słońca: jako godzinę w dowolnym polu, 24-godzinny "
                       "pierścień dnia, łuk światła, niebo za słońcem i złotą godzinę dla fotografów.",
        "text": """
Twój Garmin wie, kiedy słońce wschodzi i zachodzi tam, gdzie jesteś, a tarcza może to pokazać: jako godzinę najbliższego wschodu lub zachodu, jako światło całego dnia narysowane wokół tarczy albo jako niebo w kolorze tej godziny. Nie potrzebuje do tego GPS: tarcza używa miejsca, dla którego zegarek ma pogodę, albo miejsca Twojej ostatniej aktywności.

## Światło całego dnia

[[dygn]] rysuje Twój dzień jako 24-godzinny pierścień z południem u góry: dzisiejsze światło dzienne ciepło podświetlone od wschodu do zachodu słońca, słońce w miejscu obecnej godziny, a u dołu dzisiejszy wschód i zachód albo czas dnia, który został. [[blackline]] ma wzdłuż dolnego obrzeża łuk dnia, który wypełnia się od wschodu do zachodu słońca, pod taśmą kierunku na żywo.

[[cards:dygn,blackline]]

## Niebo, które idzie za słońcem

Na tych krajobrazach samo niebo mówi, gdzie jest słońce: świt, dzień, zmierzch i noc, wyliczone z Twojej lokalizacji, nigdy tylko z zegara.

- [[fjell]]: góra, która pokrywa się śniegiem, gdy się ruszasz.
- [[hav]]: zatoczka, której przypływ jest Twoim Body Battery, z księżycem nad wodą po zmroku.
- [[eng]], [[blom]] i [[lov]]: pole lawendy, gałąź wiśni i gałąź klonu.

[[cards:fjell,hav,eng]]

## Najbliższy wschód lub zachód w dowolnym polu

Na każdej tarczy Glean z odczytami każde pole może pokazać najbliższy wschód lub zachód słońca: rano nadchodzący zachód, po zmroku najbliższy wschód, oznaczone słońcem na horyzoncie. Wybierz to w ustawieniach tarczy: [[customize-garmin-watch-face|jak zmienić to, co pokazuje tarcza]] omawia to krok po kroku. [[siffra]] po zachodzie słońca zmienia też cyfry na nocną czerwień, by oszczędzić oczy w ciemności.

## Złota i niebieska godzina

Dla fotografów [[ljus]] to widżet poświęcony samemu światłu: odliczanie do złotej i niebieskiej godziny w podglądzie, dzisiejsze światło wokół tarczy i kompas wskazujący zachód słońca.

[[cards:ljus,siffra]]

## Gdy wschód słońca pokazuje --

Tarcza pokazuje --, dopóki nie wie, gdzie jesteś, zamiast zgadywać. Pozwól zegarkowi odebrać pogodę przez Garmin Connect w telefonie albo zapisz aktywność na zewnątrz z GPS, a godziny się pojawią. [[help|Strona pomocy]] to wyjaśnia.
""",
    },
    {
        "slug": "garmin-watch-face-with-seconds",
        "date": "2026-12-11",
        "title": "Tarcze zegarka Garmin z sekundami i sekundnikiem · Glean",
        "h1": "Tarcze zegarka Garmin z sekundami",
        "description": "Tarcze z sekundami w cyfrach albo z płynnym sekundnikiem: dlaczego na niektórych ekranach "
                       "sekundy stają, gdy opuścisz nadgarstek, i ile kosztują baterii.",
        "text": """
Wiele tarcz Connect IQ pokazuje tylko godziny i minuty. Każda płatna tarcza Glean może pokazywać sekundy i ma ustawienie, by je wyłączyć. To, czy biegną dalej, gdy opuścisz nadgarstek, zależy od ekranu zegarka.

## Sekundnik

Na tych tarczach analogowych sekundy mają własną wskazówkę:

- [[visare]]: smukły sekundnik z okrągłą przeciwwagą, który tyka albo płynie, na tarczy z dwunastoma dużymi cyframi.
- [[frost]]: sekundnik z przeciwwagą w kształcie płatka śniegu, tykający albo płynący, nad tarczą z lodu.
- [[matare]]: sekundnik, który tyka albo płynie wokół skali minutowej, nad trzema wskaźnikami przyrządów.
- [[atelier]]: mały sekundnik płynący na szóstej, we własnym liczniku, jak w zegarku wizytowym.
- [[flyg]]: pomarańczowy znacznik, który obiega obrzeże razem z sekundami, na wysokościomierzu pilota.

[[cards:visare,frost,matare]]

## Sekundy w cyfrach

Tarcze cyfrowe stawiają sekundy obok godziny albo pod nią: [[kol]] obok ogromnej białej godziny na tkanym karbonie, [[knut]] obok godziny z numerem tygodnia, a [[datum]] z sekundami na żywo przy dacie. [[artefact]] co sekundę pulsuje neonowym dwukropkiem między lampami nixie.

[[cards:kol,knut,artefact]]

## Dlaczego sekundy stają, gdy opuścisz nadgarstek

- Na ekranie memory-in-pixel, jak w fēnixie 7, fēnixie Solar, Forerunnerze 255 czy Instinkcie, sekundy biegną cały czas: Garmin pozwala tarczy co sekundę przerysować mały fragment ekranu, w ścisłym budżecie energii.
- Na ekranie AMOLED, jak w Venu, vívoactive 5, Forerunnerze 165 lub 970, fēnixie 8 czy epixie, sekundy są widoczne, gdy ekran jest aktywny. Ekran always-on je pomija, by oszczędzić wyświetlacz i baterię.

## Ile kosztują sekundy

Bardzo mało na ekranie memory-in-pixel, bo tarcza przerysowuje tylko małe pole sekund. Jeśli chcesz wycisnąć z baterii każdą godzinę, wyłącz je w ustawieniach tarczy: [[garmin-watch-face-battery-life|tarcze a bateria Twojego zegarka Garmin]] podaje inne ustawienia, które znaczą więcej.

[[customize-garmin-watch-face|Jak zmienić to, co pokazuje tarcza]] omawia ustawienia tarczy, a strona [[analog|tarcz analogowych]] pokazuje wszystkie tarcze ze wskazówkami.
""",
    },
    {
        "slug": "garmin-running-watch-face",
        "date": "2026-12-11",
        "title": "Najlepsze tarcze zegarka Garmin dla biegaczy · Glean",
        "h1": "Tarcze zegarka Garmin dla biegaczy",
        "description": "Tarcze do biegania: czas regeneracji, VO2 max, tętno, Body Battery i aktywność z całego "
                       "tygodnia na jednym ekranie, a do tego duże cyfry czytelne w ruchu.",
        "text": """
Podczas biegu zegarek pokazuje ekrany aktywności, nie tarczę. Tarcza to to, na co patrzysz przez resztę dnia: czy się zregenerowałeś, jak idzie tydzień, ile energii zostało na wieczorny trening. Te tarcze zbierają to na jednym ekranie.

## Odczyty, które liczą się dla biegacza

Na każdej tarczy Glean z odczytami każde pole może pokazać jeden z nawet dwudziestu odczytów. Dla biegacza przydatne są:

- Czas regeneracji: godziny do chwili, gdy znów jesteś gotowy na ciężki trening.
- VO2 max: miara Twojej wydolności według Garmina, na zegarkach, które ją podają.
- Tętno teraz oraz Body Battery i stres, by wiedzieć, na ile jesteś dziś gotowy.
- Wynik snu, by wiedzieć, jak minęła noc.
- Minuty intensywności w tym tygodniu, dzisiejszy dystans i kroki.

Na obecnych zegarkach pole Dystans może też pokazać dystans przebiegnięty w tym tygodniu, liczony od pierwszego dnia tygodnia ustawionego w zegarku. [[customize-garmin-watch-face|Jak zmienić to, co pokazuje tarcza]] omawia to krok po kroku, a [[garmin-watch-face-icons-explained|co oznacza każda ikona]] obrazki obok odczytów.

## Tarcze zbudowane na Twoich danych

[[lage]] daje każdemu odczytowi wokół dużej godziny werdykt, przed Twoim tempem czy za nim, nad wykresem ostatnich godzin. [[kurva]] rysuje wykresy tętna, Body Battery, stresu i ciśnienia z ostatnich godzin, każdy z najwyższą i najniższą wartością. [[vecka]] rysuje Twój tydzień jako siedem słupków, każdy dzień na tle celu, a dni zeszłego tygodnia, które jeszcze przed Tobą, w konturze, więc zawsze jest co pobić.

[[cards:lage,kurva,vecka]]

## Czytelne w ruchu

Na rozgrzewkowym truchcie albo w drodze do domu tarcza czytelna jednym spojrzeniem jest warta więcej niż gęsta. [[tavla]] stawia godzinę cyframi jak ze znaków drogowych z czterema odczytami dużym krojem; [[ruta]] kładzie każdy odczyt na wyrazistym kolorowym kafelku; [[ringar]] stawia trzy pierścienie celów wokół dużej, spokojnej godziny.

[[cards:tavla,ruta,ringar]]

## Każdy krok gdzieś się liczy

[[one-more-step]] dodaje dystans, który Twój zegarek mierzy każdego dnia, do podróży dookoła równika, 40 075 km, ze słynnymi odległościami do minięcia po drodze: liczą się do niej wszystkie Twoje biegi i spacery.

Przewodniki po [[garmin-forerunner-watch-faces|Forerunnerach]], [[garmin-forerunner-165-watch-faces|Forerunnerze 165]] i [[garmin-forerunner-970-watch-faces|Forerunnerze 970]] pokazują, co pasuje do każdego ekranu.
""",
    },
    {
        "slug": "garmin-analog-watch-face",
        "date": "2026-12-11",
        "title": "Najlepsze analogowe tarcze do Garmina: klasyczne wskazówki i dane · Glean",
        "h1": "Analogowe tarcze do zegarka Garmin",
        "description": "Analogowe tarcze Connect IQ z prawdziwymi wskazówkami: zegarek wizytowy, czytelna tarcza, "
                       "panel przyrządów, wysokościomierz pilota i więcej, z Twoimi odczytami wokół.",
        "text": """
Tarczę analogową odczytujesz jednym spojrzeniem, z kąta wskazówek, zanim przeczytasz choćby jedną cyfrę. Te tarcze są narysowane jak prawdziwe tarcze zegarków, każda z własnym charakterem, i trzymają Twoje odczyty pod ręką wokół wskazówek.

## Klasycznie i elegancko

[[atelier]] to zegarek wizytowy na smartwatchu: tarcza z promienistym giloszem, polerowane wskazówki dauphine, okienko dnia i daty oraz trzy liczniki, z Twoim imieniem lub inicjałami pod dwunastką. [[parla]] to biżuteria: tarcza z masy perłowej, wskazówki w kolorze różowego złota i szlifowany kamień przy każdej godzinie. [[frost]] to zimowa tarcza z lodu z kryształowymi indeksami i płatkiem śniegu w środku, który rośnie z Twoimi krokami.

[[cards:atelier,parla,frost]]

## Czytelnie

[[visare]] ma dwanaście dużych cyfr i dwie wskazówki, których nie pomylisz: krótką, szeroką białą godzinową i długą minutową w kolorze. Jest zrobiona do czytania bez okularów.

## Przyrządy

[[matare]] to panel przyrządów: trzy wskaźniki ze skalami i igłami, cztery odczyty w rogach i wskazówki obrysowane konturem, czytelne nad wszystkim. [[flyg]] to wysokościomierz pilota, z szerokimi białymi wskazówkami i Twoją wysokością w okienkach; ma darmową wersję próbną. [[dack]] to koło wyścigowe widziane z boku, którego opona wypełnia się Twoimi krokami.

[[cards:matare,flyg,dack]]

## Z historią

[[natt]] to gotycka tarcza z księżycem w prawdziwej fazie w okienku na szóstej. [[skold]] to okrągła wikińska tarcza bojowa, której 24 runy rozświetlają się jedna po drugiej, gdy kroki zbliżają się do celu.

[[cards:natt,skold,visare]]

## Sekundy i tarcza always-on

Większość tych tarcz ma sekundnik, tykający albo płynący, albo wyłączony: [[garmin-watch-face-with-seconds|tarcze z sekundami]] wyjaśniają, kiedy biegnie. Na zegarku z AMOLED w spoczynku każda zostawia oszczędną tarczę ze wskazówkami w konturze; [[atelier]] świeci zaledwie 1% ekranu.

Strona [[analog|tarcz analogowych]] pokazuje je wszystkie razem.
""",
    },
    {
        "slug": "minimalist-garmin-watch-face",
        "date": "2026-12-11",
        "title": "Proste, minimalistyczne tarcze do zegarka Garmin · Glean",
        "h1": "Proste, minimalistyczne tarcze do zegarka Garmin",
        "description": "Czyste tarcze Connect IQ bez niczego zbędnego: szwajcarska siatka, duże cyfry, horyzont "
                       "planety, trzy spokojne pierścienie i jak uprościć każdą tarczę.",
        "text": """
Minimalistyczna tarcza pokazuje najpierw godzinę, a wszystko inne wycisza. Te są tak narysowane: każda z jednym mocnym pomysłem, z dużą ilością czerni i odczytami tylko tam, gdzie o nie poprosisz.

## Godzina i niewiele więcej

[[stor]] stawia godziny nad minutami cyframi tak wysokimi, jak pozwala zegarek. [[klar]] też układa godzinę piętrowo, tak dużą, jak pozwala ekran, z odczytem po każdej stronie. [[siffra]] robi cyfry tak duże, jak mieści okrągły ekran, ze wskaźnikiem po każdej stronie; ma darmową wersję próbną.

[[cards:stor,klar,siffra]]

## Design, który zauważysz

[[gitter]] to szwajcarski styl typograficzny na nadgarstku: sześciokolumnowa siatka, grube godziny nad minutami w Twoim kolorze akcentu, trzy odczyty w komórkach siatki. [[horisont]] ma ciemną planetę wschodzącą nad tarczą, której horyzont to cienka linia światła rosnąca z Twoimi krokami, w czerni i bieli albo w jednym z czterech odcieni. [[ringar]] stawia trzy spokojne pierścienie celów wokół dużej godziny.

[[cards:gitter,horisont,ringar]]

## Cicho jak papier

Darmową [[vila]] czyta się jak czytnik e-booków: duża szeryfowa godzina nad grawerowaną klepsydrą, w której piasek przesypuje się, gdy chodzisz.

[[cards:vila]]

## Każdą tarczę można uprościć

Każda tarcza Glean pozwala w ustawieniach wyłączyć odczyty, jeden po drugim, i ukryć sekundy. Mniej rzeczy czyta się szybciej, a bateria zużywa się trochę wolniej: [[customize-garmin-watch-face|jak zmienić to, co pokazuje tarcza]] omawia to krok po kroku. Strona [[simple|prostych tarcz]] pokazuje je wszystkie razem, a [[easy-to-read-garmin-watch-face|czytelne tarcze]] te zrobione do czytania bez okularów.
""",
    },
    {
        "slug": "garmin-christmas-tree-watch-face",
        "date": "2026-12-11",
        "updated": "2026-12-19",
        "title": "Choinka na zegarku Garmin: jak ją dodać krok po kroku · Glean",
        "h1": "Jak dodać choinkę do zegarka Garmin",
        "description": "Choinka na Twoim Garminie w dwie minuty: tarcza, której choinkę ubierasz, chodząc, lampka po "
                       "lampce, z gwiazdą przy celu i odliczaniem do Świąt.",
        "text": """
Choinka na Garminie to tarcza zegarka: instalujesz ją z telefonu, a zegarek nosi ją, dopóki nie wybierzesz innej. Ta robi coś więcej, niż tylko stoi: to Ty ją ubierasz, każdym krokiem.

## Krok po kroku

1. W telefonie otwórz aplikację Connect IQ Store i sprawdź, czy u góry jest wybrany Twój zegarek.
2. Wyszukaj Gran albo otwórz tutaj [[gran]] i wybierz przycisk sklepu.
3. Wybierz Zainstaluj. Za Gran płacisz raz, przez Garmina; trzymaj zegarek blisko telefonu podczas synchronizacji.
4. Na zegarku przytrzymaj przycisk Menu, wybierz Tarcza zegarka i zaznacz Gran. Na dotykowym Venu lub vívoactive przytrzymaj zamiast tego palec na samej tarczy.

[[cards:gran]]

## Ubierz choinkę, gdy się ruszasz

[[gran]] to świerk w śnieżną noc z 24 lampkami na gałęziach. Rano są ciemne i zapalają się jedna po drugiej, gdy przybywa kroków, a gwiazda na czubku zapala się, gdy osiągniesz dzienny cel. Chodź więcej, a choinka będzie w pełni ubrana; odpocznij, a poczeka na Ciebie. W ustawieniach lampki mogą zamiast kroków śledzić Body Battery, minuty intensywnej aktywności albo piętra.

## Dni do Świąt pod choinką

Gran liczy pod choinką, obok prezentów, dni do Bożego Narodzenia. Może też odliczać do Wigilii albo Sylwestra lub zostawić odliczanie wyłączone, a jego cztery odczyty pokazują tętno, pogodę, Body Battery i więcej.

## Po swojemu

- Pięć motywów: Midnight, Snowfall, Nordic, Gold i Candy
- Lampki kolorowe, ciepłe białe, złote lub niebieskie
- Padający śnieg lekki, gęsty albo żaden, i śnieg na gałęziach albo nie
- 12 lub 24 godziny, sekundy i data włączone lub nie

## Ogromna choinka albo choinka w śnieżnej kuli

[[julnatt]] stawia duże, czytelne cyfry nad ogromną rozświetloną choinką na zaśnieżonym rynku. [[glob]] zamyka w śnieżnej kuli domek, jego choinkę i sanie Mikołaja i ma darmową wersję próbną: zainstaluj ją, a cała tarcza działa przez dwa dni, zanim zdecydujesz. Żeby ją zatrzymać, kup ją w sklepie albo zdobądź tutaj [[unlock|kod odblokowujący]].

[[cards:julnatt,glob]]

## Gdy choinka się nie pojawia

Tarcza, która zostaje w kolejce albo nigdy nie pojawia się na zegarku, jeszcze do niego nie dotarła: [[garmin-watch-face-not-showing|tarcza, która się nie instaluje lub nie pojawia]] omawia rozwiązania, a [[install-garmin-watch-face|jak zainstalować tarczę]] każdy krok.

## Więcej na sezon

Sanie Mikołaja na tle księżyca, sam Mikołaj, rodzina bałwanów i świąteczny sweter, który sam się dzierga, gdy chodzisz: strona [[christmas|świątecznych tarcz]] pokazuje je wszystkie.
""",
    },
    {
        "slug": "garmin-new-year-countdown-watch-face",
        "date": "2026-12-19",
        "title": "Tarcze Garmin z odliczaniem do Nowego Roku: fajerwerki, szampan, północ · Glean",
        "h1": "Tarcze Garmin z odliczaniem do Nowego Roku",
        "description": "Odliczaj do Nowego Roku na Garminie: fajerwerki, które zapalają się z Twoimi krokami, wieża z "
                       "szampanem, zegar z rzymskimi cyframi na północ i tarcza dla Twojego postanowienia.",
        "text": """
W Sylwestra zegarek odlicza za Ciebie: przez cały grudzień dni do Nowego Roku, a na większości tych tarcz ostatniego dnia godziny i minuty, a potem ostatnie sekundy do północy. Działają na okrągłych zegarkach Garmin, od fēnixa i Forerunnera po Venu i vívoactive.

## Fajerwerki z Twoich danych

[[salva]] odpala trzy fajerwerki nad nocnym miastem, a każdy jest wskaźnikiem: jego promienie zapalają się jeden po drugim, gdy rosną kroki, Body Battery lub tętno, a przy celu rozkwita drugim pierścieniem iskier. Odliczanie stoi na dachach, pod dużą, wyrazistą godziną.

[[nyar]] stawia duże, czytelne cyfry pod sylwestrowymi fajerwerkami nad zaśnieżoną starówką, z dniami do Nowego Roku, odczytem do wyboru i paskiem celu.

[[cards:salva,nyar]]

## Szampan o północy

[[bubbel]] to art déco w złocie na czerni: wieża z kieliszków szampana, która napełnia się kieliszek po kieliszku z Twoimi krokami, cztery odczyty, elegancka godzina i odliczanie do Nowego Roku obok butelki musującego wina.

## Wieża zegarowa o dwunastej

[[tolv]] to klasyczna analogowa tarcza na północ: rzymskie cyfry ze złotym XII, złote wskazówki, mała tarcza odliczająca do Nowego Roku i konfetti spadające na tarczę od za dziesięć dwunasta do pierwszej w nocy.

[[cards:bubbel,tolv]]

## Zimne ognie, które płoną z Twoim dniem

[[bloss]] wygina wzdłuż krawędzi zimne ognie, które wypalają się z upływem dnia, pod świecącą neonową godziną, z trzema polami na odliczanie, tętno i kroki.

## Dotrzymaj postanowienia

[[lofte]] rozkłada cały rok jak zegar: dwanaście miesięcznych kalendarzy, w których świeci każdy dzień, gdy osiągniesz cel, z Twoją serią i zaliczonymi dniami pośrodku. Wybierz kroki, piętra albo minuty intensywnej aktywności jako postanowienie. Do północy odlicza do Nowego Roku; 1 stycznia zaczyna się nowy rok.

[[cards:bloss,lofte]]

## Po północy

W Nowy Rok Salva, Bubbel, Tolv i Bloss pokazują cyfry nowego roku. Jeśli wolisz widzieć coś innego, miejsce odliczania przez cały rok przyjmie dowolny inny ich odczyt. Ze [[christmas|świątecznych tarcz]] również [[gran]], [[tomte]] i [[snemand]] mogą odliczać do Sylwestra.

## Jak zainstalować tarczę

Otwórz w telefonie aplikację Connect IQ Store z wybranym zegarkiem, wyszukaj tarczę po nazwie albo otwórz ją z jej strony tutaj i wybierz Zainstaluj. [[install-garmin-watch-face|Jak zainstalować tarczę]] omawia każdy krok.
""",
    },
    {
        "slug": "chinese-new-year-garmin-watch-face",
        "date": "2026-12-19",
        "title": "Tarcza na Chiński Nowy Rok do zegarka Garmin: odliczanie do Księżycowego Nowego Roku 2027 · Glean",
        "h1": "Tarcza na Chiński Nowy Rok do zegarka Garmin",
        "description": "Odliczaj na Garminie do Księżycowego Nowego Roku 6 lutego 2027, Roku Kozy, pod czerwonymi "
                       "lampionami, z dużymi cyframi, Twoimi danymi i paskiem celu.",
        "text": """
Księżycowy Nowy Rok 2027 przypada w sobotę 6 lutego, pierwszego dnia Roku Kozy. [[varfest]] odlicza do niego na Twoim Garminie, pod czerwonymi lampionami rozwieszonymi nad starą uliczką nocą.

[[cards:varfest]]

## Odliczanie

Mały lampion i liczba pozostałych dni stoją obok godziny. W czasie święta, od Nowego Roku do Święta Lampionów piętnastego dnia, lampion świeci sam; potem tarcza odlicza do kolejnego roku, z datami wbudowanymi do 2038, więc jest gotowa na każde Święto Wiosny.

## Godzina, którą da się przeczytać

Godzina stoi w jednej linii, tak szerokiej, jak pozwala okrągły ekran: godziny na biało, minuty w kolorze motywu, każda cyfra obrysowana, by była ostra na tle lampionów. Data jest w języku zegarka, sekundy obok godziny, a bateria u góry.

## Twoje dane

- Dwa odczyty: odliczanie, tętno, pogoda, kroki, Body Battery, ocena snu i więcej, z dwudziestu źródeł
- Pasek celu dla kroków, pięter, minut intensywnej aktywności, Body Battery, baterii lub stresu
- Cztery motywy, Gold, Red, Jade i Blossom, albo obraz wyłączony dla prostej czarnej tarczy
- 12 lub 24 godziny, °C lub °F

## Jak ją zainstalować

Otwórz w telefonie aplikację Connect IQ Store z wybranym zegarkiem, wyszukaj Varfest albo otwórz ją z jej strony tutaj i wybierz Zainstaluj. [[install-garmin-watch-face|Jak zainstalować tarczę]] omawia każdy krok.

## Więcej świątecznych tarcz

[[christmas|Świąteczne tarcze]] odliczają do Bożego Narodzenia, a [[garmin-new-year-countdown-watch-face|tarcze z odliczaniem do Nowego Roku]] do północy 31 grudnia.
""",
    },
]
