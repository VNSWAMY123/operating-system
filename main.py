"""
Main simulation script for Entropy-Based CPU Scheduling Algorithm.

This script demonstrates the entropy-based scheduler and compares it with
classical scheduling algorithms.
"""

import argparse
from entropy_scheduler import (
    EntropyScheduler,
    FCFSScheduler,
    SJFScheduler,
    RoundRobinScheduler,
    PriorityScheduler
)
from process_generator import ProcessGenerator
from visualizer import SchedulerVisualizer
import random


def run_simulation(workload_type='mixed', num_processes=10, visualize=True):
    """
    Run scheduling simulation with specified workload.
    
    Args:
        workload_type (str): Type of workload ('stable', 'bursty', 'mixed')
        num_processes (int): Number of processes
        visualize (bool): Whether to generate visualizations
        entropy_mode (str): Mode for Entropy-Based scheduler ('dynamic', 'non-preemptive', 'preemptive')
        time_quantum (int): Time quantum for preemption (default 4)
    """
    print(f"\n{'='*70}")
    print(f"ENTROPY-BASED CPU SCHEDULING SIMULATION")
    print(f"{'='*70}")
    print(f"Workload Type: {workload_type.upper()}")
    print(f"Number of Processes: {num_processes}")
    print(f"{'='*70}\n")
    
    # Generate workload
    if workload_type == 'stable':
        processes = ProcessGenerator.generate_stable_workload(num_processes)
    elif workload_type == 'bursty':
        processes = ProcessGenerator.generate_bursty_workload(num_processes)
    elif workload_type == 'mixed':
        processes = ProcessGenerator.generate_mixed_workload(num_processes)
    else:
        print(f"Unknown workload type: {workload_type}. Using 'mixed'.")
        processes = ProcessGenerator.generate_mixed_workload(num_processes)
    
    # Print workload summary
    ProcessGenerator.print_workload_summary(processes)
    
    # Initialize schedulers
    schedulers = {
        f'Entropy ({entropy_mode})': EntropyScheduler(window_size=10, time_quantum=time_quantum, entropy_weight=0.7, mode=entropy_mode),
        'FCFS': FCFSScheduler(),
        'SJF': SJFScheduler(),
        'Round Robin': RoundRobinScheduler(time_quantum=time_quantum),
        'Priority': PriorityScheduler()
    }
    
    # Run each scheduler
    results = {}
    print(f"\n{'='*70}")
    print("RUNNING SCHEDULERS...")
    print(f"{'='*70}\n")
    
    for name, scheduler in schedulers.items():
        print(f"Running {name}...", end=' ')
        metrics = scheduler.schedule(processes)
        gantt = scheduler.get_gantt_chart()
        completed = scheduler.get_completed_processes()
        
        results[name] = {
            'metrics': metrics,
            'gantt': gantt,
            'processes': completed
        }
        print("✓ Done")
    
    # Print results
    print(f"\n{'='*70}")
    print("PERFORMANCE METRICS")
    print(f"{'='*70}\n")
    
    print(f"{'Scheduler':<20} {'Avg Wait':<12} {'Avg TAT':<12} {'Avg Resp':<12} {'CPU %':<10} {'Switches':<10}")
    print(f"{'-'*70}")
    
    for name, data in results.items():
        m = data['metrics']
        print(f"{name:<20} {m['avg_waiting_time']:<12.2f} {m['avg_turnaround_time']:<12.2f} "
              f"{m['avg_response_time']:<12.2f} {m['cpu_utilization']:<10.2f} {m['context_switches']:<10}")
    
    print(f"{'='*70}\n")
    
    # Calculate improvements
    entropy_name = f'Entropy ({entropy_mode})'
    entropy_metrics = results[entropy_name]['metrics']
    
    print(f"\n{'='*70}")
    print(f"{entropy_name.upper()} IMPROVEMENTS")
    print(f"{'='*70}\n")
    
    for name, data in results.items():
        if name == entropy_name:
            continue
        
        m = data['metrics']
        wait_improvement = ((m['avg_waiting_time'] - entropy_metrics['avg_waiting_time']) / 
                           m['avg_waiting_time'] * 100) if m['avg_waiting_time'] > 0 else 0
        tat_improvement = ((m['avg_turnaround_time'] - entropy_metrics['avg_turnaround_time']) / 
                          m['avg_turnaround_time'] * 100) if m['avg_turnaround_time'] > 0 else 0
        
        print(f"vs {name}:")
        print(f"  Waiting Time: {wait_improvement:+.2f}%")
        print(f"  Turnaround Time: {tat_improvement:+.2f}%")
        print()
    
    print(f"{'='*70}\n")
    
    # Visualize results
    if visualize:
        print("Generating visualizations...\n")
        viz = SchedulerVisualizer()
        viz.create_comprehensive_report(results, workload_type, output_dir='results')
    
    return results


