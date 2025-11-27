import torch
from backend.model.model_architecture import HeartMurmurNet  # Assuming your model class is defined here

def load_model(model_path):
    model = HeartMurmurNet()  # Customize this constructor if your model takes args
    model.load_state_dict(torch.load(model_path, map_location=torch.device('cpu')))
    return model
