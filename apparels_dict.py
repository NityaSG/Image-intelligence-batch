men_apparels={
    "Kurtas": {
    "type": "string",
    "enum": [
        "Angrakh",
        "Pathani",
        "Straight",
        "Draped Kurta",
        "Kalidhar Kurta",
        "Shirt Kurta"
    ],
    "description": "Type of kurtas in the image"
    },
            "Shirts": {
                     "type": "string",
                 "enum": [
        "Button Down + Dress",

        "Crew",
        "Tuxedo",
        "Utility",
        "Wrap + Yukata"
    ],
    "description": "Type of shirts in the image"
    },
    "Tshirts": {
        "type": "string",
        "enum": [
            "Crew",
            "Henley",
            "Polo",
            "Tank"
            ],
        "description": "Type of t-shirts in the image"
    },
    "Blazers/Suit Sets": {
        "type": "string",
        "enum": [
            "Sports blazer",
            "Tuxedo blazer",
            "Sherwani",
            "Bandgala",
            "Bandi",
            "Single-breasted blazer",
            "Double-breasted blazer",
            "Jodhpuri suit sets",
            "None"
            ],
        "description": "Type of Blazer in the image"
    },
    "Jeans": {
        "type": "string",
        "enum": [
            "Bell Bottoms",
            "Bootcut",
            "Cargo",
            "Straight",
            "Tapered",
            "Jodhpurs",
            "Joggers",
            "Wide leg + Flare",
            "None"
        ],
        "description": "Type of jeans in the image"
    },

    "Bottoms": {
        "type": "string",
        "enum": [
            "Cargo pants + Utility trousers",
            "Chinos",
            "Chudidar",
            "Cigarette pants",
            "Cowl pants",
            "Dhoti + Lungi",
            "Dhoti pants",
            "(Tailored pants) + Khakis",
            "Harem pants",
            "Joggers + Sweatpants",
            "Patiala",
            "Salwar + Aligarh + Jodhpuri + Pathani salwar",
            "Straight pants",
            "Trackpants",
            "Boxer shorts",
            "Cargo shorts",
            "Shorts + Chino",
            "Jodhpurs",
            "Pegged pants",
            "Wide leg pants",
            "Bermuda shorts",
            "Capris",
            "Bootcut",
            "Bell bottoms",
            "None"
        ],
        "description": "Type of bottoms in the image"
        },

    "Jackets/Outerwear": {
        "type": "string",
        "enum": [
            "Anorak",
            "Biker",
            "Bomber jacket",
            "Cardigan",
            "Single breasted jacket",
            "Double breasted jacket",
            "Duffel jacket",
            "Field jacket",
            "Gilet",
            "Hoodies",
            "Jerkin",
           # "Leather jacket",
            "Macintosh",
            "Parka",
            "Peacoat",
            "Puffer",
            "Raincoat jacket",
            "Shearling jacket",
            "Sweater",
          #  "Sherwani",
            "Sweatshirt",
            "Track jacket",
            "Trenchcoat",
            "Trucker jacket",
            "Tuxedo",
            "Varsity jacket",
            "Windbreaker",
            "Shacket",
          #  "Bandhgala",
          #  "Bandi",
            "None"
        ],
        "description": "Type of jackets or outerwear in the image"
    },

    "Overalls": {
        "type": "string",
        "enum": [
            "Dungaree",
            "Jumpsuit",
            "Wrap"
        ],
        "description": "Type of overall in the image"
    }
}


