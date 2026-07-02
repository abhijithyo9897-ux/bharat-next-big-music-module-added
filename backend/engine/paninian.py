import random

# A simplified representation of Paninian syntax rules for Swaras

# Raga Yaman: Kalyan Thaat, all notes natural except Teevra Ma
RAGA_YAMAN_VALENCY = {
    "Ni(low)": ["Re", "Ga"],
    "Sa": ["Re", "Ga", "Pa"],
    "Re": ["Ga", "Ma(teevra)", "Sa", "Ni(low)"],
    "Ga": ["Ma(teevra)", "Pa", "Re"],
    "Ma(teevra)": ["Pa", "Dha", "Ga"],
    "Pa": ["Dha", "Ni", "Ma(teevra)"],
    "Dha": ["Ni", "Sa(high)", "Pa"],
    "Ni": ["Sa(high)", "Re(high)", "Dha"],
    "Sa(high)": ["Ni", "Dha"]
}

# Raga Bhairavi: Bhairavi Thaat, uses Komal (flat) Re, Ga, Dha, Ni
RAGA_BHAIRAVI_VALENCY = {
    "Sa": ["Re(komal)", "Ga(komal)", "Ma"],
    "Re(komal)": ["Sa", "Ga(komal)"],
    "Ga(komal)": ["Ma", "Re(komal)", "Sa"],
    "Ma": ["Pa", "Ga(komal)"],
    "Pa": ["Dha(komal)", "Ma"],
    "Dha(komal)": ["Ni(komal)", "Pa"],
    "Ni(komal)": ["Sa(high)", "Dha(komal)"],
    "Sa(high)": ["Ni(komal)"]
}

RAGA_LIBRARY = {
    "Yaman": RAGA_YAMAN_VALENCY,
    "Bhairavi": RAGA_BHAIRAVI_VALENCY,
    "Default": {
        "Sa": ["Re", "Ga", "Ma", "Pa"],
        "Re": ["Ga", "Ma", "Sa"],
        "Ga": ["Ma", "Pa", "Re"],
        "Ma": ["Pa", "Dha", "Ga"],
        "Pa": ["Dha", "Ni", "Ma"],
        "Dha": ["Ni", "Sa", "Pa"],
        "Ni": ["Sa", "Re", "Dha"]
    }
}

def generate_swara_sequence(seed: int, length: int = 16, raga_name: str = "Default") -> list:
    """
    Applies strict transition probabilities to generate syntactically valid Swara sequences for a specific Raga.
    """
    random.seed(seed)
    current_swara = "Sa" # Always start on tonic
    sequence = [current_swara]
    
    valency_rules = RAGA_LIBRARY.get(raga_name, RAGA_LIBRARY["Default"])
    
    for _ in range(length - 1):
        possible_next = valency_rules.get(current_swara, ["Sa"]) # Fallback to Sa if stuck
        # Simulate probabilistic selection based on harmonic stability
        current_swara = random.choice(possible_next)
        sequence.append(current_swara)
        
    return sequence
