def get_schemes(state):

    data = {
        "West Bengal": [
            "Krishak Bandhu",
            "Bangla Shasya Bima",
            "PM-KISAN"
        ],
        "Odisha": [
            "KALIA Scheme",
            "PM-KISAN"
        ],
        "Bihar": [
            "Bihar Diesel Subsidy",
            "PM-KISAN"
        ],
        "Assam": [
            "Assam Agribusiness Scheme",
            "PM-KISAN"
        ]
    }

    return data.get(state, ["No schemes available."])