women_apparel = {
    "Kurtas": {
        "type": "string",
        "enum": [
            "Abha Kurta + Pakistani Kurta",
            "A-Line kurta",
            "Anarkali Kurta + Princess Kurta",
            "Angrakha",
            "Cape kurta",
            "Column + Straight cut Kurta",
            "Highlow kurta",
            "Kaftan kurta",
            "Kalidar Kurta",
            "Shirt kurta",
            "Tiered kurta",
            "Wrap Kurta",
            "Draped kurta",
            "None"

        ],
        "description": "Type of kurtas in the image"
    },
    "Dresses": {
        "type": "string",
        "enum": [
            # "A-Line dress",
            "Apron dress",
            "Babydoll dress",
            "Ball gown dress",
            "Balloon dress",
            "Blazer dress",
            "Bodycon",
            "Camisole dress + Slip dress",
            "Corset dress",
            "Empire waist dress",
            "Maxi dress",
            "Mermaid dress",
            "Polo dress",
            "Shift dress",
            "Skater dress",
            "Tshirt dress",
            "Wrap dress",
            "Bouffont",
            "Blouson",
            "Peasant",
            "Drop Waist",
            "Tiered Dress",
            "Cape",
            "Sheath",
            # "Tent",
            "Kaftan",
            "None"
        ],
        "description": "Type of dresses in the image"
    },
    "Tops": {
        "type": "string",
        "enum": [
            "Blouson + Blouse",
            "Bodysuit",
            "Bralette",
            "Camisole",
            "Apron",
            "Corset",
            "Peplum",
            "Shirt + button-up",
            #"Tank",
            "Tunic",
            "Vest",
            "Wrap",
            "Choli",
            "Kaftan",
            "Peasant",
            "Cape",
            "None"
        ],
        "description": "Type of tops in the image"
    },
    "Tshirts": {
        "type": "string",
        "enum": [
            "Bodysuit",
            "Crew",
            "Henley",
            "Polo",
            "Tank",
            "Tube + Bandeau",
            "None"
        ],
        "description": "Type of t-shirts in the image"
    },
    "Jeans": {
        "type": "string",
        "enum": [
            # "Baggy",
            "Bell Bottoms",
            "Bootcut",
            "Cargo",
            "Straight",
            "Tapered",
            "Wide leg + Flare",
            "Jodhpurs",
            "Joggers",
            "None"
        ],
        "description": "Type of jeans in the image"
    },
    "Bottoms": {
        "type": "string",
        "enum": [
            "Capri + Pedal pushers",
            "Cargo pants",
            "Chudidhar pants",
            "Cigarette pants + Pencil Trousers",
            "Draped Pants + Gaucho dhoti pants",
            "Harem pants",
            "Joggers",
            "Leggings",
            # "Palazzo",
            "Patiala",
            "Pyjamas",
            "Salwar",
            "Sharara",
            "Shorts",
            "Straight pants",
            "Slacks + Pleated pants",
            "Track pants",
            "Dhoti pants",
            "Gharara",
            "Jodhpurs",
            "Pegged",
            "Wide leg",
            "Bermudas",
            "Boxer",
            "Culottes",
            "Hot pants",
            "Bootcut",
            "Bell bottoms",
            "None"
        ],
        "description": "Type of bottoms in the image"
    },
    "Skirts": {
        "type": "string",
        "enum": [
            "A-line skirt",
            "Antariya",
            "Pleated",
            # "Buttoned skirt",
            "Umbrella",
            "Draped skirt",
            "Godet skirt",
            "Handkerchief skirt",
            "Mermaid + Trumpet",
            "Pencil + Sheath",
            "Tiered + Layered",
            "Tulip skirt",
            "Lehenga + Gaghra",
            "Wrap + Sarong",
            "Ballgown",
            "None"
        ],
        "description": "Type of skirts in the image"
    },
    "Blazers": {
        "type": "string",
        "enum": [
            "Tuxedo blazer",
            "Single breasted blazer",
            "Double breasted blazer",
            "None"
        ],
        "description": "Type of blazers in the image"
    },
    "Jackets/Outerwear": {
        "type": "string",
        "enum": [
            "Biker jacket",
            "Bolero",
            "Bomber",
            "Capes",
            "Cardigan",
            "Cropped jacket",
            "Gilet",
            "Hoodie",
            "Jerkin",
            "Parkas",
            "Pea coat",
            "Poncho",
            "Puffer jacket",
            "Raincoat jacket",
            "Shearling jacket",
            "Shrugs",
            "Sweater",
            "Sweatshirt",
            "Track jacket",
            "Trench coat",
            "Trucker jacket",
            "Varsity jacket",
            "Waterfall shrug",
            "Wrap Jacket",
            "Windbreaker",
            "Single breasted jacket",
            "Double breasted jacket",
            "None"
        ],
        "description": "Type of jackets/outerwear in the image"
    },
    "Overalls": {
        "type": "string",
        "enum": [
            "Dungaree",
            "Jumpsuit",
            "Romper",
            "Wrap",
            "None"
        ],
        "description": "Type of overalls in the image"
    },
    "Sarees": {
        "type":"string",
        "enum":[
        "Saree",
        "Half saree",
        "Mermaid saree",
        "Ruffled",
        "Nauvari",
        "Dhoti saree",
        "Pant saree + Palazzo",
        "None"],
        "description":"Type of Saree in the image"
    }
}

