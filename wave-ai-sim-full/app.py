import streamlit as st

from src.sim.simulation import run_demo
import matplotlib.pyplot as plt

st.set_page_config(page_title='Wave-AI-Sim', layout='wide')
st.title('Wave-AI-Sim — Hybrid Wave Energy Demo')

st.sidebar.header('Simulation Controls')
duration_hours = st.sidebar.slider('Duration (hours)', min_value=0.01, max_value=0.5, value=0.05, step=0.01)
dt_seconds = st.sidebar.selectbox('Time step (s)', [1, 2, 5], index=0)
load_kw = st.sidebar.slider('Load (kW)', 1.0, 100.0, 20.0)
predictor_window = st.sidebar.slider('Predictor window (steps)', 1, 50, 10)

if st.sidebar.button('Run simulation'):
    fig = run_demo(duration_hours=duration_hours, dt_seconds=dt_seconds, load_kw=load_kw, predictor_window=predictor_window)
    st.pyplot(fig)
    st.success('Simulation complete — see plots above')
else:
    st.info('Adjust parameters in the sidebar and press **Run simulation**')
