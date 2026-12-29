# Tap a Critter — a Lottie toy for Wear OS

A standalone Wear OS app for Samsung Galaxy Watch. It plays a Lottie animation
in the middle of the screen and speaks it aloud: first a sentence about it, then
its noise. **453 items**: 150 animals, 36 feelings, 200 things, 60 actions
and 7 of Pebble the penguin, in
**English**, **Spanish** or **Norwegian**.

## Screens

| Screen | What it does |
| --- | --- |
| **Menu** | One button with a moving picture per category, and Settings. Swipe right anywhere to come back here. |
| **Play** | The toy itself. |
| **Settings** | Volume (0–100% in 10% steps), how many items each category plays, their order, how much the voice says, and language. All persist. |

## Gestures on the play screen

| Gesture | What happens |
| --- | --- |
| **Single tap** | Speaks the description ("A fox. It is clever and very quick.") then the noise ("Yip! Yip!") |
| **Double tap** | Deals the next critter from a shuffled round and introduces it |
| **Rotating bezel / crown** | Steps through the catalog in order |

Every touch also presses the critter in and springs it back, throws a ring of
stars outwards, and buzzes — a single firm click for a tap, a double pulse when
a new critter arrives. Without that, the only feedback is a sound, which a small
child may not connect to their own finger.

A single tap waits out the system double-tap timeout (~300 ms) before it fires;
that is what makes the two gestures distinguishable and is normal for any
double-tap UI. It is also the main reason this is a toy for a child who can
already tap deliberately — reliable double-tapping is usually a 4-to-5-year-old
skill, not a 2-year-old one.

### How the next critter is picked

Not by rolling a die. Uniform random feels wrong in practice — a child meets the
cat three times in a dozen taps and never meets the giraffe. [`CritterShuffler`]
deals from a shuffled deck instead: **a round is every critter exactly once**,
and only when the round runs out is a new one shuffled. The card that opens a
new round is swapped if it would repeat the one that closed the last, so a
double tap never appears to do nothing. Browsing with the bezel marks that
critter as dealt too, so the round stays honest.

[`CritterShuffler`]: app/src/main/java/com/example/crittertap/data/CritterShuffler.kt

## The items

[`catalog.json`](app/src/main/assets/catalog.json) is the whole app in one file:
every category and item, with its animation, recording, colour and words in all
three languages. The app reads it when it starts. The original thirty animals are
still the first ones in the list.

Click a category to see its items, in catalog order.

<!-- items: written by tools/list_items.py -->

| Category | Español | Norsk | Items | With a sound file |
|---|---|---|---|---|
| Animals | Animales | Dyr | 150 | 22 |
| Feelings | Emociones | Følelser | 36 | 0 |
| Things | Cosas | Ting | 200 | 0 |
| Actions | Acciones | Handlinger | 60 | 0 |
| Pebble | Pebble | Pebble | 7 | 7 |
| **Total** | | | **453** | **29** |

<details>
<summary><b>Animals</b> (150)</summary>

