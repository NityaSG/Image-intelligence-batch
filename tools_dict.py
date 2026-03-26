
fundamental_features=[{
            "type": "function",
            "function": {
                "name": "detect_feature_from_image",
                "description": "extracts relevant features from an Image provided by the user",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "gender": {
                            "type": "string",
                            "enum":["male","female","other"],
                            "description": "the gender of the subject present in the image, if the subject is not a person then assign other"
                        },
                        "footwear":{
                            "type":"string",
                            "description":"describe the footwear in detail if present"
                        },
                        "sunglasses":{
                            "type":"string",
                            "description":"describe the sunglasses in detail if present"
                        },
                        "jewellery":{
                            "type":"string",
                            "description":"describe the jewellery in detail if present"
                        },
                        "watch":{
                            "type":"string",
                            "description":"describe the watch in detail if present"
                        },
                        
                    },
                    "required": ["gender","footwear","watch","jewellery","sunglasses"]
                }
            }
        }]
    



clothes_male=[{
            "type": "function",
            "function": {
                "name": "detect_clothes_present_in_male",
                "description": "tells whether a class of apparel is present in the image or not",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "Kurtas": {
                            "type": "boolean",
                            "description": "if a kurta is present in the image or not"
                        },
                        "Shirts": {
                            "type": "boolean",
                            "description": "if a shirt is present in the image or not"
                        },
                        "Tshirts": {
                            "type": "boolean",
                            "description": "if a tshirt is present in the image or not"
                        },
                        "Jeans": {
                            "type": "boolean",
                            "description": "if a jeans is present in the image or not"
                        },
                        "Bottoms": {
                            "type": "boolean",
                            "description": "if bottom wear is present in the image or not. return true even if its partially visible"
                        },
                        "Blazers/Suit Sets": {
                            "type": "boolean",
                            "description": "if a blazer is present in the image or not"
                        },
                        "Jackets/Outerwear": {
                            "type": "boolean",
                            "description": "if an Outerwear is present in the image or not"
                        },
                        "Overalls": {
                            "type": "boolean",
                            "description": "if an overalls is present in the image or not"
                        },

                        
                    },
                    #"required": ["kurtas","Bottoms"]#,"watch","jewellery","sunglasses"]
                }
            }
        }]


clothes_female=[{
            "type": "function",
            "function": {
                "name": "detect_clothes_present_in_female",
                "description": "tells whether a class of apparel is present in the image or not. for a single apparel, only the most probable should be true. In case of saree, you should consider choli or any blouse present as tops along with saree",
                "parameters": {
                    "type": "object",
                    "properties":{
    "Kurtas": {
        "type": "boolean",
        "description": "if a kurta is present in the image or not"
    },
    "Dresses": {
        "type": "boolean",
        "description": "if a dress is present in the image or not"
     },
    "Tops": {
        "type": "boolean",
        "description": "if a top is present in the image or not"
    },
    "Tshirts": {
        "type": "boolean",
        "description": "if a tshirt is present in the image or not"
    },
    "Jeans": {
        "type": "boolean",
        "description": "if a jeans is present in the image or not"
    },
    "Bottoms": {
        "type": "boolean",
        "description": "if bottom wear is present in the image or not. return true even if its partially visible"
    },
    "Skirts": {
        "type": "boolean",
        "description": "if a skirt is present in the image or not"
    }, 
    "Blazers": {
        "type": "boolean",
        "description": "if a blazer is present in the image or not"
    },
    "Jackets/Outerwear": {
        "type": "boolean",
        "description": "if an Outerwear is present in the image or not"
    },
    "Overalls": {
        "type": "boolean",
        "description": "if an overalls is present in the image or not"
    },
    "Sarees":{
        "type":"boolean",
        "description":"If sarees is present in the image or not"
     }
    # "Dupatta":{
    #     "type":"boolean",
    #     "description":"If the subjects is wearing a dupatta"
    # }
},
                    #"required": ["kurtas","bottoms"]#,"watch","jewellery","sunglasses"]
                }
            }
        }]



