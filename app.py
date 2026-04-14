import streamlit as st
import matplotlib.pyplot as plt
from bb84 import generate_key
from otp import generate_otp

# Page config
st.set_page_config(page_title="Quantum OTP", layout="centered")

# Styling
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: white;
    }
    h1 {
        text-align: center;
        color: #00ffd5;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1>🔐 Quantum Secured OTP System</h1>", unsafe_allow_html=True)
st.write("Secure authentication using BB84 Quantum Protocol ⚛️")

# Eve toggle
eve_present = st.checkbox("🚨 Simulate Eavesdropper (Eve)")

if st.button("Generate Key & OTP"):
    key, bits, s_bases, r_bases, error_rate = generate_key(eve=eve_present)

    # Display values
    st.subheader("🔑 Quantum Key Generation")
    st.write("Sender Bits:", bits)
    st.write("Sender Bases:", s_bases)
    st.write("Receiver Bases:", r_bases)
    st.write("Shared Key:", key)

    # Error Rate
    st.subheader("📊 Error Rate")
    st.write(f"Error Rate: {round(error_rate, 2)}")

    if error_rate > 0.2:
        st.error("⚠️ Eavesdropping Detected!")
    else:
        st.success("✅ Secure Communication")

    # Graph
    st.subheader("📈 Error Rate Visualization")

    error_values = [error_rate] * 10
    fig, ax = plt.subplots()
    ax.plot(error_values, marker='o')
    ax.set_title("Error Rate Trend")
    ax.set_xlabel("Trials")
    ax.set_ylabel("Error Rate")

    st.pyplot(fig)

    # Step-by-step BB84
    st.subheader("🔍 BB84 Step-by-Step")

    for i in range(len(bits)):
        st.write(f"Qubit {i+1}")
        st.write(f"Sender Bit: {bits[i]}")
        st.write(f"Sender Basis: {s_bases[i]}")
        st.write(f"Receiver Basis: {r_bases[i]}")

        if s_bases[i] == r_bases[i]:
            st.success("✔ Match → Kept")
        else:
            st.warning("✖ Mismatch → Discarded")

    # OTP
    otp = generate_otp(key)
    st.session_state.otp = otp

    st.subheader("🔢 Generated OTP")
    st.success(otp)

# OTP Verification
st.subheader("🔐 Verify OTP")

user_input = st.text_input("Enter OTP")

if st.button("Verify"):
    if "otp" in st.session_state:
        if user_input == st.session_state.otp:
            st.success("Access Granted ✅")
        else:
            st.error("Access Denied ❌")
    else:
        st.warning("Generate OTP first")