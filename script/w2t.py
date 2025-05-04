import numpy as np
import scipy.io.wavfile as wav

# Load WAV file
wav_file = "cuchillthoi/raw.wav"  # Replace with your WAV filename
sample_rate, signal = wav.read(wav_file)

# Convert to mono if stereo
if len(signal.shape) > 1:
    signal = signal[:, 1]  # Take one channel

# Generate time axis
num_samples = len(signal)
time = np.arange(num_samples) / sample_rate  # Time in seconds

# Combine time and signal level into a table
time_level_table = np.column_stack((time, signal/(1 << 16)))

# Save to CSV (optional)
np.savetxt("../data/signal.txt", time_level_table, delimiter=" ", header="*Time,Amplitude", comments='')

# Print first few rows
print(time_level_table[:10])  # Show first 10 rows