| | English | Español | Norsk | Sound file |
|---|---|---|---|---|
| 1 | Cat | Gato | Katt | yes |
| 2 | Dog | Perro | Hund | yes |
| 3 | Cow | Vaca | Ku | yes |
| 4 | Duck | Pato | And | yes |
| 5 | Frog | Rana | Frosk | yes |
| 6 | Lion | León | Løve | yes |
| 7 | Bee | Abeja | Bie |  |
| 8 | Sheep | Oveja | Sau | yes |
| 9 | Owl | Búho | Ugle | yes |
| 10 | Pig | Cerdo | Gris | yes |
| 11 | Horse | Caballo | Hest | yes |
| 12 | Elephant | Elefante | Elefant | yes |
| 13 | Monkey | Mono | Ape | yes |
| 14 | Penguin | Pingüino | Pingvin |  |
| 15 | Tiger | Tigre | Tiger | yes |
| 16 | Bear | Oso | Bjørn | yes |
| 17 | Rabbit | Conejo | Kanin |  |
| 18 | Mouse | Ratón | Mus | yes |
| 19 | Fox | Zorro | Rev | yes |
| 20 | Wolf | Lobo | Ulv |  |
| 21 | Rooster | Gallo | Hane | yes |
| 22 | Goat | Cabra | Geit |  |
| 23 | Donkey | Burro | Esel | yes |
| 24 | Panda | Panda | Panda | yes |
| 25 | Koala | Koala | Koala |  |
| 26 | Giraffe | Jirafa | Sjiraff | yes |
| 27 | Hippo | Hipopótamo | Flodhest |  |
| 28 | Crocodile | Cocodrilo | Krokodille | yes |
| 29 | Snake | Serpiente | Slange |  |
| 30 | Parrot | Loro | Papegøye | yes |
| 31 | Whale | Ballena | Hval |  |
| 32 | Shark | Tiburón | Hai |  |
| 33 | Dolphin | Delfín | Delfin |  |
| 34 | Octopus | Pulpo | Blekksprut |  |
| 35 | Turtle | Tortuga | Skilpadde |  |
| 36 | Crab | Cangrejo | Krabbe |  |
| 37 | Butterfly | Mariposa | Sommerfugl |  |
| 38 | Squirrel | Ardilla | Ekorn |  |
| 39 | Zebra | Cebra | Sebra |  |
| 40 | Kangaroo | Canguro | Kenguru |  |
| 41 | Camel | Camello | Kamel |  |
| 42 | Deer | Ciervo | Hjort |  |
| 43 | Eagle | Águila | Ørn |  |
| 44 | Flamingo | Flamenco | Flamingo |  |
| 45 | Hamster | Hámster | Hamster |  |
| 46 | Hedgehog | Erizo | Pinnsvin |  |
| 47 | Ladybug | Mariquita | Marihøne |  |
| 48 | Llama | Llama | Lama |  |
| 49 | Lobster | Bogavante | Hummer |  |
| 50 | Mole | Topo | Muldvarp |  |
| 51 | Ostrich | Avestruz | Struts |  |
| 52 | Peacock | Pavo Real | Påfugl |  |
| 53 | Rhino | Rinoceronte | Neshorn |  |
| 54 | Scorpion | Escorpión | Skorpion |  |
| 55 | Seahorse | Caballito de mar | Sjøhest |  |
| 56 | Seal | Foca | Sel |  |
| 57 | Sloth | Perezoso | Dovendyr |  |
| 58 | Spider | Araña | Edderkopp |  |
| 59 | Toucan | Tucán | Tukan |  |
| 60 | Walrus | Morsa | Hvalross |  |
| 61 | Bat | Murciélago | Flaggermus |  |
| 62 | Beaver | Castor | Bever |  |
| 63 | Cheetah | Guepardo | Gepard |  |
| 64 | Dinosaur | Dinosaurio | Dinosaur |  |
| 65 | Gorilla | Gorila | Gorilla |  |
| 66 | Jellyfish | Medusa | Manet |  |
| 67 | Lemur | Lémur | Lemur |  |
| 68 | Leopard | Leopardo | Leopard |  |
| 69 | Otter | Nutria | Oter |  |
| 70 | Pelican | Pelícano | Pelikan |  |
| 71 | Platypus | Ornitorrinco | Nebbdyr |  |
| 72 | Polar Bear | Oso Polar | Isbjørn |  |
| 73 | Porcupine | Puercoespín | Hulepinnsvin |  |
| 74 | Raccoon | Mapache | Vaskebjørn |  |
| 75 | Red Panda | Panda Rojo | Rød panda |  |
| 76 | Snail | Caracol | Snegle |  |
| 77 | Squid | Calamar | Akkar |  |
| 78 | Starfish | Estrella de Mar | Sjøstjerne |  |
| 79 | Swan | Cisne | Svane |  |
| 80 | Turkey | Pavo | Kalkun |  |
| 81 | Ant | Hormiga | Maur |  |
| 82 | Buffalo | Búfalo | Bøffel |  |
| 83 | Hen | Gallina | Høne |  |
| 84 | Dragon | Dragón | Drage |  |
| 85 | Goldfish | Pez de colores | Gullfisk |  |
| 86 | Hyena | Hiena | Hyene |  |
| 87 | Iguana | Iguana | Iguan |  |
| 88 | Kiwi | Kiwi | Kiwi |  |
| 89 | Moose | Alce | Elg |  |
| 90 | Narwhal | Narval | Narhval |  |
| 91 | Orca | Orca | Spekkhogger |  |
| 92 | Pigeon | Paloma | Due |  |
| 93 | Reindeer | Reno | Reinsdyr |  |
| 94 | Seagull | Gaviota | Måke |  |
| 95 | Shrimp | Gamba | Reke |  |
| 96 | Skunk | Mofeta | Skunk |  |
| 97 | Stingray | Raya | Rokke |  |
| 98 | Vulture | Buitre | Gribb |  |
| 99 | Wasp | Avispa | Veps |  |
| 100 | Yak | Yak | Jak |  |
| 101 | Badger | Tejón | Grevling |  |
| 102 | Caterpillar | Oruga | Larve |  |
| 103 | Chameleon | Camleón | Kameleon |  |
| 104 | Cockatoo | Cacatúa | Kakadue |  |
| 105 | Crayfish | Cangrejo de río | Kreps |  |
| 106 | Firefly | Luciérnaga | Ildflue |  |
| 107 | Guinea Pig | Cobaya | Marsvin |  |
| 108 | Hummingbird | Colibrí | Kolibri |  |
| 109 | Kookaburra | Cucaburra | Kookaburra |  |
| 110 | Locust | Langosta | Vandregresshoppe |  |
| 111 | Meerkat | Suricata | Surikat |  |
| 112 | Mosquito | Mosquito | Mygg |  |
| 113 | Moth | Polilla | Nattsvermer |  |
| 114 | Nightingale | Ruiseñor | Nattergal |  |
| 115 | Puffin | Frailecillo | Lunde |  |
| 116 | Salamander | Salamandra | Salamander |  |
| 117 | Swordfish | Pez Espada | Sverdfisk |  |
| 118 | Woodpecker | Pájaro carpintero | Hakkespett |  |
| 119 | Hornet | Avispón | Geithams |  |
| 120 | Okapi | Okapi | Okapi |  |
| 121 | Chick | Pollito | Kylling |  |
| 122 | Unicorn | Unicornio | Enhjørning |  |
| 123 | Crow | Cuervo | Kråke |  |
| 124 | Worm | Gusano | Mark |  |
| 125 | Wild Boar | Jabalí | Villsvin |  |
| 126 | Stork | Cigüeña | Stork |  |
| 127 | Dragonfly | Libélula | Øyenstikker |  |
| 128 | Clownfish | Pez payaso | Klovnefisk |  |
| 129 | Pufferfish | Pez globo | Kulefisk |  |
| 130 | Hermit Crab | Cangrejo ermitaño | Eremittkreps |  |
| 131 | Armadillo | Armadillo | Beltedyr |  |
| 132 | Anteater | Oso hormiguero | Maursluker |  |
| 133 | Axolotl | Ajolote | Axolotl |  |
| 134 | Orangutan | Orangután | Orangutang |  |
| 135 | Capybara | Capibara | Flodsvin |  |
| 136 | Lynx | Lince | Gaupe |  |
| 137 | Manatee | Manatí | Sjøku |  |
| 138 | Pangolin | Pangolín | Skjelldyr |  |
| 139 | Tapir | Tapir | Tapir |  |
| 140 | Chipmunk | Ardilla listada | Jordekorn |  |
| 141 | Ferret | Hurón | Ilder |  |
| 142 | Wombat | Wombat | Vombat |  |
| 143 | Tasmanian Devil | Diablo de Tasmania | Tasmansk djevel |  |
| 144 | Gecko | Geco | Gekko |  |
| 145 | Cricket | Grillo | Siriss |  |
| 146 | Praying Mantis | Mantis religiosa | Kneler |  |
| 147 | Eel | Anguila | Ål |  |
| 148 | Clam | Almeja | Musling |  |
| 149 | Roadrunner | Correcaminos | Veiløper |  |
| 150 | Sea Urchin | Erizo de mar | Kråkebolle |  |