women_top_wear = {
    "Fit": {
        "type": "string",
        "enum": [
            "Fit and Flare",  # Consider "Fit & Flare" if space is a concern
            "Boxy",
            "Regular",
            "Skinny",
            "Slim",
            "None"
        ],
        "description": "Overall shape or silhouette of the garment"
    },
    "Necklines & collars": {
        "type": "string",
        "enum": [
            "Asymmetric",
            "Band collar + Mandarin collar",
            "Boat neck",
            "Bucket V",  # Consider "Bucke
            "Cowl neck",
            "Crew neck",
            "Cuban collar",
            "Grecian",
            "Halter",
            "High + Jewel",
            "Illusion",
            "Keyhole",
            "Knotch collar + Lapel collar",
            "Off shoulder",
            "Peterpan collar",
            "Plunge neck + Deep V",
            "Point collar",
            "Polo",
            "Queen Anne",
            "Regular V",
            "Roll collar",
            "Round",
            "Scoop",
            "Shawl collar",
            "Shirt collar + Spread collar",
            "Split",
            "Square",
            "Surplice",
            "Sweetheart",
            "Turtle",
            "None",
            "Wide V",  # Consider "Wide V-neck" for clarity
            "Regular V",
            "Hooded",
            "Kimono"
        ],
        "description": "Style of the neckline or collar on the garment"
    },
    "Sleeve types": {
        "type": "string",
        "enum": [
            "Batwing",
            "Bell",
            "Bishop",
            "Butterfly",
            "Cap",
            "Cowl",
            "Drop shoulder",
            "Dupatta sleeve", 
            "Flare",
            "Juliet",
            "Kimono",
            "Lantern",
            "Layered",
            "Leg-o-mutton",
            "Magyar",
            "Peasant",
            "Petal",
            "Poet's",  # Consider "Poets" if strict formatting is required
            "Puff",
            "Raglan",
            "Shirt + Cuffed sleeve",
            "Short sleeve",
            "Long sleeve",
            "3/4th sleeve",  # Consider "3/4 Sleeve" for consistency
            "Sleeveless",
            "Dolman",
            "Spaghetti strap",
            "Cold shoulder",
            "Cape Sleeve",
            "None"
        ],
        "description": "Style of the sleeves on the garment"
    },
    "Cuffs": {
        "type": "string",
        "enum": [
            "Circular",
            "Fringe",
            "Piping",
            "Rib knit",  # Consider "Rib Knit" for consistency
            "Rollup",  # Consider "Roll-up" for consistency
            "Ruffle",
            "Shirt cuff + Banded + Buttoned",
            "None"
        ],
        "description": "Style of the cuffs on the garment"
    },
    "Hem types": {
        "type": "string",
        "enum": [
            "Angular",
            "Asymmetrical",
            "Handkerchief",
            "High Low",  # Consider "High-Low" for consistency
            "Scalloped",
            "Straight",
            "Tail",
            "Tiered",
            "Apple cut",
            "None"
        ],
        "description": "Style of the hemline on the garment"
    },
    "Lengths": {
        "type": "string",
        "enum": [
            "Crop",
            "Ankle",
            "Calf",
            "Floor",
            "Hip",
            "Knee",
            "Thigh",
            "Waist",
            "None"
        ],
        "description": "Length of the garment"
    },
    "Pockets": {
        "type": "string",
        "enum": [
            "Flap pocket",
            "Inseam pocket",
            "Kangaroo pocket",
            "Patch pocket",
            "Sideseam pocket", 
            "Welt pocket",
            "Zipper pocket",
            "None"
        ],
        "description": "Types of pockets present on the garment"
    },
    "Details": {
        "type": "string",
        "enum": [
            "Bib Yoke",  # Consider "Bib yoke" for consistency
            "Gathers",
            "Pintucks",
            "Pleats",
            "Ruching",
            "Ruffles",
            "Shirring",
            "Spacetucks", 
            "Tie-up",
            "None",
            "Western Yoke",  # Consider "Western yoke" for consistency
            "Tassels",
            "Lace",
            "Pompoms",
            "Fringes",
            "Tab/Epaulette",
            "Smocking",
            "Piping",
            "Backless",
            "Belted",
            "Racerback",
            "Cutout"

        ],
        "description": "Additional details or embellishments on the garment"
    },
    "Placket types":{
        "type":"string",
        "enum":["Self","Regular","Chef","Concealed","Zipper","None"],
        "description":"type of placket in the garment"
    }
}


