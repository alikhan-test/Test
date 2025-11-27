/*
 * mc_cuda.cu - CUDA C implementation skeleton for Monte Carlo approximation
 * 
 * TODO: Implement Monte Carlo approximation for gravitational potential.
 * 
 * Instead of summing over all particles, randomly sample a subset.
 * The potential at position i is estimated as:
 *   Φ_i ≈ -(G * N / n_samples) * Σ(k=1 to n_samples) m_k / |r_i - r_k|
 * 
 * INSTRUCTIONS:
 * 1. Complete the compute_potential_mc_kernel function
 * 2. Use cuRAND to generate random particle indices
 * 3. Sample n_samples random particles for each target particle
 * 4. Scale the result appropriately
 * 
 * COMPILATION:
 *   nvcc -o mc_cuda mc_cuda.cu
 * 
 * HINTS:
 * - Initialize curandState with curand_init()
 * - Use curand() to generate random integers
 * - Avoid sampling the particle itself (i == j)
 * - Scale by (N-1)/n_samples factor
 */

#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <cuda_runtime.h>
#include <curand_kernel.h>

#define SOFTENING 0.01f  // Softening parameter to avoid singularities (ε=0.01)

/*
 * CUDA kernel for Monte Carlo approximation of gravitational potential.
 * 
 * TODO: Implement this kernel
 * 
 * Parameters:
 *   x, y, z     - Arrays of particle positions (device memory)
 *   masses      - Array of particle masses (device memory)
 *   potentials  - Output array for potentials (device memory)
 *   n_bodies    - Total number of particles
 *   n_samples   - Number of samples to take per particle
 *   G           - Gravitational constant
 *   seed        - Random seed for cuRAND
 */
__global__ void compute_potential_mc_kernel(
    const float *x, const float *y, const float *z,
    const float *masses,
    float *potentials,
    int n_bodies,
    int n_samples,
    float G,
    unsigned long long seed)
{
    // TODO: Get particle index
    int i = 0;  // FIXME
    
    if (i < n_bodies) {
        // TODO: Initialize random number generator
        curandState state;
        // HINT: curand_init(seed, i, 0, &state);
        
        float pot = 0.0f;
        
        // TODO: Get position of particle i
        float xi = 0.0f;  // FIXME
        float yi = 0.0f;  // FIXME
        float zi = 0.0f;  // FIXME
        
        // TODO: Sample n_samples random particles
        for (int k = 0; k < n_samples; k++) {
            // TODO: Generate random index j (avoiding i)
            int j;
            // HINT: j = curand(&state) % n_bodies;
            // HINT: Use do-while to ensure j != i
            
            // TODO: Calculate distance to sampled particle
            // HINT: Similar to direct summation
            
            // TODO: Accumulate contribution
            // HINT: pot -= masses[j] / r;
        }
        
        // TODO: Scale by total number and gravitational constant
        // HINT: potentials[i] = G * pot * (float)(n_bodies - 1) / (float)n_samples;
    }
}

/*
 * Host function to compute potentials using Monte Carlo method.
 * This function is complete - no changes needed here.
 */
extern "C" void compute_potential_monte_carlo(
    const float *h_x, const float *h_y, const float *h_z,
    const float *h_masses,
    float *h_potentials,
    int n_bodies,
    int n_samples,
    float G,
    unsigned long long seed)
{
    // Allocate device memory
    float *d_x, *d_y, *d_z, *d_masses, *d_potentials;
    size_t size = n_bodies * sizeof(float);
    
    cudaMalloc(&d_x, size);
    cudaMalloc(&d_y, size);
    cudaMalloc(&d_z, size);
    cudaMalloc(&d_masses, size);
    cudaMalloc(&d_potentials, size);
    
    // Copy data to device
    cudaMemcpy(d_x, h_x, size, cudaMemcpyHostToDevice);
    cudaMemcpy(d_y, h_y, size, cudaMemcpyHostToDevice);
    cudaMemcpy(d_z, h_z, size, cudaMemcpyHostToDevice);
    cudaMemcpy(d_masses, h_masses, size, cudaMemcpyHostToDevice);
    
    // Launch kernel
    int threads_per_block = 256;
    int blocks = (n_bodies + threads_per_block - 1) / threads_per_block;
    
    compute_potential_mc_kernel<<<blocks, threads_per_block>>>(
        d_x, d_y, d_z, d_masses, d_potentials, n_bodies, n_samples, G, seed);
    
    // Wait for kernel to finish
    cudaDeviceSynchronize();
    
    // Copy results back to host
    cudaMemcpy(h_potentials, d_potentials, size, cudaMemcpyDeviceToHost);
    
    // Free device memory
    cudaFree(d_x);
    cudaFree(d_y);
    cudaFree(d_z);
    cudaFree(d_masses);
    cudaFree(d_potentials);
}

/*
 * Simple test main function
 */
int main() {
    printf("CUDA Monte Carlo Skeleton\n");
    printf("TODO: Implement the compute_potential_mc_kernel function\n");
    
    // TODO: Add test code here if desired
    
    return 0;
}
