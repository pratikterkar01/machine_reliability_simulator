import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Reliability Dashboard", layout="wide")

st.title("⚙️ Advanced Reliability Engineering Dashboard")

model = st.sidebar.selectbox(
    "Select Model",
    ["Weibull", "Exponential"]
)

if model == "Weibull":
    st.header("Weibull Reliability")

    time = st.slider("Time", 0.0, 500.0, 50.0)
    shape = st.slider("Shape (β)", 0.5, 5.0, 1.5)
    scale = st.slider("Scale (η)", 10.0, 500.0, 100.0)

    if st.button("Calculate"):
        response = requests.get(
            f"{API_URL}/reliability/weibull",
            params={
                "time": time,
                "shape": shape,
                "scale": scale
            }
        )
        result = response.json()
        st.success(f"Reliability: {result['reliability']:.4f}")

elif model == "Exponential":
    st.header("Exponential Reliability")

    time = st.slider("Time", 0.0, 500.0, 50.0)
    failure_rate = st.slider("Failure Rate (λ)", 0.001, 0.1, 0.01)

    if st.button("Calculate"):
        response = requests.get(
            f"{API_URL}/reliability/exponential",
            params={
                "time": time,
                "failure_rate": failure_rate
            }
        )
        result = response.json()
        st.success(f"Reliability: {result['reliability']:.4f}")
