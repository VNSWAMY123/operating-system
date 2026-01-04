# Quick Start Guide

## Installation

1. **Navigate to the project directory:**
   ```bash
   cd /Users/swamy/osel/operating-system
   ```

2. **Install dependencies:**
   ```bash
   pip3 install -r requirements.txt
   ```

## Running the Simulation

### Basic Usage

Run with default settings (mixed workload, 10 processes):
```bash
python3 main.py
```

### Different Workload Types

**Stable Workload** (predictable processes):
```bash
python3 main.py --workload stable --processes 10
```

**Bursty Workload** (unpredictable processes):
```bash
python3 main.py --workload bursty --processes 10
```

**Mixed Workload** (combination):
```bash
python3 main.py --workload mixed --processes 15
```

### Custom Example

See entropy calculation in action:
```bash
python3 main.py --example
```

### Without Visualization

Run faster without generating plots:
```bash
python3 main.py --workload mixed --no-visualize
```

### Reproducible Results

Use a random seed:
```bash
python3 main.py --workload mixed --seed 42
```

## Running Tests

Verify the implementation:
```bash
python3 test_scheduler.py
```

## Understanding the Output

### Performance Metrics

- **Avg Waiting Time**: Average time processes spend waiting in the ready queue
- **Avg Turnaround Time**: Average total time from arrival to completion
- **Avg Response Time**: Average time from arrival to first execution
- **CPU Utilization**: Percentage of time CPU is actively executing processes
- **Context Switches**: Number of times the scheduler switches between processes

### Entropy Values

- **0.0 - 0.3**: Very Stable (highly predictable burst pattern)
- **0.3 - 0.6**: Stable (somewhat predictable)
- **0.6 - 0.8**: Moderate (mixed predictability)
- **0.8 - 0.95**: Unpredictable (irregular bursts)
- **0.95 - 1.0**: Highly Unpredictable (very random bursts)

### Interpreting Results

The entropy-based scheduler should show:
- **Lower waiting times** for stable processes
- **Better fairness** across different process types
- **More context switches** (due to dynamic priority adjustment)
- **Competitive or better** overall performance vs classical algorithms

## Visualizations

When visualization is enabled, the following files are generated in the `results/` directory:

1. **Gantt Charts**: Timeline showing when each process executes
2. **Metrics Comparison**: Bar charts comparing all schedulers
3. **Entropy Evolution**: How entropy changes as processes execute
4. **Process Tables**: Detailed metrics for each process

## Example Output

```
======================================================================
PERFORMANCE METRICS
======================================================================

Scheduler            Avg Wait     Avg TAT      Avg Resp     CPU %      Switches  
----------------------------------------------------------------------
Entropy-Based        45.20        95.40        12.30        87.50      25        
FCFS                 52.80        103.00       15.60        85.20      10        
SJF                  38.90        89.10        14.20        88.10      10        
Round Robin          48.30        98.50        8.70         86.40      42        
Priority             50.10        100.30       13.80        85.90      10        
======================================================================
```

## Customizing the Scheduler

Edit `main.py` to customize scheduler parameters:

```python
scheduler = EntropyScheduler(
    window_size=10,        # Number of recent bursts to track
    time_quantum=4,        # Time slice for execution
    entropy_weight=0.7     # Weight for entropy in priority (0-1)
)
```

## Creating Custom Workloads

Use `process_generator.py` to create custom process sets:

```python
from process_generator import ProcessGenerator

# Generate custom workload
processes = ProcessGenerator.generate_custom_workload([
    {'pid': 0, 'arrival_time': 0, 'bursts': [10, 10, 11], 'priority': 1},
    {'pid': 1, 'arrival_time': 2, 'bursts': [5, 20, 8], 'priority': 2},
    # Add more processes...
])
```

## Troubleshooting

### Module Not Found Error

If you get `ModuleNotFoundError`, ensure dependencies are installed:
```bash
pip3 install numpy matplotlib seaborn pandas
```

### Python Command Not Found

Use `python3` instead of `python`:
```bash
python3 main.py
```

### Visualization Issues

If plots don't display, try:
1. Running with `--no-visualize` flag
2. Checking that matplotlib is properly installed
3. Viewing saved images in the `results/` directory

## Next Steps

1. **Experiment** with different workload types and sizes
2. **Analyze** the generated visualizations
3. **Compare** entropy-based scheduler with classical algorithms
4. **Modify** scheduler parameters to see their effects
5. **Create** custom workloads to test specific scenarios

## Support

For issues or questions, refer to:
- `README.md` for detailed documentation
- `test_scheduler.py` for usage examples
- Source code comments for implementation details
