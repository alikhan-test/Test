"""
direct_cupy.py - CuPy implementation skeleton for direct summation

TODO: Implement the direct summation method using CuPy (GPU-accelerated NumPy).

The potential at position i is:
    Φ_i = -G * Σ(j≠i) m_j / |r_i - r_j|

INSTRUCTIONS:
1. Complete the compute_potential_direct function
2. Use CuPy array operations for GPU acceleration
3. Leverage broadcasting to compute all pairwise distances at once
4. Use a softening parameter to avoid singularities

USAGE:
    python direct_cupy.py --input plummer_data.npz --output potentials.npy

HINTS:
- Use cp.newaxis to add dimensions for broadcasting
- Calculate pairwise distances with broadcasting
- Use cp.fill_diagonal() to handle self-interactions
- Result should be a 1D array of potentials, one per particle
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


def compute_potential_direct(positions, masses, G=1.0, softening=0.01):
    """
    Calculate gravitational potential using direct summation on GPU.
    
    TODO: Implement this function
    
    Parameters:
    -----------
    positions : cupy.ndarray or numpy.ndarray
        Array of shape (n_bodies, 3) containing x, y, z positions
    masses : cupy.ndarray or numpy.ndarray
        Array of shape (n_bodies,) containing masses
    G : float
        Gravitational constant (default: 1.0)
    softening : float
        Softening parameter to avoid singularities (default: 0.01)
        
    Returns:
    --------
    potentials : cupy.ndarray
        Array of shape (n_bodies,) containing gravitational potentials
    
    HINTS:
    - Convert inputs to CuPy arrays if needed: cp.asarray()
    - Use broadcasting: positions_i[:, cp.newaxis, :] and positions_j[cp.newaxis, :, :]
    - Calculate distance: r = cp.sqrt(cp.sum(dr**2, axis=2) + softening**2)
    - Avoid self-interaction: cp.fill_diagonal(r, cp.inf)
    - Calculate potential matrix: -G * masses / r
    - Sum along axis to get final potentials
    """
    
    # TODO: Convert to CuPy arrays if needed
    if not isinstance(positions, cp.ndarray):
        positions = cp.asarray(positions)
    if not isinstance(masses, cp.ndarray):
        masses = cp.asarray(masses)
    
    n_bodies = positions.shape[0]
    
    # TODO: Expand dimensions for broadcasting
    # HINT: positions_i should be (n_bodies, 1, 3)
    # HINT: positions_j should be (1, n_bodies, 3)
    positions_i = None  # FIXME
    positions_j = None  # FIXME
    
    # TODO: Calculate pairwise displacement vectors
    # HINT: dr should have shape (n_bodies, n_bodies, 3)
    dr = None  # FIXME
    
    # TODO: Calculate distances with softening
    # HINT: r should have shape (n_bodies, n_bodies)
    r = None  # FIXME
    
    # TODO: Avoid division by zero on diagonal (self-interaction)
    # HINT: Use cp.fill_diagonal(r, cp.inf)
    
    # TODO: Calculate potential contributions
    # HINT: potential_matrix has shape (n_bodies, n_bodies)
    potential_matrix = None  # FIXME
    
    # TODO: Sum over all j (axis=1) to get potential at each i
    potentials = None  # FIXME
    
    return potentials


def main():
    parser = argparse.ArgumentParser(description='Direct summation with CuPy')
    parser.add_argument('--input', type=str, default='plummer_data.npz',
                        help='Input data file (default: plummer_data.npz)')
    parser.add_argument('--output', type=str, default='potentials_direct.npy',
                        help='Output file for potentials (default: potentials_direct.npy)')
    parser.add_argument('--G', type=float, default=1.0,
                        help='Gravitational constant (default: 1.0)')
    
    args = parser.parse_args()
    
    # Load data
    print(f"Loading data from {args.input}...")
    data = np.load(args.input)
    positions = data['positions']
    masses = data['masses']
    print(f"  Number of bodies: {len(positions)}")
    
    # Compute potentials
    print("Computing potentials using direct summation (CuPy)...")
    potentials = compute_potential_direct(positions, masses, G=args.G)
    
    # Convert back to NumPy and save
    potentials_cpu = cp.asnumpy(potentials)
    np.save(args.output, potentials_cpu)
    
    print(f"Results saved to {args.output}")
    print(f"  Mean potential: {potentials_cpu.mean():.6f}")
    print(f"  Std potential: {potentials_cpu.std():.6f}")
    print(f"  Min potential: {potentials_cpu.min():.6f}")
    print(f"  Max potential: {potentials_cpu.max():.6f}")


if __name__ == "__main__":
    main()
