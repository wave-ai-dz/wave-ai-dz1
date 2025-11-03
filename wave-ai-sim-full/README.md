# Wave-AI-Sim (Demo) 🌊🤖
**Hybrid Wave Energy Simulation (OWC + Point Absorber) with AI Prediction & Battery Storage**

## Overview
This demo simulates a hybrid marine energy system composed of:
- **Oscillating Water Column (OWC)**
- **Point Absorber (PA)**
- **Battery storage**
- **Simple AI-based wave predictor (moving average)**
- **Rule-based hybrid controller** that allocates generation between OWC and PA based on predicted wave height

The repo contains:
- `src/` : simulation code (plant models, controller, predictor, and sim runner)
- `run_demo.py` : quick command-line runner
- `app.py` : a lightweight Streamlit UI to run and visualize the simulation from the browser
- `requirements.txt` : Python dependencies

## Quick start (local)
1. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # macOS / Linux
   venv\Scripts\activate    # Windows (PowerShell)
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the demo (CLI):
   ```bash
   python run_demo.py
   ```
   This opens matplotlib plots showing wave height (actual vs predicted), power from OWC/PA, and battery SoC.

## Run with Streamlit (web UI)
1. Install streamlit (already in requirements).
2. Start the app:
   ```bash
   streamlit run app.py
   ```
3. The app provides interactive controls (simulation duration, load, predictor window) and shows plots inline.

## Run in Google Colab
1. Open Colab and choose "GitHub" then paste the repo URL (or upload files).
2. Install matplotlib:
   ```python
   !pip install matplotlib
   ```
3. Run the simulation cell (you can copy the `run_demo.py` logic into a Colab cell).

## Project structure
```
wave-ai-sim-full/
├─ README.md
├─ requirements.txt
├─ run_demo.py
├─ app.py
└─ src/
   ├─ plant/
   │  ├─ point_absorber.py
   │  ├─ owc.py
   │  └─ battery.py
   ├─ controllers/
   │  └─ hybrid_controller.py
   ├─ models/
   │  └─ wave_predictor.py
   └─ sim/
      └─ simulation.py
```

## Notes
- This demo uses simplified physical models (linear/quadratic) to focus on control and storage mechanics.
- You can later replace the predictor with a trained LSTM or other model.
- License: MIT (feel free to change).
