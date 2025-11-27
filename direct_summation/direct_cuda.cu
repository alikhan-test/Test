/*
 * direct_cuda.cu - CUDA C implementation skeleton for direct summation
 * 
 * TODO: Implement the direct summation method for calculating gravitational potential.
 * 
 * The potential at position i is:
 *   Φ_i = -G * Σ(j≠i) m_j / |r_i - r_j|
 * 
 * INSTRUCTIONS:
 * 1. Complete the compute_potential_kernel function
 * 2. Each thread should compute the potential for one particle
 * 3. Use a softening parameter (SOFTENING) to avoid singularities
 * 4. The host function is provided - you only need to implement the kernel
 * 
 * COMPILATION:
 *   nvcc -o direct_cuda direct_cuda.cu
 * 
 * HINTS:
 * - Use blockIdx.x and threadIdx.x to get the particle index
 * - Loop over all other particles to sum contributions
 * - Use sqrtf() for square root calculation
 * - Don't forget to check if i != j to avoid self-interaction
 */

#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <cuda_runtime.h>

#define SOFTENING 0.01f  // Softening parameter to avoid singularities (ε=0.01)

/*
 * CUDA kernel for direct summation of gravitational potential.
 * 
 * TODO: Implement this kernel
 * 
 * Parameters:
 *   x, y, z     - Arrays of particle positions (device memory)
 *   masses      - Array of particle masses (device memory)
 *   potentials  - Output array for potentials (device memory)
 *   n_bodies    - Total number of particles
 *   G           - Gravitational constant
 */
__global__ void compute_potential_kernel(
    const float *x, const float *y, const float *z,
    const float *masses,
    float *potentials,
    int n_bodies,
    float G)
{
    // TODO: Get the index of the current particle
    int i = 0;  // FIXME: Calculate from blockIdx and threadIdx
    
    if (i < n_bodies) {
        // TODO: Initialize potential to zero
        float pot = 0.0f;
        
        // TODO: Get the position of particle i
        float xi = 0.0f;  // FIXME
        float yi = 0.0f;  // FIXME
        float zi = 0.0f;  // FIXME
        
        // TODO: Loop over all particles j and sum contributions
        // HINT: Use a for loop from j=0 to j<n_bodies
        // HINT: Skip when i==j (self-interaction)
        // HINT: Calculate distance r = sqrt(dx^2 + dy^2 + dz^2 + SOFTENING^2)
        // HINT: Add contribution: pot -= G * masses[j] / r
        
        // TODO: Store the result
        // FIXME: potentials[i] = pot;
    }
}

/*
 * Host function to compute potentials using direct summation.
 * This function is complete - no changes needed here.
 */
extern "C" void compute_potential_direct(
    const float *h_x, const float *h_y, const float *h_z,
    const float *h_masses,
    float *h_potentials,
    int n_bodies,
    float G)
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
    
    compute_potential_kernel<<<blocks, threads_per_block>>>(
        d_x, d_y, d_z, d_masses, d_potentials, n_bodies, G);
    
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
    printf("CUDA Direct Summation Skeleton\n");
    printf("TODO: Implement the compute_potential_kernel function\n");
    
    // TODO: Add test code here if desired
    // You can load data from a .npz file or generate test data
    
    return 0;
}
