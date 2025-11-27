import torch
import torchaudio
from backend.utils.audio_utils import extract_features
from backend.model import model_loader # assumes model_loader loads your model

model_loader.load_model("backend/model/heart_murmur_cnn_transformer_best1.pt")
model.eval()

def predict_from_audio(file_path):
    features = extract_features(file_path)  # Returns tensor shape (1, channels, freq, time)
    with torch.no_grad():
        output = model(features)
        prediction = torch.argmax(output, dim=1).item()
    return "Murmur" if prediction == 1 else "Normal"
