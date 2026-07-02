import time
from .paninian import generate_swara_sequence
from .vitruvian import generate_vitruvian_structure
from .eq_router import dynamic_eq_router, calculate_3_band_downmix
from .four_liner import generate_synthetic_stem
from .cryptography import generate_cryptographic_hash, volatile_memory_assembly, inject_psychoacoustic_hash
from .schema import create_catalog_block, generate_action_ledger_entry

def execute_master_formula(seed: str, duration_minutes: float, public_key: str):
    """
    Executes the Master Equation (Least Precision Formula).
    M(t) = sum( P(S_i) * Phi(t_i) ) x F^-1(H_eq)
    """
    seed_int = sum(ord(c) for c in seed)
    
    # 1. P(S_i): Paninian Algorithm (Now using specific Raga Yaman)
    swara_seq = generate_swara_sequence(seed_int, length=8, raga_name="Yaman")
    
    # 2. Phi(t_i): Vitruvian Engine
    vitruvian_props = generate_vitruvian_structure(base_length=1.0, num_sections=4)
    
    # 3. Simulate Data Ingestion & Calibration (Universal Four-Liner)
    # SWARA to Frequency Map (C Root = 261.63Hz)
    swara_freqs = {
        "Sa": 261.63, "Re(komal)": 277.18, "Re": 293.66, "Ga(komal)": 311.13,
        "Ga": 329.63, "Ma": 349.23, "Ma(teevra)": 369.99, "Pa": 392.00,
        "Dha(komal)": 415.30, "Dha": 440.00, "Ni(komal)": 466.16, "Ni": 493.88,
        "Sa(high)": 523.25, "Re(high)": 587.33, "Ni(low)": 246.94
    }

    note_duration = 0.5 
    swara_audio = []
    edm_audio = []
    
    for swara in swara_seq:
        freq = swara_freqs.get(swara, 261.63)
        swara_audio.extend(generate_synthetic_stem(freq, duration=note_duration, waveform="sine"))
        edm_audio.extend(generate_synthetic_stem(0.0, duration=note_duration, instrument_profile="808_Sub_Bass"))
        
    # 4. F^-1(H_eq): Dynamic Multi-Band Collision & Allocation Matrix (FFT processing)
    mixed_audio, gain_mask = dynamic_eq_router(swara_audio, edm_audio)
    
    # 5. The 3-Band Translation
    downmix_3_band = calculate_3_band_downmix(gain_mask)
    
    # 6. Cryptographic Ledger Integration
    timestamp = time.time()
    crypto_hash = generate_cryptographic_hash(seed, swara_seq, timestamp, public_key)
    
    # Simulate Psychoacoustic Hash Injection
    watermarked_mix = inject_psychoacoustic_hash(mixed_audio, crypto_hash)
    
    # Action Ledger
    action_ledger = [
        generate_action_ledger_entry(vitruvian_props[0], np_mean(gain_mask), "10-band JBL Profile"),
        generate_action_ledger_entry(vitruvian_props[1], downmix_3_band["Low"], "3-band Bose Profile")
    ]
    
    # Write to WAV file
    import os
    import scipy.io.wavfile as wavfile
    import numpy as np
    
    static_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")
    os.makedirs(static_dir, exist_ok=True)
    file_name = f"{crypto_hash[:10]}.wav"
    file_path = os.path.join(static_dir, file_name)
    
    # Normalize and convert to int16
    audio_data = np.array(watermarked_mix)
    if np.max(np.abs(audio_data)) > 0:
        audio_data = np.int16(audio_data / np.max(np.abs(audio_data)) * 32767)
    else:
        audio_data = np.int16(audio_data)
    wavfile.write(file_path, 48000, audio_data)
    
    audio_url = f"http://localhost:8000/static/{file_name}"

    # Master Schema Output
    catalog_block = create_catalog_block(
        seed, swara_seq, vitruvian_props, action_ledger, crypto_hash,
        raga_name="Yaman", instrument_name="808_Sub_Bass"
    )
    
    return {
        "catalog_block": catalog_block,
        "audio_sample": watermarked_mix[:100], # Keep for backward compatibility
        "audio_url": audio_url
    }

def np_mean(arr):
    import numpy as np
    return float(np.mean(arr))