</details>

<details>
<summary><b>Feelings</b> (36)</summary>

| | English | Español | Norsk | Sound file |
|---|---|---|---|---|
| 1 | Happy | Feliz | Glad |  |
| 2 | Sad | Triste | Trist |  |
| 3 | Angry | Enfadada | Sint |  |
| 4 | Scared | Asustado | Redd |  |
| 5 | Surprised | Sorprendida | Overrasket |  |
| 6 | Excited | Emocionado | Spent |  |
| 7 | Proud | Orgullosa | Stolt |  |
| 8 | Shy | Tímido | Sjenert |  |
| 9 | Embarrassed | Avergonzada | Flau |  |
| 10 | Jealous | Celoso | Sjalu |  |
| 11 | Bored | Aburrida | Kjeder seg |  |
| 12 | Tired | Cansado | Trøtt |  |
| 13 | Lonely | Sola | Ensom |  |
| 14 | Loved | Querido | Elsket |  |
| 15 | Calm | Tranquila | Rolig |  |
| 16 | Worried | Preocupado | Bekymret |  |
| 17 | Nervous | Nerviosa | Nervøs |  |
| 18 | Confused | Confundido | Forvirret |  |
| 19 | Curious | Curiosa | Nysgjerrig |  |
| 20 | Disgusted | Asqueado | Vemmes |  |
| 21 | Frustrated | Frustrada | Frustrert |  |
| 22 | Grumpy | Gruñón | Grinete |  |
| 23 | Disappointed | Decepcionada | Skuffet |  |
| 24 | Guilty | Culpable | Skyldig |  |
| 25 | Grateful | Agradecida | Takknemlig |  |
| 26 | Hopeful | Ilusionado | Håpefull |  |
| 27 | Brave | Valiente | Modig |  |
| 28 | Silly | Chistoso | Tullete |  |
| 29 | Playful | Juguetona | Leken |  |
| 30 | Relieved | Aliviado | Lettet |  |
| 31 | Hurt | Lastimada | Har vondt |  |
| 32 | Sick | Enfermo | Syk |  |
| 33 | Hungry | Hambrienta | Sulten |  |
| 34 | Thirsty | Sediento | Tørst |  |
| 35 | Cold | Con frío | Kald |  |
| 36 | Hot | Con calor | Varm |  |

</details>

<details>
<summary><b>Things</b> (200)</summary>

