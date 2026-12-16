# Changelog

A projekt nevezetes változásai. A formátum a
[Keep a Changelog](https://keepachangelog.com/hu/) ajánlását követi, a
verziószámozás a [Semantic Versioning](https://semver.org/lang/hu/) szerint
történik. Minden verzióhoz git-címke (`vX.Y.Z`) tartozik.

## [1.60.4] - 2026-12-16

### Javítva
- **Kedvezményezett települések** — a 105/2015. (IV. 23.) Korm. rendelet
  listájában Komoró és Kömörő (mindkettő Szabolcs-Szatmár-Bereg megyében)
  ékezet nélkül ugyanazt a kulcsot kapta, ezért egy bejegyzéssé olvadt: a
  lista 1623 települést mutatott 1624 helyett. A két település jelzője a
  rendeletben azonos, így egyetlen település adata sem változik; a lista
  most mindkettőt külön tartalmazza, ugyanazzal a szabállyal, amely az
  1.60.3-ban a többi párosítást javította.

## [1.60.3] - 2026-12-15

### Javítva
- **Kömlő, Komoró, Kömörő** — a négy településnév közül kettő-kettő ékezet
  nélkül ugyanaz (Komló–Kömlő, Komoró–Kömörő), és a feldolgozás egy része
  ékezet nélküli névvel párosított. Ezért Kömlő (Heves) Komló koordinátáját,
  menetidejét, rendelőit, gyógyszertárait és buszmegállóit kapta, Kömörő
  pedig Komoró rendelőjét és gyógyszertárát, Komoró koordinátája pedig
  Kömörőé volt. Mostantól a település pontja a KSH-kód szerint, minden más
  a pontos név szerint párosul; ha a névjegyzékben új ilyen pár jelenne meg,
  a feldolgozás megáll.
- **Havi adatfrissítés** — a KSH TIMEA katalógusa egy mutatónál üresen
  hagyta a települési évek mezőjét, az NFSZ szervere pedig hiányos
  tanúsítványláncot küld; mindkettő miatt elakadt a decemberi frissítés.
  A hiányzó éveket a feldolgozás a legutóbbi archivált katalógusból veszi,
  az NFSZ-kapcsolat pedig a hiányzó köztes tanúsítvánnyal, ellenőrzötten
  épül fel. A jövedelem-, népmozgalmi és álláskereső-adatok így frissültek.
- A menetidők a 2026. december 14-i OpenStreetMap-úthálózatból készültek.

## [1.60.2] - 2026-11-26

### Javítva
- **Keresőmotorok** — a település-, megye- és járásoldalak linkjei eddig a
  címben vitték tovább az olvasó helyét (`?m=…&tel=…`), így a Google a
  nagyjából harminc app-oldalt kb. 30 000 külön címen találta meg; a Search
  Console 12 840-et „duplikátum, kanonikus nélkül” jelölt meg. A linkek
  címében mostantól csak az áll, ami az oldalt meghatározza (a megyeoldalon
  a megye, a járásoldalon a járás); a hely kattintáskor kerül hozzá, így az
  olvasó ugyanoda érkezik, mint eddig. A régi címek továbbra is működnek.

## [1.60.1] - 2026-11-22

### Javítva
- **WebGL nélküli böngésző** — ahol a böngésző nem tud térképet rajzolni, az
  oldal eddig teljesen kiürült, amint térképhez ért (főoldal, Továbbiak, az
  Elemző térképes részei, a beágyazható térkép). Mostantól csak a térkép
  helyén jelenik meg egy rövid üzenet, minden más működik tovább.

## [1.60.0] - 2026-11-22

### Új
- **Várólisták** (Továbbiak, `#varolistak`) — a NEAK nyilvántartásából
  beavatkozásonként az országos várakozás és a listát közlő intézmények.
  Személyes és esetszintű adat nélkül.
- **Praxisközösségek** (Elemző › Járások és megyék, `#praxiskozossegek`) — az
  OKFŐ területi beosztása a járások betöltetlenségével. Nem taglista: a NEAK
  ilyet nem közöl.
- **Kórház elérése** (Európa, `#korhaz-eleres`) — Eurostat GISCO-menetidők
  országonként és a határ két oldalán, külső ellenőrzésként a saját
  sürgősségi menetidőnk mellett.
- **Orvoshiány a szomszédban** (Európa, `#szomszedok`) — Szlovákia járási
  adatai az ÚDZS-től; a többi szomszédnál kiírjuk, miért nincs adat.

### Javítva
- **Holtverseny minden kiírt helyezésnél** — a megyei kimeneti rangsorok, a
  térkép megyei helyezése, az európai rangsorok, a nehezen elérhető járások
  és a legrosszabb nyolc járás listája sorszám helyett közös helyet ad az
  egyenlő értékeknek.

## [1.59.1] - 2026-11-21

### Javítva
- **Települési oldalak, „Hol áll ez a település?”** — a mondat fordított
  százalékot írt: a rangsorban az 1. a legmagasabb indexű, legrosszabb
  helyzetű település, a képlet viszont fordítva számolt, így Budakalász
  (3046./3177) „az ország 4,1%-ánál” kedvezőbb helyzetűnek tűnt 95,8% helyett.
  Pfening András jelezte, köszönjük.
- **Holtverseny a rangsorokban** — az egy tizedesre kerekített indexen a
  3177 településből 3057 osztozik valakivel egy értéken, és eddig az egyformák
  is eltérő helyet kaptak. Most azonos helyen állnak (1 + ahány magasabb), így
  a „rosszabb helyzetűek” száma pontosan helyezés − 1. Ugyanígy a járási és
  megyei rangsorok a megyei és járási oldalakon.
- **Rangsorok iránya** — a megyei oldal helyezései, a járási eloszlásdiagram
  és a járási összegző mondat kiírja, hogy az 1. a legrosszabb (a PDF-ben az
  1. a legkedvezőbb, ezt eddig is jelezte).

### Új
- **„+ Közreműködők” gomb** a lábléc „Készítette” sorában, a GitHubon lévő
  [CONTRIBUTORS.md](CONTRIBUTORS.md)-re mutat — az alkalmazásban és a
  statikus településoldalakon is. A listába új szakasz került a
  hibabejelentőknek.

## [1.59.0] - 2026-11-20

### Változott
- **Főoldal** — Dr. Tyukodi Levente ([@Lordkex](https://github.com/Lordkex))
  második közreműködése ([#6](https://github.com/ZoliQua/Praxisterkep/issues/6)):
  a települési kereső az első képernyőn, a körzetállomány halmozott
  diagramon (TEK nélküli praxisokkal, táblázat-váltóval), a térképpanel
  Nézet / Szűrők / Rétegek csoportokban, egységes váltók, átdolgozott
  kiemelő kártyák és görgetős bevezető. A főoldali animáció, a bevezető
  szöveg, a lábléc sorrendje és a menü változatlan maradt.

### Javítva
- **KSH TIMEA** ([#4](https://github.com/ZoliQua/Praxisterkep/issues/4)): a
  KSH kivette katalógusából a háziorvosi mutatókat (TYWJ001, 011, 012, 013),
  miközben az adatok továbbra is lekérhetők; a havi futás emiatt leállt. Az
  évlista és a megnevezés most az utolsó archivált katalógusból jön, külön
  fájlban, a nyers katalógus érintetlen marad.

## [1.58.0] - 2026-11-18

### Változott
- **Módszertan oldal** — Dr. Tyukodi Levente
  ([@Lordkex](https://github.com/Lordkex)) első közreműködése
  ([#5](https://github.com/ZoliQua/Praxisterkep/issues/5)): a parciális
  korreláció és az előrejelzés képletei szedett formában (MathML), egységes
  szövegszélesség, nem ugráló oldalsó menü, a beágyazási kód a letöltéseknél,
  és a havi adatkönyvtár legutóbbi hónapjának fájljai közvetlenül
  letölthetők. A források és a változásnapló linkje a letöltéseknél marad.

## [1.57.2] - 2026-11-13

### Hozzáadva
- Új médiamegjelenés: az Infostart cikke Dul Zoltán InfoRádiós
  interjújáról (2026. november 11.).

## [1.57.1] - 2026-11-13

### Hozzáadva
- Két új médiamegjelenés: a Klubrádió Reggeli gyors című műsora és a
  Medical Online átvétele a Népszabadság cikkéből (mindkettő 2026.
  november 10.). A rádióadás „Rádió” címkét kap, mint a tévéadás a „TV”-t.

## [1.57.0] - 2026-11-10

### Hozzáadva
- **Pályázatnyertesek közös rendelőcímen.** Ahol egy rendelőcímen több körzet
  működik, és a havi adatokból nem dönthető el, melyiket töltötte be a
  nyertes (vagy a NEAK elírta a címet), a nyertes nevét a cím, illetve a
  település jelölt körzeteinek orvosával vetjük össze — sosem országosan. A
  név nem kerül ki; az így talált körzetek külön látszanak, és nem
  számítanak bele az arányokba.

### Változott
- A főoldali körzetállomány-sor kifejti a rövidítést: „TEK (területi
  ellátási kötelezettség) nélküli”.
- A Praxistérkép név bal felül a főoldalon is a főoldal tetejére visz, mint
  minden más oldalon.
- A README felsorolja a TEK nélküli háziorvosok és a médiamegjelenések
  oldalát.

## [1.56.0] - 2026-11-10

### Hozzáadva
- **TEK nélküli háziorvosi praxisok.** Új oldal (`tek-nelkul.html`, a
  Térkép menüben): a területi ellátási kötelezettség nélküli praxisok
  típusonként, ki működteti őket (állami szervek, egyetemek, cégek, egyéni
  vállalkozó orvosok), hogyan fogytak 2019 óta (173 → 76), kik szűntek meg
  és kik jöttek, mennyire állandó az orvosuk, és hol vannak. Az adat minden
  archivált NEAK-nyilvántartásból készül (`etl/nonterritorial.py`), név
  nélkül.
- **A főoldali körzetállomány-táblázat** a 6281 TEK-es körzet mellett a TEK
  nélküli praxisokat és az összesen 6357 praxist is mutatja, megmagyarázza
  a különbséget, és az új oldalra visz.
- **Médiamegjelenések.** Új oldal (`media.html`) a Praxistérkép adataiból
  készült cikkekkel és műsorokkal, rövid szemlével; az M1 Híradó riportja
  kis, kattintásra betöltődő lejátszóban. A láblécben a Médiamegjelenések és
  a Facebook-oldal linkje.
- **Mi változott?** Az elemző oldalon a betöltetlen körzetek kódonként
  összevetve, idén hónapról hónapra, korábban évről évre, PDF-jelentéssel
  bármely időszakra.
- Az elemző oldal áttekintésre és hat, külön betöltődő részre bontva; a
  pályázatnyertesek évenként, megyénként és ábránként nyithatók.
- Kanonikus címek az alkalmazásoldalakon, a megye- és járásoldalak a
  sitemapben, `robots.txt`.

### Javítva
- **Betöltés közbeni ugrálás (CLS).** A történetek, a megyeválasztó és a
  járástérkép betöltés közben is fenntartja a helyét, így az oldal nem
  ugrik le; a Speed Insights oldalanként mér.
- A Nominatim 5xx-hibánál és időtúllépésnél újrapróbál; ha a KSH lassú, az
  archivált népszámlálási változat lép be.

### Adatvédelem
- Az adatkezelési tájékoztató és a lábléc megnevezi a YouTube-ot (süti
  nélküli lejátszó, csak kattintásra).

## [1.55.0] - 2026-10-25

### Hozzáadva
- **Új Térkép-menü.** A Térkép alatt négy oszlop: Kiemelések, Megye (mind
  a 20 megye, egy kattintással a megye oldalára), Járás és Település (a
  településlista megyénként). A Megye, a Járás és a Település külön
  menüpontja megszűnt. A belső oldalról érkezőknek a „Belső ↗” a Továbbiak
  után áll, a Módszertan helyén.
- **Animáció minden településoldalon.** Mind a 3177 település magyar és
  angol oldalán a „Kik laknak itt?” fölött legfeljebb kilenc jelenet mondja
  el a település adatait: lakosság és korösszetétel, háziorvosi és
  fogorvosi körzetek, a betöltetlenség hossza, menetidő, busz,
  gyógyszertár, kockázati index, változás, jövedelem. Ahol egy adat
  hiányzik, a jelenet kimarad; orvos neve egyikben sincs. Csak akkor
  töltődik be, amikor az olvasó odagörget.

### Változott
- **Gyorsabb betöltés, kevesebb adatforgalom.** A programfájlokat és az
  adatfájlokat a böngésző egy évig tárolja; minden adatlekérés a fájl
  tartalmából képzett azonosítót visel, így új adat esetén azonnal az
  újat tölti le. Az angol szótár csak angol oldalon töltődik be; a
  térképmotor, a főoldali térkép, a pontos térképek és az Elemző lejjebb
  lévő részei akkor, amikor az olvasó a közelükbe ér. A főoldal első
  betöltése 629 kB-ról 263 kB programkódra, az Elemzőé 658-ról 296 kB-ra
  csökkent (tömörítve).

## [1.54.0] - 2026-10-24

### Hozzáadva
- **Világos és sötét mód, hét színskála.** A menü végén két új gomb: a
  nap/hold a világos és a sötét mód között vált (alapból sötét), a paletta
  ikon hét színskálát kínál (Praxistérkép, színtévesztő-barát Okabe–Ito,
  Viridis, Magma, Tableau, kék, nagy kontraszt). A térképek, a grafikonok és
  a 3177 statikus településoldal is azonnal átszíneződik; világos módban
  minden skála sötétebb, fehéren is olvasható változatot kap. A választást
  csak a böngésző tárolja, ezt az adatkezelési tájékoztató is leírja.
- **Papírkivágás-animáció minden főoldal elején.** A főoldal, a megye, a
  járás, az Elemző, az Európa, a Továbbiak és a Módszertan oldal tetején
  30 másodperces animáció mondja el az oldal saját adatait; a megye- és
  járásoldalon a kiválasztott terület számaiból. A főoldalon az „Amit eddig
  senki nem számolt ki” rész alatt egy második animáció a négy kiemelést
  meséli el. Világos módban az éjszakai égből nappal lesz.
- **„A prevenciós lánc” új rajza.** Mind a négy változat (háziorvos és
  fogorvos, van és nincs orvos) ugyanebben a stílusban, animálva; a szövegek
  és a számok nem változtak.
- **Visszalépés a belső elemzőoldalra.** A belső oldalról `?belso=true`
  véggel érkező látogatónak a böngészőlap bezárásáig a menü első helyén
  „Belső” pont áll, a Módszertan pedig a láblécbe kerül, az Adatkezelés
  elé. Csak navigáció: semmilyen adat nem megy át.

### Javítva
- Az EESZT-térkép pontméret-kifejezése érvénytelen volt (a nagyítás egy
  feltételen belül állt), ezért a térkép elutasította; a nagyítás most a
  kifejezés élén áll.
- A statikus oldalak generátora fájlnév alapján kereste a stíluslapot, ami
  több CSS-fájl mellett rosszat választott volna; most tartalom alapján
  keresi.

## [1.53.2] - 2026-10-22

### Javítva
- **Az ischaemiás szívbetegség sora a magas vérnyomás másolata volt.** A KSH
  TIMEA szolgáltatása a TYWJ013 (ischaemiás szívbetegség) mutatóra járási és
  megyei szinten minden évben a TYWJ012 (magas vérnyomás) számait adja
  vissza – mind az 1365 érték egyezik, élőben és az archivált letöltésben is.
  Az ETL mostantól visszatart minden mutatót, amely egy másiknak cellánként
  pontos másolata (`withhold_copies`, `etl/ksh_timea.py`), és figyelmeztetést
  ír. Az ischaemiás oszlop így kikerült az összefüggések mátrixából és a
  PDF-ből; helyette egy megjegyzés mondja el, miért. Ha a KSH javítja a
  forrást, a sor magától visszatér.

## [1.53.1] - 2026-10-20

### Hozzáadva
- **PDF-export az Elemző és az Európa oldalon is.** Az Elemzőnél egyenként
  választható: országos helyzet, időbeli alakulás, megyék és járások
  rangsora (első 10, 20 vagy mind), betöltetlenségi túlélés
  (Kaplan–Meier), 12 hónapos előrejelzés, mi jár együtt a
  betöltetlenséggel (r, ρ, parciális r), jövedelem × betöltetlenség ×
  halálozás rács, letelepedési támogatások, sürgősségi elérés. Az Európa
  oldalnál **mutatónként** választható mind a 41, mellettük összesítő
  táblázat és orvosvándorlás; országcsoport (EU-27 + UK, Közép-Kelet-Európa,
  V4) és a középpontba állított ország is választható, alapból az, amit az
  oldal épp mutat. Minden mutatónál rangsor, érték és év, EU-27-érték vagy
  medián, forrás és adatkészlet.

### Javítva
- A megyetérképen 14 megye neve kézzel igazított helyre került (Pest nem
  takarja Budapestet, Veszprém, Somogy, Vas, Nógrád stb. a saját területén
  belül); a helyek földrajzi koordinátaként vannak tárolva
  (`web/src/lib/countyLabels.ts`), így a PDF térképe is ugyanígy írja őket.
- Budapest megyei oldalán a kerületek táblázata rendes táblázatstílust
  kapott; a csak fővárosi szinten létező jövedelem- és vándorlásoszlop
  helyett a felsőfokú végzettségűek aránya szerepel, „Kerület” fejléccel.
- A „Négy keresztmetszet” rész kimarad egy megye vagy járás oldaláról, ha
  nincs mit mutatnia (nincs csak betöltetlen körzetű település, ellátási
  sivatag vagy érintett busz nélküli település — pl. Budapest 02. kerület).
- A `code-review-2026-10-19.md` a `.gitignore`-ba került.

## [1.53.0] - 2026-10-19

### Hozzáadva
- **PDF-export a megye, a járás és a település oldalán.** A címsor melletti
  „PDF” gomb ablakot nyit: választható részek (összefoglaló, korösszetétel,
  ellátás, orvosváltások, elérhetőség, rangsor, egészség és életkörülmények,
  előrejelzés, járások, településlista 25/50/mind; településnél rendelők,
  busz, kockázati index, álláskeresők, változás, gyógyszertárak), nyelv
  (magyar/angol, az oldal nyelvétől függetlenül, a számformátummal együtt),
  ellátási ág, betűtípus (IBM Plex Sans, Source Serif 4, Roboto — mind teljes
  magyar ékezetkészlettel, beágyazva), betűméret, négy színpaletta
  (Praxistérkép, színtévesztő-barát, szürkeárnyalatos, egyszínű kék),
  grafikonméret, rácsvonalak, értékcímkék, A4 álló/fekvő, oldalszámozás. A
  beállításokat a böngésző megjegyzi.
- A jelentés: minden oldalon fejléc a Praxistérkép logójával; a cím alatt a
  terület az ország térképén (megyénél a 20 megye, járásnál a 197 járás,
  kerületnél a főváros); az összefoglalóban az oldal két kártyája egymás
  mellett („településen nincs szerződött háziorvos”, „betöltetlen fogorvosi
  körzet a megyében lévőkből”); vektoros grafikonok fehér háttéren, leíró
  felirattal és forrással; a végén kiemelve az adatállapot; a láblécben
  „Praxistérkép · verzió · www.praxisterkep.hu · Nyilvános adatokból készült
  elemzés”, a készítés dátuma és az oldalszám. Betöltetlen ≠ ellátatlan és a
  névszabály a PDF-ben is érvényes.
- A pdfmake és a betűtípusok csak az első gombnyomásra töltődnek le; a
  település-oldalak egy 625 bájtos szkriptet kapnak, a saját adatukat
  beágyazva viszik.
- Zenodo: minden kiadás archiválva, az összes verzió DOI-ja
  10.5281/zenodo.23460426 (README, `CITATION.cff`).

### Módosítva
- Az adatkezelési tájékoztató szerint a böngésző a PDF-export legutóbbi
  beállításait is őrzi; a `LICENSE.md` felsorolja a betűtípusok OFL 1.1 és a
  pdfmake MIT licencét.
- A vetítés (`web/src/lib/projection.ts`) React nélküli modulba került, hogy
  a PDF ugyanazokat az alakzatokat rajzolhassa, mint az oldal.

## [1.52.0] - 2026-10-19

### Hozzáadva
- **Vercel Speed Insights** (a Vercel javaslata, átvéve): süti és azonosító
  nélküli betöltési sebességmérés az alkalmazás oldalain. Ugyanarra az
  „Elfogadom”-ra indul, mint a Google Analytics, nélküle semmi nem töltődik
  be; a cím lekérdezési részét (megye, település) elküldés előtt levágja
  (`web/src/lib/measure.ts`, `consent.js`). Az adatkezelési tájékoztató, a
  lábléc és a sütisáv szövege ehhez igazodott; hatályos 2026. október 19-től.

### Javítva (a 2026-10-19-i code review alapján)
- A névmező-őr részszót is figyel: `doctorName`, `orvosNeve`, `providerName`
  ugyanúgy megállítja a publikálást, mint a `doctor` (`validate.py`, új teszt).
- `build_eeszt.py`: a tömörített EESZT-archívum `with` blokkban nyílik meg.
- `geocode.yml`: a `limit` bemenet környezeti változóként, egész számra
  ellenőrizve jut a parancssorba.
- A havi munkafolyamat hiba esetén nem nyit második azonos issue-t: ha már
  van nyitott „ETL failed” issue, ahhoz fűz megjegyzést.
- A NEAK nyilvántartási XLS-ekben nincs tárgyhónap; ez most a kódban
  dokumentálva van, a sorszám-őr és az azonos futásban letöltött PDF-ek
  hónapja áll helyette.
- Ruff: importrendezés és a többi biztonságos automatikus javítás; a hat
  B023-találat (téves riasztás) indoklással ellátott `noqa`-t kapott.

## [1.51.1] - 2026-10-19

### Hozzáadva
- **Saját favicon-csomag** minden oldalon, a 6354 statikus település-oldalon is:
  `favicon.ico`, SVG, PNG-méretek, Apple-ikon, `site.webmanifest` és
  `theme-color`. A régi `favicon.svg` helyére lépett.

### Javítva
- **Telefonon a felső menü egy gomb mögé csukódik**: a hét menüpont addig
  három sort foglalt, a település-oldalakon a szakaszsávval együtt a képernyő
  ötödét. Asztali nézetben nem változott.
- A település-oldalakon telefonon a szöveg a képernyő széléig ért: egy
  CSS-szabály lenullázta a konténer oldalsó margóját.
- **A bal oldali menü a megyeoldalon nem lépett tovább** az első pontról: az
  első célpont az egész oldalt magában foglalja, így mindig az látszott
  „legfelül”. Most az a pont világít, amelynek a teteje legutoljára haladt át
  a képernyő felső harmadán (megye, járás, Továbbiak, Európa, Elemző).
- Az Európa oldalon a „generalista orvos” helyett **„általános orvos”** (FEOR
  2211, az Eurostat „generalist medical practitioners” kategóriája).

### Módosítva
- **A főoldal bevezetője** az egész oldalt írja le: térkép és statisztikai
  elemző, megyei, járási, települési bontás, európai kitekintés, és hogy mi
  jár együtt a háziorvos-hiánnyal (menetidő, jövedelem, iskolázottság,
  álláskeresők, elkerülhető halálozás — együttjárás, nem ok-okozat).
- `docs/` és `CLAUDE.md` kikerült a git-történetből, és a `.gitignore`-ba
  került (az `ime-kezirat/` mappával együtt).

## [1.51.0] - 2026-10-19

### Hozzáadva
- **Európa oldal (`europa.html`, új menüpont az Elemző után).** Magyarország
  az EU 27 tagállama és az Egyesült Királyság között, szűkíthetően
  Közép-Kelet-Európára (HU, AT, SK, CZ, PL, RO, BG, mércének DE és UK) vagy a
  V4-re, bármelyik ország középpontba állítható. Öt témakör háziorvosi és
  fogorvosi ágon: ki van a rendelőben (orvos-, háziorvos-, fogorvos-, ápolósűrűség,
  az 55 év feletti orvosok aránya, végzettek), eljut-e a beteg (látogatás
  városban és vidéken, kimaradt ellátás a legszegényebb és a leggazdagabb
  ötödben), mit ér el (elkerülhető halálozás, szűrőprogramok, influenzaoltás,
  elkerülhető kórházi felvételek), mennyit költünk rá, mennyit keres az orvos.
  Mindegyikhez rangsor, térkép, idősor. Mellettük két tetszőleges mutató
  pontdiagramja, a NUTS 2 régiók térképe és kilenc határ menti régiópár
  (orvosok, halálozás, várható élettartam, GDP).
- **Új forrás (R): OECD Health Statistics** (CC BY 4.0) — elkerülhető kórházi
  felvételek, orvosi jövedelmek, az Egyesült Királyság 2019 után. A Q forrás
  (Eurostat) kibővült az egészségügyi és a regionális adatbázissal és a GISCO
  határaival (`etl/eu_compare.py`, `data/europe.json`, `data/geo/europe.json`).
  Egy ország idősora mindig egy kiadótól származik; a brit OECD-sor csak akkor
  kerül be, ha a közös években 5%-on belül egyezik az Eurostattal.
- Az Európa oldal bővítése: **Kinek kell az ellátás?** (65 év felettiek aránya,
  várható élettartam, egészségben eltöltött évek 65 évesen, saját egészség,
  tartós betegség), **gyermekkori oltások** (DTP, kanyaró — OECD), **külföldön
  végzett orvosok**, és **orvosvándorlás**: honnan jöttek az itt dolgozók, és
  hány itt végzett orvos dolgozik a jelentő országokban (térképpel; a képzés
  helye nem állampolgárság, nettó veszteséget nem számolunk). Minden
  mutatónál **Most / Tíz év alatt** nézet, az áttekintésben **erősségek és
  gyengeségek** diagram a középpontban álló országra.
- A főoldalon két európai kiemelés: a háziorvos-sűrűség és a fogorvoshoz
  járás, mindkettő a régió országai között (`data/europe_summary.json`).
- Az Európa oldal tetején a tartalomjegyzék a ragadós országválasztó sáv alá
  csúszott; az oldalsó menü és a felső lenyíló menü ugyanezt adja, ezért
  kikerült.
- Módszertan: „Az európai összevetés” fejezet; lábléc: európai források.
- **Oldalsó menü** a megyei, a járási és a „Továbbiak” (eddig „Ki lát el
  még?”) oldalon, és a településlistán a húsz megyével — ugyanaz a csúszó
  menü, mint az Elemzőn: széles képernyőn a bal margón, telefonon pöttysor.
- **Verziószám a láblécben** minden oldalon, a 6354 statikus lapon is; a
  `web/package.json` az egyetlen helye, a kiadási jegyzetekre mutat.
- A menüpont neve „Ki lát el még?” helyett **„Továbbiak”**.
- Jogi: a lábléc kimondja, hogy az Eurostat- és OECD-adatok feldolgozása nem a
  kiadók álláspontja; a `LICENSE.md` szerint a `data/geo/europe.json` (GISCO)
  csak nem kereskedelmi célra használható, nem CC BY 4.0.
- A felső menü magassága minden oldalon mérve van, így a ragadós sávok és a
  szakaszcímek telefonon sem csúsznak a többsoros menü alá.
- A sitemap minden alkalmazásoldalt felsorol (eddig a megye-, járás- és
  módszertani oldal hiányzott).
- **`CITATION.cff`** a Zenodo-kiadáshoz (a szerző ORCID-jával és a fő
  adatforrásokkal; a DOI az archiválás után kerül bele).
- **Kétnyelvű README:** elöl angolul, utána magyarul.

### Javítva (kódáttekintés)
- Négy táblázatoszlop és két részletsor a fordítási kulcsát írta ki a
  felirat helyett (`eeszt.colLicence`, `eeszt.colApprox`,
  `eeszt.colFunded`) az ügyeleti, védőnői, szakellátási, gyógyszertári és
  gyse-táblákban.
- A havi munkafolyamat a geokódolási és a címdöntési gyorsítótárat nem
  mentette: a felhőben lekért koordináták elvesztek, a következő futás újra
  lekérdezte őket, egy helyi újraépítésből pedig hiányoztak (19 település
  rendelőinél). Most a `data/` mellett a két gyorsítótár is commitolódik.
- Az Eurostat-adatot egy archivált válasz után soha nem kérte le újra; most
  30 napnál régebbi archívumnál újra letölti, hiba esetén figyelmeztetéssel
  az archívumból dolgozik.
- Az új elemzőmodulok párhuzamos sorai (`zip`) szigorú módban futnak:
  eltérő hosszúságnál hibát dobnak, nem csonkolnak csendben.
- A főoldal „Miért fontos?” kártyája egy átirányító oldalon át vezetett
  vissza önmagához; most közvetlenül a szakaszra mutat.
- Fel nem használt importok az ETL-ben.

## [1.50.0] — 2026-10-18

Két nyelven mindenhol, áttekinthetőbb elemző, és Magyarország Európában.

### Hozzáadva
- **Angol változat mindenhol.** A HU/EN váltó minden oldal fejlécében ott
  van, és mind a 3177 településlap angolul is elkészül
  (`/en/telepules/<slug>/`, `hreflang`-párral, a sitemapben is). A
  generátor minden szövege az i18n-fájlokba került; a magyar lapok szövege
  karakterre azonos a korábbival.
- **Az elemző csoportosítva:** Országos kép · Mi várható? · Járások és
  megyék · Elérhetőség · Települések — csoportfejlécekkel, csoportosított
  tartalomjegyzékkel, a felső menüben mind a 22 szakasz csoportonként, és
  oldalsó, az aktuális részt kiemelő menüvel (mobilon pöttysor a bal
  szélen). A módszertan oldal ugyanilyen oldalmenüt és bekezdésenként
  horgonyt kapott.
- **A legveszélyeztetettebb járások** a járási oldalon: négy elérhetőségi
  mutató rangsorszázalékainak átlaga a 174 vidéki járás között, soronként a
  négy összetevővel, és hogy mi jár velük (elkerülhető halálozás, jövedelem,
  álláskeresők).
- **A négy keresztmetszet** minden megyei és járási lapon, a terület saját
  településeire.
- **Hol áll Magyarország Európában?** Az Eurostat magyar és EU-27 idősora
  (Q forrás): 2023-ban 472,7 kontra 237,7 elkerülhető halálozás 100 ezer
  lakosra. Az NNGYK-adatok az Eurostat felosztása szerint is (a mindkét
  listán szereplő okok fele-fele).
- **A főoldalon két új eredmény** az elemzőből (támogatott háziorvosi
  körzetek kontra illesztett párok; a legalább tíz éve üres fogorvosi
  körzetek), és a „Mit nézz meg ezután?” új sorrendje: megye, járás, elemző,
  miért fontos.
- A településlap oldalsávja hangsúlyosabb, kiemeli az aktuális részt, és
  mobilon a fejléc alatt jelenik meg.
- A lábléc forrás- és jogi része összecsukható, alapból összecsukva.

### Javítva
- A településlapok „A járás egészségi adatai →” linkje hibás járásnevet
  adott át („Kalocsai?m=…”).
- A járási térképen a budapesti kiemelés belelógott az Alföldbe, a kiírás
  az ország északnyugati részébe; most három, egymást nem fedő sáv.
- „középső település / járás” helyett medián.
- A régi `oep-ellatas.vercel.app` cím a praxisterkep.hu-ra irányít; a
  beágyazási kód és a letöltési példa mindig a valódi címet mutatja.
- A módszertan: a tartós betöltetlenség jogi meghatározása a 313/2011.
  Korm. rendelet 2. § (1) b) pontja szerint; a térképleírás a járási
  térképekhez igazítva.
- Hat régebbi szöveg, amely számhoz ragasztott ragot („a {total}-ből”).

### Eltávolítva
- **„Ki tartja a körzeteket?”** — név szerint párosított orvosokat
  körzetek között; két azonos nevű orvost nyilvános azonosító híján nem
  lehet megkülönböztetni.

## [1.49.0] — 2026-10-18

Tisztább archívum, igazságosabb összevetés, előrejelzés településre.

### Hozzáadva
- **Illesztett összevetés a letelepedési támogatásoknál.** Minden támogatott
  körzet mellé legfeljebb öt, támogatást nem kapott körzet ugyanabból a
  hónapból, azonos üresedési és településméret-sávban, lehetőleg azonos
  megyében. A támogatott háziorvosi körzetek 91%-ában van ma orvos, a
  párjaikban 17%-ban; fogorvosnál 91% és 23%.
- **Előrejelzés településre.** Minden településlapon: mekkora az esélye,
  hogy egy év múlva a települést ellátó körzetek közül legalább egy
  betöltetlen lesz, és hány ellátó körzet tartozik az ország legkockázatosabb
  tizedébe — a településről, nem egy-egy orvosról. Az elemző oldalon a
  legveszélyeztetettebb, ma még ellátott kistelepülések listája.

### Javítva
- **Az egész archívum a Helységnévtár írásmódjával.** A régi havi
  pillanatképekben 58 584 településnév szerepelt a NEAK eredeti alakjában
  („Budapest XI. kerület”, „Budapest 11”, „Gyor”); egy kerület így két-három
  külön helyként is megjelent. Egy egyszeri átírás (`etl/respell_archive.py`)
  újraolvasás nélkül egységesítette a neveket és összevonta a kettévált
  bejegyzéseket; minden hónap átment a pillanatkép-ellenőrzésen. Ettől a
  támogatások párosítása is pontosabb lett (a nem egyértelmű esetek 61-ről
  42-re csökkentek).

### Módosítva
- A havi munkafolyamat kézzel indítva a felhőben is végigfutott az összes új
  lépéssel (tesztek, pipeline, `pipeline.py --check` hibátlan); a felhőben
  épült hónap már átírás nélkül is a Helységnévtár neveit viseli. A
  CLAUDE.md-ből kikerült a régóta nem létező Cloudflare-munkafolyamat.

## [1.48.0] — 2026-10-18

Kik élnek ott, ahol nincs orvos; milyen messze a sürgősségi osztály; megérte-e
a letelepedési támogatás; és mi várható egy év múlva.

### Hozzáadva
- **Népszámlálás (KSH 2022, CC BY 4.0)** települési, járási és megyei szinten:
  felsőfokú végzettség (a 20 év felettiek arányában), foglalkoztatottság,
  digitális inaktivitás, rossz minőségű lakások, csak idősekből álló
  háztartások. Az elrejtett kis cellákat nem becsüljük; a rossz lakásokat
  pontos azonossággal állítjuk vissza (1635 hiányból 12 maradt).
- **Sürgősségi osztály** mint kilencedik menetidő-réteg (NEAK 4602 és 4605
  szakmakód, 67 helyszín): térkép, sávok, és a „se saját háziorvos, se közeli
  sürgősségi” települések listája.
- **A letelepedési és praxisjog-támogatások sorsa** (NEAK nyertes-listák,
  2019, 2021–2025, név nélkül): minden nyertes körzetét a havi archívumban
  követjük, és összevetjük a támogatás nélkül, legalább egy éve üres
  körzetekkel. A közös rendelőcímű, el nem dönthető eseteket kihagyjuk.
- **Előrejelzés egy évre**: a kockázati modell és a túlélési görbék
  összerakva, 90%-os sávval és visszaméréssel; országos görbe, megyei
  súlyzódiagram, járási térkép.
- **Kettős kontroll**: az összefüggés-mátrix és a halálozási szakasz a
  jövedelem és a végzettség együttes kiszűrése után is mutatja a
  kapcsolatot (másodrendű parciális korreláció).
- A járási lapon hét új kártya és a járás támogatott körzetei; a megyei lapon
  kilenc rangsor, előrejelzési görbe és a támogatások évenként; minden
  településlapon népszámlálási pontdiagram, a település támogatásai, a járás
  előrejelzése és a sürgősségi osztály a menetidő-táblázatban.
- A módszertan oldalon az új források és módszerek; a benne idézett számok
  az adatfájlból töltődnek, így nem avulnak el.
- `LICENSE.md` (a `LICENSE` helyett, a teljes forrás- és licenclistával),
  frissített `CODE_OF_CONDUCT.md`, új `CONTRIBUTORS.md`, átírt README.

### Módosítva
- **A fő eredmény pontosabb lett.** A betöltetlenség és az elkerülhető
  halálozás kapcsolata a jövedelmet kiszűrve 0,36, a jövedelmet és a
  végzettséget együtt kiszűrve 0,17 (p ≈ 0,02): gyengébb, de megmarad. A
  sürgősségi osztály távolsága a két kontroll után nem jár együtt a
  halálozással; ezt null-eredményként közöljük.

### Javítva
- **Ékezet nélküli településnevek a NEAK fogorvosi listáján.** 2026 óta a
  lista „Gyor”, „Hejokeresztúr”, „Csengod” alakban írja a településeket;
  ezek a körzetek nem jelentek meg a saját településük lapján. Minden
  telephelynév a KSH Helységnévtár írásmódjára kerül, ha az ékezet nélküli
  név egyetlen települést jelöl.
- **Kömlő és Komló, Kömörő és Komoró.** Az ékezetfüggetlen keresés az egyik
  település népességét a másikhoz rendelhette; a kereső előbb pontos nevet
  keres.
- A módszertan letöltési táblájában három fájl leírás nélkül szerepelt, a
  járáshatár kétszer; az új `census.json`, `grants.json` és `forecast.json`
  is letölthető lett.

### Nem készült el
- **Szűrési részvétel és átoltottság.** Járási vagy települési bontásban
  egyik intézmény sem közli nyilvánosan, géppel olvashatóan; becslést nem
  teszünk közzé.

## [1.47.0] — 2026-10-18

Mivel jár együtt a betöltetlenség? Elkerülhető halálozás, jövedelem,
munkanélküliség és elvándorlás — országos, megyei, járási és települési
szinten.

### Hozzáadva
- **Három új nyilvános forrás.** Az NNGYK halandósági adatbázisa
  (standardizált halálozás járásonként és megyénként, tíz halálok és az
  elkerülhető halálozás három csoportja), a KSH TIMEA (jövedelem a NAV
  adataiból, természetes fogyás, vándorlás, egy háziorvosra jutó
  betegforgalom, településenként) és az NFSZ településsoros
  álláskeresői adatai 2019-től. Mindhárom archiválva van, és minden
  beolvasás ellenőrzi magát (197 járás és 20 megye; az NFSZ minden
  munkalapja a saját megyei összesítőjét adja ki).
- **Az elemző oldalon hat új szakasz:** elkerülhető halálozás (térkép,
  szórásdiagram, jövedelem × betöltetlenség rács), jövedelem,
  álláskeresők, népesség, összefüggés-mátrix parciális korrelációval,
  és négy keresztmetszet új adat nélkül (betöltetlenség hossza ×
  menetidő, korösszetétel, buszelérés, ellátási sivatagok).
- **A járás- és a megyelapon** új „Egészség és életkörülmények” rész:
  a járás helye a 174 vidéki járás között mértékenként, halálokok az
  országos arányhoz mérve, idősorok; a megye a többi tizenkilenc
  között, és a járásai egymás mellett.
- **Mind a 3177 településlapon** új „Hogyan élnek itt?” szakasz
  szkript nélkül: jövedelem, álláskeresők idősorral, születés és
  halálozás, vándorlás, betegforgalom, a járás, a megye és a középső
  település mellett, plusz a járás elkerülhető halálozása.
- A módszertan oldalon a források és a statisztika leírása (`#kimenetek`),
  a láblécben a három új forrás közvetlen linkje.

### Fő eredmény
- A 174 vidéki járásban a betöltetlen háziorvosi körzetek aránya és az
  elkerülhető halálozás között r = 0,44; a jövedelmet kiszűrve is
  0,36 marad. Ami nem igazolódott, az is szerepel: a nyilvántartott
  krónikus betegek aránya nem függ össze a betöltetlenséggel.

## [1.46.1] — 2026-10-18

### Módosítva
- **Az adatkezelő megnevezése pontosabb lett.** A praxisterkep.hu domain a
  Mackó Dental Kft. nevén van bejegyezve, a tájékoztató viszont csak
  Dr. Dul Zoltánt nevezte meg — aki a whois-t megnézi, egy olyan
  társaságot talál, amiről a tájékoztató hallgat. Az új szöveg
  mindkettőt kimondja, és szétválasztja a szerepeket: a célokról és
  eszközökről Dr. Dul Zoltán dönt, így a GDPR szerint ő az adatkezelő;
  a társaság a domaint és a technikai hátteret adja, a látogatók
  adatait nem használja saját célra. A bekezdés azt is kimondja, hogy
  az oldal nem szolgál üzleti célt: nincs rajta hirdetés, nem
  értékesít és nem gyűjt ügyfeleket.
- A domain éles üzembe állítása: a névszerverek a Vercelre mutatnak
  (`ns1`/`ns2.vercel-dns.com`), a `www` 308-cal az apexre irányít.

## [1.46.0] — 2026-10-18

Saját domén (praxisterkep.hu), látogatói statisztika hozzájárulással,
és minden forrás letölthető helye kilinkelve.

### Hozzáadva
- **Google Analytics 4, de csak igenre.** A `web/public/consent.js` egy
  kézzel írt fájl (nem bundle), amit **mind a 3182 oldal** betölt —
  a 3177 statikus településlap is, mert a keresők oda küldik az
  embereket. A működése: `analytics_storage: denied` a consent
  alapértelmezés, így a mérőkód nem is töltődik be és süti sem
  kerül a gépre, amíg nincs kifejezett elfogadás. A két gomb
  egyformán néz ki és egyik sincs előre kiválasztva; a döntés
  bármikor visszavonható a lábléc „Sütibeállítás" linkjéről.
  A mérési azonosító a `VITE_GA_ID` környezeti változóból jön —
  **ha nincs beállítva, semmi nem töltődik és sáv sem jelenik meg.**
  A beágyazható minitérkép szándékosan kimarad: ott a süti a
  beágyazó oldal hozzájárulási kérdése lenne, nem a miénk.
- **Adatkezelési tájékoztató** (`adatkezeles.html`): ki az adatkezelő,
  mit kezelünk, mi a jogalap, meddig, kinek adjuk tovább, mit őriz a
  böngésző, milyen jogaid vannak. Rövid és konkrét, mert az oldal
  majdnem semmit nem mér.
- **Minden forrás kilinkelve, onnan, ahonnan letölthető.** A lábléc
  forráslistája hét csoportban **22 közvetlen linket** ad: a nyolc
  NEAK-állomány külön-külön (betöltetlen fogorvosi és
  háziorvosi listák, szerződött szolgáltatók, beutalási
  törzslista, szakellátó intézmények) és a NEAK letöltőoldala, az
  OKFŐ két tájékoztatója, az EESZT törzspublikáció, a KSH
  helységnévtár és népszámlálás, a két kormányrendelet, az OSM,
  a Geofabrik-kivonat és a GTFS — végül **a mi saját feldolgozott
  adataink és a havonta archivált eredeti fájlok**. Mind a 22 link
  ellenőrizve (HTTP 200). A lista egy fájlból
  (`src/lib/sources.json`) jön, amit a React lábléc és a statikus
  generátor is olvas, így nem térhetnek el egymástól.

### Módosítva
- **A nyitó mondat pontosabb lett.** A korábbi „saját adatgyűjtést nem
  végez" elhallgatta, hogy az oldal havonta letölti és archiválja a
  nyilvános állományokat — ami nem szégyellni való, hanem éppen az
  ellenőrizhetőség alapja. Az új szöveg ezt ki is mondja, és a
  „nem gyűjtünk adatot" állítás oda került, ahol igaz: a
  látogatókra és a betegekre.
- A sitemap a **praxisterkep.hu** címet írja (`VITE_SITE_URL`
  felülbírja).

## [1.45.0] — 2026-10-18

Nyilvánosságra készülés: mit mond magáról az oldal, és mit nem.

### Hozzáadva
- **Minden lap alján ugyanaz a forrás- és jogi blokk** — a
  főoldalon, a megye-, járás- és elemzőlapon, a „Ki lát el
  még?"-en, a módszertanon és mind a 3177 statikus
  településlapon. Egy szöveg, két rendereő (a React komponens és
  a statikus generátor ugyanabból az `i18n/hu.json`-ból olvas).
- **Az első sor, kiemelve:** az oldal kizárólag nyilvánosan
  közzétett hatósági és statisztikai adatokat használ, és
  azokat összesítve elemzi; saját adatgyűjtést nem végez,
  beteg- vagy más személyes egészségügyi adatot nem tartalmaz.
- **Jogi tudnivalók hat pontban**: a NEAK adatai tájékoztató
  jellegűek és nem alapoznak meg hatósági vagy jogi
  döntést; a betöltetlen körzet nem ellátatlan; orvosnév csak
  ott, ahol a NEAK maga is közli (betöltött körzet) —
  betöltetlennél, megszűntnél és helyettesítőnél soha;
  mit tárol és mit nem az oldal; hogy ez
  **magánkezdeményezés, nem a NEAK, az OKFŐ vagy bármely
  hatóság hivatalos kiadványa**, és a szerző beosztása
  azonosítási célú, nem intézményi jóváhagyás; és hol
  lehet hibát jelezni.
- A szerző névjegye: **Dr. Dul Zoltán, országos kollegiális
  szakmai vezető fogorvos**, a név a dulzoltan.hu-ra mutat.
- A forráslista kiegészült a **jogszabályi besorolásokkal**
  (290/2014. és 105/2015. Korm. rendelet) és a **menetrendi
  adattal**, a KSH-sor pedig a helységnévtárat és a
  népszámlálást is megnevezi, licenccel együtt.

### Módosítva
- **A védőnői ellátás átkerült a „Ki lát el még?" lapra**,
  annak első szekciójaként és első menüpontjaként, a meglévő
  statisztikáival együtt (4017 területi és 1006 iskolai
  szolgálat, 2375 lakos egy területi szolgálatra, 290
  fenntartó). A főoldal felső sávjából az ikon eltűnt: ott
  egy olyan nézőpont rejtőzött, amit „ki lát el engem?" kérdéssel
  érkező olvasó sosem talált meg.
- **A „Nyilvántartás" menüpont megszűnt.** Az EESZT-összevetés
  csak a lábléc „Kiegészítő adatok: EESZT
  törzspublikáció" soráról érhető el, és a lap tetején
  kiemelt szöveg mondja ki, hogy ez **belső elemzési célú
  munkalap**: két nyilvános nyilvántartás közötti
  inkonzisztenciákat mutat, adminisztrációs eltéréseket —
  nem orvosra, szolgáltatóra vagy ellátásra vonatkozó
  megállapításokat, és senkiről nem állít hibát vagy
  mulasztást.
- A beágyazható minitérkép is a szűkebb olvasatot mutatja
  (betöltetlen, megszűnt nélkül), ahogy a főoldal.

### Ellenőrizve
A lábléc állításai nem ígéretek, hanem mért tények: a
betöltetlen és megszűnt körzeteken **0 orvosnév** szerepel
(mindkét ágon), a buildben **nincs analítika vagy nyomkövető
script**. Amit a böngésző tárol (nyelv, térképrétegek) és
amit külső szolgáltató szolgál ki (Google Fonts; kattintásra a
MapTiler és az OpenStreetMap), az ki van írva — ígérni
olyat, ami nem igaz, rosszabb, mint közzétenni.

## [1.44.0] — 2026-10-17

### Javítva
- **A járásoknak eddig nem volt korfájuk.** A települési adatlap a
  népszámlálási számokat `censusTotal`/`censusYoung`/`censusOld`
  néven viszi, az összegzés viszont `total`-t keresett — így
  egyetlen járás sem kapott korfát, és a „65 év felettiek
  aránya" mértékhez nem tartozott grafika. Most mind a 197-nek van.
- **A mérték-eloszlás többé nem csúszik el.** A „Fogorvosi
  betöltetlenség" és az „Elmaradott települések" mértéknél
  69, illetve 52 járás áll pontosan nullán — egy pontrajban ez
  69 pont magas oszlop, ami lenyomta az egész lapot. Hisztogram lett
  belőle: a nullán álló harmad most a chart legbeszédesebb
  eleme, a magasság pedig minden mértéknél ugyanaz. Egy sávra
  rávive a benne lévő járások névre kilátszanak és
  át lehet kattintani rájuk.

### Hozzáadva
- **A járástérkép megszólal.** A keret üres északnyugati
  sarkában hoverre kiírja a járás nevét, a székhelyét és a
  betöltetlenségi arányát, középre rendezve, saját
  panelen (a kereten belül ide ér be Győr-Moson-Sopron, és egy
  szám egy vonal fölött olvashatatlan).
- **Budapest kerületei kinagyítva**, a jobb alsó sarokban: az
  ország területének 0,6%-a, lakosságának egytizede és az
  ország legrosszabb fogorvosi járása.
- **A számok mellé mérce.** A járás lakossága és
  településszáma sávban áll az átlagos járás mellett
  (a főváros kerületei nélkül számolva); kerületnél a
  saját összehasonlítása: lakosság Budapest egészéhez, terület
  az átlagos kerülethez. A terület (hektár) a KSH
  helységnévtárából jön.
- **A fejlettségi kártyák grafikusak**: a komplex mutató a
  tényleges országos sávon (18,6–84,0) áll, rajta a
  kedvezményezettség határával; az elmaradott települések
  pedig pontonként, egy pont egy település.
- **Elemző: „Járási kép" szekció, saját menüponttal.** 197
  járás elég megfigyelés ahhoz, hogy látsszon, együtt
  mozog-e a fejlettség és az orvoshiány: a lap ki is számolja a
  korrelációt (r = −0,26 a fogorvosi ágon), és néven nevezi a
  kivételeket — „elmaradott, mégis ellátott" és
  „jómódú, mégis orvoshiányos".
- **Megyelapon**: mekkora megye ez — településszám és
  lakosság az átlagos megyéhez mérve.
- **Településlapokon „Hol áll ez a település?"**: lakosság a
  járás átlagos településéhez, menetidő a járási
  mediánhoz, kockázati index az országos járási mediánhoz —
  végig script nélkül.
- A „Van-e orvos?" kártyán a két állapot külön színnel, egy
  sorban: **„Van betöltött körzete." zölden, „Van betöltetlen
  körzete." pirosan**. Ami egyik listán sincs, az továbbra sem
  jelenik meg.

### Módosítva
- A főoldali kiemelő **beljebb került mindkét oldalon** a többi
  szekcióhoz képest.
- **Mobilra egységes oldalsó margó** (640 px alatt 16, 420 px alatt
  12 pixel), és a széles grafikák a saját dobozukban gördülnek,
  nem viszik oldalra az egész lapot. A járástérkép kivétel:
  azt alakként olvassa az ember, nem skálaként, így mindig befér.

## [1.43.0] — 2026-10-17

A járáslap megmondja, hány körzetben nincs orvos. Mostantól azt is,
hogy milyen járásban.

### Hozzáadva
- **Színskála a járástérkép alatt**: mit jelent a sötét és a
  világos árnyalat, hol a skála teteje (90. percentilis), és melyik
  alakzatnak nincs adata.
- **„Milyen járás ez?" — fejlettség a másik oldalon.** Egy
  betöltetlenségi arány önmagában nem mondja meg, hogy gazdag
  ingazóövezetről vagy az ország legszegényebb sarkáról van-e
  szó. Erre van hivatalos válasz, és nem a mi dolgunk kitalálni:
  a **290/2014. (XI. 26.) Korm. rendelet** minden járást egy KSH-építette
  **komplex mutató** szerint rangsorol (társadalmi, demográfiai,
  lakás-, munkaerőpiaci és gazdasági mutatókból), és három
  fokozatba sorolja őket. A lap kiírja a mutatót, a rangsorszámot
  (1. = legelmaradottabb) és a besorolást.
- **Mennyi a járásból elmaradott**: a 105/2015. Korm. rendelet szerint
  hány települése kedvezményezett (társadalmi-gazdasági,
  munkanélküliséggel sújtott, átmeneti), és a lakosság mekkora
  része él bennük. A járás egészéről szóló mutató és ez két
  külön kérdés egy olyan járásban, ahol egy város van és harminc falu.
- **„Hol áll ez a 197 járás között?" — mind a 197 egy vonalon.**
  Egy rangsorszám nem mond távolságot: a 103. lehet hajszálnyira a
  mediántól és félúton a mélypontig is. A pontfelhő megmutatja,
  melyik — **nyolc mérték között válthatsz** (háziorvosi és
  fogorvosi betöltetlenség, fejlettség, elmaradott települések,
  menetidők, öregedés, kockázati index), a medián be van jelölve,
  és minden pont egy másik járás, amire át lehet kattintani.
- A **pontfelhő vízszintes tengelye váltható**: menetidő vagy
  fejlettség. „Az orvoshiány a szegénységet követi?” — a felhő
  alakja válaszol.
- ETL: **`etl/district_development.py`** → `data/district_development.json`.
  A rendelet szövege a Nemzeti Jogszabálytárból jön, a
  `data/raw/kedvezmenyezett/` alá archiválva (a git-történet az
  audit nyoma). Mind a 197 járás illeszkedik; egyetlen néveltérés
  van (a rendelet „Jánoshalmi”, a KSH „Jánoshalmai”), ez névre
  szólóan, kommentben indokolva került be — a többi nem
  illeszkedő név hibát dobna, nem tippül kapna szomszédot.

### Megjegyzés
A komplex mutató 2014-es mérés és ma is érvényes besorolás: ez
dönti el, melyik járás mire pályázhat. Nem a mai állapot
mérése, és a lap ezt ki is mondja.

## [1.42.0] — 2026-10-16

A fővárosnak három neve volt, és emiatt Józsefváros három hely.

### Javítva
- **Egy írásmód a fővárosra, a helységnévtáré.** A NEAK ugyanazt a
  kerületet háromféleképpen írja: a fogorvosi nyilvántartás
  „Budapest 08”, a háziorvosi „Budapest VIII. kerület”, a
  betöltetlenségi lista néhol csak „Budapest”. A településindex
  azt a nevet használta, amit kapott — így Józsefváros három helyként
  érkezett: az egyikben a betöltött körzet, a másikban a
  betöltetlenek, a harmadikban semmi. **A saját lapja azt írta, hogy
  nincs betöltetlen fogorvosi körzete, miközben a NEAK listáján 22 van
  ott.** Mostantól minden forrás a KSH helységnévtárának alakjára
  íródik át („Budapest 08. ker.”): mindkét nyilvántartás, mindkét
  betöltetlenségi lista, a megszűnt lista ellátott települései, a
  háziorvosi ellátott-település lista és az OKFŐ jegyzék.
- **A kerület nélküli „Budapest" kerületet kap az irányítószámból.**
  38 fogorvosi szolgálat (36 betöltetlen, 2 megszűnt) így szerepelt —
  22 közülük egyetlen címen, az 1088 Szentkirályi u. 47. alatt. A
  budapesti irányítószám 2–3. jegye a kerület; ellenőrizve azon az
  1582 fővárosi soron, amelyik maga is megnevezi a kerületét: mind
  egyezett. (A FIN-kód előtagja is kódolja, de **nem** általánosan —
  1162 sor ellentmond neki —, ezért arra nem építünk.)
- **Hatás:** a járáslapon már **nincs besorolatlan szolgálat**;
  Józsefváros 23 fogorvosi körzetéből **22 betöltetlen (95,7%)** — ez
  az ország legrosszabb fogorvosi járása, eddig sehol nem látszott. Az
  országos és a megyei számok nem változtak (262/42, illetve 1026): azok
  mindig is helyesek voltak, csak a főváros belső bontása nem.
- **A félbemaradt EESZT-letöltés többé nem néz ki késznek.** A letöltés
  eddig közvetlenül a végleges fájlba írt, így egy megszakadt
  kapcsolat fél regisztert hagyott maga után — a következő futás pedig
  „már letöltöttük ma” alapon elfogadta. Mostantól ideiglenes fájlba
  tölt, és csak hibátlan befejezés után nevezi át; a meta-fájl a
  nyugta. Négy félkész fájl törölve (egyikük már a git-ben volt).

## [1.41.0] — 2026-10-14

**Járás szint.** A megye húsz sor, a település háromezer — a
köztük lévő szint az, amiben az emberek élnek: itt van a
körzetszékhely, itt van az ügyeleti pont, és innen indul „a
legközelebbi város, ahol van fogorvos”. Új menüpont a Megye és a
Település között.

### Hozzáadva
- **`jaras.html`**: az ország 174 járása és a főváros 23
  kerülete, egyenként. A zoomszintek mostantól: ország → megye →
  **járás** → település.
- **Országtérkép 197 alakzattal**, betöltetlenség szerint
  színezve, kattinthatóan. Ez az, amit a megyetérkép elrejt: egy
  közepes megyén belül az egyik járás 60%-on áll, a másik
  nullán. A skála teteje a 90. percentilis, különben egyetlen
  szélsőséges járás a háttérbe nyomná az összes
  többit.
- **Mondatban is megfogalmazott elemzés** minden járásra: hányadik a
  197 mérhető között, hol áll az országos mediánhoz és a saját
  megyéjéhez képest, mennyi a medián menetidő.
- **Kártya-sor**: lakosság és korfának megfelelő kordiagram,
  háziorvosi és fogorvosi körzetgyűrű (betöltött / betöltetlen /
  megszűnt, jelmagyarázattal), menetidők és elérés.
- **Rangsor**: a legrosszabb és a legjobb nyolc járás, közöttük a
  kiválasztott, országos mediánvonallal. A sávok kattinthatók.
- **Pontfelhő**: medián menetidő a rendelőig × betöltetlenség,
  minden járás egy pont, a pont mérete a lakosság — két külön
  baj, vagy egy.
- **A járás települései** rendezhető táblázatban, a székhely
  kiemelve, minden név a saját lapjára visz.
- ETL: **`etl/district_profiles.py`** → `data/districts.json` (197 sor,
  451 KB). Minden szám a települési adatlapokból és a NEAK havi
  listáiból jön, semmit nem számolunk újra — a járáslap és a
  településlap nem mondhat mást. A székhely a KSH
  helységnévtárának saját oszlopából jön: a névből
  visszafejteni („Pápai” → „Pápa”) csak tippelés lenne, és öt
  székhely nem is járásszékhely rangú.
- A kiválasztott járás a címsorban utazik (`?jar=`), mint a megye és a
  település.
- **Magyar határozott névelő számok előtt** (`huArticle`): „az 1.",
  „a 27.", „az 50." — a „a(z)" űrlapnyelv helyett.

### Megjegyzés
Egy körzet ahhoz a járáshoz tartozik, amelyikben a rendelője áll
(a fogorvosi nyilvántartásban nincs járás oszlop). 38 fogorvosi
szolgálat címében csak „Budapest” szerepel kerület nélkül; ezeket
külön számoljuk, nem szórjuk szét a kerületek között.

## [1.40.0] — 2026-10-14

A címtisztítás második köre, és egy oszlop, ami eddig többet
állított, mint amit tudott.

### Javítva
- **„Nincs működési engedély" helyett „✓ illesztett"**, ahol a
  keresztellenőrzés talált engedélyt. Az automatikus párosítás
  a körzet saját szervezeti egysége alatt keres; ahol nem talál, a
  keresztellenőrzés tovább néz (ugyanaz a cím másik egység alatt,
  egyező adószám, ugyanaz az utca). Országosan **160 körzet**
  került át ebbe a kategóriába — Szombathelyen az összes ilyen —,
  és mindössze **két** betöltött körzet maradt, amelyhez egyik
  módszer sem talál engedélyt. A buborék megmondja, mi alapján
  illesztett, és melyik engedélyt javasolja.
- **A római számok visszakapták a nagybetűiket**: az előző kör
  „III. em."-ből „Iii. em."-et csinált. Számot tartalmazó szót
  tovább nem írunk át.

### Hozzáadva — címek, második kör
Végignézve mind a 3177 település: a maradt eltérések **mind** a
házszám utáni részben (emelet, ajtó) vagy az ajtóbetűben (2/A és
2/B) különböznek — ezek valóban külön címek. Ami ebben a körben
egységesült:
- **A két nyilvántartás együtt dől el.** A fogorvosi és a
  háziorvosi listát eddig külön oldottuk fel, így a „Fő u. 179."
  és a „Fő út 179." sosem találkozott.
- **Budapest kerületei egy helyek**, bárhogy írja a NEAK
  („Budapest 04." és „Budapest IV. kerület").
- **Elhagyott középső kezdőbetű**: „Markusovszky u." és
  „Markusovszky L. u." egy utca; „Szent M." és „Szent István" nem.
- **Kétbetűs kiabálás** („FŐ u." → „Fő u."), **ô és û**
  elgépelés (→ ő, ű), **hiányzó szóköz pont után**
  („Dózsa Gy.u." → „Dózsa Gy. u.", „Dr.Lumniczer" → „Dr. Lumniczer"),
  **„utja" → „útja"**, **kéttétört házszámtartomány**
  („12. -14." → „12-14.").
- **Épületbetű a házszámban**: „47. c. ép." → „47/C.",
  „21. „E" épület." → „21/E.".
- **Emelet és ajtó egyféleképp**: „fszt." és „fsz,4." → „fsz. 4.",
  „A épület" → „A. ép.".
- **A címből kikerül a megismételt település**: „2626. Nagymaros,
  Fő tér 10." → „Fő tér 10." — de a városrész marad
  („Agárd, Balatoni u. 84." Gárdonyban).

Összesen **4109 cím** kapott egységes alakot (előző kör: 3666).

## [1.39.0] — 2026-10-14

Egy rendelőnek egy címe. A NEAK-nyilvántartást kézzel gépelik,
húsz megyében, évek óta, és látszik is: Szombathelyen ugyanaz a
fogászati rendelő négy alakban szerepelt.

### Hozzáadva
- **Címtisztítás az ETL-ben** (`etl/address.py`). Külön válik a
  helyesírás (nagybetűs kiabálás, „utca" → „u.", házszám:
  „20/a" → „20/A.") és az összevonás (egy településen belül az
  azonos helyek egy címkét kapnak). Az eredmény: *9700 Szombathely,
  Kiskar u. 5-7.* lett a „KISKAR 7.", „kISKAR 7." és „Kiskar u. 7."
  alakokból, *Szent Márton u. 20/A.* a „Szent M. u."-ból,
  *Nádasdy Ferenc út 43.* a kétféle „u./út" írásmódból.
  Országosan **3666 cím** kapott egységes alakot.
- A döntések **`etl/address_cache.json`-ben rögzülnek** (ahogy a
  geokód-gyorsítótár), így havi frissítéskor csak az új sorokat
  kell eldönteni, és egy későbbi hónap nem nevezi át hátulról a
  rendelőt. Kézi javítás: `etl/address_overrides.json`.
  Semmi nem vész el: ahol a két alak eltér, az entitás viszi magával
  a nyilvántartás saját szövegét (`addressRaw`), és a
  településlapon egy pont jelöli, amire ráhúzva kiírja.
- **EESZT engedély oszlop** a településlapok orvostábláiban: van-e a
  körzethez illeszthető működési engedély, a közzétett címen
  („van"), másik telephelyen („van (más telephely)"), vagy nincs —
  az indokkal. Rendezhető, mint a többi oszlop.

### Módosítva
- **Alapértelmezés: megszűnt körzetek nélkül.** „Betöltetlen" azt
  jelenti, amit a NEAK betöltetlenségi listája jelent; a megszűnt
  szerződésű körzet külön dolog, amit a lap külön nevez meg.
  A kapcsoló a főoldalon **egy sorban áll a fogorvosi/háziorvosi
  váltóval**, a megyei rangsornál pedig az **évszűrő mellé** került.
- A **„Mi a helyzet nálam?"-nak nincs kapcsolója**: ott soha nem adjuk
  össze a kettőt. A megszűnt körzet saját sort és saját
  felsorolást kap a betöltetlenek alatt.
- A **megyeoldal körzetgyűrűje mindig számol a megszűntekkel** — ez a
  megye saját állománya —, és saját szelettel mutatja őket; a megye
  tetején nincs többé kapcsoló.
- Frissült az EESZT törzspublikáció (2026-10-14) és vele minden rá
  épülő kiegészítő és elemzés.

## [1.38.0] — 2026-10-14

A megszűnt szerződésű körzetek eddig némán bele voltak
számolva minden betöltetlenségi számba — vagy nem, lapja
válogatta. Mostantól az olvasó dönt, és a döntés
a címsorban utazik.

### Hozzáadva
- **„Megszűnt körzetek: beleértve / nélkül" kapcsoló**
  mindenhol, ahol betöltetlenségi szám van: főoldal, statisztika,
  településkereső, térkép, megyeoldal és rangsor. A
  választás a címben is ott van (`?msz=0`), így egy megosztott
  link azt az olvasatot viszi tovább, amelyikben készült. A szöveg
  követi a számot: 304-nél „betöltetlen vagy megszűnt
  szerződésű", 262-nél „betöltetlen".
- A **megye-összehasonlítóban mindkét olvasat egyszerre** látszik:
  betöltetlen, arány és érintett lakosság megszűnttel és
  megszűnt nélkül, hat sorban.
- **A településkeresőben mind a 3177 település** szerepel, az is,
  amelyik egyetlen NEAK-listán sincs rajta. Ilyenkor a kártya ki is mondja,
  hogy ez nem ellátáshiány, hanem adathiány.
- **NEAK kód oszlop** a településlapokon: az orvostáblákban
  (rendezhetően), a betöltetlen és megszűnt körzeteknél és
  a „Mi változott egy év alatt?" táblázatban.
- A **településjegyzéken** a megyeszékhely nagyobb, félkövér
  és aláhúzott, a járásszékhely nagyobb és
  félkövér (KSH-rangok a városrétegből).
- A főoldali **körbejáró kiemelő szűk képernyőn is
  mutatja az idősávot**, és a csempesor **odább csúszik az
  éppen aktív csempére**, hogy ne a képernyőn kívül
  váltson a reflektor.

### Javítva
- **A megyeoldal két kördiagramja nem reagált az egérre**: a gyűrű
  közepére írt szám láthatatlanul lefedte az egészét, és
  elnyelte a hovert. Mostantól a szelet megnevezi magát, a többi
  elhalványul — és mindkettő mellé kikerült egy
  **jelmagyarázat**, amelyik ugyanígy működik.
- **A típusonkénti bontás és a főszám nem ugyanazt mondta**:
  a táblázat a nyilvántartásból számolt (megszűnt
  nélkül), a 11,0% viszont megszűnttel. Most mindkettő ugyanazt az
  olvasatot követi.

### Módosítva
- A **„Hogyan áll a körzetállomány?"** saját szekció lett,
  ugyanolyan címmel és szélességgel, mint a többi.
- A `settlement_slugs.json` a lakosságszámot is viszi (séma: 2), hogy a
  kereső a listákon kívüli településekről is mondjon valamit.

## [1.37.0] — 2026-10-14

Rendezhető orvostáblák a településlapokon, és néhány helyre tett dolog a
főoldalon. Továbbra is **JavaScript nélkül**: a rendezés és a
csoportosítás rádiógomb, `:has()` és CSS `order`.

### Hozzáadva
- **A „Háziorvosok a településen" és a „Fogorvosok a településen" táblázat
  minden oszlop szerint rendezhető** — orvos, körzet típusa, rendelő címe,
  mióta. Az oszlopfejléc maga a kapcsoló. Alapértelmezés: **orvos neve
  ABC-sorrendben**.
- **Csoportosítás telephely és orvos szerint.** Egy címen gyakran több orvos
  rendel, és egy orvos gyakran több körzetet vagy telephelyet visz — a
  csoportosított nézet ezt mutatja meg, a listában pedig ⧉ jelöli az
  érintett sorokat. A táblázat fölötti sor egy mondatban összegzi
  („3 címen több orvos is rendel").
- A főoldali **„Mi a helyzet nálam?"** a betöltetlen körzetek számát
  **pirossal, külön sorban** is kiírja a felsorolás előtt.
- A **körzetállomány** saját menüpontot kapott a Térkép menü tetején.

### Módosítva
- **A főoldal sorrendje**: scrollos bevezető → hatrészes interaktív grafika
  → körzetállomány → „Mi a helyzet nálam?" → térkép → „Miért fontos?".
  A keresés szűkíti a térképet, ezért került a térkép a kérdés mögé,
  amire válaszol.
- A telephely szerinti csoportosítás **összevonja a nyilvántartás eltérő
  írásmódjait** (pl. „Huszár ltp." és „Huszár Ltp." egy cím).

### Javítva
- **A „Védőnői szolgálat" belógott a „Betöltetlen és megszűnt körzetek"
  lenyiló alá** — a betöltetlenségi blokk `<details>`-e nem záródott le.
  Most külön szakasz, ahogy szánva volt.

## [1.36.0] — 2026-10-13

A településlapok átépítése. Minden továbbra is **JavaScript nélkül** működik
(a térképek kivételével, amik gombnyomásra töltődnek): a kapcsolók
jelölőnégyzetek, a lenyílók `<details>`-ek, a kiemelés CSS.

### Hozzáadva
- **Oldalsó, mindig látható szakaszmenü** ikonokkal: Elhelyezkedés ·
  Lakosság · Elérhetőség · Orvosok · Távolság · Gyógyszertár · Közlekedés ·
  Kockázati index · Változás. Csak azokra a szakaszokra mutat, amik az adott
  lapon léteznek; mobilon vízszintes sávvá fekszik.
- **A térkép rétegei ki-be kapcsolhatók**: háziorvos, fogorvos, központi
  ügyelet, kórház, gyógyszertár, járásszékhelyek. A térképen megnevezett
  települések **kattinthatók**, átvisznek a saját lapjukra.
- **Menetidő-grafika** a táblázat fölött, **buszelérés-mutatók** a mondatok
  fölött, és az **index skálája** a település jelölőjével — mellette „?",
  ami elmagyarázza, miből áll.
- **A „Mi változott egy év alatt?" kifejti magát**: lenyitható táblázat arról,
  melyik körzet vált betöltetlenné és melyikben kezdett orvos (névvel,
  dátummal). Csak az szerepel benne, amit a mai pillanatkép megerősít.
- **Gyógyszertár-szakasz**: beágyazott utcaszintű térkép, csak a
  gyógyszertárakkal.
- A **korfa is kattintható**, és a korcsoportok aránya a „/100" háttérszámmal
  olvasható („35 idős / 100 munkaképes korú").

### Módosítva
- **A „Van-e orvos?" sorrendje**: elöl a két összefoglaló panel, utána a
  háziorvosok és fogorvosok **lenyitható** táblázata (ágra utaló ikonnal,
  létszámmal és névelőnézettel), majd elválasztó, a betöltetlen körzetek, és
  a védőnői szolgálat — ez utóbbi is saját ikonnal és kerettel.
- **Az „Utcaszinten" szakasz a harmadik helyre került**, „Elérhetőség" néven
  a menüben.
- Kisebb térköz a lap tetején: a térkép fölötti üres sáv a felére csökkent.

### Javítva
- A betöltetlen körzetek „mióta" oszlopa **„NaN éve"-t írt**: a
  `sinceLabel(month)` paraméter elfedte az adathónapot, amiből számolt.
- A „?" buborék mobilon kilógott a képernyőről, és vele az egész lap.

## [1.35.0] — 2026-10-13

### Hozzáadva
- **Járáshatárok és járásszékhelyek a településlapok térképén.** A saját
  járás kiemelve, a határok vékony vonallal, a járásszékhelyek kis ponttal —
  az ügyelet és a járóbeteg-ellátás ezen a szinten szerveződik, így a
  „melyik járásban vagyok" valódi kérdés.
- **A „Kik laknak itt?" interaktív lett — JavaScript nélkül.** Ezek a lapok
  szkript nélküli statikus HTML-ek, és ez a lényegük; az egérkezelés CSS-ben
  történik (`:has()`), a kattintás pedig horgonnyal rögzíthető (`:target`).
  A kördiagram szeletére húzva a közepén megjelenik az arány és a létszám, a
  többi szelet elhalványul; a korfa sávjai ugyanígy válaszolnak.
- **Két új ábra**: „Száz lakosból" — száz pont korcsoport szerint színezve —,
  és az országos aránnyal való összevetés, ahol a sötét vonal az országos
  érték, a sáv pedig a településé.

### Hozzáadva (dokumentum)
- **`docs/neak-adatigenyles.md`**: levélminta a NEAK-hoz a fogászati körzetek
  ellátott településeinek listájáért, és **`docs/neak-adatigenyles-minta.xlsx`**,
  egy kitöltésre előkészített munkafüzet (oszlopok, példasorok, útmutató lap).
  A kérés azért szűk, mert pontosan egy hiányt pótol: a háziorvosi listában
  szerepel az ellátott települések oszlopa, a fogászatiban nem — emiatt 3177
  településből 2105 nem jelenik meg egyetlen fogászati körzet listáján sem.
  A munkafüzet újragenerálható: `python scripts/neak_template.py`.

## [1.34.0] — 2026-10-13

### Hozzáadva
- **A megyelap köreire rá lehet kattintani.** A háziorvosi gyűrű szeletére
  kattintva az alatta lévő településtáblázat arra a halmazra szűkül („csak
  azok a települések, ahol csak betöltetlen körzet van"), a szűrés egy
  kattintással el is engedhető.
- **A fogorvosi kártya is kördiagramot kapott** (betöltött / betöltetlen /
  megszűnt körzet a megyében), ugyanúgy kattintható.
- **Az ügyeleti kártya a pontokat magukat mutatja**: minden ügyeleti pont és
  mentőállomás egy-egy címke a település nevével, rájuk húzva kiírja a
  fenntartót, kattintva a település lapja nyílik.
- **Korfa minden településlapon**: a népszámlálás nemek szerinti bontását
  eddig összeadtuk és eldobtuk, pedig ugyanabban a válaszban megvolt. Mellé a
  KSH szokásos mutatói: hány idős és hány gyermek jut száz munkaképes korúra
  (az országos értékkel összevetve), az öregedési index és a nők aránya.
- **A „Van-e orvos?" az orvosok nevével kezdődik** — háziorvosok, fogorvosok
  névvel, címmel, azután a betöltetlenségi kép és a betöltetlen körzetek
  listája.
- **Védőnői blokk**: a szolgálatok telephelye és fenntartója. A védőnő nevét
  egyetlen nyilvános nyilvántartás sem közli, ezt a lap ki is mondja.
- **„Melyik fogászati körzethez tartozik?"** — annál a 2105 településnél,
  amelyik egyetlen fogászati körzet listáján sem szerepel, a lap megmondja,
  miért (a NEAK a fogászatnál csak a székhelyet közli), és megmutatja a
  legközelebbi rendelőt — kimondva, hogy az a legközelebbi, nem feltétlenül
  az illetékes.

## [1.33.3] — 2026-10-12

### Módosítva
- **A megyei mutatók válaszolnak az egérre.** A kördiagram szeletére (vagy a
  jelmagyarázat sorára) húzva a kártya átáll arra a halmazra: kiírja a
  nevét, a darabszámot és az arányt, a többi szelet elhalványul. Ugyanez a
  gyűrűdiagramon: „22 / 183 település: betöltött és betöltetlen körzete is
  van (12,0%)". Az ábrák nagyobbak lettek (150 px).

### Javítva
- **A körvonal az egér alatti megyénél is a szomszédok alá került.** A
  kiválasztottat már korábban előre hoztam, de az egér alattit nem: a
  Bács-Kiskunra húzva a határának csak egy darabja látszott. Mostantól
  mindkettő a többi fölé rajzolódik.
- **A kiválasztott megye neve** szélesebb, mint maga a megye, így félig a
  saját kitöltésén, félig sötét szomszédokon feküdt; a sötét betű világos
  holdudvarral az utóbbi felén maszatnak látszott. Most világos betű sötét
  holdudvarral, ami mindkét felén olvasható.

## [1.33.2] — 2026-10-12

### Javítva
- **A megyeválasztó kijelölése a szomszédok alá került.** Az SVG a
  dokumentum sorrendjében rajzol, így a kiválasztott megye körvonalát a
  későbbi megyék felülírták; a fókuszkeret ráadásul egy téglalap volt az
  ország negyede fölött. A kiválasztott megye mostantól utoljára rajzolódik,
  a keret pedig az alakját követi.
- **A megyei mutatókártyák szövege nem fért ki**: a gyűrűdiagram mellett a
  feliratok szavanként törtek, a korosztályi bontás számai pedig lelógtak a
  kártyáról. A kártyák két oszlopban állnak (széles képernyőn négyben), a
  szöveg saját helyet kap, a háttérikon halványabb.
- **A településlista tetején nem volt menü** — csak a logó. Ugyanazt a sávot
  kapja, mint minden más lap.
- A megyetérképek **csak a saját megyéjük városait** címkézik: a
  bács-kiskuni bélyegképen eddig Szeged és Szekszárd is szerepelt, mert
  beleestek a keretbe.
- **Mobilon az egész oldal oldalra csúszott**: a széles táblázatok, a
  nyolcelemű rétegválasztó és az idősáv kitolták a lapot. A táblázatok
  mostantól a saját dobozukban gördülnek, a kapcsolósorok tördelnek —
  mind a nyolc lap elfér 420 pixelen.

## [1.33.1] — 2026-10-11

### Módosítva
- A megyelapon az ág váltása a **felső sáv fog/sztetoszkóp ikonjaival**
  történik, nem egy szekción belüli szöveges kapcsolóval — ugyanúgy, mint
  minden más lapon. A megyeválasztás közben megmarad.

### Javítva
- **A „Szakellátó intézmények" menüpont a semmibe mutatott**: a `#szakellatas`
  horgony egyetlen szekcióhoz sem tartozott, így a link a lap tetejére vitt,
  a horgonykereső pedig nyolc másodpercig kereste a nem létező szekciót.
- **A segédeszköz-nyilvántartás „Főváros"-nak hívja Budapestet**, minden más
  forrásunk Budapestnek. A közös megyeválasztás bevezetése óta ez azt
  jelentette, hogy Budapestet választva a réteg 627 telephelye eltűnt, a
  „Főváros" kiválasztása pedig olyan megyére állította az egész oldalt,
  amit a többi lap nem ismer.
- **Nyers i18n-kulcsok jelentek meg a lapon**: a `status.vacant`,
  `status.dissolved` és `eeszt.colAddress` kulcsoknak egyik nyelvi fájlban
  sem volt párjuk. A körzetállapot neve mostantól egy helyen dől el.
- **Az utcaszintű térkép két ponttípusa** (betegszállítás, művese) név és
  szín nélkül maradt: a jelmagyarázatban az angol kulcsuk látszott.
- **A menetidő-csúszka országos választ adott akkor is, ha a térkép mellette
  egy megyére volt szűrve.** Mostantól a kiválasztott megyére felel, és
  megnevezi, mire vonatkozik.

## [1.33.0] — 2026-10-10

### Hozzáadva
- **Küszöbcsúszka a menetidőhöz** (Elemző → Menetidő). Eddig a rész egy kép
  volt: medián, maximum, 10/20/30 perces sávok. Mostantól eszköz: beállítod,
  hány percet tartasz elfogadhatónak, és a lap megmondja, **hány lakos lakik
  ennél távolabb, hány településen** — a térkép pedig átszíneződik, a küszöb
  fölöttiek kiemelve. Mellette görbe arról, hogyan csökken az érintett
  lakosság a küszöb emelésével, és a legtávolabbi települések névvel.
  A csúszka ott indul, ahol az adott rétegnek mondanivalója van: háziorvosnál
  10, kórháznál 30 percnél. Néhány szám belőle: **10 percnél messzebb él a
  legközelebbi háziorvostól 63 488 ember** 120 településen; 30 percnél
  messzebb a kórháztól 136 706 ember; 20 percnél messzebb a központi
  ügyelettől **274 968 ember 382 településen**.
- **Fluktuációs hőtérkép** (Megye → Mennyire cserélődnek az orvosok): 20 megye
  × 8 év, egy cellában az évesített orvosváltási ráta (váltás 100 körzetre,
  évente). A megyenévre kattintva az egész oldal arra a megyére áll.

### Módosítva
- A fluktuációs adat mostantól **pillanatkép-páronként** is tárolja a
  váltásokat (`intervals`), a köztük eltelt hónapokkal. Enélkül a hőtérkép
  hazudna: az archívum egyenetlen — van, ahol egy hónap, van, ahol 27 telik
  két használható pillanatkép között —, így a nyers darabszám főleg azt
  mutatná, mikor őriztünk meg fájlt. Egy év, amelyről nincs pillanatképünk,
  üresen marad, nem nullaként.

## [1.32.0] — 2026-10-09

### Hozzáadva
- **Körzetállomány a főoldal tetején**, a betöltetlenségi szám fölött. Eddig
  az oldal egy „1026"-tal nyitott, és az olvasóra hagyta, hogy mennyiből:
  most elöl áll a teljes állomány, sávon és számokban, hogy **mennyi a
  betöltött, a betöltetlen és (ahol a NEAK ilyet közöl) a megszűnt** körzet.
  Háziorvosi: 6283 körzetből 5257 betöltött (83,7%), 1026 betöltetlen.
  Fogorvosi: 2776-ból 2472 betöltött (89,0%), 262 betöltetlen, 42 megszűnt.
- **Típusonkénti bontás**, mert egy szám két különböző országot takar. A
  háziorvosi ellátásban a **felnőtt** körzetek 10,2%-a betöltetlen, a **házi
  gyermekorvosi** körzeteké 18,3%, a **vegyeseké** 28,4% — vagyis ott a
  legrosszabb, ahol egyetlen körzet lát el mindenkit. Fogászatban: felnőtt
  4,9%, gyermek 13,2%, vegyes 11,7%, iskolai 0%. A sávok a legrosszabb
  típushoz arányosítva, hogy a típusok egymáshoz képest legyenek olvashatók.
- A típusnevek ágfüggők: a „gyermek" a háziorvosi ellátásban **házi
  gyermekorvosi körzet**, fogászatban **gyermekfogászat**.

### Javítva
- A geokódoló workflow **rebase-el a push előtt**. Az első futás 2 óra 36
  perc alatt végzett, majd eldobta az egészet, mert közben három commit
  érkezett a `main`-re, és a push elutasításra került.

## [1.31.0] — 2026-10-08

### Hozzáadva
- **Utcaszintű térkép a településlapokon**, gombra betöltve. A lapok
  változatlanul JavaScript nélküli statikus HTML-ek; a térkép csak akkor
  töltődik be, ha valaki kéri, és csak akkor íródik ki egyáltalán, ha van
  beállított csempeszolgáltató (`VITE_MAP_STYLE`). Rajta: minden betöltött
  háziorvosi és fogorvosi rendelő az orvos nevével és címével, a
  gyógyszertárak, az ügyeleti pont, a mentőállomás, a kórház, a
  járóbeteg-szakrendelés és a segédeszköz-kiadóhely — mind kattintható.
- **A betöltött praxisok geokódolása** (`etl/geocode_filled.py`): eddig csak
  a betöltetlen körzeteknek volt koordinátája, mert a térkép a hiányt
  mutatta. 7729 betöltött körzetből 5326-hoz kellett cím szerinti keresés.
  A munka megszakítható és folytatható, mert minden találat azonnal a közös
  gyorsítótárba kerül.
- **`.github/workflows/geocode.yml`**: a geokódolás a futtatón megy, nem egy
  laptopon — másodpercenként egy Nominatim-kérés, utána újraépíti a
  településprofilokat és commitol.
- A településprofilok mostantól viszik a rendelők, gyógyszertárak és a
  település minden egyéb ellátóhelyének koordinátáját.

## [1.30.0] — 2026-10-08

### Hozzáadva
- **Kattintható Magyarország-térkép a megyelapon**: a húsz megye körvonala,
  kattintásra az egész oldal arra a megyére áll át. A négy vezető szám
  grafikát kapott és kicserélődött: korösszetétel-kördiagram a lakosságszám
  mellé, gyűrűdiagram arról, hány településen nincs szerződött háziorvos,
  fogászati körzetszám fog-ikonnal, és a megye **közfinanszírozott ügyeleti
  pontjainak** száma (mentőállomásokkal és a mediánnal).
- **Praxisfluktuáció** (`etl/fluctuation.py`, megyelap): hány körzetben
  cserélődött az orvos. Egy hét éve ugyanazzal az orvossal működő körzet és
  egy négy év alatt hármat látott körzet a térképen egyformán „betöltött" —
  ez a rész a különbség. Az elmúlt 12 hónapban **431 háziorvosi és 251
  fogorvosi körzetben** váltott az orvos; a legnagyobb mozgás Pest (12,3%)
  és Borsod-Abaúj-Zemplén (16,5%) megyében.
- **Településlapok**: a „Kik laknak itt?" felkerült a térkép alá, és két
  kördiagramot kapott — a település korösszetétele és az országos átlagtól
  való eltérése. Új táblázat a **betöltetlen és megszűnt körzetekről** (ág,
  típus, állapot, mióta, székhely), új **„Mi változott egy év alatt?"** rész
  (betöltetlenség egy éve és ma, új orvosok), és a „Milyen messze?" tábla
  „Hol" oszlopa mostantól **átvisz a másik település lapjára**.
- A **településlistán** minden megye fölött kis megyetérkép a székhellyel és
  a nagyobb városokkal.
- **Budapestnél a kerülethatárok** is rajzolódnak a településlap térképén.
- A „Ki lát el még?" menüpont almenüjébe felkerült a **Szakellátó
  intézmények**, a szakmalefedettséghez pedig **szakmaválasztó megyetérkép**:
  egy szakmát kiválasztva látszik, mely megyékben érhető el egyáltalán.
- A segédeszköz-részben **megyei táblázat és térkép**: hány lakosra jut egy
  kiadóhely megyénként.

### Módosítva
- **„Miért fontos?" visszakerült a térkép oldalára** — a menüpont megmaradt,
  most horgonyként. A korábbi `miert.html` átirányít.
- A **Szakellátás oldal térképei egy megyére nyitnak** (mindhárom ugyanarra),
  a többi megye halványan látszik; alapból a megyenevek, megyeszékhelyek,
  járáshatárok és Budapest kerületei vannak bekapcsolva, a többi réteg nem.
  A „Körzetnevek" kapcsoló itt **„Telephelyek"**, és **településenként egy
  felirat** jelenik meg — eddig egy megyeszékhely annyiszor írta ki a nevét,
  ahány telephelye volt.

### Javítva
- **A gyógyszertár-térkép üres volt**, amint megyét választott valaki: a
  gyógyszertársorokban nem volt megye, így a szűrés mindent kidobott. A NEAK
  listája nem közöl megyét, ezért a helységnévtárból kapja (3194/3205 sorhoz).
- A megyeszűrő `select` csak olyan megyéket kínál, amelyek szerepelnek is az
  adott réteg soraiban.

## [1.29.0] — 2026-10-07

### Hozzáadva
- **Megyetérkép minden településlapon.** Beégetett SVG (ezek a lapok
  JavaScriptet nem futtatnak): a megye körvonala, a megyeszékhely és a nagyobb
  városok tájékozódásnak, nagyban kiemelve maga a település — és szaggatott
  vonallal, menetidővel felirat ozva, hol áll a legközelebbi **háziorvosi
  rendelő, fogorvosi rendelő, központi ügyelet, kórház és gyógyszertár**, ha
  nem helyben van. Az egy településre eső szolgáltatások egyetlen feliratba
  kerülnek, a feliratok pedig kitérnek egymás és a pontok elől.
  A vonal nem útvonal, és a felirat ezt ki is mondja.
- **„Betöltött háziorvosi/fogorvosi körzetek a településen"** táblázat: orvos
  neve, körzet típusa, rendelő címe — és hogy **mióta látja el ugyanaz az
  orvos**, éves bontásban („< 1 éve", „3 éve", „7. éve vagy régebben").
  Rendelési időt egyik nyilvános forrás sem közöl, ezt a lap meg is mondja.
- **Gyógyszertár-blokk**: a településen működő szerződött gyógyszertárak
  nevekkel és címmel, ha pedig egy sincs, a legközelebbi hely és menetideje.
- Új ETL-lépés: **`etl/tenure.py`** → `data/tenure.json`. A betöltöttség
  hosszát a saját archívumunkból olvassa (24 fogorvosi és 20 háziorvosi havi
  pillanatkép 2017-10, illetve 2019-03 óta). Amelyik körzetet a legrégebbi
  pillanatkép is ugyanazzal az orvossal mutatja, ott a válasz **„vagy
  régebben"** — a NEAK kezdődátumot nem közöl, és kitalálni nem fogunk.
  A regiszter nélkül újraépített hónapok (csak betöltetlen lista) nem
  szakítják meg a sorozatot, mert nem mondanak semmit.
  1439 fogorvosi és 3938 háziorvosi körzetnél tart ugyanaz az orvos az
  archívum kezdete óta.

### Módosítva
- **„Vármegye" helyett újra „megye"** az egész felületen (62 szöveg). Az ETL
  mindkét írásmódot ismeri továbbra is, mert a források is vegyesen használják.
- A településprofilok (`data/settlements.json`) mostantól viszik a település
  betöltött körzeteit, gyógyszertárait és a legközelebbi gyógyszertár
  menetidejét is.

### Eltávolítva
- A Cloudflare Pages-re mutató `.github/workflows/deploy.yml`. Két titok
  hiányában minden pusholásnál elbukott, miközben az élesítést a Vercel
  végzi — a hibajelzés csak zaj volt.

## [1.28.0] — 2026-10-07

Az oldal szerkezetének újratervezése — `docs/UJRATERVEZES.md`. Az adatoldal
rég kész volt, a megjelenítés viszont a növekedés sorrendjében épült: négyféle
navigáció ugyanarra az oldalra, elveszett ágválasztás a lapok között, 3177
településlap, ahová csak a kereső vitt el, és egy főoldal, ami négy oldal
munkáját végezte.

### Hozzáadva
- **Közös kontextus** (`web/src/lib/context.ts`): az ág, a vármegye és a
  település egyetlen kiválasztás, ami az URL-ben utazik (`?k=&m=&tel=`), és
  minden lapközi link átviszi. Aki a térképen háziorvosit választ és átmegy az
  Elemzőre, **háziorvosi adatot kap** — eddig fogorvosit kapott, szó nélkül.
  Minden lap tetején ugyanott egy **kontextussáv** mutatja, mire szűkítettünk,
  és egy kattintással el is engedhető.
- **Vármegyei lap** (`megye.html`): az ország és a 3177 település közötti
  hiányzó szint. Lakosság, települések, betöltetlenség áganként, medián
  menetidők, buszelérés, kockázati sávok, a vármegye helye a rangsorban — és
  a vármegye **összes települése** táblázatban, mindegyik a saját lapjára
  linkelve. Mögötte új ETL-lépés (`etl/county_profiles.py` →
  `data/counties.json`, 265 KB), ami ugyanazokból a településprofilokból
  dolgozik, így a két lap nem mondhat mást.
- **Mit nézz meg ezután?** sávok: a szekciók végén 2–4 kártya a következő
  kérdéssel, a kontextust megtartva. Eddig minden válasz zsákutca volt.
- **Kattintható településnevek minden táblázatban** (34 oszlopdefiníció egy
  `link: 'settlement'` jelzőt kapott): a menetidő, az index, a hiányterületek,
  a gyógyszertárak és a többi tábla minden sora elvezet a település lapjára.
- **Megosztható táblázatok**: a nyitott tábla és a keresése az URL-be kerül
  (`?tabla=…&tq=…`), így egy konkrét szűrés továbbküldhető.
- Két új lap a főoldalról leválasztva: **`miert.html`** (Miért fontos? és a
  megelőzés láncolata) és **`modszertan.html`** (módszertan + adatexport).

### Módosítva
- **Egyetlen menü, hét ponttal, a nagyítás sorrendjében**: Térkép · Vármegye ·
  Település · Elemző · Nyilvántartás · Ki lát el még? · Módszertan. A
  definíció egy helyen van (`web/src/lib/siteNav.json`), és **a 3177 statikus
  településlap ugyanonnan építi a sávját**, tehát nem csúszhatnak szét.
  Az „EESZT" innentől „Nyilvántartás", a „Szakellátás" „Ki lát el még?".
- **A főoldalon csak a kérdés maradt**: hero, térkép, „Nálam". Az országos
  trendek, a Háziorvos vs Fogorvos összevetés és a légvonalbeli távolság az
  Elemzőre költözött, a vármegyei rangsor a vármegyei lapra. A régi
  horgonylinkek (`/#alapellatas`, `/#adatok`, `/#rangsor`…) átirányítanak oda,
  ahol a tartalmuk most van.
- A `/megye/<slug>/` megosztólapok a vármegyei lapra visznek, nem a térkép
  egy szűrőjére.
- A térkép vármegyeszűrője a közös kontextust állítja: amit ott kiválasztasz,
  azzal nyílnak az elemzések is.

### Javítva
- **A horgonyok végre megérkeznek.** A böngésző akkor ugrott a `#nalam`-ra,
  amikor az oldal még üres `<div id="root">` volt, így minden lapközi link a
  lap tetejére vitt. Mostantól a cél addig marad a helyén, amíg a felette
  betöltődő ábrák lejjebb tolják — és azonnal elengedi, ha az olvasó görget.
- A térkép körzetfelirat-jelölői `lat !== null`-t vizsgáltak, ami az
  `undefined`-ot átengedte: egy hiányzó koordináta `NaN`-nal dobta el a
  MapLibre-t, és vele az egész lapot. Most `Number.isFinite` a feltétel.

## [1.27.1] — 2026-10-07

### Hozzáadva
- **Októberi NEAK-adatok.** Fogorvosi: 2776 körzetből **262 betöltetlen**
  (szeptemberben 259), az érintett lakosság 780 226 fő; 42 megszűnt
  körzet. Háziorvosi: 6283 körzetből **1026 betöltetlen** (1025), 1 398 925
  lakos. A beutalási törzslistából 69 kód lépett be és 47 ki. Minden
  kiegészítés és elemzés újraszámolva, a 3177 településlap is.

### Javítva
A havi futás október 5-én elhasalt, és ez most már látszik is: az új
`--check` megállította a kiadást és nyitott egy hibajegyet ahelyett, hogy
hiányos adatot tett volna ki. Három oka volt, mindhárom megszűnt.
- **Az EESZT-portál 404-et adott** a NEAK_FINSZOLG törzsre, és magával
  vitte mind a 16 rá épülő lépést. Ha egy törzs nem tölthető le, a futás
  mostantól a **legutóbbi archivált példánnyal megy tovább, és kiírja, hány
  napos** — 45 napnál öregebb archívumnál viszont hibával áll meg. Egy
  rossz napja a portálnak nem viheti el a fél oldalt, elavult adatot viszont
  nem adunk ki mai gyanánt.
- **A gyógyszertári munkafüzetet** nem a NEAK havi könyvtárából kell
  szedni, hanem egy landing oldalról — a lépés eddig csak kereste a fájlt.
  Most maga tölti le.
- **A településközéppontokhoz tartozó Overpass-gyorsítótár** `.gitignore`-ban
  volt, így CI-gépen soha nem tudott lefutni, és vitte a menetidőt, a
  buszelérést meg a településlapokat. A két szükséges fájl (2,2 MB statikus
  geometria) mostantól a repó része; a nehéz járás-lekérdezések kint
  maradnak.
- Mindhárom hibára teszt került (`etl/tests/test_pipeline_recovery.py`).

## [1.27.0] — 2026-09-28

### Hozzáadva
- **Településlap mind a 3177 településnek** (`/telepules/<slug>/`). Az
  elemzések eddig országos és vármegyei szinten álltak; innentől minden
  településnek van egy statikus, kereshető lapja: ki látja el (háziorvos,
  fogorvos, védőnő, iskola-egészségügy), mennyi a menetidő a
  legközelebbi rendelőig, ügyeletig, mentőállomásig, kórházig,
  gyógyszertárig, jár-e busz, milyen az életkori összetétel, és hogy áll
  az összetett kockázati indexben. A névazonosság feloldva (Komló és
  Kömlő ugyanarra a slugra egyszerűsödött): a nagyobb kapja a rövid
  címet, a többi vármegyenevet kap. Lapindex és sitemap is készül —
  összesen 3182 URL.
- **NEAK beutalási törzslista** (`etl/referral.py`, Módszertan oldal).
  A havonta közzétett „9 jegyű beutalási törzslista” 35 320 finanszírozási
  kódot ír le, ebből 9183 körzet, és négy munkalapja közül kettő
  változásnapló. Vagyis a NEAK **mégis megnevezi, melyik kód lépett ki és
  melyik be** — háziorvosira is, amire betöltetlenségi listán kívül nincs
  más forrás. Ebben a hónapban 33 belépő és 65 kilépő kód; a kilépők közül
  11 olyan körzet, amit mi is közlünk, és **mind a 11-et már eddig is
  megszűntként tartottuk nyilván**. A körzetcímke 5351 sorban orvosnevet
  tartalmaz: ezeket a fájl visszatartja, mert ez a lista nem mondja meg,
  betöltött-e a körzet (CLAUDE.md 3. szabály).
- **Szerződött gyógyszertárak** (`etl/pharmacy.py`, Szakellátás oldal).
  3205 közforgalmú gyógyszertár 1552 településen — vagyis **1625
  településen egy sincs**. Egy gyógyszertárra átlagosan 2976 lakos jut.
  Menetidőben a legkönnyebben elérhető réteg az egész oldalon: a medián
  2,1 perc, a maximum 17,0, és nincs olyan lakos, aki 30 percnél
  távolabb lakna. Az adat a NEAK szerződött partneri listájából jön; az
  OGYÉI gyógyszertár-keresőjét **nem** használjuk, mert a `robots.txt`-je
  tiltja és a jogi nyilatkozata is kizárja az adatbázis-szerű
  feldolgozást.
- **„Mióta működik a mai szervezeti egység?”** (EESZT oldal,
  `etl/eeszt_history.py`). Az engedélytörzs — és csak az — visszamenőleg
  is válaszol: ugyanaz a végpont elfogad egy dátumot, így hét
  pillanatképet kértünk le 2024-01-15 és ma között. Ebből 33 128
  szolgálatra megállapítható, hogy **4066 olyan szervezeti egység alatt
  dolgozik, amelyik az időszak elején még nem létezett** (járóbeteg 2025,
  háziorvosi 781, fogászati 494, védőnői 289, iskola-egészségügy 254,
  fekvőbeteg 167, ügyelet 52).
  A fontosabb eredmény az, amit **nem** tudunk meg: a 2024-01 és 2026-07
  között is meglévő 81 600 egységből mindössze **kettő** váltott
  szolgáltatót. Az egység tehát véglegesen a szolgáltatójához tartozik,
  működtetőváltáskor új egység jön létre, a FIN-kód és az egység
  kapcsolatának pedig nincs nyilvános története — így a „ki működtette ezt
  a körzetet 2024-ben” kérdés nyilvános adatból nem válaszolható meg, és
  az oldal nem is állítja az ellenkezőjét. A pillanatképek tömörített
  kivonatként kerülnek az archívumba, nem teljes törzsként.

### Módosítva
- **A hónapos futás megmondja, ha valami kimaradt.** Az ellenőrzések és
  kiegészítések eddig egy try/except-ben ültek: ami elhasalt, csendben
  kimaradt a kiadásból. Innentől minden lépés deklarálja, mire épül
  (`etl/pipeline.py`), a futtató kihagyja azt, aminek az előzménye nem
  épült fel, az eredmény bekerül a `data/pipeline.json`-ba, és a
  GitHub Action `--check`-kel bukik, ha bármi hibázott vagy kimaradt —
  a snapshot viszont már előtte el van mentve.
- **A CI-ban addig nem is volt meg minden könyvtár**, amivel az
  útvonal-számítás és a menetidő fut: a `numpy`, `scipy` és `osmium`
  most bekerült az `etl/requirements.txt`-be. Visszamenőleg kiderült,
  hogy ezek a lépések a havi futásból mindig kimaradtak — észrevétlenül,
  mert nem volt, ami szóljon.
- Az engedélytörzs pillanatképeinek dátumlistája **magát hosszabbítja**:
  minden év január és július 15-e bekerül, amint elmúlt, így a
  vizsgált időszak külön kézi szerkesztés nélkül nő.

### Javítva
- A fájl 10 MB lett volna, mert minden szolgálathoz sort írt, azoknak is,
  amelyekre a nyilvános adat nem mond dátumot: a `licence_history.json`
  mostantól csak a datálható 4066 sort közli, a többit számként. 1,2 MB.

## [1.26.0] — 2026-09-24

### Hozzáadva
- **Hivatalos összerendelés — második vélemény** (EESZT-oldal). A NEAK
  bővített finanszírozási törzse (NEAK_FINSZOLG_EXT, 33 962 sor) minden
  FIN-kódhoz megnevezi a szolgáltatót — pont azt a kapcsolatot, amit a
  keresztellenőrzés címből és névből talál ki. A két forrás egymás
  mellett: 8291 praxisból **99,1% egyezés**, 71 eltérés. A kódláncból
  származó engedélyeknél 7860 egyezik és 10 tér el; a heurisztikus
  keresztellenőrzésnél 310 és **61** — vagyis pontosan ott gyenge, ahol
  sejteni lehetett. Négy olyan praxishoz is nevez szolgáltatót, amelyhez mi
  semmit nem találtunk.
  A saját láncunkat **nem cseréltük le**: ez egy másik elemzés, nem végső
  igazság, és ahol eltérnek, az eltérés maga az eredmény.
- **Gyógyászati segédeszköz-forgalmazók** (Szakellátás oldal): 1458
  telephely 506 szolgáltatónál, hét engedélyezett tevékenységgel. Ezek nem
  cserélhetők fel — javítóműhely nem ad ki járókeretet —, ezért a
  távolsági kérdés a három kiadó tevékenységre vonatkozik: **1305
  kiadóhely mindössze 231 településen**. Menetidőben a medián 10,8 perc,
  a maximum 42,2; 11 710 lakos lakik 30 percnél távolabb a legközelebbi
  kiadóhelytől. Egy telephelyre a legtöbb lakos Pest (7592),
  Bács-Kiskun (6881) és Szabolcs-Szatmár-Bereg (6124) vármegyében jut.
- Új ETL-lépések: `officialmap.py` és `gyse.py`; a segédeszköz-kiadóhelyek
  a menetidő-elemzés önálló rétegeként is szerepelnek.

### Módosítva
- **Új felső menü**: tíz lapos link helyett hat pont, legördülő almenükkel.
  Térkép (Miért fontos?, Nálam) · Statisztika (Rangsor, Háziorvos vs
  Fogorvos, Távolság) · Módszertan (Adat export) · Elemző · EESZT ·
  Szakellátás. Egérrel és kattintásra is nyílik, Escape és kívülre
  kattintás zárja, mobilon a menü alá kerül. Az aloldalak ugyanezt a
  sávot kapták.

### Javítva
- A törzsek letöltője eddig minden törzstől elvárta, hogy az első oszlopa
  egyedi legyen; a forgalmazói törzsben egy szolgáltató több telephellyel
  szerepel, ezért ez a szabály mostantól törzsenként kapcsolható.
- A törzseket nem mindig ugyanazon a napon töltjük le. Eddig egy friss
  törzs eltörte volna a régebbiek beolvasását; mostantól minden törzs a
  saját, kért dátumnál nem későbbi pillanatképét olvassa.

## [1.25.0] — 2026-09-24

### Hozzáadva
- **Menetidő légvonal helyett.** Az oldal minden távolsága eddig légvonalban
  értendő kilométer volt; mostantól ugyanazok a távolságok az
  OpenStreetMap úthálózatán számított, szabad forgalmi autós percekben is
  szerepelnek. Medián menetidő: háziorvosig 2,8 perc, fogorvosig 6,1,
  központi ügyeletig 12,9, kórházig 13,9 perc. 138 648 lakos lakik 30
  percnél távolabb kórháztól, 14 484 ügyelettől. Egy légvonalbeli
  kilométerre mediánban 1,15 perc jut — a legnagyobb eltérések ott vannak,
  ahol folyó vagy hegyhát van közben (Zalkod, Szigetmonostor, Nagymaros).
- **Tömegközlekedés (GTFS).** A Volánbusz országos menetrendjéből (CC0,
  napi frissítésű): egy átlagos szerdán 3154 településből 3147-ről indul
  menetrend szerinti busz. Közvetlen járat oda, ahol az ellátás van, **137
  településről nincs háziorvoshoz** (81 293 lakos), **269-ről a központi
  ügyelethez** (379 672 lakos) és 476-ról kórházhoz (502 329 lakos).
- Új ETL-lépések: `roads.py` (OSM úthálózat → gráf), `traveltime.py`
  (többforrású Dijkstra rétegenként), `transit.py` (GTFS-feldolgozás).
  Az OSM-kivonat és a menetrendi zip nem kerül a repóba, a URL és a
  dátum reprodukálja őket.

### Módosítva
- Az **összetett index távolság-összetevői percben** számolnak a korábbi
  légvonalbeli kilométerek helyett, és bekülött egy **tömegközlekedési
  hátrány** összetevő (10% súly): fele a közvetlen járat hiánya a három
  célhoz, fele a járatsűrűség. A súlyok újraosztása után a két
  legmagasabb sávban 640 település van (309 197 lakos). A légvonalbeli
  kilométerek minden sorban ott maradnak, hogy a két mérőszám
  összevethető legyen.
- Az összefüggő hiányterületek újraszámolva az új indexszel: 56 terület,
  433 település, 163 682 lakos.

### Ismert korlátok
- A menetidő szabad forgalmi alsó becslés: forgalom, kanyarodási tilalom,
  komp és szezonális lezárás nincs modellezve.
- Vonat nincs a menetrendi adatban: a MÁV-START csak regisztrációs
  űrlapon adja ki a GTFS-ét, így néhány vasúttal ellátott település
  (Nagymaros, Budakalász) úgy látszik, mintha nem lenne közlekedése. A
  budapesti hálózat külön adatforrás, ezért a főváros 23 kerülete
  kimarad a buszos részből — nem „ellátatlanként” szerepel.

## [1.24.0] — 2026-09-23

### Hozzáadva
- **Ügyelet és mentő** az elemző oldalon — a „betöltetlen ≠ ellátatlan”
  hiányzó fele. Ugyanabból az EESZT-törzsből, amit havonta amúgy is
  letöltünk: 213 központi ügyeleti szolgálat (202 telephellyel), 264
  mentőszolgálati egység, 58 betegszállító és 68 művese-egység. Medián
  távolság a legközelebbi ügyeletig 10,6 km (mentőállomásig 8,1 km);
  111 675 lakos él 20 km-nél távolabb ügyelettől. Az orvos nélküli
  körzetektől a medián 7,8 km, 31 körzet 20 km-nél távolabb.
- **Ki tartja a körzeteket?** — orvosváltás és több körzetet tartó orvosok
  az archívumból. Fogorvosi: 2297 orvos tartja a 2474 körzetet, 135-en
  egynél többet (279 körzet), a legnagyobb állomány 4 körzet; a körzetek
  25,1%-a cserélt orvost legalább egyszer. Háziorvosi: 5006 orvos, 169-en
  több körzettel (426 körzet), a legnagyobb 8, váltás 12,5%. 154 háziorvos
  tart körzetet egynél több vármegyében.
- **A települési lefedettség idősora**: eddig csak a mai állapot látszott.
  Háziorvosi oldalon 2019-03-ban 589 települést érintett betöltetlen
  körzet, ma 1081-et; fogorvosin 232-ről 299-re nőtt. A grafikon külön
  vonalon mutatja azokat, amelyeket kizárólag betöltetlen körzet szolgál.
- **Összefüggő ellátási hiányterületek**: a két legfelső index-sáv
  településeit összekapcsolva 58 összefüggő terület rajzolódik ki, 435
  településsel és 195 350 lakossal; 208 település marad magában. A
  legnagyobb a Vilmány körüli cserehát–hegyközi folyosó. Módszer:
  egyszeres láncolás 6 km-es sugárral, legalább 3 település — a
  kiterjedés minden sornál ott van a méret mellett.
- Új ETL-lépések: `emergency.py`, `workforce.py`, `clusters.py`.

### Módosítva
- Az összetett index kapott egy nyolcadik összetevőt: **távolság a
  legközelebbi központi ügyeletig** (10% súly). A többi súly ennek
  megfelelően újrasúlyozva; a két legmagasabb sávban most 643 település
  van 369 143 lakossal.

### Adatvédelem
- Orvosnév a munkaerő-elemzésből sem kerül ki: a feldolgozó minden nevet
  álnevesített kulccsá alakít, mielőtt bármit megszámolna, és őr ellenőrzi
  a kimenetet. A név gyenge azonosító (két orvost hívhatnak ugyanúgy) — ez
  korlátként ki van írva az oldalon.

## [1.23.0] — 2026-09-21

### Hozzáadva
- **Védőnői körzetek** a főoldalon, saját ikonnal a fejlécben (fogorvos és
  háziorvos mellé): 5050 finanszírozott szolgálat (4038 területi, 1012
  iskolai), 293 fenntartó a 2023-as állami átvétel óta, telephely 1663
  településen. Egy területi szolgálatra 2362 lakos, ebből 343 gyermek
  (0–14 éves). Forrás az EESZT törzspublikáció: védőnői körzetekre sem a
  NEAK, sem az OKFŐ nem közöl betöltetlen listát, ezért ez a rész
  betöltetlenségről nem beszél — ezt ki is mondja. Védőnő neve sehol nem
  jelenik meg; a kimenetet őr járja át névmarkerért.
- **Szakellátó intézmények külön oldalon** (`szakellato.html`): 157
  fekvőbeteg-intézmény 2498 osztállyal, 351 járóbeteg-intézmény 12 931
  rendelővel, 221 szakma 1138 telephelyen. Szakmai lefedettség
  vármegyénként és a legfeljebb három vármegyében elérhető ritka szakmák
  listája. Mindkét lista az XLSX-ből készül: a járóbeteg-PDF 84 sorral
  korábban ér véget, mint a saját táblázata, így hiányos forrás.
- **Túlélés-elemzés** az elemző oldalon: 766 fogorvosi és 1765 háziorvosi
  üresedési időszak Kaplan–Meier-görbével, a még tartó időszakok
  cenzoráltként bent maradnak. Medián üresedés: fogorvosi 36 hónap,
  háziorvosi 76 hónap; 12 hónap után még mindig üres 90%, illetve 88%.
  Bontás településméret, körzettípus, kedvezményezett státusz és vármegye
  szerint.
- **Települési lefedettség a körzetszékhely helyett**: háziorvosi oldalon a
  betöltetlenség 1081 települést érint a székhely szerinti 666 helyett — a
  különbség az a 415 település, amelyet egy máshol székelő körzet lát el.
  667 települést kizárólag betöltetlen körzet szolgál. Fogorvosi oldalon a
  nyilvántartás nem közli az ellátott településeket, ezért ott a „nincs
  adat” gyengébb állítás — külön jelölve.
- **Összetett ellátási kockázati index** településenként: nyolc összetevő
  (betöltetlenség, távolság háziorvosig, fogorvosig, járóbeteg-telephelyig
  és kórházig, 65+ arány, körzeti kockázat, kedvezményezett státusz)
  országos rangsorszázalékké alakítva, kerek és közzétett súlyokkal.
  3177 településből 638 esik a két legmagasabb sávba (372 762 lakos).
  Minden pontszám szétszedhető az őt alkotó összetevőkre.
- **KSH korösszetétel** minden szinten: település, vármegye, ország
  (0–14: 14,5%, 65+: 20,6%). Forrás a 2022. évi népszámlálás nyilvános
  adatbázisa (CC BY 4.0), KSH-törzsszám szerint illesztve; a népszámlálási
  arányok a mai lakosságra vetítve. Ahol a KSH adatvédelmi okból elhagyta a
  cellát, csak a számtanilag egyértelmű eseteket pótoltuk, a többi hiányzó marad.
- Új ETL-lépések: `vedono.py`, `specialist.py`, `ksh_age.py`, `centroids.py`,
  `survival.py`, `coverage.py`, `composite.py`; új adatfájlok mind letölthetők
  az Adatok részben.

### Módosítva
- A `kockazat.html` neve **`elemzo.html`** lett, és a négy elemzést egy
  oldalon fogja össze (kockázati előrejelzés, túlélés, lefedettség,
  összetett index) ugrópontokkal.
- Az **EESZT-kiegészítés leköltözött a főoldalról** a saját oldalára
  (`eeszt.html`): négy blokkra, egy keresztellenőrzésre és két teljes
  adatböngészőre nőtt, és maga alá temette az utána következőket.
- A települések középpontja új közös réteg (OpenStreetMap), így a
  településszintű kérdések egységes koordinátán dolgoznak.

## [1.22.0] — 2026-09-21

### Hozzáadva
- **Kockázati előrejelzés külön oldalon** (`kockazat.html`, fogorvosi és
  háziorvosi részre egyaránt): minden körzet, ahol ma van szerződött
  orvos, rangsorolva aszerint, mekkora eséllyel válik betöltetlenné 12
  hónapon belül. Fogorvosi: 2474 körzet, átlagos 12 havi esély 1,8%;
  háziorvosi: 5263 körzet, 3,1%.
- A modell az archivált havi NEAK-pillanatképekből tanul (fogorvosi 23
  teljes hónap 2017-10 óta, háziorvosi 19 hónap 2019-03 óta): a jellemzők
  (mióta ugyanaz az orvos, településméret, kedvezményezett státusz, volt-e
  már üres, körzettípus, egyszolgálatos szolgáltató) melletti tényleges
  átmeneti arányokat méri, nincs fekete doboz: minden sor megmondja, mi
  vitte fel vagy le a saját számát, és a szorzók táblázatban is látszanak.
- Az oldal a saját ellenőrzését is kiteszi: a modellt a 2023-01 előtti
  hónapokon illesztjük, és a későbbi valódi üresedéseken mérjük
  (fogorvosi 136 esemény, legkockázatosabb tized 3,5% vs. 2,0% — 1,79×,
  AUC 0,682; háziorvosi 87 esemény, 5,2% vs. 3,2% — 1,62×, AUC 0,574).
  Rangsorolásra való, egyedi jóslásra nem — a korlátok az oldalon.
- Térkép kockázati sáv szerint színezve, körzetszintű és vármegyei
  táblázat, minden eddigi szűrő-, export- és PNG-mentő segédlettel.
- Új ETL-lépés: `etl/risk.py` → `data/risk.json`.

### Adatvédelem
- Orvosnév nem hagyja el a feldolgozót: a „ugyanaz az orvos” jellemző
  csak időtartamként jelenik meg, a kimenetet őr járja át névmarkerért.

## [1.21.0] — 2026-09-21

### Javítva
- A működési szinten az „NNGYK9 azonosítók száma” nulla volt olyan
  soroknál, ahol a mellette lévő oszlop engedélyt mutatott: a szám a
  finanszírozási törzs szerinti egységeket számolta, az engedély viszont a
  keresztellenőrzésből jött, másik egység alatt. A szám mostantól azt
  mutatja, ami a sorban látszik; a finanszírozási törzs szerinti
  egységek külön (alapértelmezésben rejtett) oszlopba kerültek. 16
  praxishoz a finanszírozási törzs egyáltalán nem köt szervezeti
  egységet — ez is külön számként látszik.
- A térképi városfeliratoknál több hely a pont és a név között.
- A szövegekbe tévedt markdown-csillagok eltávolítva.

### Módosítva
- A „2. Működési szint” elválasztva és lélegzőbb lett, és grafikus
  bontást kapott ellátástípus szerint (háziorvosi körzet 5263, fogorvosi
  2474, szakellátás 501, ügyelet 34, egyetemi alapellátás 19).
- A kedvezményezett települések összevetésében a körzetszámok
  kattinthatóak: megnyitják az adott csoport körzeteit táblázatban.
- Vármegye kiválasztásakor a vármegye határa vastagabb vonallal látszik.

## [1.20.0] — 2026-09-21

### Hozzáadva
- **Kedvezményezett települések réteg**: a 105/2015. (IV. 23.) Korm.
  rendelet 2. és 3. melléklete alapján 1623 település státusza (1053
  társadalmi-gazdasági és infrastrukturális szempontból kedvezményezett,
  839 jelentős munkanélküliséggel sújtott, 394 átmenetileg
  kedvezményezett). A térképeken kapcsolható réteg: az ilyen településen
  lévő körzetek glóriát kapnak.
- **Összevetés a távolság-szekcióban**: a kedvezményezett települések
  körzeteiben a legközelebbi működő fogorvosi rendelő átlagosan 6,0
  km-re van, másutt 3,0 km-re; a medián 6,2 km, illetve 0,8 km. A
  távolságtáblázat új oszlopokat kapott (kedvezményezett-e, és milyen
  jogcímen), így szűrhető és exportálható.
- Új ETL-lépés: `etl/kedvezmenyezett.py` → `data/kedvezmenyezett.json`.
  A rendelet egységes szerkezetű szövegét a Nemzeti Jogszabálytárból
  tölti le, archiválja dátummal, és formátumváltáskor (túl kevés sor,
  hiányzó melléklet) hangosan elhasal.

## [1.19.0] — 2026-09-20

### Hozzáadva
- **Térkép mentése PNG-be** minden térképen (főtérkép, EESZT, szakellátás,
  távolság, és a táblázatok feletti térképek is): az aktuális nézet
  mentődik, a városnevekkel és megyenevekkel együtt, forrásmegjelöléssel.
- **Körzetnevek** kapcsoló a térképen: vármegye kiválasztásakor jelenik
  meg (alapból bekapcsolva), országos nézetben nincs, mert átláthatatlan
  lenne.
- **Vármegyei összefoglaló a távolságokról**: táblázat-ikon a szekció
  fejlécében — vármegyénként átlag, medián és legnagyobb távolság, hány
  körzet van 5 km-en belül, hány 10 km felett és mennyi lakost érint.
  Vármegye kiválasztásakor ugyanez egy mondatban a térkép alatt is megjelenik.

### Javítva
- A táblázatok megnyitásakor a háttér (és vele a térkép) elcsúszott
  oldalra, mert a modál elrejtette a gördítősávot. Az oldal mostantól
  állandóan fenntartja a sáv helyét (`scrollbar-gutter: stable`), így
  sehol nem ugrik.

## [1.18.0] — 2026-09-20

### Hozzáadva
- Az „Egységes NEAK lista” két részre bomlott: **1. Szolgáltató szint**
  (a korábbi tábla) és **2. Működési szint** (új).
- A működési szint praxisonként egy sor: 9 jegyű FIN-kód, a szolgáltató
  cégjegyzék szerinti neve, törzsszám/adószám, a NEAK 4 jegyű és az EESZT
  6 jegyű azonosítója, az NNGYK9 azonosítók száma, és a működési
  engedély NNGYK9-enként, saját telephellyel és címmel. 8291 praxis: 7873
  engedély a kódláncból, 412 a keresztellenőrzés elfogadott javaslataiból
  (beleértve a 11 kézi esetet), 6 sornál „NINCS TALÁLAT”. 34 praxis több
  telephelyen működik — ott minden NNGYK9-hez külön cím tartozik.
- A megszűnt és betöltetlen körzetek szándékosan nem szerepelnek a
  működési szinten; ezt a szekció leírása is kiírja.
- Új ETL-lépés: `etl/operating.py` → `data/operating.json`.

## [1.17.0] — 2026-09-20

### Hozzáadva
- **4. Egységes NEAK lista** (háziorvosi ágon 3.): egy sor = egy szerződött
  szolgáltató. A NEAK rövid neve és kódja mellé odakerül a **hivatalos
  cégnév, az adószám és a székhely** az EESZT szolgáltatói törzséből,
  valamint a teljes portfólió: hány fogorvosi és háziorvosi körzet,
  ügyelet, egyetemi alapellátás és szakellátás, hány vármegyében és
  településen. 6990 szolgáltatóból 6979 azonosított (6908 adószám
  alapján, determinisztikusan; 71 cégnév alapján).
- Új ETL-lépés: `etl/providers.py` → `data/providers.json`, saját őrrel
  (nincs duplikált NEAK kód, a portfólió számai összeadódnak, azonosítás
  csak szolgáltató-azonosítóval, és a táblázat nem fogad be ismeretlen
  mezőt — például cégjegyzéki tisztségviselőt).

### Megjegyzés
- A cégjegyzéki **ügyvezető** egyik felhasznált nyilvántartásban sem
  szerepel (sem a NEAK-listákban, sem az EESZT törzsekben, sem az EU
  adóalany-ellenőrzőben), így ez a mező egyelőre nincs a listában.

## [1.16.0] — 2026-09-20

### Javítva
- A keresztellenőrzés három új bizonyítékszintet kapott, mert változatlan
  címeken is elbukott (bejelentés: a 190090001 ajkai háziorvosi körzet):
  - **eltérő címírás**: az utcanév törzse + utcatípus + házszám alapján is
    párosítunk, így a „Semmelweis I. u. 1.” ↔ „Semmelweis utca 1.” pár
    összejön, a „Kossuth tér” és a „Kossuth utca” viszont továbbra is
    különbözik;
  - **szolgáltatói adószám**: a finanszírozási törzs adószámát összevetjük
    a szolgáltatói törzzél — determinisztikus kapcsolat, nem hasonlóság;
  - **szolgáltatónév jogi forma nélkül**: a „Kft.” ↔ „Korlátolt
    Felelősségű Társaság” különbség már nem akadály, és a pontozás
    tartalmazás alapú.
- Egy címen több rendelő esetén (egészségházak) a jelölteket erősség
  szerint rendezzük: elöl az, amelyiket a szolgáltató adószáma is
  megerősít. Új oszlop mutatja az adószám-egyezést.
- Az eredmény: 605 nem illeszthető rekordból már **574-re** van javaslat
  (korábban 481), a „nincs javaslat” 124-ről 31-re csökkent. Az új
  „A szolgáltató adószáma egyezik” verdikt 78 esetet fed le.
- Az info-panel keresztellenőrzés füle a három új szintet is végigvezeti.

## [1.15.0] — 2026-09-20

### Hozzáadva
- **Távolság-elemzés** (új „Távolság” szekció): minden szerződött orvos
  nélküli körzetre megmérjük, milyen messze van a legközelebbi működő
  rendelő (légvonalban, a betöltött körzetek EESZT-telephelyétől).
  Fogorvosi: medián 3,7 km, 21 körzet 10 km-nél távolabb (67 137 lakos).
  Háziorvosi: medián 0,3 km, 13 körzet 10 km felett. Távolságsáv szerint
  színezett térkép, szűrhető táblázat, CSV/TSV export.
  A szöveg végig külön tartja a „betöltetlen” és az „ellátatlan” fogalmat:
  a távolság elérhetőségi közelítés, nem állítás az ellátatlanságról.
- **„Adatok és letöltés” szekció**: minden kiszolgált adatfájl listája
  tartalomleírással, mérettel, frissítési dátummal és közvetlen
  letöltéssel. A lista a build által írt `manifest.json`-ból jön, így nem
  hirdethet nem létező fájlt.
- Új ETL-lépés: `etl/access.py` → `data/access.json`, saját őrrel
  (sávhatárok, számok egyezése, 300 km feletti távolság tiltva).

### Javítva
- A keresztellenőrzés „csak az EESZT-ben” magyarázata régi, `archive`
  blokk nélküli gyorsítótárazott fájllal is működik.
- A felső menü tíz szekciónál görgethető lett a levágás helyett.

## [1.14.0] — 2026-09-20

### Hozzáadva
- Három új kapcsolható térképréteg: **járásszékhelyek** (151 pont, az OSM
  járás-relációk `admin_centre` tagjaiból, így egyetlen nevet sem kell a
  járás nevéből kitalálni), **járáshatárok** (a meglévő
  `jaras.geojson`-ból) és **megyenevek**. Mindhárom alapból kikapcsolva.
- A megyenevek kapcsolója minden térképen ott van, és a fő „Betöltetlenség
  a térképen” térképen marad alapból bekapcsolva — a rétegek térképenkénti
  alapértelmezést kaptak, a látogató választása pedig felülírja azt minden
  térképen.
- A „nagyobb városok” réteg méret szerint működik (20 000 fő felett, 60
  település), függetlenül attól, hogy a település járásszékhely-e.

### Módosítva
- A havi ETL-workflow commit-azonossága a GitHub noreply címére váltott
  (a repóban nem marad e-mail cím).

## [1.13.0] — 2026-09-20

### Hozzáadva
- Tájékozódási rétegek minden térképen, kapcsolhatóan: **megyeszékhelyek**
  (19), **megyei jogú városok** (további 5), **nagyobb városok** (20 000 fő
  felett, 36 település) és **Budapest kerülethatárai** (23 kerület). A
  választott rétegeket minden térkép követi (főtérkép, EESZT-térkép,
  szakellátási térkép, táblázatok feletti térképek), és a böngésző
  megjegyzi őket.
- Új geo-adatok OpenStreetMapből (`etl/fetch_geo.py --what cities|budapest`):
  `data/geo/cities.geojson` (városrang szerint bélyegezve) és
  `data/geo/budapest.geojson`. A városfeliratok DOM-jelölők, így nem kell
  hozzájuk külső betűtípus-szolgáltatás, és nem fogják el a térképi
  kattintásokat.

## [1.12.0] — 2026-09-20

### Hozzáadva
- „Kézi ellenőrzésre javasolt” táblázat a keresztellenőrzésben: az a 11
  fogorvosi körzet, ahol a saját szervezeti egységének van engedélye a NEAK
  szerinti címen, mégsem született automatikus párosítás. Soronként
  megmutatja az összes szóba jövő engedélyt, hogy miért nem választott az
  automatika, és konkrét javaslatot ad: mindegyiknél a székhelycímen lévő
  engedély a helyes pár, a többi ugyanannak a körzetnek a másik
  településen lévő rendelője.
- A „Csak az EESZT-ben szerepel” táblázat összeveti a kódokat a 38
  archivált havi NEAK-pillanatképpel (2017-10 óta): új oszlopok mondják meg,
  szerepelt-e korábban a listában, mikor láttuk utoljára, milyen
  állapotban és melyik településen. 91 szolgálatból 10 ilyen
  „maradány” (7 betöltetlen, 3 betöltött körzet volt), 81-et pedig
  egyetlen archivált NEAK-lista sem tartalmazott.

## [1.11.0] — 2026-09-20

### Hozzáadva
- **3. Keresztellenőrzés** (háziorvosi ágon 2.): ahol a kódlánc nem talált
  EESZT-engedélyt, ott a rendelő címe és a szolgáltató neve alapján
  keressük meg, hogy ugyanaz a rendelő vagy szolgáltató szerepel-e az
  EESZT-ben — esetleg másik szervezeti egység alatt. 605 rekordból 481-re
  van értelmezhető javaslat; 379 esetben ugyanazon a címen van azonos
  szakmájú engedély, csak más szervezeti egység alatt.
- A táblázat rekordonként kiírja a javasolt szervezeti egységet, az
  engedély-azonosítót, az EESZT telephelyet, a szakmát, az egyezés alapját
  (telephelycím / utcanév / szolgáltatónév) és egy teljes mondatos
  indoklást; szűrhető, rendezhető, CSV/TSV-be exportálható.
- „Csak az EESZT-ben szerepel” táblázat: 7 fogorvosi és 84 háziorvosi
  finanszírozott szolgálat, amely a NEAK közzétett listáiban nem szerepel.
- Az info-panel negyedik füle a keresztellenőrzés módszerét írja le
  (cím- és névnormalizálás, szakmacsalád-szűrés, bizonyítékszintek,
  korlátok), élő eredménytáblával; a számokra kattintva minden jelölt
  soronként megjelenik.
- Új ETL-lépés: `etl/crosscheck.py` → `data/crosscheck.json`. A javaslatok
  sehol nem módosítják a körzetadatokat és a lefedettségi számokat.

## [1.10.0] — 2026-09-20

### Hozzáadva
- „Nem illeszthető” gomb a fogorvosi ügyeletnél (6 szolgálat) és
  „Nem illeszthető szakellátások” a szakellátásnál (31) — minden sornál
  a konkrét indokkal, a szóba jövő engedélyek felsorolásával, szűrhető
  és CSV/TSV-be exportálható formában. Az egyetemi alapellátásnál nincs
  ilyen eset, ott a gomb sem jelenik meg.
- Az „Hogyan illesztettük az EESZT-adatokat?” panel füles lett. Az 1–3.
  pont (mi ez, források, letöltés) közös, a 4–12. pont pedig adatkörönként
  külön: **Körzetek (alapellátás)**, **Ügyelet és egyetemi alapellátás**,
  **Szakellátás**. Minden fül a saját illesztési láncát, döntési szabályait,
  névkezelését, helymeghatározását, élő eredménytábláját, kidolgozott
  példáját és korlátait írja le.
- A szolgálatos füleken is kattinthatóak az eredménytábla számai: a
  kétértelmű eseteknél soronként megjelenik minden szóba jövő engedély
  (szervezeti egység, engedély-azonosító, telephely, szakma, közfinanszírozás).

## [1.9.0] — 2026-09-20

### Hozzáadva
- Az EESZT-szekció két részre tagolódik. **1. Alapellátás** a körzetek eddigi
  elemzése, alatta két új blokk: a **fogorvosi ügyelet** (34 szolgálat,
  376 regisztersor) és az **egyetemi alapellátás** (19 szolgálat) —
  összegző számokkal és teljes értékű, szűrhető táblázattal (térkép
  nélkül).
- **2. Szakellátás**: a fogászati szakellátás mind az 560 szerződött
  szolgálata (fogszabályozás 158, röntgen 128, egyetemi szakellátás 127,
  szájsebészet 108, fogyatékkal élők ellátása 24, parodontológia 9,
  gyermek szakellátás 6) típusonkénti bontással, típus szerint színezett
  térképpel és ugyanazzal a szűrhető, rendezhető, CSV/TSV-be exportálható
  táblázattal, amit a körzeteknél is használunk. A táblázat feletti térkép
  követi a szűrést.
- Az ETL új kimenete: `data/dental_extra.json` (`etl/build_dental_extra.py`).
  A szolgálatokat ugyanazzal a kódlánccal illesztjük az EESZT-hez, mint a
  körzeteket, de a szolgáltatás típusához tartozó szakmakóddal (röntgen →
  1306, fogszabályozás → 1302, szájsebészet → 1301, parodontológia → 1303).
  Mind a 613 szolgálat a térképen van: ahol van EESZT-engedély, annak
  telephelyén, egyébként a NEAK rendelőcímén (a táblázat oszlopban mutatja,
  melyik).
- A szakellátási szervezeti egység kódja betűt is tartalmazhat
  (`02006A425`), ezért a parser 9 karakteres alfanumerikus kódot vár — így
  a 832 szakellátási sorból egy sem vész el; formátumváltáskor a build
  hangosan elhasal.

### Módosítva
- `CLAUDE.md`: rögzítve, mi számít körzetnek (fogorvosi: `Ellátási szint =
  Alapellátás` + körzeti típus; háziorvosi: `ellátási forma = T`), és hogy
  minden más szolgálat a kiegészítő fájlba kerül, nem a betöltetlenségi
  arányba.
- A táblázatfejléc mostantól a megfelelő egységben számol (körzet, sor vagy
  szolgálat).

## [1.8.0] — 2026-09-20

### Hozzáadva
- Két új oszlop az EESZT-táblázatban a NEAK nyilvántartásából: **betöltő
  orvos neve** és **NEAK kód** (a szerződött szolgáltató kódja). Mindkettő
  kizárólag betöltött körzetnél jelenik meg; betöltetlen és megszűnt
  körzetnél soha (CLAUDE.md 3. szabály).
- A Státusz oszlop „Betöltött” jelvénye kattintható, és felugró
  NEAK-adatlapot nyit a körzetről: szervezeti egység kódja (FIN/HSZ),
  NEAK kód, szolgáltató neve, ellátási szint, szervezeti egység típusa,
  rendelő címe, megye, járás, ellátandó települések, betöltő orvos —
  forrásmegjelöléssel együtt.
- Színes jelvények a Típus, EESZT-illesztés, Telephely a körzet
  településén, Ügyelet és Közfin. oszlopokban is, a Státusz mintájára; a
  típusok a diagramokon használt színeket viszik tovább.
- Az ETL átveszi a regiszter eddig eldobott mezőit (NEAK kód, szolgáltató
  neve, ellátási szint). A szolgáltató neve és kódja csak ott kerül be,
  ahol a NEAK szerződőtt orvost is közöl — egy betöltetlen körzetnél a
  szolgáltató neve a helyettesítőt azonosítaná.

### Javítva
- A névvédő ellenőrzés a `provider` mezőre is kiterjed: a snapshot minden
  olyan részében hibát dob, ami nem betöltött körzet.
- Friss EESZT-törzsadatok (2026-09-20) és minden engedélyezett telephely
  geokódolva: 8496 körzet látszik a térképen.

## [1.7.0] — 2026-09-20

### Hozzáadva
- Az info-ablak „9. Eredmények” szakaszában a négy illesztési indok
  száma kattintható: a „Nincs működési engedély”, „Kétértelmű
  telephely”, „Nincs az EESZT-ben” és „Más szakmájú engedély” sorokból
  részletes, szűrhető, rendezhető és CSV/TSV-be exportálható
  táblázat nyílik — ágazatonként (fogorvosi / háziorvosi) külön.
- A kétértelmű eseteknél a táblázat a körzet minden szóba jövő
  engedélyét felsorolja soronként (engedély-azonosító, szervezeti
  egység, telephely, szakma, közfinanszírozottság), így látszik, miért
  nem lehetett egyértelműen választani. A más szakmájú engedélyeknél
  az derül ki, mire szól ténylegesen az engedély (pl. fogászati
  röntgen).
- Az ETL a nem illesztett körzetek engedélysorait is exportálja
  (`unmatchedDetails`), névadatok nélkül, ETL-őrrel ellenőrizve.

### Módosítva
- Az EESZT-szekcióból eltűnt a 20 soros előnézeti táblázat: a teljes,
  szűrhető táblázat a táblázat-ikonnal nyílik meg.
- Az engedélysoros táblázatok fejléce sorban, nem körzetben számol.

## [1.6.0] — 2026-09-19

### Hozzáadva
- „Hogyan illesztettük?” info-ablak (ⓘ) az EESZT-szekcióban: a három
  forrás élő portál-linkkel, sorszámmal és archivált nyers fájllal; a
  letöltés módja és ellenőrzései; az illesztés lépésről lépésre a valódi
  mezőnevekkel; döntési szabályok; névvédelem; körzetszám-kinyerés;
  geokódolás; élő eredménytábla; kidolgozott példa (Sásd) élő
  EESZT-linkekkel; önellenőrzési útmutató; korlátok.
- Visszakövetés: körzetenként exportált kódlánc (szervezeti egység,
  engedély-azonosító, betöltött körzetnél szolgáltató-azonosító). A
  térkép oldalpanelén és a táblázat új oszlopaiban mindegyik kód az
  EESZT nyilvános portálján pontosan a forrássort nyitja meg.
- A névvédelem miatt rejtett esetek száma az ETL-ben számolva jelenik
  meg (nem beégetett érték).

### Javítva
- A geokódoló nem áll le a telephely nélküli EESZT-engedélyen; az ETL
  ilyenkor címmel rendelkező engedélyt választ; üres telephely nem
  jelenik meg a felületen.

## [1.5.0] — 2026-09-19

### Hozzáadva
- EESZT-térkép: minden illesztett körzet az engedélyezett telephelyén;
  nagyítható, megyére szűrhető (ráközelítéssel), a pontokra kattintva
  oldalpanel mutatja a körzet EESZT-adatait. Színek: betöltött /
  betöltetlen / megszűnt; gyűrű: a telephely másik településen van;
  halvány pont: hozzávetőleges (település-középponti) hely.
- A teljes EESZT-táblázat felett ki/be kapcsolható térkép, amely mindig
  a táblázat aktuális szűrését követi, és a szűrt pontokra közelít.
- Az engedélyezett telephelyek geokódolása (`etl/geocode_eeszt.py`,
  Nominatim, 1 kérés/mp, közös cache); új „hozzávetőleges hely” oszlop.

### Javítva
- A geokódoló cache írása atomi (párhuzamos olvasó nem kaphat félig
  kiírt fájlt).

## [1.4.0] — 2026-09-19

### Hozzáadva
- Általános adattábla-böngésző: minden oszlop szerint rendezhető
  (növekvő/csökkenő/ki), oszloponkénti szűrés (szöveg, választó,
  igen/nem/üres, szám-összehasonlítás pl. `>=2`), globális keresés,
  oszlopok ki-be kapcsolása, lapméret-választás, valamint a szűrt és
  rendezett adatok exportja CSV (RFC 4180) és TSV formátumban.
- Az EESZT-szekcióban alapból 20 soros előnézet; a teljes adat
  (20 oszlop) a táblázat-ikonnal nyílik.
- Külön táblázat a nem illeszthető körzetekről, körzetenkénti indokkal
  és részletes magyarázattal (nincs az EESZT-ben; más szolgálattípus;
  kétértelmű telephely; más szakmájú engedély; nincs működési engedély).

### Javítva
- EESZT-statisztika: a kétértelmű eseteket korábban „nincs engedély”-
  ként is számoltuk; most minden körzet pontosan egy kategóriába esik,
  és a build ellenőrzi, hogy illesztett + nem illesztett = összes.
- Két modal egymás utáni nyitásakor a korábbi ablak késleltetett
  bezárás-eseménye nem zárhatja be az újonnan megnyitottat.

## [1.3.0] — 2026-09-19

### Hozzáadva
- EESZT-kiegészítés (H forrás): az EESZT törzspublikáció három nyilvános
  törzse (NEAK_FINSZOLG, EUSZOLG_PUBLIKUS, EUSZOLG_ENGEDELY_PUBLIKUS)
  teljes letöltése a portál REST-végpontjáról (`etl/fetch_eeszt.py`,
  archívum: `data/raw/eeszt/`), és illesztése a körzetekhez kizárólag
  hivatalos kódokkal: FIN-kód → szervezeti egység → működési engedély
  (`etl/build_eeszt.py` → `data/eeszt.json`).
- A körzetekhez: hivatalos körzetsorszám, engedélyezett telephely,
  ügyeleti részvétel, közfinanszírozás; betöltött körzetnél a
  finanszírozott szolgáltató és intézménykód. Megjelenik a
  térkép-popupban, a keresőkártyán és új „EESZT” szekcióban
  (illesztési lefedettség + szűrhető táblázat, eltérés-szűrővel).
- A keresőkártyán a település összes működési engedélyes
  alapellátási rendelője (nevek nélkül).
- Pontossági ellenőrzések: telephely–település egyezés, az engedélyes
  és a finanszírozott szolgáltató adószámának egyezése; az ellentmondó
  (több telephelyre mutató) esetekben nem mutatunk telephelyet.
  Névvédelmi őr a buildben és tesztekben: betöltetlen körzetnél soha
  nem kerül ki szolgáltató- vagy szervezeti egység-név.

## [1.2.0] — 2026-09-19

### Hozzáadva
- Új „Összevetés” szekció: a fogorvosi és háziorvosi ág mutatói egymás
  mellett, közös arány- és medián-idősorral és megyénkénti
  dumbbell-diagrammal.
- „Lekerültek a betöltetlen listáról” kártya a statisztikában: a két
  legutóbbi archivált hónap közti változás körzetenként, a betöltött
  körzeteknél a NEAK által közölt szerződött orvos nevével.
- Angol nyelvű felület (navbar HU/EN váltó, ?lang= paraméter,
  honosított szám- és dátumformátumok).
- OKFŐ-historikum: a tartósan-betöltetlen jelölés visszamenőleges
  feltöltése az archivált hónapokra a Wayback Machine mentéseiből
  (`etl/backfill_okfo.py`).
- Megyénkénti megosztó-oldalak (`/megye/<megye>/`) OG-metaadatokkal és
  buildkor generált közösségi előnézeti kép (og.png).
- Cloudflare Pages deploy-workflow (`.github/workflows/deploy.yml`).
- A Tippelj!-játék megyeválasztójában az összes körzet száma.

## [1.1.0] — 2026-09-19

### Hozzáadva
- Fogászati prevenciós történet (Van/Nincs fogorvos) kurátori illusztrációkkal.
- Görgetésre épülő országos bevezető adatvezérelt ország- és megyesziluettekkel
  (legrosszabb megye, leghosszabb ideje üres körzet településjelölővel,
  megyeszékhelyekkel).
- Megye-összehasonlító és Tippelj!-játék a rangsor szekcióban.
- Település-szintű betöltetlenség-idővonal a keresőben.
- Járás-szintű kartogram (OSM-határok, `etl/fetch_geo.py`).
- Szinkronizált statisztikai diagramok, PNG- és CSV-export.
- Beágyazható mini-térkép (`embed.html`) és beágyazókód a módszertanban.
- Megosztható körzet-mélylinkek (`?p=FIN`).

### Javítva
- A bevezető első száma a betöltetlen körzeteket mutatja (a megszűnt
  szerződésűek nélkül); a kézi jelenetválasztást nem írja felül az
  automatikus léptetés; feliratpozíció-ugrás a prevenciós láncban.

## [1.0.0] — 2026-09-19

Első nyilvános kiadás a GitHubon.

### Hozzáadva
- Magyar README jelvényekkel, magatartási kódex (Contributor Covenant 2.1
  magyar adaptáció), MIT licenc a kódra — a `data/` tartalma a forrás-
  intézmények (NEAK/OEP, OKFŐ, KSH, OpenStreetMap) saját feltételei alatt.
- CHANGELOG és verziókövetés (git-címkék).

### Módosítva
- Kapcsolattartás GitHub-profilon keresztül (@ZoliQua); a Nominatim
  user-agent a repó URL-jét adja meg elérhetőségként.

## [0.9.1] — 2026-09-17

### Javítva
- A két sérült háziorvosi hónap (2023-12, 2024-03) helyreállítása a Wayback
  Machine csonka mentéseiből (lineárizált PDF-rekonstrukció, hiánytalan
  30/30 és 29/29 oldal, ellenőrzött adatközlési hónapokkal). A háziorvosi
  idősor 26 archivált hónapra bővült.

## [0.9.0] — 2026-09-16

### Hozzáadva
- OKFŐ tartósan betöltetlen körzetek (E forrás): település + típus +
  betöltetlenség-kezdet szerinti párosítás, `longTerm`/`longTermSince`
  mezők, megyei/országos darabszámok; jelvény a keresőben, oszlop a
  táblázatban, csempe a statisztikában, fánkdiagram a nyitóoldalon.

## [0.8.0] — 2026-09-16

### Hozzáadva
- KSH Helységnévtár integráció (F forrás): településszintű lakónépesség,
  lakossághányad- és 10 000 lakosra vetített mutatók, új térképi metrika.
- 2026. szeptemberi NEAK-adatok.

## [0.7.0] — 2026-08-25

### Hozzáadva
- Interaktív térkép: havi idő-csúszka lejátszással, megyefókusz
  panellel, üresedési idő szerinti színezés és szűrés, hover-tooltip,
  felugró→kereső hidak, megosztható URL-állapot.

## [0.6.0] — 2026-08-25

### Hozzáadva
- Nyitóoldali statisztika-vitrin: egymás után megjelenő, animált
  mutatók számfelfutással és mutatónkénti vizualizációval.

## [0.5.0] — 2026-08-24

### Hozzáadva
- Animált prevenciós történet („Van háziorvos / Nincs háziorvos"),
  flat-illusztrációs karakterekkel, 2×4 jelenettel.

### Módosítva
- „Vármegye" → „megye" szóhasználat az egész felületen.

## [0.4.0] — 2026-08-23

### Hozzáadva
- Térképi megyecímkék és oszlopnézet, alapellátás-magyarázó szekció,
  betöltött praxisok orvosneve és címe a keresőben, összesített
  körzet-táblázat, rendezhető-szűrhető betöltetlenségi táblázat,
  megyei rangsor időtartam-szűrővel, navbar ágváltó ikonok.

## [0.3.0] — 2026-08-23

### Hozzáadva
- Történeti archívum saját gyűjtésből (2017-10-től) `etl/backfill.py`
  visszatöltővel, generáció-felismerő parserekkel.
- Statisztikai elemzés oldal: idősorok, ki-be áramlás, medián üresedési
  idő, eloszlások, tartósság.

## [0.2.0] — 2026-08-23

### Hozzáadva
- Háziorvosi (GP) ág: kettős kazettás ETL és felület, lefedettség-alapú
  településkereső a körzeti törzslistából.

## [0.1.0] — 2026-08-23

### Hozzáadva
- Fogorvosi MVP: teljes ETL-csővezeték (letöltés → parse → geokódolás →
  validálás → snapshot), sötét témájú egyoldalas SPA térképpel,
  keresővel, rangsorral és módszertannal; havi GitHub Actions workflow.

[1.6.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v1.6.0
[1.5.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v1.5.0
[1.4.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v1.4.0
[1.3.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v1.3.0
[1.2.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v1.2.0
[1.1.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v1.1.0
[1.0.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v1.0.0
[0.9.1]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v0.9.1
[0.9.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v0.9.0
[0.8.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v0.8.0
[0.7.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v0.7.0
[0.6.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v0.6.0
[0.5.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v0.5.0
[0.4.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v0.4.0
[0.3.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v0.3.0
[0.2.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v0.2.0
[0.1.0]: https://github.com/ZoliQua/OEP-Alapellatas/releases/tag/v0.1.0
