# Entropy-Based CPU Scheduler

## 🎓 Advanced Operating Systems Project

A novel CPU scheduling simulation platform that utilizes **Shannon's Entropy** to dynamically adjust process priorities based on their behavior predictability. This project demonstrates advanced OS concepts through an interactive, educational web interface.

![Project Banner](static/images/banner_placeholder.png)

---

## 🚀 Key Features

### 1. Novel Scheduling Algorithm
- **Entropy-Based Scheduler**: Uses Information Theory to analyze process burst history.
- **Dynamic Priority**: Predictable processes (low entropy) get higher priority.
- **Adaptive Behavior**: Adjusts in real-time to changing process patterns.

### 2. Classical Algorithms Implemented
- **FCFS** (First-Come, First-Served)
- **SJF** (Shortest Job First - Non-preemptive)
- **Round Robin** (Time-sliced)
- **Priority Scheduling** (Static priority)

### 3. Interactive Educational Platform
- **Visual Simulation**: Real-time Gantt charts and process state visualization.
- **Dynamic Help System**: Context-aware educational content for each algorithm.
- **Performance Metrics**: Real-time calculation of Waiting Time, Turnaround Time, Response Time, and CPU Utilization.
- **Algorithm Comparison**: Side-by-side performance analysis of all schedulers.

---

## 🛠️ Installation & Usage

### Prerequisites
- Python 3.8+
- pip

### Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/entropy-scheduler.git
   cd entropy-scheduler
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python web_app.py
   ```

4. **Access the interface**
   Open your browser and navigate to: `http://localhost:5001`

---

## 📚 Theoretical Foundation

### Shannon's Entropy in Scheduling
The core innovation of this project is applying Shannon's Entropy formula to CPU scheduling:

$$ H(X) = -\sum p(i) \log_2 p(i) $$

Where $p(i)$ is the probability of a specific burst duration occurring.

- **Low Entropy ($H \approx 0$)**: The process is highly predictable (e.g., always 10ms bursts).
- **High Entropy ($H > 0$)**: The process is unpredictable (random burst lengths).

**Scheduling Logic**:
The scheduler prioritizes processes with **lower entropy**, rewarding predictability and potentially improving system stability.

---

## 🧪 Testing

Run the included unit tests to verify scheduler logic:

```bash
python3 tests/test_scheduler.py
```

---

## 📂 Project Structure

```
entropy-scheduler/
├── entropy_scheduler/       # Core logic package
│   ├── scheduler.py         # Entropy scheduler implementation
│   ├── classical_schedulers.py # FCFS, SJF, RR, Priority
│   ├── process.py           # Process data structure
│   └── entropy_calculator.py # Information theory logic
├── static/                  # Frontend assets
│   ├── css/                 # Styles (Glassmorphism)
│   ├── js/                  # Interactive logic
│   └── images/              # Assets
├── templates/               # HTML templates
├── tests/                   # Unit tests
├── web_app.py               # Flask application entry point
└── requirements.txt         # Dependencies
```

---

## 👥 Contributors

- **Swamy** - Lead Developer & Researcher

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.