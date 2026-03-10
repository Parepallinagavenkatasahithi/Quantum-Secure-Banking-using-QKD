import streamlit as st
import random
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Quantum Bank Security",
    page_icon="🏦",
    layout="wide"
)

# ----------------------------
# CUSTOM STYLE
# ----------------------------
st.markdown("""
<style>
.main {
    background-color: #f4f8ff;
}
hr {
    display: none;
}
.stButton > button {
    background-color: #003366;
    color: white;
    font-size: 16px;
    height: 3em;
    border-radius: 8px;
    border: none;
    transition: all 0.3s ease;
}
.stButton > button:hover {
    background-color: #0055aa !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# HEADER
# ----------------------------
st.title("🏦 Quantum Secure Banking Dashboard")
st.markdown("### Fraud Detection using Quantum Key Distribution (QKD)")

# ----------------------------
# SIDEBAR SETTINGS
# ----------------------------
st.sidebar.header("⚙ Security Settings")

num_qubits = st.sidebar.slider("Number of Qubits", 20, 100, 40)
attacker = st.sidebar.toggle("Enable Attacker (Eve)", False)

threshold = 0.20

# ----------------------------
# QUANTUM SIMULATION FUNCTION
# ----------------------------
def quantum_simulation(num_qubits, attacker=False):

    backend = Aer.get_backend("aer_simulator")

    bank_bits = [random.randint(0, 1) for _ in range(num_qubits)]
    bank_bases = [random.choice(['Z', 'X']) for _ in range(num_qubits)]
    customer_bases = [random.choice(['Z', 'X']) for _ in range(num_qubits)]

    customer_results = []

    for i in range(num_qubits):

        qc = QuantumCircuit(1, 1)

        # Bank encoding
        if bank_bits[i] == 1:
            qc.x(0)
        if bank_bases[i] == 'X':
            qc.h(0)

        # Attacker (Eve)
        if attacker:
            eve_basis = random.choice(['Z', 'X'])
            if eve_basis == 'X':
                qc.h(0)
            qc.measure(0, 0)
            qc.reset(0)

            compiled = transpile(qc, backend)
            result = backend.run(compiled, shots=1).result()
            measured_bit = int(list(result.get_counts().keys())[0])

            if measured_bit == 1:
                qc.x(0)

        # Customer measurement
        if customer_bases[i] == 'X':
            qc.h(0)

        qc.measure(0, 0)

        compiled = transpile(qc, backend)
        result = backend.run(compiled, shots=1).result()
        measured_bit = int(list(result.get_counts().keys())[0])
        customer_results.append(measured_bit)

    matched = 0
    errors = 0
    secret_key = []

    for i in range(num_qubits):
        if bank_bases[i] == customer_bases[i]:
            matched += 1
            secret_key.append(bank_bits[i])
            if bank_bits[i] != customer_results[i]:
                errors += 1

    qber = errors / matched if matched > 0 else 0

    return secret_key, qber


# ----------------------------
# CREATE TABS
# ----------------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "💳 Transaction",
    "📊 Security Analytics",
    "🔬 Live Quantum Circuit",
    "📄 Download Report",
    "ℹ About System"
])

# ============================
# TAB 1 – TRANSACTION
# ============================
with tab1:

    st.subheader("Process Secure Transaction")

    account_number = st.text_input("Account Number")
    amount = st.number_input("Transaction Amount (₹)", min_value=0.0)

    if st.button("🔐 Process Transaction"):

        if account_number == "" or amount == 0:
            st.error("Please enter valid details.")
        else:
            secret_key, qber = quantum_simulation(num_qubits, attacker)

            st.session_state["qber"] = qber
            st.session_state["secret_key"] = secret_key
            st.session_state["amount"] = amount

            if qber < threshold:
                st.success(f"₹ {amount} transferred successfully.")
            else:
                st.error("Fraud Detected! Transaction Blocked.")


# ============================
# TAB 2 – SECURITY ANALYTICS
# ============================
with tab2:

    st.subheader("Quantum Security Analysis")

    if "qber" in st.session_state:

        qber = st.session_state["qber"]
        secret_key = st.session_state["secret_key"]

        col1, col2 = st.columns(2)

        with col1:
            st.metric("QBER (Error Rate)", round(qber, 3))

            if qber < threshold:
                st.success("Secure Channel")
            else:
                st.error("Security Breach")

        with col2:
            st.write("Generated Secret Key")
            st.code(secret_key)

        fig, ax = plt.subplots()
        ax.bar(["QBER"], [qber])
        ax.axhline(y=threshold, linestyle="--")
        ax.set_ylim(0, 1)
        ax.set_ylabel("Error Rate")
        st.pyplot(fig)

        if attacker:
            st.warning("Attacker was active. QBER increased due to quantum disturbance.")
        else:
            st.info("No attacker detected during communication.")

    else:
        st.info("No transaction processed yet.")


# ============================
# TAB 3 – LIVE QUANTUM CIRCUIT
# ============================
with tab3:

    st.subheader("Live Quantum Circuit Visualization")

    if st.button("Generate Sample Quantum Circuit"):

        qc = QuantumCircuit(1, 1)
        qc.h(0)
        qc.measure(0, 0)

        st.write("Sample BB84 Quantum Circuit:")

        try:
            # Try Matplotlib drawing
            fig = qc.draw(output="mpl")
            st.pyplot(fig)
        except Exception:
            # Fallback to text drawing if mpl fails
            st.warning("Graphical circuit unavailable. Showing text version instead.")
            st.text(qc.draw(output="text"))

    st.info("This visualization demonstrates qubit preparation and measurement in QKD.")

# ============================
# TAB 4 – DOWNLOAD REPORT
# ============================
with tab4:

    st.subheader("Download Transaction Report")

    if "qber" in st.session_state:

        report_data = f"""
Quantum Secure Banking Report
------------------------------
Transaction Amount: ₹ {st.session_state['amount']}
QBER: {round(st.session_state['qber'], 3)}
Secret Key Length: {len(st.session_state['secret_key'])}
Security Status: {"Secure" if st.session_state['qber'] < threshold else "Fraud Detected"}
"""

        st.download_button(
            label="📥 Download Report",
            data=report_data,
            file_name="quantum_transaction_report.txt",
            mime="text/plain"
        )

    else:
        st.info("No transaction available to generate report.")


# ============================
# TAB 5 – ABOUT SYSTEM
# ============================
with tab5:

    st.subheader("About the Project")

    st.write("""
This system uses Quantum Key Distribution (QKD) to secure banking transactions.

How it works:
1. Bank encodes secret bits into qubits.
2. Customer measures qubits randomly.
3. Matching bases form a secret key.
4. If attacker intercepts, QBER increases.
5. If QBER > threshold → transaction blocked.
""")

    st.write("This project demonstrates real-world quantum cryptography concepts applied to banking security.")