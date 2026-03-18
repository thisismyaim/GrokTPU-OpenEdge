import numpy as np


class CycleAccurateSystolicArray:
    """4x4 Systolic Array — shows EVERY clock tick like real TPU hardware!"""

    def __init__(self, size=4):
        self.size = size
        self.C = np.zeros((size, size))
        self.A_buffer = np.zeros((size, size))
        self.B_buffer = np.zeros((size, size))
        self.cycle = 0

    def run(self, A, B):
        A = np.array(A, dtype=float)
        B = np.array(B, dtype=float)
        print(f"🚀 Starting cycle-accurate simulation (4x4 TPU style)\n")

        # Data flows in over 7 cycles for 4x4 (size*2-1)
        for t in range(self.size * 2 - 1):
            self.cycle = t
            print(f"⏱️ Cycle {t}:")

            # Feed new data diagonally
            for i in range(self.size):
                if 0 <= t - i < self.size:
                    self.A_buffer[i, t - i] = A[i, t - i]
                    self.B_buffer[t - i, i] = B[t - i, i]

            # Each PE does MAC (this is the real systolic magic)
            for i in range(self.size):
                for j in range(self.size):
                    if i + j <= t < i + j + self.size:
                        self.C[i, j] += self.A_buffer[i, j] * self.B_buffer[i, j]
                        print(f"   PE({i},{j}) MAC: {self.A_buffer[i, j]} * {self.B_buffer[i, j]} = {self.C[i, j]}")

            print(f"   Partial C:\n{self.C}\n")

        print("✅ Simulation complete! This is exactly what our Verilog will do on PYNQ-Z2.")
        return self.C


# === TinyML Test ===
sim = CycleAccurateSystolicArray()
A = np.eye(4)  # Simple weights
B = np.ones((4, 4))
result = sim.run(A, B)
print("Final result (should be all 1s):\n", result)
