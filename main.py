from software import cycle_accurate_simulator
import numpy as np

if __name__ == "__main__":
    sim = cycle_accurate_simulator.CycleAccurateSystolicArray()
    A = np.eye(4)  # Simple weights
    B = np.ones((4, 4))
    result = sim.run(A, B)
    print("Final result (should be all 1s):\n", result)