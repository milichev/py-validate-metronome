import librosa
import numpy as np
import matplotlib.pyplot as plt
import os

def analyze_metronome(file_path, delta=0.3, hop_length=512):
    rel_path, filename = os.path.split(file_path)
    name, ext = os.path.splitext(filename)
    log_file_path = os.path.join(rel_path, f'{name}.txt')
    plot_file_path = os.path.join(rel_path, f'{name}.png')

    # Load audio
    y, sr = librosa.load(file_path)
    
    # Precise onset detection
    # Adjust onset detection parameters
    o_env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop_length)
    times = librosa.times_like(o_env, sr=sr, hop_length=hop_length)
    onsets = librosa.onset.onset_detect(onset_envelope=o_env, sr=sr, units='time', backtrack=True, delta=delta, hop_length=hop_length)
    
    # Calculate intervals and local BPM
    intervals = np.diff(onsets)
    bpms = 60 / intervals
    
    # Statistics
    mean_bpm = np.mean(bpms)
    std_dev = np.std(intervals)  # Variability in seconds
    cv = (std_dev / np.mean(intervals)) * 100  # Coefficient of Variation (%)

    # Prepare report
    report = f"""--- Metronome Analysis Report ---
Average BPM: {mean_bpm:.2f}
Standard Deviation: {std_dev:.4f} seconds
Coefficient of Variation: {cv:.2f}%
(A functional digital metronome should have CV < 0.1%)

Timecodes:

  #    Absolute   Relative"""
    
    beat_timecodes = []

    # Visual Proof
    plt.figure(figsize=(10, 4))
    plt.plot(times, o_env, label='Onset strength')
    plt.vlines(onsets, 0, o_env.max(), color='r', alpha=0.9, linestyle='--', label='Onsets')

    for i, onset in enumerate(onsets):
        abs_time_ms = onset * 1000
        rel_time_ms = abs_time_ms if i == 0 else (onset - onsets[i - 1]) * 1000
        beat_timecodes.append(f"{i + 1:>3} {abs_time_ms:>10.0f} {rel_time_ms:>10.0f}")
        # Add labels with relative offsets
        plt.text(onset - 0.01, o_env.max() * 0.8, f'{i + 1}: {rel_time_ms:.0f}',
                 ha='right', va='bottom', fontsize=8, color='r', rotation=90)

    report += "\n" + "\n".join(beat_timecodes) + "\n"

    # Print report to stdout
    print(report)

    # Write report to log file
    with open(log_file_path, 'w') as log_file:
        log_file.write(report)

    print(f"\nReport saved to '{log_file_path}'")

    plt.legend()
    plt.title('Onset Strength vs Time')
    plt.xlabel('Time (s)')
    plt.ylabel('Onset strength')
    plt.savefig(plot_file_path)
    print(f"\nVisual evidence saved to '{plot_file_path}'")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print(f"Usage: python {os.path.basename(sys.argv[0])} <audio_file_path>", file=sys.stderr)
        sys.exit(1)

    file_path = sys.argv[1]

    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.", file=sys.stderr)
        sys.exit(1)

    analyze_metronome(file_path)
