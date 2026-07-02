import numpy as np

# Standard 12-tone equal temperament frequencies (approx)
STANDARD_12_TONE = {
    "C": 261.63, "C#": 277.18, "D": 293.66, "D#": 311.13,
    "E": 329.63, "F": 349.23, "F#": 369.99, "G": 392.00,
    "G#": 415.30, "A": 440.00, "A#": 466.16, "B": 493.88
}

# Microtonal Shrutis mapping (simplified for algorithmic ingestion)
SHRUTI_MULTIPLIERS = [1.0, 1.0535, 1.1111, 1.1852, 1.25, 1.3333, 1.4062, 1.5, 1.5802, 1.6667, 1.7778, 1.875]

# Electronic Instrument Library (Base frequency and spectral shape)
ELECTRONIC_LIBRARY = {
    "808_Sub_Bass": {"freq": 40.0, "waveform": "sine_saturated", "decay": "long"},
    "TR_909_Kick": {"freq": 55.0, "waveform": "sine_pitch_envelope", "decay": "short"},
    "Moog_Synth": {"freq": 110.0, "waveform": "sawtooth", "filter": "low_pass"}
}

def generate_four_liner_matrix(base_freq: float = 261.63):
    """
    Maps standard 12-tone equal temperament alongside the microtones (Shrutis).
    Creates a continuous matrix - the Four-Liner.
    """
    matrix = []
    for m in SHRUTI_MULTIPLIERS:
        matrix.append(base_freq * m)
    return matrix

def generate_synthetic_stem(freq: float, sample_rate: int = 48000, duration: float = 1.0, waveform: str = "sine", instrument_profile: str = None):
    """
    Generates synthetic waveform for testing the routing matrix.
    If instrument_profile is provided, overrides raw parameters to simulate the specific instrument.
    """
    if instrument_profile and instrument_profile in ELECTRONIC_LIBRARY:
        profile = ELECTRONIC_LIBRARY[instrument_profile]
        freq = profile["freq"]
        waveform = profile["waveform"]

    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    
    if waveform == "sine":
        audio = np.sin(2 * np.pi * freq * t)
    elif waveform == "square":
        audio = np.sign(np.sin(2 * np.pi * freq * t))
    elif waveform == "sawtooth":
        audio = 2 * (t * freq - np.floor(0.5 + t * freq))
    elif waveform == "sine_saturated":
        # 808 style subtle saturation
        raw_sine = np.sin(2 * np.pi * freq * t)
        audio = np.tanh(raw_sine * 2.0)
    elif waveform == "sine_pitch_envelope":
        # 909 style punchy kick
        pitch_env = np.exp(-t * 15.0)
        audio = np.sin(2 * np.pi * freq * (1.0 + 3.0 * pitch_env) * t) * np.exp(-t * 5.0)
    else:
        audio = np.sin(2 * np.pi * freq * t)
    
    # Apply fade in/out to prevent clicks
    fade = int(sample_rate * 0.05)
    if len(audio) > fade * 2:
        audio[:fade] *= np.linspace(0, 1, fade)
        audio[-fade:] *= np.linspace(1, 0, fade)
        
    return audio.tolist()
