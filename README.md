# 🛡️ Project Q-SHELTER

**Quantum-Secure, Humanitarian, Ethical, & Logistics Technology for Emergency Response**

[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-FF4B4B?logo=streamlit)](https://streamlit.io/)
[![Qiskit](https://img.shields.io/badge/Quantum-Qiskit-6929C4?logo=qiskit)](https://qiskit.org/)
[![TensorFlow](https://img.shields.io/badge/AI-TensorFlow-FF6F00?logo=tensorflow)](https://tensorflow.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🌟 Overview

Project Q-SHELTER is a visionary hackathon prototype designed to revolutionize disaster response. It addresses the critical inefficiencies in the initial 72-hour window following a natural disaster by integrating cutting-edge technologies into a unified, ethical platform.

Our solution leverages a **simulated data fabric**, a **mock AI damage assessment model**, and a **quantum-inspired optimization algorithm** to demonstrate how we can make disaster response faster, more efficient, and secure.

**Watch our Hackathon Pitch Video:** [Link to your video here]

## 🚀 Inspiration

During disasters like hurricanes, earthquakes, and wildfires, response efforts are plagued by:
- **Chaotic Data Ecosystems:** Siloed information leads to duplicated efforts and critical gaps in aid.
- **Insecure Communications:** Vulnerable systems risk sensitive data and disrupt supply chains.
- **Unoptimized Logistics:** Routing aid through damaged infrastructure is a complex problem that classical computers struggle to solve in real-time.

We asked: *What if we could use quantum computing and AI to orchestrate chaos into clarity?* Project Q-SHELTER is our answer.

## ⚙️ How It Works (Proof-of-Concept)

The prototype is built on three core pillars, integrated into a single Streamlit dashboard:

1.  **Simulated Humanitarian Data Fabric:**
    - Creates a unified view of a simulated disaster zone with key locations (hospitals, shelters, etc.).
    - Generates mock social media aid requests using natural language processing (NLP) concepts.

2.  **Collaborative Intelligence Core (Simulated):**
    - Features a mock Convolutional Neural Network (CNN) for damage assessment. For the PoC, it classifies simulated "satellite imagery" based on color analysis (e.g., red = high damage, green = low damage).
    - Parses simulated social media requests to extract key information like location and need.

3.  **Logistics Quantum Optimizer (LQO):**
    - The heart of our innovation. We model the aid routing problem as a **Traveling Salesperson Problem (TSP)**.
    - We implement a **Quantum Approximate Optimization Algorithm (QAOA)** using `Qiskit` to find the most efficient route for aid trucks from a central warehouse to all disaster points.
    - *Note:* This PoC runs on a quantum simulator, showcasing the algorithm's potential on near-term quantum hardware.

## 🖥️ Dashboard Preview

### Main Dashboard
The main interface provides a unified operational view of the disaster zone, including the map, aid requests, and optimization controls.
![Main Dashboard](<img width="2239" height="1112" alt="image" src="https://github.com/user-attachments/assets/98b126d8-b8b8-45c8-a64f-6caa9dcad24c" />) 

### AI Damage Assessment
This panel shows how our mock AI model analyzes satellite imagery to assess damage levels and prioritize response zones.
![AI Analysis](<img width="811" height="1109" alt="image" src="https://github.com/user-attachments/assets/67255d37-7300-4606-8bb8-9f718011c8c1" />)

### Quantum Optimization Results
After clicking "Calculate Optimal Routes," the QAOA algorithm computes and displays the most efficient path for delivering aid.
![Quantum Results](<img width="1484" height="966" alt="image" src="https://github.com/user-attachments/assets/dc7a3f79-409b-4210-b833-2d3b586c7320" />)

## 🛠️ Tech Stack

- **Frontend & Dashboard:** `Streamlit`, `Plotly`
- **Quantum Computing:** `Qiskit`, `QAOA Algorithm`
- **Artificial Intelligence:** `TensorFlow` (Conceptual), `PIL` (for image analysis)
- **Data Processing & Simulation:** `Pandas`, `NumPy`
- **Geospatial Visualization:** `Folium`/`Plotly` (for mapping)

## 📦 Installation & Setup

To run this prototype locally, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/project-q-shelter.git
    cd project-q-shelter
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: .\venv\Scripts\activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Streamlit application:**
    ```bash
    streamlit run app.py
    ```

5.  **Open your browser** and go to `http://localhost:8501`.

## 🧠 How to Use the Prototype

1.  **View the Map:** The landing page shows a map of the simulated disaster area with key points of interest.
2.  **See Aid Requests:** Check the sidebar for a list of simulated aid requests pulled from "social media."
3.  **Analyze Damage:** A simulated satellite image is automatically analyzed. The AI's damage assessment is displayed (Low/Medium/High).
4.  **Run the Quantum Optimizer:** Click the **"Calculate Optimal Routes"** button in the sidebar. Watch the console for output from the quantum algorithm (this may take a moment).
5.  **View the Results:** The optimal route for aid delivery will be drawn on the map, connecting the points in the most efficient order.

## 🔮 Future Roadmap

- [ ] Integrate with real APIs (e.g., Twitter, NASA satellites, OpenStreetMap).
- [ ] Train a real CNN on disaster imagery datasets (e.g., xView2).
- [ ] Develop a true hybrid quantum-classical algorithm for larger-scale VRP problems.
- [ ] Implement a blockchain-based integrity system for the data fabric.
- [ ] Containerize the application using Docker for easier deployment.


## 📄 License

This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.

## 🙏 Acknowledgments

- **IBM** and the `Qiskit` team for their incredible quantum computing framework and educational resources.
- **Streamlit** for making it incredibly fast to build beautiful data apps.
- The organizers and mentors of [Hackathon Name] for the opportunity and inspiration.