| | English | Español | Norsk | Sound file |
|---|---|---|---|---|
| 1 | Ball | Pelota | Ball |  |
| 2 | Car | Coche | Bil |  |
| 3 | Chair | Silla | Stol |  |
| 4 | Table | Mesa | Bord |  |
| 5 | Spoon | Cuchara | Skje |  |
| 6 | Cup | Taza | Kopp |  |
| 7 | Bed | Cama | Seng |  |
| 8 | Book | Libro | Bok |  |
| 9 | Shoe | Zapato | Sko |  |
| 10 | Door | Puerta | Dør |  |
| 11 | House | Casa | Hus |  |
| 12 | Apple | Manzana | Eple |  |
| 13 | Banana | Plátano | Banan |  |
| 14 | Bread | Pan | Brød |  |
| 15 | Milk | Leche | Melk |  |
| 16 | Hat | Sombrero | Hatt |  |
| 17 | Key | Llave | Nøkkel |  |
| 18 | Phone | Teléfono | Telefon |  |
| 19 | Clock | Reloj | Klokke |  |
| 20 | Lamp | Lámpara | Lampe |  |
| 21 | Bus | Autobús | Buss |  |
| 22 | Train | Tren | Tog |  |
| 23 | Airplane | Avión | Fly |  |
| 24 | Bicycle | Bicicleta | Sykkel |  |
| 25 | Computer | Computadora | Datamaskin |  |
| 26 | Toothbrush | Cepillo de dientes | Tannbørste |  |
| 27 | Soap | Jabón | Såpe |  |
| 28 | Umbrella | Paraguas | Paraply |  |
| 29 | Pencil | Lápiz | Blyant |  |
| 30 | Scissors | Tijeras | Saks |  |
| 31 | Teddy Bear | Osito de peluche | Bamse |  |
| 32 | Sock | Calcetín | Sokk |  |
| 33 | Balloon | Globo | Ballong |  |
| 34 | Cookie | Galleta | Kjeks |  |
| 35 | Bathtub | Bañera | Badekar |  |
| 36 | Boat | Barco | Båt |  |
| 37 | Cake | Pastel | Kake |  |
| 38 | Egg | Huevo | Egg |  |
| 39 | Window | Ventana | Vindu |  |
| 40 | Bottle | Botella | Flaske |  |
| 41 | Flower | Flor | Blomst |  |
| 42 | Orange | Naranja | Appelsin |  |
| 43 | Truck | Camión | Lastebil |  |
| 44 | Television | Televisión | TV |  |
| 45 | Towel | Toalla | Håndkle |  |
| 46 | Pillow | Almohada | Pute |  |
| 47 | Blanket | Manta | Teppe |  |
| 48 | Fork | Tenedor | Gaffel |  |
| 49 | Plate | Plato | Tallerken |  |
| 50 | Bell | Campana | Bjelle |  |
| 51 | Drum | Tambor | Tromme |  |
| 52 | Doll | Muñeca | Dukke |  |
| 53 | Blocks | Bloques | Klosser |  |
| 54 | Kite | Cometa | Drage |  |
| 55 | Backpack | Mochila | Ryggsekk |  |
| 56 | Slide | Tobogán | Sklie |  |
| 57 | Swing | Columpio | Huske |  |
| 58 | Tractor | Tractor | Traktor |  |
| 59 | Rocket | Cohete | Rakett |  |
| 60 | Pizza | Pizza | Pizza |  |
| 61 | Ice Cream | Helado | Is |  |
| 62 | Ambulance | Ambulancia | Ambulanse |  |
| 63 | Yo-yo | Yoyó | Jojo |  |
| 64 | Glasses | Gafas | Briller |  |
| 65 | Fire Truck | Camión de bomberos | Brannbil |  |
| 66 | Piano | Piano | Piano |  |
| 67 | Helicopter | Helicóptero | Helikopter |  |
| 68 | Box | Caja | Eske |  |
| 69 | Crayon | Crayón | Fargestift |  |
| 70 | Juice | Jugo | Juice |  |
| 71 | Boot | Bota | Støvel |  |
| 72 | Toilet | Inodoro | Toalett |  |
| 73 | Sink | Lavabo | Vask |  |
| 74 | Comb | Peine | Kam |  |
| 75 | Brush | Cepillo | Hårbørste |  |
| 76 | Shirt | Camisa | Skjorte |  |
| 77 | Pants | Pantalones | Bukse |  |
| 78 | Dress | Vestido | Kjole |  |
| 79 | Jacket | Chaqueta | Jakke |  |
| 80 | Glove | Guante | Hanske |  |
| 81 | Scarf | Bufanda | Skjerf |  |
| 82 | Bucket | Cubo | Bøtte |  |
| 83 | Shovel | Pala | Spade |  |
| 84 | Broom | Escoba | Kost |  |
| 85 | Lemon | Limón | Sitron |  |
| 86 | Carrot | Zanahoria | Gulrot |  |
| 87 | Cheese | Queso | Ost |  |
| 88 | Sandwich | Sándwich | Sandwich |  |
| 89 | Bowl | Tazón | Skål |  |
| 90 | Glass | Vaso | Glass |  |
| 91 | Pot | Olla | Gryte |  |
| 92 | Frying Pan | Sartén | Stekepanne |  |
| 93 | Fridge | Refrigerador | Kjøleskap |  |
| 94 | Oven | Horno | Stekeovn |  |
| 95 | Toaster | Tostadora | Brødrister |  |
| 96 | Kettle | Hervidor | Kjele |  |
| 97 | Teapot | Tetera | Tekanne |  |
| 98 | Washing Machine | Lavadora | Vaskemaskin |  |
| 99 | Dishwasher | Lavavajillas | Oppvaskmaskin |  |
| 100 | Vacuum Cleaner | Aspiradora | Støvsuger |  |
| 101 | Microwave | Microondas | Mikrobølgeovn |  |
| 102 | Shower | Ducha | Dusj |  |
| 103 | Faucet | Grifo | Vannkran |  |
| 104 | Mirror | Espejo | Speil |  |
| 105 | Couch | Sofá | Sofa |  |
| 106 | Bench | Banco | Benk |  |
| 107 | Desk | Escritorio | Skrivebord |  |
| 108 | Curtain | Cortina | Gardin |  |
| 109 | Stairs | Escaleras | Trapp |  |
| 110 | Fan | Ventilador | Vifte |  |
| 111 | Crane | Grúa | Heisekran |  |
| 112 | Motorcycle | Moto | Motorsykkel |  |
| 113 | Taxi | Taxi | Taxi |  |
| 114 | Garbage Truck | Camión de basura | Søppelbil |  |
| 115 | Bulldozer | Buldócer | Bulldoser |  |
| 116 | Wagon | Carrito | Lekevogn |  |
| 117 | Stroller | Cochecito | Barnevogn |  |
| 118 | Skateboard | Patineta | Rullebrett |  |
| 119 | Traffic Light | Semáforo | Trafikklys |  |
| 120 | Bridge | Puente | Bro |  |
| 121 | Building | Edificio | Blokk |  |
| 122 | Castle | Castillo | Slott |  |
| 123 | Lighthouse | Faro | Fyrtårn |  |
| 124 | Tent | Tienda de campaña | Telt |  |
| 125 | Fence | Valla | Gjerde |  |
| 126 | Fountain | Fuente | Fontene |  |
| 127 | Elevator | Ascensor | Heis |  |
| 128 | Flag | Bandera | Flagg |  |
| 129 | Map | Mapa | Kart |  |
| 130 | Globe | Globo terráqueo | Globus |  |
| 131 | Notebook | Cuaderno | Skrivebok |  |
| 132 | Pen | Bolígrafo | Penn |  |
| 133 | Eraser | Goma de borrar | Viskelær |  |
| 134 | Ruler | Regla | Linjal |  |
| 135 | Glue | Pegamento | Lim |  |
| 136 | Paintbrush | Pincel | Pensel |  |
| 137 | Envelope | Sobre | Konvolutt |  |
| 138 | Newspaper | Periódico | Avis |  |
| 139 | Calendar | Calendario | Kalender |  |
| 140 | Calculator | Calculadora | Kalkulator |  |
| 141 | Keyboard | Teclado | Tastatur |  |
| 142 | Printer | Impresora | Printer |  |
| 143 | Camera | Cámara | Kamera |  |
| 144 | Radio | Radio | Radio |  |
| 145 | Microphone | Micrófono | Mikrofon |  |
| 146 | Headphones | Auriculares | Hodetelefoner |  |
| 147 | Telescope | Telescopio | Stjernekikkert |  |
| 148 | Magnifying Glass | Lupa | Lupe |  |
| 149 | Magnet | Imán | Magnet |  |
| 150 | Battery | Pila | Batteri |  |
| 151 | Light Bulb | Bombilla | Lyspære |  |
| 152 | Flashlight | Linterna | Lommelykt |  |
| 153 | Candle | Vela | Stearinlys |  |
| 154 | Lock | Candado | Hengelås |  |
| 155 | Coin | Moneda | Mynt |  |
| 156 | Wallet | Cartera | Lommebok |  |
| 157 | Purse | Bolso | Veske |  |
| 158 | Suitcase | Maleta | Koffert |  |
| 159 | Basket | Canasta | Kurv |  |
| 160 | Gift | Regalo | Gave |  |
| 161 | Watch | Reloj de pulsera | Armbåndsur |  |
| 162 | Ring | Anillo | Ring |  |
| 163 | Necklace | Collar | Halskjede |  |
| 164 | Button | Botón | Knapp |  |
| 165 | Zipper | Cremallera | Glidelås |  |
| 166 | Belt | Cinturón | Belte |  |
| 167 | Skirt | Falda | Skjørt |  |
| 168 | Coat | Abrigo | Kåpe |  |
| 169 | Apron | Delantal | Forkle |  |
| 170 | Helmet | Casco | Hjelm |  |
| 171 | Napkin | Servilleta | Serviett |  |
| 172 | Knife | Cuchillo | Kniv |  |
| 173 | Quilt | Colcha | Lappeteppe |  |
| 174 | Hammock | Hamaca | Hengekøye |  |
| 175 | Vase | Florero | Vase |  |
| 176 | Picture | Cuadro | Bilde |  |
| 177 | Trash Can | Papelera | Søppelbøtte |  |
| 178 | Mop | Trapeador | Mopp |  |
| 179 | Iron | Plancha | Strykejern |  |
| 180 | Hairdryer | Secador de pelo | Hårføner |  |
| 181 | Hose | Manguera | Hageslange |  |
| 182 | Watering Can | Regadera | Vannkanne |  |
| 183 | Leaf | Hoja | Blad |  |
| 184 | Ladder | Escalera de mano | Stige |  |
| 185 | Hammer | Martillo | Hammer |  |
| 186 | Saw | Serrucho | Sag |  |
| 187 | Screwdriver | Destornillador | Skrutrekker |  |
| 188 | Drill | Taladro | Drill |  |
| 189 | Rope | Cuerda | Tau |  |
| 190 | Wheel | Rueda | Hjul |  |
| 191 | Tooth | Diente | Tann |  |
| 192 | X-ray | Radiografía | Røntgenbilde |  |
| 193 | Xylophone | Xilófono | Xylofon |  |
| 194 | Violin | Violín | Fiolin |  |
| 195 | Guitar | Guitarra | Gitar |  |
| 196 | Whistle | Silbato | Fløyte |  |
| 197 | Dice | Dados | Terninger |  |
| 198 | Jigsaw Puzzle | Rompecabezas | Puslespill |  |
| 199 | Robot | Robot | Robot |  |
| 200 | Yarn | Ovillo de lana | Garn |  |

