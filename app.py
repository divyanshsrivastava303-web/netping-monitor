import streamlit as st
import time
import urllib.request
import pandas as pd
import plotly.express as px

st.title("NetPing 🌐")
st.subheader("Uptime Monitor & Latency Grapher")

target = st.text_input("Enter Target URL:", "https://www.google.com")

if st.button("Check Availability"):
    results = []
    
    with st.spinner("Pinging destination 5 times..."):
        for i in range(5):
            start = time.time()
            status_code = 0
            try:
                # Disable SSL check for simple ping test
                response = urllib.request.urlopen(target, timeout=3)
                status_code = response.getcode()
            except Exception as e:
                status_code = 500
                
            latency = (time.time() - start) * 1000
            results.append({"Attempt": i+1, "Latency (ms)": latency, "Status": status_code})
            time.sleep(0.5)
            
    df = pd.DataFrame(results)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Avg Latency", f"{df['Latency (ms)'].mean():.1f} ms")
        st.metric("Connection Status", "ONLINE" if df["Status"].iloc[-1] == 200 else "ERROR")
    with col2:
        fig = px.line(df, x="Attempt", y="Latency (ms)", markers=True, title="Latency Timeline")
        st.plotly_chart(fig, use_container_width=True)
