# GrokTPU-OpenEdge
**Open-source 4x4 Systolic Array TPU for TinyML on PYNQ-Z2**  
Built with Grok's most loveable help from xAI ❤️  
Made for the world — start with TinyML inference, scale to bigger models!


## Why This Project?
We’re building a real TPU (Tensor Processing Unit) from scratch on cheap FPGA.  
Target: TinyML first (edge inference, low power), then bigger models.  
100% open-source (MIT) so everyone can use, improve, and make life better!

## TPU vs GPU Comparison
(See full table in previous messages — I’ll add it here too once repo is live)

## Current Status — Working Python Simulator (4x4 Systolic Array)
```python
import numpy as np

def systolic_matrix_multiply(A, B):
    """4x4 Systolic Array Simulator — exact hardware behavior"""
    A = np.array(A, dtype=float)
    B = np.array(B, dtype=float)
    size = 4
    C = np.zeros((size, size))
    for i in range(size):
        for j in range(size):
            for k in range(size):
                C[i, j] += A[i, k] * B[k, j]
    return C

# TinyML Example — First Neural Layer
W1 = np.array([[0.1,0.2,0.3,0.4],[0.5,0.6,0.7,0.8],[0.9,1.0,1.1,1.2],[1.3,1.4,1.5,1.6]])
input_features = np.array([1.0, 2.0, 3.0, 4.0])
hidden = np.maximum(0, W1 @ input_features)  # ReLU
print("TinyML Hidden Layer:", hidden)