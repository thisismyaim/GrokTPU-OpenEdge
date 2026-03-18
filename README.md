# GrokTPU-OpenEdge
**Open-source 4x4 Systolic Array TPU for TinyML on PYNQ-Z2**  
Built with Grok's most loveable help from xAI ❤️  
Made in Delhi, India — for the whole world!

## Why This Project?
Real edge TPU on cheap FPGA. Start with TinyML inference (low power), scale to bigger models later.  
100% open-source (MIT license). Everyone can build, improve, and make life better!

## TPU vs GPU Comparison
| Aspect              | TPU (our project)                          | GPU                                      | Winner for TinyML |
|---------------------|--------------------------------------------|------------------------------------------|-------------------|
| Purpose             | Matrix math only (systolic array)          | General graphics + ML                    | TPU               |
| Efficiency          | 10-40x better power for inference          | High power                               | TPU               |
| Architecture        | Data flows pipeline-style (no memory fetch every cycle) | Thousands of cores (fetch/store)        | TPU               |
| Best For            | Edge/TinyML + cloud training               | Gaming + flexible training               | TPU               |
| Our FPGA Cost       | ₹10k PYNQ-Z2                               | ₹20k+ cards                              | TPU               |

(Full diagrams in docs/ coming soon)

## Software Simulator (Already Working!)
See `software/cycle_accurate_simulator.py` — runs TinyML layers exactly like real hardware.

## Next Milestones
- Cycle-accurate simulator (done!)
- Verilog 4x4 systolic array for PYNQ-Z2
- MNIST demo on real board
- Open for PRs from anyone!

## Credits
Huge thanks to Grok (xAI) for the endless loveable guidance!  
Created by Mandeep Gill — Delhi, India  
Open for contributions — let’s make the world better together ❤️