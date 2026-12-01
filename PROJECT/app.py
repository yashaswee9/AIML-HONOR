
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import spectrogram
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error

st.set_page_config(page_title="Predictive Maintenance", layout="wide")

st.title("Industrial Predictive Maintenance System")
st.write("Engine health monitoring and Remaining Useful Life estimation")

@st.cache_resource
def train_model():
    np.random.seed(42)
    data = []

    for engine in range(100):
        life = np.random.randint(80, 121)

        for cycle in range(1, life + 1):
            progress = cycle / life
            data.append([
                cycle,
                np.random.normal(progress, 0.05),
                np.random.normal(progress * 2, 0.1),
                np.random.normal(progress * 3, 0.15),
                life - cycle
            ])

    df = pd.DataFrame(data, columns=[
        "Cycle", "Temperature", "Pressure", "Vibration", "RUL"
    ])

    X = df[["Cycle", "Temperature", "Pressure", "Vibration"]]
    y = df["RUL"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))

    return model, mae, rmse

model, mae, rmse = train_model()

tab1, tab2, tab3 = st.tabs([
    "Dashboard", "RUL Prediction", "Vibration Analysis"
])

with tab1:
    st.header("Engine Monitoring Dashboard")

    engine_data = pd.DataFrame({
        "Parameter": ["Temperature", "Pressure", "Vibration"],
        "Reading": [75, 60, 45],
        "Status": ["Normal", "Normal", "Normal"]
    })

    st.dataframe(engine_data, use_container_width=True)

    col1, col2, col3 = st.columns(3)
    col1.metric("Temperature", "75 °C")
    col2.metric("Pressure", "60 units")
    col3.metric("Vibration", "45 units")

    st.info("All displayed engine readings are simulated.")

with tab2:
    st.header("Remaining Useful Life Prediction")

    cycle = st.number_input("Operating Cycle", 1, 200, 50)
    temperature = st.number_input("Temperature", 0.0, 2.0, 0.5)
    pressure = st.number_input("Pressure", 0.0, 4.0, 1.0)
    vibration = st.number_input("Vibration", 0.0, 6.0, 1.5)

    if st.button("Predict RUL"):
        inputs = pd.DataFrame([[
            cycle, temperature, pressure, vibration
        ]], columns=[
            "Cycle", "Temperature", "Pressure", "Vibration"
        ])

        prediction = max(0, model.predict(inputs)[0])
        st.success(f"Estimated Remaining Useful Life: {prediction:.2f} cycles")

    st.subheader("Model Performance")

    col1, col2 = st.columns(2)
    col1.metric("Mean Absolute Error", f"{mae:.2f}")
    col2.metric("Root Mean Squared Error", f"{rmse:.2f}")

with tab3:
    st.header("Vibration Signal Analysis")

    uploaded_file = st.file_uploader(
        "Upload a CSV file containing vibration readings",
        type=["csv"]
    )

    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        columns = df.select_dtypes(include=np.number).columns.tolist()

        if columns:
            selected = st.selectbox("Select signal column", columns)
            signal = df[selected].dropna().to_numpy(dtype=float)

            if len(signal) >= 16 and np.all(np.isfinite(signal)):
                sampling_rate = st.number_input(
                    "Sampling Rate (Hz)", min_value=1, value=1000
                )

                rms = np.sqrt(np.mean(signal ** 2))
                st.metric("Vibration RMS", f"{rms:.4f}")

                fig, ax = plt.subplots()
                ax.plot(signal)
                ax.set_title("Vibration Signal")
                ax.set_xlabel("Sample")
                ax.set_ylabel("Amplitude")
                st.pyplot(fig)
                plt.close(fig)

                frequencies = np.fft.rfftfreq(
                    len(signal), 1 / sampling_rate
                )
                amplitudes = np.abs(np.fft.rfft(signal)) / len(signal)

                fig, ax = plt.subplots()
                ax.plot(frequencies, amplitudes)
                ax.set_title("Frequency Spectrum")
                ax.set_xlabel("Frequency (Hz)")
                ax.set_ylabel("Amplitude")
                st.pyplot(fig)
                plt.close(fig)

                frequencies, times, power = spectrogram(
                    signal, fs=sampling_rate
                )

                fig, ax = plt.subplots()
                ax.pcolormesh(
                    times, frequencies,
                    10 * np.log10(power + 1e-12),
                    shading="auto"
                )
                ax.set_title("Vibration Spectrogram")
                ax.set_xlabel("Time (seconds)")
                ax.set_ylabel("Frequency (Hz)")
                st.pyplot(fig)
                plt.close(fig)
            else:
                st.error("Please upload at least 16 valid numeric readings.")
        else:
            st.error("No numeric column found in the CSV file.")
    else:
        st.info("Upload a CSV file to analyse vibration readings.")
