"""
mc_cupy.py - CuPy implementation skeleton for Monte Carlo approximation

TODO: Implement Monte Carlo approximation using CuPy.

Instead of summing over all particles, randomly sample a subset.
The potential at position i is estimated as:
    Φ_i ≈ -(G * N / n_samples) * Σ(k=1 to n_samples) m_k / |r_i - r_k|

INSTRUCTIONS:
1. Complete the compute_potential_monte_carlo function
2. Use random sampling to select particles
3. Scale the result appropriately

USAGE:
    python mc_cupy.py --input plummer_data.npz --output potentials_mc.npy --n_samples 100

HINTS:
- Use cp.random.randint() to generate random indices
- Sample shape should be (n_bodies, n_samples)
- Use array indexing to get sampled positions and masses
- Scale by (N-1)/n_samples factor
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


def compute_potential_monte_carlo(positions, masses, n_samples, G=1.0, softening=0.01, seed=None):
    """
    Calculate gravitational potential using Monte Carlo approximation on GPU.
    
    TODO: Implement this function
    
    Parameters:
    -----------
    positions : cupy.ndarray or numpy.ndarray
        Array of shape (n_bodies, 3) containing x, y, z positions
    masses : cupy.ndarray or numpy.ndarray
        Array of shape (n_bodies,) containing masses
    n_samples : int
        Number of particles to sample for each potential calculation
    G : float
        Gravitational constant (default: 1.0)
    softening : float
        Softening parameter to avoid singularities (default: 0.01)
    seed : int, optional
        Random seed for reproducibility
        
    Returns:
    --------
    potentials : cupy.ndarray
        Array of shape (n_bodies,) containing estimated gravitational potentials
    
    HINTS:
    - Set random seed: cp.random.seed(seed)
    - Generate sample indices: cp.random.randint(0, n_bodies, size=(n_bodies, n_samples))
    - Use array indexing: sampled_positions = positions[sample_indices]
    - Calculate distances using broadcasting (similar to direct summation)
    - Scale factor: G * (n_bodies - 1) / n_samples
    """
    
    # TODO: Convert to CuPy arrays if needed
    if not isinstance(positions, cp.ndarray):
        positions = cp.asarray(positions)
    if not isinstance(masses, cp.ndarray):
        masses = cp.asarray(masses)
    
    n_bodies = positions.shape[0]
    
    # TODO: Set random seed if provided
    if seed is not None:
        pass  # FIXME: cp.random.seed(seed)
    
    # TODO: Generate random sample indices for each particle
    # HINT: Shape should be (n_bodies, n_samples)
    sample_indices = None  # FIXME
    
    # TODO: Get sampled positions and masses
    # HINT: sampled_positions shape: (n_bodies, n_samples, 3)
    # HINT: sampled_masses shape: (n_bodies, n_samples)
    sampled_positions = None  # FIXME
    sampled_masses = None  # FIXME
    
    # TODO: Expand dimensions for broadcasting
    # HINT: positions_i should be (n_bodies, 1, 3)
    positions_i = None  # FIXME
    
    # TODO: Calculate distances from each particle to its samples
    # HINT: dr shape: (n_bodies, n_samples, 3)
    dr = None  # FIXME
    
    # TODO: Distance with softening
    # HINT: r shape: (n_bodies, n_samples)
    r = None  # FIXME
    
    # TODO: Calculate potential contributions
    potential_contributions = None  # FIXME
    
    # TODO: Sum contributions and scale
    # HINT: scale_factor = G * (n_bodies - 1) / n_samples
    potentials = None  # FIXME
    
    return potentials


def main():
    parser = argparse.ArgumentParser(description='Monte Carlo approximation with CuPy')
    parser.add_argument('--input', type=str, default='plummer_data.npz',
                        help='Input data file (default: plummer_data.npz)')
    parser.add_argument('--output', type=str, default='potentials_mc.npy',
                        help='Output file for potentials (default: potentials_mc.npy)')
    parser.add_argument('--n_samples', type=int, default=100,
                        help='Number of samples per particle (default: 100)')
    parser.add_argument('--G', type=float, default=1.0,
                        help='Gravitational constant (default: 1.0)')
    parser.add_argument('--seed', type=int, default=42,
                        help='Random seed (default: 42)')
    
    args = parser.parse_args()
    
    # Load data
    print(f"Loading data from {args.input}...")
    data = np.load(args.input)
    positions = data['positions']
    masses = data['masses']
    print(f"  Number of bodies: {len(positions)}")
    
    # Compute potentials
    print(f"Computing potentials using Monte Carlo (n_samples={args.n_samples})...")
    potentials = compute_potential_monte_carlo(
        positions, masses, args.n_samples, G=args.G, seed=args.seed
    )
    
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
