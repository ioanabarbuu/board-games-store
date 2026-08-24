PRODUCTS = [
    {
        "id": 1,
        "name": "Catan",
        "price": 199.99,
        "image": "Catan-2015-boxart.jpg",
        "description": "Construieste asezari si drumuri pe insula Catan. Joc de strategie pentru 3-4 jucatori.",
        "category": "strategy",
    },
    {
        "id": 2,
        "name": "Carcassone",
        "price": 149.50,
        "image": "carcassone.jpeg",
        "description": "Pune piese si construieste un peisaj medieval. Usor de invatat, distractiv pentru toata familia.",
        "category": "family",
    },
    {
        "id": 3,
        "name": "Ticket to Ride",
        "price": 229.00,
        "image": "ticket.jpeg",
        "description": "Construieste rute de tren pe harta. Un joc clasic pentru toata familia.",
        "category": "family",
    },
    {
        "id": 4,
        "name": "Monopoly",
        "price": 129.99,
        "image": "res_d85b582a05424082a934d75a472e2ec3.avif",
        "description": "Clasicul joc cu proprietati. Cumpara, vinde si falimenteaza-ti adversarii!",
        "category": "family",
    },
    {
        "id": 5,
        "name": "Risk",
        "price": 179.00,
        "image": "GUEST_1811d24c-99fa-4bc9-8e04-cd884c68fdd2.avif",
        "description": "Joc de strategie globala. Cucereste lumea cu armatele tale.",
        "category": "strategy",
    },
    {
        "id": 6,
        "name": "Dixit",
        "price": 159.50,
        "image": "joc-dixit-433975.webp",
        "description": "Joc de carti cu imagini frumoase, bazat pe imaginatie si povestit.",
        "category": "party",
    },
    {
        "id": 7,
        "name": "Pandemic",
        "price": 219.00,
        "image": "pandemic-288394.webp",
        "description": "Joc cooperativ. Salvati lumea de epidemii, lucrand impreuna.",
        "category": "strategy",
    },
    {
        "id": 8,
        "name": "Azul",
        "price": 169.00,
        "image": "azul.jpeg",
        "description": "Decoreaza palatul regelui cu placi colorate. Joc abstract, frumos si simplu.",
        "category": "family",
    },
    {
        "id": 9,
        "name": "Splendor",
        "price": 169.99,
        "image": "splendor.jpeg",
        "description": "Colecteaza jetoane, cumpara carti si construieste un motor eficient. Rapid si elegant.",
        "category": "strategy",
    },
    {
        "id": 10,
        "name": "7 Wonders",
        "price": 199.00,
        "image": "nastolna_igra_7_wonders_2nd_edition_semeyna_1643304193_0.jpg",
        "description": "Drafting de carti si civilizatii. Construieste minuni si domina epocile.",
        "category": "strategy",
    },
    {
        "id": 11,
        "name": "Codenames",
        "price": 119.00,
        "image": "codenames.jpeg",
        "description": "Joc de cuvinte pe echipe. Gaseste agentii secreti cu indicii inteligente.",
        "category": "party",
    },
    {
        "id": 12,
        "name": "Dobble",
        "price": 69.00,
        "image": "joc-dobble---limba-romana_1_fullsize.webp",
        "description": "Super rapid si amuzant. Gaseste simbolul comun mai repede decat ceilalti.",
        "category": "party",
    },
    {
        "id": 13,
        "name": "Wingspan",
        "price": 279.00,
        "image": "240934688.avif",
        "description": "Construieste o rezervatie de pasari cu un motor de resurse. Frumos si relaxant.",
        "category": "strategy",
    },
    {
        "id": 14,
        "name": "The Crew",
        "price": 99.00,
        "image": "thecrew.jpeg",
        "description": "Cooperativ pe misiuni, bazat pe trick-taking. Comunicare limitata, teamwork maxim.",
        "category": "co-op",
    },
    {
        "id": 15,
        "name": "Just One",
        "price": 109.00,
        "image": "REPJOEN01_2.webp",
        "description": "Cooperativ de cuvinte. Ofera indicii unice fara sa le duplici cu ceilalti.",
        "category": "party",
    },
    {
        "id": 16,
        "name": "Kingdomino",
        "price": 119.50,
        "image": "res_9d415a707c4fdf1a9604727b6aec93d0.jpg",
        "description": "Construieste un regat din piese domino. Simplu, rapid si perfect pentru familie.",
        "category": "family",
    },
]


def get_all_products():
    return PRODUCTS


def get_product_by_id(product_id):
    for p in PRODUCTS:
        if p["id"] == product_id:
            return p
    return None