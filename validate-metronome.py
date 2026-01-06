import argparse
import librosa
import matplotlib.pyplot as plt
import numpy as np
import os
import sys


def validate_metronome(file_path: str, delta: float, hop_length: int, expected_bpm:float) -> None:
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
    median_interval = np.median(intervals)
    std_interval = np.std(intervals)

    # Keep intervals within reasonable bounds
    valid_mask = np.abs(intervals - median_interval) < 2 * std_interval
    filtered_intervals = intervals[valid_mask]    # Remove outliers beyond 2σ from mean interval
    
    bpms = 60 / intervals
    
    # Statistics
    mean_bpm = np.mean(bpms)
    cv = (std_interval / np.mean(intervals)) * 100  # Coefficient of Variation (%)

    # Check if drift is linear or chaotic
    drift = np.polyfit(range(len(bpms)), bpms, 1)[0]

    report_lines = []

    report_lines.append(f"Metronome Analysis Report")

    report_lines.append("\nParameters:\n")

    report_lines.append(f"Onset detection threshold: {delta:.2f}")
    report_lines.append(f"Librosa hop length: {hop_length:.0f}")
    report_lines.append(f"Recorded at stated {expected_bpm:.2f} BPM")

    report_lines.append("\nResults:\n")

    report_lines.append(f"Detected onsets: {len(onsets)}")
    report_lines.append(f"Intervals retained after filtering: {len(filtered_intervals)} / {len(intervals)}")
    report_lines.append(f"Coefficient of Variation before filter: {(np.std(intervals) / np.mean(intervals)) * 100:.2f}% (a functional metronome should have CV < 0.1%)")
    report_lines.append(f"Coefficient of Variation after filter: {(np.std(filtered_intervals) / np.mean(filtered_intervals)) * 100:.2f}%")

    deviation_percent = ((mean_bpm - expected_bpm) / expected_bpm) * 100
    direction = "overspeed" if deviation_percent > 0 else "lag"
    report_lines.append(
        f"Actual average: {mean_bpm:.2f} BPM "
        f"({abs(deviation_percent):.1f}% {direction})"
    )

    report_lines.append(f"Standard Deviation: {std_interval:.4f} seconds")
    report_lines.append(f"Tempo drift rate: {drift:.4f} BPM/beat (steadily {"accelerates" if drift > 0 else "decelerates"})")
    
    report_lines.append("\nBeat Timecodes:")
    report_lines.append("\n   #   Absolute   Relative")

    # Visual Proof
    plt.figure(figsize=(10, 4))
    plt.plot(times, o_env, label='Onset strength')
    plt.vlines(onsets, 0, o_env.max(), color='r', alpha=0.9, linestyle='--', label='Onsets')

    for i, onset in enumerate(onsets):
        abs_time_ms = onset * 1000
        rel_time_ms = abs_time_ms if i == 0 else (onset - onsets[i - 1]) * 1000
        report_lines.append(f"{i + 1:>4} {abs_time_ms:>10.0f} {rel_time_ms:>10.0f}")
        # Add labels with relative offsets
        plt.text(onset - 0.01, o_env.max() * 0.8, f'{i + 1}: {rel_time_ms:.0f}',
                 ha='right', va='bottom', fontsize=8, color='r', rotation=90)

    report = "\n".join(report_lines) + "\n"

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
    parser = argparse.ArgumentParser(
        description="Analyze metronome timing precision from audio file"
    )
    parser.add_argument("file_path", help="Path to audio file")
    parser.add_argument(
        "--delta",
        type=float,
        default=0.3,
        help="Onset detection threshold (default: 0.3)"
    )
    parser.add_argument(
        "--hop-length",
        type=int,
        default=512,
        help="Librosa hop length (default: 512)"
    )
    parser.add_argument(
        "--expected-bpm",
        type=float,        
        default=60,
        help="Expected BPM (default: 60)"
    )
    
    args = parser.parse_args()
    
    if not os.path.exists(args.file_path):
        print(f"Error: File '{args.file_path}' not found.", file=sys.stderr)
        sys.exit(1)
    
    validate_metronome(args.file_path, delta=args.delta, hop_length=args.hop_length, expected_bpm=args.expected_bpm)