men_top_wear = {
    "Shapes": {
        "type": "string",
        "enum": [
            "Boxy fit + Oversized + Relaxed", 
#            "Oversized",
            "Regular",
 #           "Relaxed",
            "Slim fit + Tailored fit",
            #"Tailored",
            "Skinny",
            "Fit and Flare",  # Consider "Fit & Flare" if space is a concern
            "None"
        ],
        "description": "Overall shape or silhouette of the garment"
    },
    "Necklines & collars": {
        "type": "string",
        "enum": [
            "Band collar + Mandarin collar",
            "Shirt collar",  # Consider "Button-down" if space is a concern
            "Club collar",
            "Crew neck",
            "Cuban collar",
            "Henley neck",
            "Knotch collar",  # Consider "Notch collar" for consistency
            #"Mandarin collar",
            #"Mockneck",
            "Point collar",
            "Rib collar",
            "Sailor collar",
            "Scoop neck",
            "Shawl collar",
            "Shirt collar",
            "Turtle neck + Mock neck",
            "V neck", 
            "Wing tip collar",
            "Hooded",
            "kimono"
            "None" 
        ],
        "description": "Style of the neckline or collar on the garment"
    },
    "Placket types": {
        "type": "string",
        "enum": [
            "Self", 
            "Regular",
            "Chef",
            "Concealed",
            "Zipper",
            "Potli buttons",
            "None"
        ],
        "description": "Type of placket on the garment (typically for shirts)"
    },
    "Sleeve Details": {
        "type": "string",
        "enum": [
            "Shirt sleeve",
            "Raglan sleeve",
            "Roll up sleeve", 
            "Kimono sleeve",
            "Bishop sleeve",
            "3 piece sleeve", # Consider "3-piece sleeve" for consistency
            "Short sleeve",
            "Long sleeve",
            "3/4th sleeve",  
            "Sleeveless",
            "None"
        ],
        "description": "Style of the sleeves on the garment"
    },
    "Cuffs": {
        "type": "string",
        "enum": [
            "Piping",
            "Rib knit",  # Consider "Rib Knit" for consistency
            "Rollup",   # Consider "Roll-up" for consistency
            "Shirt cuff + Buttoned + Banded",
            "French cuffs",
            "None"
        ],
        "description": "Style of the cuffs on the garment"
    },
    "Hem types": {
        "type": "string",
        "enum": [
            "Straight hem",
            "Shirttail hem", 
            "Rounded hem",
            "High low hem", 
            "Asymmetrical hem",
            "Scalloped hem",
            "Vent hem",
            "Notched hem",
            "Apple cut",
            "None"
        ],
        "description": "Style of the hemline on the garment"
    },
    "Lengths": {
        "type": "string",
        "enum": [
            "Crop",
            "Ankle",
            "Calf",
            "Floor",
            "Hip",
            "Knee",
            "Thigh",
            "Waist",
            "None"
        ],
        "description": "Length of the garment"
    },
    "Pockets": {
        "type": "string",
        "enum": [
            "Flap pocket",
          #  "Inseam pocket",
            "Kangaroo pocket",
            "Patch pocket",
            "Sideseam pocket", 
            "Welt pocket",
            "Zipper pocket",
          #  "Pocketless",
            "None" 
        ],
        "description": "Types of pockets present on the garment"
    },
    "Details": {
        "type": "string",
        "enum": [
            "Bib Yoke", # Consider "Bib yoke" for consistency
            "Gathers",
            "Pintucks",
            "Pleats",
            "Ruching",
            "Ruffles",
            "Shirring",
            "Spacetucks", 
            "Tie-up",
            "Western Yoke",  # Consider "Western yoke" for consistency
            "None",
            "Tassels",
            "Lace",
            "Pompoms",
            "Fringes",
            "Tab/Epaulette",
            "Smocking",
            "Piping",
            "Belted",
            "Cutout",
            "None"
        ],
        "description": "Additional details or embellishments on the garment"
    }

}


