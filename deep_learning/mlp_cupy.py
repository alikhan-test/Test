"""
mlp_cupy.py - CuPy from-scratch MLP implementation (OPTIONAL/ADVANCED)

TODO: Implement a Multi-Layer Perceptron from scratch using CuPy.

This is an advanced exercise to implement neural network components
without using PyTorch or TensorFlow, only CuPy for GPU acceleration.

INSTRUCTIONS:
1. Implement forward and backward passes for each layer
2. Implement activation functions (ReLU, sigmoid)
3. Implement loss function (MSE)
4. Implement optimization (SGD or Adam)

This is OPTIONAL and recommended for advanced students who want
to understand the inner workings of neural networks at a lower level.

HINTS:
- Use CuPy kernels for custom operations
- Implement matrix multiplications with cp.dot()
- Store gradients for backpropagation
- Use ReLU: max(0, x) for forward, gradient: 1 if x>0 else 0
"""

import numpy as np
import argparse

try:
    import cupy as cp
    CUPY_AVAILABLE = True
except ImportError:
    CUPY_AVAILABLE = False
    print("ERROR: CuPy not installed. Install with: pip install cupy-cuda11x")
    exit(1)


class Layer:
    """Base class for neural network layers."""
    
    def forward(self, x):
        """Forward pass."""
        raise NotImplementedError
    
    def backward(self, grad_output):
        """Backward pass."""
        raise NotImplementedError


class LinearLayer(Layer):
    """
    Fully connected linear layer.
    
    TODO: Implement this class
    """
    
    def __init__(self, in_features, out_features):
        """
        Initialize linear layer.
        
        TODO: Implement weight initialization
        
        HINTS:
        - Initialize weights: cp.random.randn() * scale
        - Initialize bias: cp.zeros()
        - Use Xavier/He initialization for better training
        """
        # TODO: Initialize parameters
        self.weights = None  # FIXME
        self.bias = None  # FIXME
        
        # Cache for backward pass
        self.input = None
        self.grad_weights = None
        self.grad_bias = None
    
    def forward(self, x):
        """
        Forward pass: y = xW + b
        
        TODO: Implement forward pass
        """
        self.input = x
        # TODO: Compute output
        return None  # FIXME
    
    def backward(self, grad_output):
        """
        Backward pass.
        
        TODO: Implement backward pass
        
        HINTS:
        - grad_weights = input.T @ grad_output
        - grad_bias = sum(grad_output, axis=0)
        - grad_input = grad_output @ weights.T
        """
        # TODO: Compute gradients
        self.grad_weights = None  # FIXME
        self.grad_bias = None  # FIXME
        grad_input = None  # FIXME
        return grad_input


class ReLULayer(Layer):
    """
    ReLU activation layer.
    
    TODO: Implement this class
    """
    
    def __init__(self):
        self.mask = None
    
    def forward(self, x):
        """
        Forward pass: y = max(0, x)
        
        TODO: Implement ReLU forward pass
        """
        # TODO: Apply ReLU
        self.mask = None  # FIXME: Store mask for backward (x > 0)
        return None  # FIXME
    
    def backward(self, grad_output):
        """
        Backward pass: gradient is 1 where input > 0, else 0
        
        TODO: Implement ReLU backward pass
        """
        # TODO: Apply mask
        return None  # FIXME


class MLPFromScratch:
    """
    Multi-Layer Perceptron implemented from scratch with CuPy.
    
    TODO: Complete this class
    """
    
    def __init__(self, layer_sizes=[4, 128, 256, 128, 64, 1]):
        """
        Initialize MLP.
        
        TODO: Create layers
        """
        self.layers = []
        
        # TODO: Create linear and activation layers
        # HINT: Alternate between LinearLayer and ReLULayer
        # HINT: No activation after final layer
        
    def forward(self, x):
        """
        Forward pass through all layers.
        
        TODO: Implement forward pass
        """
        # TODO: Pass through each layer
        return None  # FIXME
    
    def backward(self, grad_output):
        """
        Backward pass through all layers.
        
        TODO: Implement backward pass
        """
        # TODO: Backpropagate through layers in reverse
        pass
    
    def update_parameters(self, learning_rate):
        """
        Update parameters using gradients.
        
        TODO: Implement parameter update (SGD)
        """
        # TODO: Update weights and biases
        for layer in self.layers:
            if isinstance(layer, LinearLayer):
                # TODO: Update layer.weights and layer.bias
                pass


def mse_loss(predictions, targets):
    """
    Mean squared error loss.
    
    TODO: Implement MSE loss
    """
    # TODO: Calculate MSE
    return None  # FIXME


def mse_loss_gradient(predictions, targets):
    """
    Gradient of MSE loss.
    
    TODO: Implement MSE gradient
    """
    # TODO: Calculate gradient: 2(predictions - targets) / n
    return None  # FIXME


def train_from_scratch(model, X, y, epochs=100, learning_rate=0.001, batch_size=256):
    """
    Train MLP from scratch.
    
    TODO: Implement training loop
    """
    n_samples = X.shape[0]
    
    for epoch in range(epochs):
        # TODO: Shuffle data
        
        # TODO: Mini-batch training
        for i in range(0, n_samples, batch_size):
            # TODO: Get batch
            
            # TODO: Forward pass
            
            # TODO: Calculate loss
            
            # TODO: Backward pass
            
            # TODO: Update parameters
            pass
        
        if (epoch + 1) % 10 == 0:
            # TODO: Calculate and print loss
            print(f"Epoch [{epoch+1}/{epochs}], Loss: ???")


def main():
    print("CuPy from-scratch MLP (OPTIONAL/ADVANCED)")
    print("=" * 60)
    print("This is an advanced exercise to implement a neural network")
    print("from scratch using only CuPy for GPU acceleration.")
    print("=" * 60)
    print("\nTODO: Implement the MLP components above")
    
    # TODO: Add example usage
    # 1. Load data
    # 2. Create model
    # 3. Train model
    # 4. Make predictions


if __name__ == "__main__":
    main()
