fabrics={
    "pattern": {
    "type": "string",
    "enum": ["Traditional florals",
"Butti floras",
"Chintz",
"Contemporary florals",
"Ditsy Florals",
"Textured florals",
"Botanicals",
"Tribal flora and fauna",
"Damask florals",
"2D florals",
"Tropical patterns",
"Paisley",
"Traditional Fauna",
"Animal textures",
"Jaal & Jharoka",
"Geometry",
"Geometric tile",
"Ditsy Geometry",
"Tribal geometry",
"Pixelated",
"Ikat",
"Tie & Dye",
"Pin Stripes",
"Bar Stripes",
"Variated Stripes",
"Wavy stripes",
"Checks",
"Pin checks",
"Windowpane checks",
"Gingham",
"Madras Checks",
"Argyle",
"Houndstooth",
"Conversationals prints",
"Abstract",
"Narrative patterns",
"Astro patterns",
"Color Block",
"Typography",
"Number graphics",
"Varsity prints",
"Automobile prints",
"Graffiti",
"Comics",
"Music/ Music artists",
"None"
    ],
    "description": "the pattern of the apparel asked by the user in the image"
    },

    "Embroidery": {
        "type": "string",
        "enum": ["Metal work", "Gota", "Silk embroidery", "Aari work", "Kasuti", "Tribal", "Applique", "Sequins", "Blanket stitch", "Running stitch", "Cutwork", "Mirror work", "French knots", "Chain stitch fill", "Cross stitch","None","Dori work","3D embroidery"],
        "description": "Type of embroidery used on the garment"
    },
    "Washes": {
        "type": "string",
        "enum": [
            "Stone wash",  # or "Stone Wash" for consistency
            "Acid Wash", # or "Acid wash"
            "Distressed",
            "Bleach",
            "Light Wash", # or "Light wash"
            "Sulphur Dyed",  # or "Sulphur dyed"
            "Tinted",
            "None"
        ],
        "description": "Type of wash applied to the garment"
    },
    "Woven Fabrics": {  # Title case for consistency
        "type": "string",
        "enum": ["Brocade", "Satin","Raw silk", "Chiffon", "Corduroy", "Velvet", "Fur", "Sherpa", "Leather","Suiting", "Denim","Tweed", "Nylon", "Poplin", "Chambray", "Oxford", "Cotton twill", "Rayon", "Linen", "Seersucker", "Swiss dot", "Organza","Flannel", "Cheesecloth", "Metallic (Lurex)", "Lace","Tissue", "Schiffli", "None"],
        "description": "Type of woven fabric used in the garment"
    },
    "Knitted Fabrics": {  # Title case for consistency.
        "type": "string",
        "enum": ["Birdseye", "Fleece", "Rib", "Melange", "Spandex", "Mesh", "Cable knit","Single Jersey","Crotchet","None"],
        "description": "Type of knitted fabric used in the garment"
    }
}

pattern={
    "Indian Textile":{
        "type":"string",
        "enum":["Ajrakh","Bagh","Bagru","Banarasi","Bandhej","Batik","Bomkai","Buti","Chikankari","Dabu","Ikat","Ilkal","Jamdhani","Kalamkari","Kanjeevaram","Kasavu","Kinauri","Lehriya","Lepcha","Madras checks","Mangalgiri","Paithani","Pashmina","Patola","Phulkari","Pochampally","Sambalpuri","Sanganeri","None"],
        "description":"type of indian textile pattern present in the image"
    },
    "Indian Folk":{
        "type":"string",
        "enum": ["Bhil","Chittara","Gond","Madubhani","Patachitra","Pochampally","Warli","None"],
        "description":"type of indian folk pattern present in the image"
    },
    "Indian Architecture":{
        "type":"string",
        "enum":["Jaali work","Jharokha motifs","Mandala motifs","Mughal Fauna","Mughal floral butti","Vijaynagara","None"],
        "description":"type of indian architecture pattern present in the image"
    },
    "Persian Art": {
        "type": "string",
        "enum":["Calligraphy","Paisley","Qalamkari","Minakari","Bakhtiari","Isfahan","Abadeh","Tabriz","Gabbeh","Nain","None"],
        "description": "type of Persian art pattern present in the image"
    },
    "African Art": {
        "type": "string",
        "enum":["Adire","Adinkra","Ankara","Batik","Kente","Kuba","Mudcloth","Shweshwe","None"],
        "description": "type of African art pattern present in the image"
    },
    "European Art": {
        "type": "string",
        "enum":["Argyle","Azulejos","Baroque","Chintz","Damask","Gingham","Heraldic","Herringbone","Houndstooth","Rococo","Rosemaling","Tartan","Toile de Jouy","William Morris","None"],
        "description": "type of European art pattern present in the image"
    },
    "Japanese Art": {
        "type": "string",
        "enum":["Asanoha","Hishi","Kikkō","Kumo","Sakura","Satsuma","Seigaiha","Shibori","Shippō","Tatewaku","Ukiyoe","Uroko","Yagasuri","None"],
        "description": "type of Japanese art pattern present in the image"
    },
    "Chinese Art": {
        "type": "string",
        "enum":["Chinese Brocade","Chinese characters","Dragon and Phoenix","Lotus","Peony","None"],
        "description": "type of Chinese art pattern present in the image"
    },
    "South American Art": {
        "type": "string",
        "enum": ["Aztec","Celestial motifs","Quechua","Tribal motifs","None"],
        "description": "type of South American art pattern present in the image"
    },
    "American": {
        "type": "string",
        "enum":["60s Florals","70s Funk","Andy Warhol","Hawaiian","Kaleidoscopic","Pop Art","None"],
        "description": "type of American art pattern present in the image"
    },
    "Stripes": {
        "type": "string",
        "enum":["Asymmetric stripes","Bengal stripes","Deckchair Stripes","Painted Stripe","Pin Stripe","None"],
        "description": "type of stripe pattern present in the image"
    },
    "Checks": {
        "type": "string",
        "enum":["Asymmetric checks","Gingham checks","Pin checks","Plaid checks","Windowpane checks","None"],
        "description": "type of checkered pattern present in the image"
    },
    "Generic": {
        "type": "string",
        "enum":["Abstract Geometry","Animal print","Color block","Marbling","Ombre","Polka","None"],
        "description": "type of generic pattern present in the image"
    },
    "Floral": {
        "type": "string",
        "enum":["Watercolor florals","Abstract florals","Ditsy florals","Geometric florals","Stencil florals","Vine florals","Line florals"],
        "description" :"type of floral pattern present in the apparel"
    }
}

#print(type(pattern["American"]))