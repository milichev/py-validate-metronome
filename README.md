# `validate-metronome.py`

> One-off script for validating metronome accuracy.

## The Problem

I bought a malfunctioning metronome: it is syncopating like Duke Ellington in his wildest years. Also, the numbers etched in the gauge do not correspond to the real BPM.

So, I need to provide some evidence to get a refund.

## The Solution

I recorded some MP3 files (f.x. [mp3/metronome-60bpm.mp3](./mp3/metronome-60bpm.mp3)). I could send them to the seller, but if they are deaf or arythmic, the recordings would be pretty OK for them.

So, I wanted to get a waveform, find beats in it, and get the timestamps to calculate sample distances or so...

## Implementation

The `validate-metronome.py` script does the following:

1. Loads the provided audio file,
2. Detects beats
3. Writes the report in the output and the log file near the input audio file:
  * Average BPM,
  * Standard Deviation, in seconds,
  * Coefficient of Variation, in percents

### Installation

```sh
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# or on Windows:
# .venv\Scripts\activate

pip install -r requirements.txt
```

### Usage

```sh
python validate-metronome.py [-h] [--delta DELTA] [--hop-length HOP_LENGTH] [--expected-bpm EXPECTED_BPM] file_path

Analyze metronome timing precision from audio file

positional arguments:
  file_path                    Path to audio file

options:
  -h, --help                   show this help message and exit
  --delta DELTA                Onset detection threshold (default: 0.3)
  --hop-length HOP_LENGTH      Librosa hop length (default: 512)
  --expected-bpm EXPECTED_BPM  Expected BPM (default: 60)
```

#### Examples

```sh
python ./validate-metronome.py ./mp3/metronome-132bpm.mp3 --delta=0.4 --expected-bpm=132
```

### Result

I don't now if I'll get the refund with this.

But more than that, it was my learning Python exercise, and I think it's pretty cool 8-)
