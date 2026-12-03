def pest_solution(pest):

    data = {

        "Aphids": {
            "organic": "Spray Neem Oil every 7 days.",
            "chemical": "Imidacloprid 17.8 SL",
            "prevention": "Avoid excessive nitrogen fertilizer."
        },

        "Armyworm": {
            "organic": "Use Bacillus thuringiensis (Bt).",
            "chemical": "Emamectin Benzoate 5 SG",
            "prevention": "Inspect fields regularly."
        },

        "Whitefly": {
            "organic": "Yellow sticky traps.",
            "chemical": "Thiamethoxam 25 WG",
            "prevention": "Remove infected leaves."
        }

    }

    return data.get(pest)