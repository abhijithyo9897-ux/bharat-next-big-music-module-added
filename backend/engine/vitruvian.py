PHI = 1.61803398875

def generate_vitruvian_structure(base_length: float, num_sections: int = 4) -> list:
    """
    Applies the Golden Ratio to determine rhythmic structures and phrase lengths.
    L_n = L_{n-1} * phi
    """
    sections = []
    current_length = base_length
    for _ in range(num_sections):
        sections.append(current_length)
        current_length = current_length * PHI
        
    return sections
