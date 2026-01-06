# `syncopate.py`

## The Problem

I bought a malfunctioning metronome: it is syncopating like Duke Ellington in his wildest years. Also, the numbers etched in the gauge do not correspond to the real average BPM.

So, I need to provide some evidence to get a refund.

## The Solution

I recorded some MP3 files (f.x. [mp3/metronome-60bpm.mp3](./mp3/metronome-60bpm.mp3)). I could send them to the seller, but if they are deaf or arythmic, the recordings would be pretty OK for them.

So, I want to get a waveform, find beats in it, and get the timestamps to calculate sample distances or so.

## Implementation

The `syncopate.py` script does the following:

1. Loads the provided audio file,
2. Detects beats
3. Writes the report in the output and the log file near the input audio file:
  * Average BPM,
  * Standard Deviation, in seconds,
  * Coefficient of Variation, in percents

### Usage

```sh
python syncopate.py <audio_file_path>
```