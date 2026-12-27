# Load balancing with C++ and pybind11

The [CoreXY truck loader](https://github.com/someone192/CoreXY-truck-loader) places boxes on a grid. I ported the simulated annealing experiment to C++ so I could call it from Python and study larger instances separately from the robot.

## How to read the project

| File | Role |
| --- | --- |
| `anneal.cpp` and `anneal.h` | Solver implementation and declarations |
| `pybind_module.cpp` | Python bindings |
| `main.py` | Python entry point |
| `CMakeLists.txt` and `build.sh` | Build configuration and helper |
| `requirements.txt` | Python dependencies |

## Follow the call

In `main.py`, the sample groups masses and specifies a 3D loading space, a target and axle parameters. The script calls `my_module.anneal_3d`. In `pybind_module.cpp`, pybind11 exposes the C++ routine to Python. Start with `greedy_start` in `anneal.cpp` to see how the initial placement is chosen.

The original `run.sh` calls `build.sh`, which removes the local build directory before compiling, and then launches `main.py`. Preserve any work in that directory before rebuilding.

## A small, reproducible comparison

Run `python3 examples/grid_reference.py` with Python 3.9 or later. This standalone reference uses only the standard library. It checks every placement of five labeled boxes on a 3 × 3 grid. It is an educational example added for the portfolio, separate from the C++ implementation and its original results.

| Example | Center offset |
| --- | --- |
| Starting layout | 76.94 mm |
| Greedy placement followed by improving swaps | 8.94 mm |
| Best of 15,120 placements | 0.00 mm |

## What I would measure next

The earlier loader notes report that annealing and random swaps both reached approximately 0.3 mm of calculated offset on a 20-box problem. The original run logs are unavailable. To investigate larger cases, I would fix the initial placement, random seeds and evaluation budget, then record runtime and final offset separately.

## Development environment

On Linux, create a Python virtual environment with `python3 -m venv .venv`, activate it with `source .venv/bin/activate` and install the listed dependencies with `python -m pip install -r requirements.txt`. Review the CMake configuration and build helper before building the extension for your Python version. The native build has not been revalidated for this documentation update.