def run_custom_example():
    """Run a custom example with predefined processes."""
    print(f"\n{'='*70}")
    print("CUSTOM EXAMPLE: Demonstrating Entropy Calculation")
    print(f"{'='*70}\n")
    
    # Create custom processes with specific patterns
    custom_specs = [
        # Stable process (low entropy)
        {'pid': 0, 'arrival_time': 0, 'bursts': [10, 10, 11, 10, 10], 'priority': 2},
        
        # Bursty process (high entropy)
        {'pid': 1, 'arrival_time': 2, 'bursts': [5, 20, 8, 25, 10], 'priority': 1},
        
        # Periodic process (medium entropy)
        {'pid': 2, 'arrival_time': 4, 'bursts': [8, 15, 8, 15, 8], 'priority': 3},
        
        # Increasing process
        {'pid': 3, 'arrival_time': 6, 'bursts': [5, 8, 11, 14, 17], 'priority': 2},
        
        # Another stable process
        {'pid': 4, 'arrival_time': 8, 'bursts': [12, 13, 12, 12, 13], 'priority': 1},
    ]
    
    processes = ProcessGenerator.generate_custom_workload(custom_specs)
    ProcessGenerator.print_workload_summary(processes)
    
    # Run entropy-based scheduler
    scheduler = EntropyScheduler(window_size=10, time_quantum=4, entropy_weight=0.7)
    metrics = scheduler.schedule(processes)
    completed = scheduler.get_completed_processes()
    
    # Show entropy values
    print(f"\n{'='*70}")
    print("ENTROPY ANALYSIS")
    print(f"{'='*70}\n")
    print(f"{'Process':<12} {'Burst Pattern':<30} {'Entropy':<12} {'Category':<20}")
    print(f"{'-'*70}")
    
    from entropy_scheduler import EntropyCalculator
    calc = EntropyCalculator()
    
    for p in sorted(completed, key=lambda x: x.pid):
        if p.burst_history:
            entropy = calc.calculate_normalized_entropy(p.burst_history)
            category = calc.get_entropy_category(entropy)
            bursts_str = str(p.burst_history[:5])
            print(f"P{p.pid:<11} {bursts_str:<30} {entropy:<12.4f} {category:<20}")
    
    print(f"{'='*70}\n")
    
    # Visualize
    viz = SchedulerVisualizer()
    viz.plot_gantt_chart(scheduler.get_gantt_chart(), 
                        title="Entropy-Based Scheduler - Custom Example")
    viz.plot_entropy_evolution(completed)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Entropy-Based CPU Scheduling Algorithm Simulation',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --workload mixed --processes 10
  python main.py --workload stable --processes 15 --no-visualize
  python main.py --example
        """
    )
    
    parser.add_argument('--workload', type=str, default='mixed',
                       choices=['stable', 'bursty', 'mixed'],
                       help='Type of workload to generate')
    parser.add_argument('--processes', type=int, default=10,
                       help='Number of processes to generate')
    parser.add_argument('--no-visualize', action='store_true',
                       help='Disable visualization')
    parser.add_argument('--entropy-mode', type=str, default='dynamic',
                       choices=['dynamic', 'non-preemptive', 'preemptive'],
                       help='Mode for Entropy-Based scheduler')
    parser.add_argument('--example', action='store_true',
                       help='Run custom example demonstrating entropy')
    parser.add_argument('--seed', type=int, default=None,
                       help='Random seed for reproducibility')
    parser.add_argument('--quantum', type=int, default=4,
                       help='Time quantum for Round Robin and Dynamic Entropy (1-10)')
    
    args = parser.parse_args()
    
    # Set random seed if provided
    if args.seed is not None:
        random.seed(args.seed)
        print(f"Random seed set to: {args.seed}")
    
    if args.example:
        run_custom_example()
    else:
        run_simulation(
            workload_type=args.workload,
            num_processes=args.processes,
            visualize=not args.no_visualize,
            entropy_mode=args.entropy_mode,
            time_quantum=args.quantum
        )


if __name__ == '__main__':
    main()
