import librosa
import numpy as np
import matplotlib.pyplot as plt

def analyze_metronome(file_path):
    # Load audio
    y, sr = librosa.load(file_path)
    
    # Precise onset detection
    onsets = librosa.onset.onset_detect(y=y, sr=sr, units='time', backtrack=True)
    
    # Calculate intervals and local BPM
    intervals = np.diff(onsets)
    bpms = 60 / intervals
    
    # Statistics
    mean_bpm = np.mean(bpms)
    std_dev = np.std(intervals) # Variability in seconds
    cv = (std_dev / np.mean(intervals)) * 100 # Coefficient of Variation (%)

    # Print the "Evidence"
    print(f"--- Metronome Analysis Report ---")
    print(f"Average BPM: {mean_bpm:.2f}")
    print(f"Standard Deviation: {std_dev:.4f} seconds")
    print(f"Coefficient of Variation: {cv:.2f}%") 
    print(f"(A functional digital metronome should have CV < 0.1%)")

    # TODO: print the absolute and relative (offset from the previous beat) timecodes of beats, one per line. Prepend the header "Beat Timecodes:"

    # TODO: write the report as above to `{rel_path}/{filename}.log` derived from file_path

    # Visual Proof
    plt.figure(figsize=(10, 4))
    plt.plot(bpms, marker='o', linestyle='-', color='red')
    plt.axhline(y=mean_bpm, color='blue', linestyle='--', label='Average')
    plt.title('BPM Instability (The "Ellington" Effect)')
    plt.ylabel('Calculated BPM')
    plt.xlabel('Beat Number')
    plt.grid(True, alpha=0.3)
    plt.savefig('evidence_plot.png')
    print("\nVisual evidence saved to 'evidence_plot.png'")

if __name__ == "__main__":
    # TODO: take the file_path from the stdin
    analyze_metronome('wav/metronome-132bpm.wav')