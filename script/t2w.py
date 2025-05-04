import numpy as np
import scipy.io.wavfile as wav
from scipy.interpolate import interp1d

# Load CSV file (assuming two columns: time, level)
csv_file = "../data/wet.csv"  # Replace with your CSV filename
data = np.genfromtxt(csv_file, delimiter=';', skip_header=1)  # Adjust delimiter if needed

# Separate time and level
time_orig = data[:, 0]
signal_orig = data[:, 1]
print(time_orig)


# Set desired sample rate
sample_rate = 44100  # For example, 44.1 kHz

# Create a new uniform time axis based on the sample rate
time_uniform = np.arange(time_orig[0], time_orig[-1], 1/sample_rate)

# Interpolate the original signal to this uniform time axis
interpolator = interp1d(time_orig, signal_orig, kind='linear', fill_value="extrapolate")
signal_uniform = interpolator(time_uniform)

# Normalize the interpolated signal to 16-bit PCM range (-32768 to 32767)
# signal_uniform = signal_uniform / np.max(np.abs(signal_uniform))  # Normalize between -1 and 1
signal_int16 = (signal_uniform * 32767).astype(np.int16)

# Save to WAV
wav_file = "cuchillthoi/sink02.wav"
wav.write(wav_file, sample_rate, signal_int16)

print(f"Saved {wav_file} successfully!")