</details>

<details>
<summary><b>Actions</b> (60)</summary>

| | English | Español | Norsk | Sound file |
|---|---|---|---|---|
| 1 | Run | Correr | Løpe |  |
| 2 | Walk | Caminar | Gå |  |
| 3 | Jump | Saltar | Hoppe |  |
| 4 | Sit | Sentarse | Sitte |  |
| 5 | Stand | Ponerse de pie | Stå |  |
| 6 | Lie Down | Acostarse | Legge seg |  |
| 7 | Sleep | Dormir | Sove |  |
| 8 | Wake Up | Despertar | Våkne |  |
| 9 | Eat | Comer | Spise |  |
| 10 | Drink | Beber | Drikke |  |
| 11 | Cry | Llorar | Gråte |  |
| 12 | Smile | Sonreír | Smile |  |
| 13 | Laugh | Reír | Le |  |
| 14 | Talk | Hablar | Snakke |  |
| 15 | Sing | Cantar | Synge |  |
| 16 | Dance | Bailar | Danse |  |
| 17 | Clap | Aplaudir | Klappe |  |
| 18 | Wave | Saludar | Vinke |  |
| 19 | Hug | Abrazar | Klemme |  |
| 20 | Kiss | Besar | Kysse |  |
| 21 | Climb | Trepar | Klatre |  |
| 22 | Crawl | Gatear | Krabbe |  |
| 23 | Swim | Nadar | Svømme |  |
| 24 | Ride | Montar | Sykle |  |
| 25 | Throw | Lanzar | Kaste |  |
| 26 | Catch | Atrapar | Ta imot |  |
| 27 | Kick | Patear | Sparke |  |
| 28 | Push | Empujar | Dytte |  |
| 29 | Pull | Jalar | Dra |  |
| 30 | Carry | Cargar | Bære |  |
| 31 | Cut | Cortar | Klippe |  |
| 32 | Draw | Dibujar | Tegne |  |
| 33 | Paint | Pintar | Male |  |
| 34 | Write | Escribir | Skrive |  |
| 35 | Read | Leer | Lese |  |
| 36 | Build | Construir | Bygge |  |
| 37 | Cook | Cocinar | Lage mat |  |
| 38 | Stir | Revolver | Røre |  |
| 39 | Pour | Verter | Helle |  |
| 40 | Wash | Lavar | Vaske |  |
| 41 | Brush Teeth | Cepillar dientes | Pusse tenner |  |
| 42 | Comb | Peinarse | Gre håret |  |
| 43 | Bathe | Bañarse | Bade |  |
| 44 | Get Dressed | Vestirse | Kle på seg |  |
| 45 | Sweep | Barrer | Feie |  |
| 46 | Dig | Cavar | Grave |  |
| 47 | Plant | Plantar | Plante |  |
| 48 | Water | Regar | Vanne |  |
| 49 | Open | Abrir | Åpne |  |
| 50 | Close | Cerrar | Lukke |  |
| 51 | Point | Señalar | Peke |  |
| 52 | Listen | Escuchar | Lytte |  |
| 53 | Look | Mirar | Se |  |
| 54 | Whisper | Susurrar | Hviske |  |
| 55 | Shout | Gritar | Rope |  |
| 56 | Sneeze | Estornudar | Nyse |  |
| 57 | Yawn | Bostezar | Gjespe |  |
| 58 | Stretch | Estirarse | Strekke seg |  |
| 59 | Spin | Girar | Snurre |  |
| 60 | Fall | Caerse | Falle |  |

