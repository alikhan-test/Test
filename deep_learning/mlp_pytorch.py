"""
mlp_pytorch.py - PyTorch implementation skeleton for MLP gravitational potential prediction

TODO: Implement a Multi-Layer Perceptron to predict gravitational potential.

The MLP learns to map particle positions and masses to gravitational potential.

INSTRUCTIONS:
1. Complete the GravitationalPotentialMLP class
2. Implement the training loop
3. Implement the prediction function

USAGE:
    # Generate training data first with direct summation
    python mlp_pytorch.py --train --input plummer_data.npz --ground_truth potentials_direct.npy --epochs 100
    
    # Make predictions with trained model
    python mlp_pytorch.py --predict --input test_data.npz --model model.pt --output predictions.npy

HINTS:
- Use nn.Linear for fully connected layers
- Use nn.ReLU for activation functions
- Use nn.MSELoss for loss function
- Use optim.Adam for optimization
"""

import numpy as np
import argparse
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader


class GravitationalPotentialMLP(nn.Module):
    """
    Multi-Layer Perceptron for predicting gravitational potential.
    
    TODO: Complete this class
    
    Architecture suggestion:
    - Input: 4 features (x, y, z, mass)
    - Hidden layers: [128, 256, 128, 64] with ReLU activation
    - Output: 1 scalar (potential)
    - Add dropout for regularization
    """
    
    def __init__(self, input_dim=4, hidden_dims=[128, 256, 128, 64], dropout_rate=0.1):
        """
        Initialize the MLP.
        
        TODO: Implement this method
        
        HINTS:
        - Use nn.Linear(in_features, out_features) for layers
        - Use nn.ReLU() for activation
        - Use nn.Dropout(dropout_rate) for regularization
        - Stack layers in nn.Sequential()
        """
        super(GravitationalPotentialMLP, self).__init__()
        
        # TODO: Build the network
        # FIXME: Create layers
        self.network = None  # FIXME
    
    def forward(self, x):
        """
        Forward pass through the network.
        
        TODO: Implement this method
        
        HINTS:
        - Pass input through self.network
        - Use .squeeze(-1) to remove last dimension
        """
        # TODO: Forward pass
        return None  # FIXME


class NBodyDataset(Dataset):
    """
    Dataset for N-body gravitational potential prediction.
    
    TODO: Complete this class
    """
    
    def __init__(self, positions, masses, potentials):
        """
        Initialize dataset.
        
        TODO: Implement this method
        
        HINTS:
        - Convert numpy arrays to torch.FloatTensor
        - Combine positions and masses into features
        - features shape: (n_samples, 4)
        """
        # TODO: Convert to tensors and create features
        self.features = None  # FIXME
        self.potentials = None  # FIXME
    
    def __len__(self):
        """Return the size of the dataset."""
        # TODO: Return dataset size
        return 0  # FIXME
    
    def __getitem__(self, idx):
        """Get a single sample."""
        # TODO: Return features and target for index idx
        return None, None  # FIXME


def train_model(model, train_loader, val_loader, epochs=100, lr=0.001, device='cuda'):
    """
    Train the gravitational potential MLP.
    
    TODO: Implement this function
    
    HINTS:
    - Move model to device: model.to(device)
    - Use nn.MSELoss() for criterion
    - Use optim.Adam(model.parameters(), lr=lr) for optimizer
    - Training loop: model.train(), forward pass, loss.backward(), optimizer.step()
    - Validation loop: model.eval(), torch.no_grad()
    """
    
    # TODO: Setup training
    model = model.to(device)
    criterion = None  # FIXME: nn.MSELoss()
    optimizer = None  # FIXME: optim.Adam()
    
    # TODO: Training loop
    for epoch in range(epochs):
        # TODO: Training phase
        model.train()
        train_loss = 0.0
        # HINT: Loop over train_loader
        
        # TODO: Validation phase
        model.eval()
        val_loss = 0.0
        # HINT: Loop over val_loader with torch.no_grad()
        
        # TODO: Print progress
        if (epoch + 1) % 10 == 0:
            print(f'Epoch [{epoch+1}/{epochs}], Train Loss: {train_loss:.6f}, Val Loss: {val_loss:.6f}')
    
    return model


def predict_potential(model, positions, masses, device='cuda', batch_size=1024):
    """
    Predict gravitational potentials using trained model.
    
    TODO: Implement this function
    
    HINTS:
    - Create dataset and dataloader
    - Set model to eval mode
    - Use torch.no_grad() for inference
    - Collect predictions and convert to numpy
    """
    
    # TODO: Setup prediction
    model = model.to(device)
    model.eval()
    
    # TODO: Create dataset with dummy potentials
    # HINT: Use NBodyDataset with zeros for potentials
    
    # TODO: Make predictions
    predictions = []
    with torch.no_grad():
        # HINT: Loop over dataloader
        pass
    
    # TODO: Return concatenated predictions
    return None  # FIXME


def main():
    parser = argparse.ArgumentParser(description='MLP for gravitational potential')
    parser.add_argument('--train', action='store_true', help='Train mode')
    parser.add_argument('--predict', action='store_true', help='Prediction mode')
    parser.add_argument('--input', type=str, required=True, help='Input data file')
    parser.add_argument('--ground_truth', type=str, help='Ground truth potentials (for training)')
    parser.add_argument('--model', type=str, default='model.pt', help='Model file')
    parser.add_argument('--output', type=str, default='predictions.npy', help='Output file')
    parser.add_argument('--epochs', type=int, default=100, help='Number of epochs')
    parser.add_argument('--lr', type=float, default=0.001, help='Learning rate')
    
    args = parser.parse_args()
    
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    print(f"Using device: {device}")
    
    if args.train:
        # TODO: Implement training mode
        print("Training mode")
        print("TODO: Load data, create datasets, train model, save model")
        
    elif args.predict:
        # TODO: Implement prediction mode
        print("Prediction mode")
        print("TODO: Load model, load data, make predictions, save results")
        
    else:
        print("Please specify --train or --predict")


if __name__ == "__main__":
    main()
