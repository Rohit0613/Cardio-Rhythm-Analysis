# backend/model/model_architecture.py

import torch
import torch.nn as nn
import torch.nn.functional as F

class HeartMurmurNet(nn.Module):
    def __init__(self, input_channels=1, num_classes=2, cnn_out_channels=64, transformer_dim=128, nhead=4, num_layers=2):
        super(HeartMurmurNet, self).__init__()
        
        # CNN feature extractor
        self.cnn = nn.Sequential(
            nn.Conv1d(input_channels, 32, kernel_size=5, stride=1, padding=2),
            nn.BatchNorm1d(32),
            nn.ReLU(),
            nn.MaxPool1d(kernel_size=2),

            nn.Conv1d(32, cnn_out_channels, kernel_size=3, stride=1, padding=1),
            nn.BatchNorm1d(cnn_out_channels),
            nn.ReLU(),
            nn.MaxPool1d(kernel_size=2),
        )
        
        # Transformer Encoder expects input shape (seq_len, batch, feature_dim)
        encoder_layer = nn.TransformerEncoderLayer(d_model=transformer_dim, nhead=nhead)
        self.transformer_encoder = nn.TransformerEncoder(encoder_layer, num_layers=num_layers)
        
        # Project CNN output to transformer_dim