</details>

<details>
<summary><b>Pebble</b> (7)</summary>

| | English | Español | Norsk | Sound file |
|---|---|---|---|---|
| 1 | Walk | Caminar | Gå | yes |
| 2 | Run | Correr | Løpe | yes |
| 3 | Talk | Hablar | Snakke | yes |
| 4 | Shout | Gritar | Rope | yes |
| 5 | Jump | Saltar | Hoppe | yes |
| 6 | Eat | Comer | Spise | yes |
| 7 | Drink | Beber | Drikke | yes |

</details>

<!-- end of items -->

---

## Requirements

* JDK 17+ (built against the Microsoft OpenJDK 21 on this machine)
* Android SDK with **platform 36** installed (`compileSdk = 36`)
* A Galaxy Watch 4 or newer (`minSdk = 30`, Wear OS 3+), or the
  `Wear_OS_Large_Round` emulator

`local.properties` holds the path of your Android SDK. It is not in git.

## Build

Every command below is also a task in `taskfile.yaml`: run `task` to list them,
or `task deploy` to build, install and open the app ([Task](https://taskfile.dev)).

```bash
./gradlew :app:assembleDebug
```

The debug APK lands in `app/build/outputs/apk/debug/app-debug.apk`. It is ~37 MB
because debug builds skip R8; the minified release APK is about **7.6 MB**:

```bash
./gradlew :app:assembleRelease
```

The release build is signed with the debug key. Before you distribute it, see
*Sign the app with your own key* under [How to](#how-to).

```bash
./gradlew :app:testDebugUnitTest
```

The gesture tests need a running watch emulator or a connected watch:

```bash
./gradlew :app:connectedDebugAndroidTest
```

## Run on the emulator

```bash
"$ANDROID_HOME/emulator/emulator" -avd Wear_OS_Large_Round
```

```bash
./gradlew :app:installDebug
```

Note: the Wear OS emulator image has **no text-to-speech engine installed**, so
the app runs silently there and shows a small `no voice engine` or `no speaker/headset` note at the top
of the play screen. That note does not appear on a real Galaxy Watch, which
ships with Samsung/Google TTS.

## Install on the Galaxy Watch

1. On the watch: **Settings → About watch → Software → Build number**, tap it 7
   times to unlock developer options.
2. **Settings → Developer options → ADB debugging → on**, then
   **Wireless debugging → on**.
3. Wear OS 4/5 (Galaxy Watch 5 and newer) uses pairing codes — tap
   **Pair new device** on the watch and run:

   ```bash
   adb pair <watch-ip>:<pairing-port>
   ```

   Wear OS 3 (Galaxy Watch 4) skips this step.
4. Connect and install:

   ```bash
   adb connect <watch-ip>:<debug-port>
   ```

   ```bash
   adb -s <watch-ip>:<debug-port> install -r app/build/outputs/apk/debug/app-debug.apk
   ```

IP and ports are shown on the watch's Wireless debugging screen. Keep the watch
on its charger and on the same Wi-Fi as the PC.

---

## How to

After any change to `catalog.json`, build and test, then refresh the list above:

```bash
./gradlew :app:testDebugUnitTest :app:assembleDebug
```

```bash
python tools/list_items.py
```

### Change a word, a sentence or a colour

Find the item in `app/src/main/assets/catalog.json` and edit it there. Do it for all
three languages. Leave its `id` alone.

### Add an item

Follow [Adding a critter](#adding-a-critter). It works the same in every category: the
animation goes in `assets/animations/<category id>/` and the block in that category's
`items`.

### Remove an item

Delete its block from `catalog.json`, and the comma before it if it was the last one.
Then delete its animation, and its sound file if it has one.

### Add a category

1. Make the folder `app/src/main/assets/animations/<id>/` with its animations.
2. Add a block at the place in `categories` where it should appear in the menu:

   ```json
   {
     "id": "vehicles",
     "color": "#8A4B14",
     "icon": "animations/vehicles/car.json",
     "names": { "english": "Vehicles", "spanish": "Vehículos", "norwegian": "Kjøretøy" },
     "items": [ ]
   }
   ```

3. Fill `items`; an empty list stops the build. [The fields](#categories-and-the-children)
   are explained below.

Menu and Settings show it by themselves. White text has to be readable on `color`.

### Add or replace a sound

1. Put the file in `app/src/main/assets/sounds/<category id>/`.
2. Name it in the item's block, under `animation`:

   ```json
   "sound": "sounds/animals/bee.ogg",
   ```

For animals there is a shortcut: save the file as `sounds/bee.ogg` in the project
folder and run `python tools/wire_sounds.py --only bee`. It does both steps.
Without a `sound`, the watch speaks the `noise`.

### Change one of Pebble's sounds

Needs Python with `numpy`, and `ffmpeg`.

1. Edit its function in `tools/gen_pebble_sounds.py`, for example `shout()`.
2. Run the script. It replaces the files in `app/src/main/assets/sounds/pebble/`:

   ```bash
   python tools/gen_pebble_sounds.py
   ```

3. Build the app again.

### Sign the app with your own key

1. Make a file `keystore.properties` in the project folder. Git ignores it; never add it.

   ```properties
   storeFile=C:/path/to/your_keystore
   storePassword=...
   keyAlias=...
   keyPassword=...
   ```

2. In `app/build.gradle.kts`, under `buildTypes` > `release`, change
   `signingConfigs.getByName("debug")` to `signingConfigs.getByName("release")`.
3. Build with `./gradlew :app:assembleRelease`.

A watch that has the app signed with another key refuses the update: remove the app
there first, which also removes its settings.

### Change the password of your key

1. Make a backup copy of the key file.
2. Run this and type the new password when asked:

   ```bash
   keytool -storepasswd -keystore C:/path/to/your_keystore
   ```

3. Put the new password in `keystore.properties`, in both `storePassword` and
   `keyPassword`. This is for a PKCS12 key file, the usual kind, where one password
   covers both.

---

## Adding a critter

This is for an animal. For the other categories read *Categories and the
children* too.

1. Drop `<id>.json` into `app/src/main/assets/animations/animals/` (or add
   `tools/critters/<id>.py` defining a function of the same name, and
   regenerate — see *Where the animations come from*).
2. Add a block to the `items` of `animals` in `app/src/main/assets/catalog.json`:

   ```json
   {
     "id": "otter",
     "animation": "animations/animals/otter.json",
     "color": "#795548",
     "texts": {
       "english": { "name": "Otter", "description": "An otter. It floats on its back.", "noise": "Chirp! Chirp!" },
       "spanish": { "name": "…", "description": "…", "noise": "…" },
       "norwegian": { "name": "…", "description": "…", "noise": "…" }
     }
   }
   ```

No Kotlin changes. Every build runs `checkCatalog` first, which stops and lists
each mistake with the item's name: a missing text or file, an id used twice, a
misspelt field, a stray comma. The unit tests also fail if a description is a copy
of the English one, or if two items in a category share a name.

## Categories and the children

The menu shows the categories in the order of `catalog.json`. Each has its own
number of items in Settings. To add one, add a block with these fields:

| Field | Meaning |
|---|---|
| `id` | small letters; do not change it later, the saved settings use it |
| `color` | the menu button |
| `icon` | the picture on the button |
| `names` | the name in each language |
| `sortByName` | optional, `true` plays the items A to Z in the chosen language (Things) |
| `smoothMotion` | optional, `true` also draws between whole frames (Animals); art with parts that jump, like the children, comes apart there |
| `items` | its items; the animations go in `animations/<category id>/` |

An empty `noise` means nothing is said after the words.

The feelings and actions are two children, a girl and a boy, drawn in
AniCraft:

* **Edit a word:** open `tools/anicraft/shared/children.anicraft` and pick the
  scene named after its id.
* **Change a child:** edit its symbols in the Library folders `Girl`, `Boy` or
  `Shared` > `Face`. One symbol is often not enough: some scenes use their own
  copies (the boy's smile parts, many with `close` in the name, and the girl's
  sitting, crying and wailing ones) or their own brows, lids, mouths, arms,
  forearms and legs, so change those too. Then export every word that shows
  that child again.
* **New scenes** are copied from the `rig/…` scenes, which hold the resting
  poses. Duplicating drops the layer parents: set them again as in `rig/…`,
  and keep new scenes last.
* **Export a word:** export Lottie over that scene's frames only (`from` = the
  frames of all scenes before it, `to` = `from` + 89), with a transparent
  background, to the word's file above. The next build runs `fixLottieOrder` by
  itself, which the watch needs to draw the file.
* **Never edit the JSON by hand:** the next export would lose the change.

The things are in `tools/anicraft/shared/things_*.anicraft`, the thirty newest
animals in `animals.anicraft` and the menu pictures in `menu.anicraft`, one
scene per picture. They are exported in the same way; menu pictures go to
`animations/menu/`.

Pebble comes from a project of its own (`pebble.anicraft`, 600 x 600, 48 fps). Its
exports were converted for this app: 300 x 300, 30 fps at the same speed, enlarged
to fill the picture, and with a cream edge, or the dark blue is lost on the black
screen.

Limits: 300 x 300, 30 fps, 90 frames (Pebble's loops are shorter), at most 300 kB (things 100 kB), and no motion inside a
moving symbol. The rig is parented layers (not bones). The children stand at
normal size; a constant scale on `Torso` enlarges them (cry 1.2, smile 1.9).

## Adding a language

1. Add a case to `Language` with its BCP-47 tag.
2. Add a `UiStrings` block to `UiText` — all on-screen phrases.
3. Add its section, the name of the case in small letters, to every `names` and
   `texts` in `catalog.json`, and to `languages` in `checkCatalog`
   (`app/build.gradle.kts`).

The wording lives in these two places rather than `strings.xml` on purpose: the language
is chosen **inside the app**, not by the watch's system locale, and the critter
names have to switch with it.

Whether the watch actually *speaks* a new language depends on its TTS engine
having that voice. If it does not, the settings screen says so instead of
silently reading Spanish with an English voice.

## Where the animations come from

The feelings, actions, things, menu pictures and the thirty newest animals are
drawn in AniCraft (see *Categories and the children*). The other 120 animals are
**generated**. Nothing is downloaded, so there are no third-party licence strings
attached:

```bash
python tools/gen_critters.py
```

```
tools/lottie_kit.py       Bodymovin JSON primitives — ellipses, rects, bezier
                          paths, fills, strokes, animated transforms
tools/lottie_bounds.py    measures the built geometry so each critter can be
                          scaled and centred to a common size
tools/critter_parts.py    shared features — the idle bob, blinking eyes,
                          wiggling ears, slit pupils, teeth, tufts
tools/critters/<name>.py  one file per animal, named after it: gorilla.py
                          defines gorilla(). Adding a file is all it takes
                          to add an animal — nothing registers it anywhere
tools/gen_critters.py     the runner
tools/live_preview.py     the edit loop: rebuilds the animal you are editing
                          and pushes it to the browser as you save it
tools/gen_anicraft.py     builds tools/anicraft/<name>.anicraft, an editable
                          AniCraft document per animal. Files that exist are
                          kept; naming one with --force discards its edits
tools/anicraft_kit.py     bodies, faces and actions the AniCraft redraws share
tools/anicraft_art_*.py   the redraws, one function per animal. A redraw wins over
                          critters/<name>.py, in the app and in AniCraft.
                          Edits made in AniCraft itself do not reach the app
```

While working on an animal, run the live preview instead of regenerating by
hand:

```bash
python tools/live_preview.py          # opens on the animal you edited last
```

It watches `tools/critters/*.py`, rebuilds in ~30 ms on save, switches the page
to whichever animal you are editing, and shows the traceback in the page
instead of dying if the file does not compile.

Each generated animal is 300×300, 30 fps, 3 s, with no image assets, no
expressions and no fonts — the subset that renders fastest on a watch.

`critter()` measures the finished geometry with `tools/lottie_bounds.py` and
applies one corrective scale-and-offset, so every generated critter ends up exactly 272
units across its longer axis and centred on the canvas. Without it, hand-placed
features drift outside the canvas and get clipped — the rabbit's ears used to
overflow the top by 70 units — and an elephant would arrive on screen nearly
twice the size of a parrot.

To preview them in a browser while iterating:

```bash
python -m http.server 8099
```

then open `http://127.0.0.1:8099/tools/preview/index.html`.

**Using files from lottiefiles.com instead** works the same way: download the
`.json`, drop it in `assets/animations/animals/`, add its block to the catalog. Prefer
shape-only animations — image assets, masks and mattes are heavier on a watch —
and check each file's licence before shipping it.

## Sound

`CritterVoice` speaks in two parts: the description, a 280 ms silence, then the
noise. 22 animals and all of Pebble have a recording in
`app/src/main/assets/sounds/`, which plays in
place of the spoken noise. Everything else is spoken, so the words always match
the catalog and the chosen language.

It talks to a `SpeechEngine` interface rather than to `TextToSpeech` directly.
That split exists because **the Wear emulator ships no text-to-speech engine at
all**, so the order of the two parts, the volume, the language switch and the
recording hand-off cannot be confirmed by listening — `CritterVoiceTest` drives
a fake engine and asserts them instead.

Pebble's effects are not recordings: `tools/gen_pebble_sounds.py` builds them from
tones and noise. [How to](#how-to) tells how to change these and add others.

The description is still spoken first; the recording starts when it finishes,
in place of the spoken noise. Volume from the settings screen applies to both.

## Layout

```
app/src/main/
  assets/catalog.json                every category and item, with all of its words
  assets/animations/                 one folder per category, plus menu
  assets/sounds/                     the recordings, one folder per category
  java/com/example/crittertap/
    MainActivity.kt                  keeps the screen awake, sets the content
    ui/CritterApp.kt                 the three destinations and swipe-back
    ui/MenuScreen.kt                 one button per category, with its picture / settings
    ui/PlayScreen.kt                 tap, double tap, rotary, and the animation
    ui/SettingsScreen.kt             volume, item counts, order, voice detail, language
    ui/PlayViewModel.kt              which item is shown, and what comes next
    ui/FittedText.kt                 one line of text that shrinks to fit
    ui/theme/Theme.kt                black-background Wear Material 3 theme
    data/Catalog.kt                  reads catalog.json
    data/Category.kt                 one menu button and the items it plays
    data/Critter.kt                  one item: animation, colour, words, optional recording
    data/CritterShuffler.kt          the shuffled deck that deals them
    data/Language.kt                 English, Spanish, Norwegian
    data/UiText.kt                   settings and messages, per language
    settings/SettingsRepository.kt   all of the settings, in shared preferences
    audio/CritterVoice.kt            what to say and in what order (no android.*)
    audio/SpeechEngine.kt            the engine + player interfaces it talks to
    audio/AndroidSpeechEngine.kt     TextToSpeech and MediaPlayer behind them
    ui/CritterHaptics.kt             the two buzzes
    ui/SparkleBurst.kt               the stars thrown on each touch
app/src/test/…                       catalog, translations, speech sequencing
app/src/androidTest/…                what the two gestures mean
```