women_bottom_wear_pants = {
    "Shapes": {
        "type": "string",
        "enum": [
            "Baggy",
            "Skinny",
            "Slim",
            "Regular",
            "None"
        ],
        "description": "Overall shape or silhouette of the pants" 
    },
    "Lengths": {
        "type": "string",
        "enum": [
            "Ankle length",
            "Floor",
            "Knee",
            "Calf",
            "Mini",
            "Micro",
            "Full length",
            "None"
        ],
        "description": "Length of the pants"
    },
    "Hem types": {
        "type": "string",
        "enum": [
            "Angular",
            "Asymmetrical",
            "Handkerchief",
            "High Low",  # Consider "High-Low" for consistency
            "Notch hem",
            "Raw hem",
            "Scalloped",
            "Straight",
            "Tail",
            "Tiered",
            "Elasticated hem",
            "Rolled hem",
            "None"
        ],
        "description": "Style of the hemline on the pants"
    },
    "Waistband": {
        "type": "string",
        "enum": [
            "Belt waistband",
            "Clean waistband",
            "Drawstring waistband", 
            "Elastic waistband",
            "Fixed waistband",
            "High waistband",
            "Low waistband",
            "Paperbag waistband",
            "None" 
        ],
        "description": "Type of waistband on the pants"
    },
    "Pockets": {
        "type": "string",
        "enum": [
            "Box pleat flap",  
            "Cargo pocket",
            "Coin pocket",
            "Flap pocket",
            "Inverted pleat", 
            "Patch pocket",
            "Welt pocket",
            "Welt pocket with button", 
            "Welt pocket with flap", 
            "Welt pocket with zipper",
            "Slant pocket",
            "Round pocket",
            "None"
        ],
        "description": "Types of pockets on the pants"
    },
    "Details": {
        "type": "string",
        "enum": ["Gathers",
                 "Pintucks",
                 "Pleats",
                 "Ruching",
                 "Ruffles",
                 "Shirring",
                 "Spacetucks",
                 "Tie-up",
                 "Tassels",
                 "Lace",
                 "Pompoms",
                 "Fringes",
                 "Smocking",
                 "Piping",
                 "Belted","None"],
        "description": "Additional details or embellishments on the pants"
    }

}

