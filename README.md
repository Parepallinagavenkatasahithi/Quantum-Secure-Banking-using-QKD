# 🏦 Quantum Secure Banking using QKD

## 📌 Project Overview
This project demonstrates a **Quantum Secure Banking System** that detects fraud in banking transactions using **Quantum Key Distribution (QKD)**.

The system simulates secure communication between a bank and a customer. If an attacker intercepts the quantum communication, the **Quantum Bit Error Rate (QBER)** increases, allowing the system to detect fraud and block the transaction.

The application is built as an interactive dashboard using Streamlit and quantum circuits simulated with Qiskit.

---

## ⚛ Key Concept
The project uses the **BB84 Quantum Key Distribution Protocol**.

Process:
1. Bank encodes secret bits into qubits  
2. Customer measures qubits randomly  
3. Matching bases generate a secret key  
4. If an attacker intercepts the qubits, the quantum state changes  
5. Increased QBER indicates possible fraud or eavesdropping

---

## 🚀 Features
- Secure banking transaction simulation  
- Quantum fraud detection using QBER  
- Secret key generation  
- Security analytics dashboard  
- Live quantum circuit visualization  
- Downloadable transaction report  

---

## ⚙ Technologies Used
- Python  
- Streamlit  
- Qiskit  
- Matplotlib  

---

## ▶ How to Run

Install dependencies:

 - pip install streamlit qiskit qiskit-aer matplotlib
   
### Run the application:

 - streamlit run "Quantum Secure Banking using QKD in streamlit.py"

### Open in browser:

http://localhost:8501
## Output

 - The system provides:

 - Generated secret quantum key

 - Quantum Bit Error Rate (QBER)

Transaction status (Approved / Fraud Detected)
