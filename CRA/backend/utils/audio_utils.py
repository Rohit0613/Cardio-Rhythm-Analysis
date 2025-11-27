import torchaudio
import torch

def extract_features(file_path):
    waveform, sr = torchaudio.load(file_path)
    transform = torchaudio.transforms.MelSpectrogram(sample_rate=sr, n_mels=128)
    mel_spec = transform(waveform)
    return mel_spec.unsqueeze(0)  # Add batch dimension