men_bottom_wear = {
    "Shapes": {
        "type": "string",
        "enum": [
            "Baggy",
            "Skinny",
            "Regular",
            "Slim",  # Consistent hyphenation
            "None"
        ],
        "description": "Overall shape or silhouette of the pants"
    },
    "Lengths": {
        "type": "string",
        "enum": [
            "Ankle length",
            "Floor",
            "Calf",
            "Knee",
            "Mini",
            "Full length",
            "None"
        ],
        "description": "Length of the pants"
    },
    "Hem types": {
        "type": "string",
        "enum": [
            "Cuffed",
            "Curved hem",
            "Notch hem",
            "Raw hem",
            "Scallop hem",  # Consistent naming with other attributes
            "Straight",
            "Elasticated hem",
            "Rolled hem",
            "None"
        ],
        "description": "Style of the hemline on the pants"
    },
    "Waistband": {
        "type": "string",
        "enum": [
            "Belt waistband",
            "Clean waistband",
            "Drawstring waistband",
            "Elastic waistband",
            "Fixed waistband",
            "High waistband",
            "Low waistband",
            "None"
        ],
        "description": "Type of waistband on the pants"
    },
    "Pockets": {
        "type": "string",
        "enum": [
            "Box pleat flap", 
            "Cargo pocket",
            "Coin pocket",  # Consistent capitalization
            "Flap pocket",
            "Inverted pleat",
            "Patch pocket",
            "Saddle pocket",
            "Safari pocket",
            "Slide pocket",
            "Welt pocket",
            "Welt pocket with button",
            "Welt pocket with flap",
            "Welt pocket with zipper",
            "Pocketless",
            "Slant pocket",
            "Round pocket",
            "None"
        ],
        "description": "Types of pockets on the pants"
    },
    "Details": {
        "type": "string",
        "enum": [
            "Gathers",
            "Pintucks",
            "Pleats",
            "Ruching",
            "Ruffles",
            "Shirring",
            "Spacetucks",
            "Tie-up",
            "Tassels",
            "Lace",
            "Pompoms",
            "Fringes",
            "Smocking",
            "Piping",
            "Belted",
            "None"
        ],
        "description": "Additional details or embellishments on the pants"
    }
}


women_bottom_wear_skirts = {
    "Fit": {
        "type": "string",
        "enum": ["Skinny", "Slim", "Fit and Flare", "Regular", "None"],
        "description": "Overall shape or silhouette of the skirt"
    },
    "Hem length": {  # "Hem length" is more common than "Hem Length" 
        "type": "string",
        "enum": [  
            "Maxi",
            "Midi",
            "Mini",
            "None"
        ],
        "description": "Length of the skirt's hemline"
    },
    "Hem types": {
        "type": "string",
        "enum": [
            "Angular",
            "Asymmetrical",
            "Handkerchief",
            "High Low",
            "Notch Hem",
            "Raw Hem",
            "Scalloped",
            "Straight",
            "Tail",
            "Tiered",
            "Train",
            "None"
        ],
        "description": "Style of the hemline on the skirt"
    },
    "Waistband": {
        "type": "string",
        "enum": [
            "Belt waistband",
            "Clean waistband",
            "Drawstring waistband",
            "Elastic waistband",
            "Fixed waistband",
            "High waistband",
            "Low waistband",
            "Paperbag waistband",
            "None"
        ],
        "description": "Type of waistband on the skirt"
    },
    "Pockets": {
        "type": "string",
        "enum": [
            "Box pleat flap",
            "Cargo pocket",
            "Coin pocket",
            "Flap pocket",
            "Inverted pleat",
            "Patch pocket",
            "Welt pocket",
            "Welt pocket with button",
            "Welt pocket with flap",
            "Welt pocket with zipper",
            "Slant pocket",
            "Round pocket",
            "None"
        ],
        "description": "Types of pockets on the skirt"
    },
    "Details": {
        "type": "string",
        "enum": [
            "Gathers",
            "Pintucks",
            "Pleats",
            "Ruching",
            "Ruffles",
            "Shirring",
            "Spacetucks",
            "Tie-up",
            "Tassels",
            "Lace",
            "Pompoms",
            "Fringes",
            "Smocking",
            "Piping",
            "Belted",
            "None"
        ],
        "description": "Additional details or embellishments on the skirt"
}
}


