import numpy as np
import scipy.io.wavfile as wav
from PySpice.Spice.NgSpice.Shared import NgSpiceShared
from PySpice.Logging.Logging import setup_logging
from PySpice.Unit import *

from PySpice.Spice.Parser import SpiceParser
import argparse

setup_logging()

def load_circuit(netlist_path):
    parser = SpiceParser(path=netlist_path)
    return parser.build_circuit()


def process_audio(circuit, input_wav, output_wav):
    # Load input wav file
    sample_rate, data = wav.read(input_wav)
    if data.ndim > 1:
        data = data[:, 0]  # Convert to mono if stereo

    data = data / np.max(np.abs(data))  # Normalize to [-1, 1]
    time = np.linspace(0, len(data) / sample_rate, len(data))

    # Create voltage source
    source = circuit.V('in', 'in', circuit.gnd, 0@u_V)

    # Run transient simulation
    simulator = circuit.simulator(temperature=25, nominal_temperature=25)
    analysis = simulator.transient(step_time=(1/sample_rate)@u_s, end_time=(len(data)/sample_rate)@u_s)

    # Fetch output signal
    output_signal = np.array([np.interp(analysis['out'], t) for t in time])
    output_signal = (output_signal * 32767).astype(np.int16)  # Convert back to int16

    # Save output wav file
    wav.write(output_wav, sample_rate, output_signal)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('netlist', help='Path to the .cir netlist file')
    parser.add_argument('input_wav', help='Path to the input .wav file')
    parser.add_argument('output_wav', help='Path to the output .wav file')
    args = parser.parse_args()

    circuit = load_circuit(args.netlist)
    process_audio(circuit, args.input_wav, args.output_wav)

if __name__ == '__main__':
    main()