level_2_tools=[{
            "type": "function",
            "function": {
                "name": "detect_type_and_features",
                "description": "detects the type and features of an apparel or cloth",
                "parameters": {
                    "type": "object",
                    "properties": {}  
                    },
                    #"required": ["type","features"]#,"watch","jewellery","sunglasses"]
                }
            }
        ]


level_4_tools=[{
            "type": "function",
            "function": {
                "name": "detect_print_and_fabrics",
                "description": "detects the pattern and fabric of an apparel or cloth",
                "parameters": {
                    "type": "object",
                    "properties": {},  
                  #  },
                   # "required": ["pattern_family","pattern_description","Embroidery","Washes","Woven Fabrics"]#,"watch","jewellery","sunglasses"]
                }}
            }
        ]


level_5_tools=[{
            "type": "function",
            "function": {
                "name": "detect_print",
                "description": "detects the pattern of an apparel or cloth",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "pattern":{}
                    },  
                  #  },
                }}
            }
        ]

#print(clothes_female[0]['function']['parameters']['properties']['kurta'])
temp=[{
    'type': 'function',
     'function': 
     {'name': 'detect_type_and_features',
      'description': 'detects the type and features of an apparel or cloth',
       'parameters': {'type': 'object', 'properties': 
       {
        'type': 
            {'type': 'string',
            'enum': ['Angrakh', 'Bandgala', 'Pathani', 'Sherwani', 'Short kurta', 'Straight'],
            'description': 'Type of kurtas in the image'},
        'features': 
            {'Shapes': {'type': 'string', 'enum': ['Boxy fit', 'Oversized fit', 'Regular fit', 'Relaxed fit', 'Slim fit', 'Tailored fit'], 'description': 'Overall shape or silhouette of the garment'}, 'Necklines & collars': {'type': 'string', 'enum': ['Band collar', 'Button down collar', 'Club collar', 'Crew neck', 'Cuban collar', 'Henley neck', 'Knotch collar', 'Mandarin collar', 'Mockneck', 'Point collar', 'Rib collar', 'Sailor collar', 'Scoop neck', 'Shawl collar', 'Spread collar', 'Turtle neck', 'V neck', 'Wing tip collar'], 'description': 'Style of the neckline or collar on the garment'}, 'Placket types': {'type': 'string', 'enum': ['Self', 'Regular', 'Chef', 'Concealed'], 'description': 'Type of placket on the garment (typically for shirts)'}, 'Sleeve Details': {'type': 'string', 'enum': ['Shirt sleeve', 'Raglan sleeve', 'Roll up sleeve', 'Kimono sleeve', 'Bishop sleeve', '3 piece sleeve', 'Short sleeve', 'Long sleeve', '3/4th sleeve', 'Sleeveless'], 'description': 'Style of the sleeves on the garment'}, 'Cuffs': {'type': 'string', 'enum': ['Barrel cuff', 'Banded', 'Buttoned', 'Circular', 'Piping', 'Rib knit', 'Rollup', 'Shirt cuff', 'French cuffs'], 'description': 'Style of the cuffs on the garment'}, 'Hem types': {'type': 'string', 'enum': ['Straight hem', 'Shirttail hem', 'Rounded hem', 'High low hem', 'Asymmetrical hem', 'Scalloped hem', 'Vent hem', 'Notched hem'], 'description': 'Style of the hemline on the garment'}, 'Lengths': {'type': 'string', 'enum': ['Waist length', 'Hip length', 'Above knee length', 'Knee length', 'Below knee length'], 'description': 'Length of the garment'}, 'Pockets': {'type': 'string', 'enum': ['Flap pocket', 'Inseam pocket', 'Kangaroo pocket', 'Patch pocket', 'Sideseam pocket', 'Welt pocket', 'Zipper pocket', 'Pocketless'], 'description': 'Types of pockets present on the garment'}, 'Details': {'type': 'string', 'enum': ['Bib Yoke', 'Gathers', 'Pintucks', 'Pleats', 'Ruching', 'Ruffles', 'Shirring', 'Spacetucks', 'Tie-up', 'Western Yoke'], 'description': 'Additional details or embellishments on the garment'}}}}}}]