def get_apparel_types(gender,apparel):
    if gender=="male":
        return {"type":men_apparels[apparel]}
    if gender=="female":
        return {"type":women_apparel[apparel]}


def get_apparel_features(gender,apparel):
    if gender=="male":
        if apparel in ["Kurtas", "Tshirts", "Shirts", "Blazers", "Jackets/Outerwear","Blazers/Suit Sets"]:
            return men_top_wear
        if apparel== "Overalls":
            return men_top_wear
        if apparel in ["Jeans","Bottoms"]:
            return men_bottom_wear

    if gender=="female":
        if apparel in ["Kurtas","Dresses","Overalls","Sarees"]:
            return women_top_wear
        if apparel in ["Tops","Tshitrs","Blazers","Jackets/Outerwear","Blazers/Suit Sets"]:
            return women_top_wear
        if apparel in ["Jeans","Bottoms"]:
            return women_bottom_wear_pants
        if apparel=="Skirts":
            return women_bottom_wear_skirts



def build_master_options():
    """
    Builds a single dictionary (MASTER_OPTIONS) with
    attribute -> list of possible enum values.
    """

    MASTER_OPTIONS = {}

    # 1) Combine all "apparel type" enumerations:
    #    men_apparels and women_apparel each have keys like "Kurtas", "Shirts"...
    #    We'll flatten them out so that MASTER_OPTIONS["Kurtas"] = [...]
    for apparel_name, data in men_apparels.items():
        MASTER_OPTIONS[apparel_name] = data["enum"]

    for apparel_name, data in women_apparel.items():
        # If both men & women have the same apparel (e.g. 'Kurtas'), you might want to merge or keep separate
        if apparel_name in MASTER_OPTIONS:
            # Merge both enumerations (deduplicate if needed)
            combined = list(set(MASTER_OPTIONS[apparel_name] + data["enum"]))
            MASTER_OPTIONS[apparel_name] = sorted(combined)
        else:
            MASTER_OPTIONS[apparel_name] = data["enum"]

    # 2) Combine all top-wear, bottom-wear attributes, etc. for men and women
    #    For instance, men_top_wear has keys: "Shapes", "Necklines & collars", ...
    #    We'll flatten them out so that MASTER_OPTIONS["Shapes"] = [...]
    #    or MASTER_OPTIONS["Necklines & collars"] = [...]

    # ---- MEN ----
    for attr_name, data in men_top_wear.items():
        MASTER_OPTIONS.setdefault(attr_name, [])
        MASTER_OPTIONS[attr_name] = list(set(MASTER_OPTIONS[attr_name] + data["enum"]))

    for attr_name, data in men_bottom_wear.items():
        MASTER_OPTIONS.setdefault(attr_name, [])
        MASTER_OPTIONS[attr_name] = list(set(MASTER_OPTIONS[attr_name] + data["enum"]))

    # ---- WOMEN ----
    for attr_name, data in women_top_wear.items():
        MASTER_OPTIONS.setdefault(attr_name, [])
        MASTER_OPTIONS[attr_name] = list(set(MASTER_OPTIONS[attr_name] + data["enum"]))

    for attr_name, data in women_bottom_wear_pants.items():
        MASTER_OPTIONS.setdefault(attr_name, [])
        MASTER_OPTIONS[attr_name] = list(set(MASTER_OPTIONS[attr_name] + data["enum"]))

    # women_bottom_wear_skirts has keys like "Shapes", "Hem length", etc.
    for attr_name, data in women_bottom_wear_skirts.items():
        MASTER_OPTIONS.setdefault(attr_name, [])
        MASTER_OPTIONS[attr_name] = list(set(MASTER_OPTIONS[attr_name] + data["enum"]))

    # 3) Sort each list of enum values for neatness
    for k, v in MASTER_OPTIONS.items():
        MASTER_OPTIONS[k] = sorted(set(v))

    return MASTER_OPTIONS