import numpy as np
import scipy.fft as fft

def dynamic_eq_router(swara_buffer, edm_buffer, sample_rate=48000, n_fft=2048):
    """
    Analyzes audio buffers for frequency collisions and ducks the EDM stem
    to preserve the Swara based on mathematical priority weighting.
    """
    # Ensure inputs are numpy arrays
    swara_buffer = np.array(swara_buffer)
    edm_buffer = np.array(edm_buffer)

    # 1. Windowing (Hanning) to prevent spectral leakage
    window = np.hanning(len(swara_buffer))
    swara_windowed = swara_buffer * window
    edm_windowed = edm_buffer * window
    
    # 2. Convert to Frequency Domain (FFT)
    S_f = fft.rfft(swara_windowed, n=n_fft)
    E_f = fft.rfft(edm_windowed, n=n_fft)
    
    # Calculate magnitude (Energy)
    mag_S = np.abs(S_f)
    mag_E = np.abs(E_f)
    
    # Generate Frequency Bins
    freqs = fft.rfftfreq(n_fft, 1 / sample_rate)
    
    # 3. Apply Priority Weighting (Simplified Psychoacoustic Curve)
    # Give Swaras heavy priority in the 1kHz - 4kHz range
    rho_s = np.where((freqs >= 1000) & (freqs <= 4000), 2.5, 1.0)
    # Give EDM priority in the 20Hz - 80Hz range
    rho_e = np.where((freqs >= 20) & (freqs <= 80), 2.0, 1.0)
    
    # 4. Calculate Collision Mask & Ducking
    masking_threshold = 0.5 # Arbitrary threshold for energy collision
    
    # Initialize a gain mask of 1.0 (no ducking)
    gain_mask = np.ones(len(freqs))
    
    for i in range(len(freqs)):
        # If combined weighted energy exceeds threshold, trigger collision
        if (mag_S[i] + mag_E[i]) > masking_threshold:
            # Calculate Delta G (Duck target)
            duck_amount = (rho_s[i] * mag_S[i]) - (rho_e[i] * mag_E[i])
            
            if duck_amount > 0:
                # Invert and normalize the duck amount into a multiplier (0.0 to 1.0)
                max_mag_S = np.max(mag_S) if np.max(mag_S) > 0 else 1.0
                gain_mask[i] = max(0.1, 1.0 - (duck_amount / max_mag_S))

    # 5. Apply the Mask to the EDM frequency spectrum
    E_f_ducked = E_f * gain_mask
    
    # 6. Convert back to Time Domain (IFFT)
    edm_ducked_buffer = fft.irfft(E_f_ducked, n=len(edm_buffer))
    
    # The final output is the untouched Swara combined with the ducked EDM
    final_mix = swara_buffer + edm_ducked_buffer
    
    return final_mix.tolist(), gain_mask.tolist()

def calculate_3_band_downmix(gain_mask):
    """
    Folds the 10-band matrix down into a 3-band structure (Low, Mid, High).
    Approximated for this implementation.
    """
    mask = np.array(gain_mask)
    n = len(mask)
    
    # Lows: Bands 1-3 (approx first 30%)
    low_idx = int(n * 0.3)
    # Mids: Bands 4-7 (approx next 40%)
    mid_idx = int(n * 0.7)
    
    lows = np.mean(mask[:low_idx]) if low_idx > 0 else 1.0
    mids = np.mean(mask[low_idx:mid_idx]) if mid_idx > low_idx else 1.0
    highs = np.mean(mask[mid_idx:]) if n > mid_idx else 1.0
    
    return {"Low": lows, "Mid": mids, "High": highs}
