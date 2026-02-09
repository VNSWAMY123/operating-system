"""
Interactive Web Application for Entropy-Based CPU Scheduling Algorithm.
Uses Flask to create a web interface for selecting and visualizing schedulers.
"""

from flask import Flask, render_template, jsonify, request
import json
import io
import base64
import matplotlib
import statistics
import numpy as np
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns

from entropy_scheduler import (
    EntropyScheduler,
    FCFSScheduler,
    SJFScheduler,
    RoundRobinScheduler,
    PriorityScheduler,
    Process
)
from process_generator import ProcessGenerator
from entropy_scheduler import EntropyCalculator

app = Flask(__name__)
app.config['SECRET_KEY'] = 'entropy-scheduler-2026'

# Set plotting style
sns.set_palette("husl")


@app.route('/')
def index():
    """Render the welcome/landing page."""
    return render_template('welcome.html')


@app.route('/app')
def app_page():
    """Render the main simulator application."""
    import time
    return render_template('index.html', cache_bust=int(time.time()))


@app.route('/learn')
def learn():
    """Render the interactive learning journey."""
    return render_template('learning.html')


@app.route('/api/schedulers')
def get_schedulers():
    """Get list of available schedulers."""
    schedulers = [
        {'id': 'entropy_dynamic', 'name': 'Entropy (Dynamic)', 'description': 'Original behavior with time quantum and learning'},
        {'id': 'entropy_non_preemptive', 'name': 'Entropy (Non-preemptive)', 'description': 'Static priority, runs until completion'},
        {'id': 'entropy_preemptive', 'name': 'Entropy (Preemptive)', 'description': 'Static priority, preemption on arrival of higher priority'},
        {'id': 'fcfs', 'name': 'FCFS', 'description': 'First Come First Serve'},
        {'id': 'sjf', 'name': 'SJF', 'description': 'Shortest Job First'},
        {'id': 'rr', 'name': 'Round Robin', 'description': 'Time-sliced scheduling'},
        {'id': 'priority', 'name': 'Priority', 'description': 'Priority-based scheduling'}
    ]
    return jsonify(schedulers)


@app.route('/api/workloads')
def get_workloads():
    """Get list of available workload types."""
    workloads = [
        {'id': 'stable', 'name': 'Stable Workload', 'description': 'Predictable processes (low entropy)'},
        {'id': 'bursty', 'name': 'Bursty Workload', 'description': 'Unpredictable processes (high entropy)'},
        {'id': 'mixed', 'name': 'Mixed Workload', 'description': 'Combination of different patterns'},
        {'id': 'custom', 'name': 'Custom Example', 'description': 'Predefined demonstration'}
    ]
    return jsonify(workloads)


@app.route('/api/simulate', methods=['POST'])
def simulate():
    """Run simulation with selected scheduler and workload."""
    try:
        data = request.json
        
        # Validate inputs
        scheduler_id = data.get('scheduler', 'entropy_dynamic')
        valid_schedulers = ['entropy', 'entropy_dynamic', 'entropy_non_preemptive', 'entropy_preemptive', 'fcfs', 'sjf', 'rr', 'priority']
        if scheduler_id not in valid_schedulers:
            return jsonify({'error': f'Invalid scheduler. Must be one of: {", ".join(valid_schedulers)}'}), 400
        
        workload_id = data.get('workload', 'mixed')
        valid_workloads = ['stable', 'bursty', 'mixed', 'custom']
        if workload_id not in valid_workloads:
            return jsonify({'error': f'Invalid workload. Must be one of: {", ".join(valid_workloads)}'}), 400
        
        num_processes = data.get('num_processes', 8)
        if not isinstance(num_processes, int) or not (1 <= num_processes <= 20):
            return jsonify({'error': 'Number of processes must be an integer between 1 and 20'}), 400
        
        time_quantum = data.get('time_quantum', 4)
        if not isinstance(time_quantum, int) or not (1 <= time_quantum <= 10):
            return jsonify({'error': 'Time quantum must be an integer between 1 and 10'}), 400
        
        # Generate workload
        if workload_id == 'stable':
            processes = ProcessGenerator.generate_stable_workload(num_processes)
        elif workload_id == 'bursty':
            processes = ProcessGenerator.generate_bursty_workload(num_processes)
        elif workload_id == 'custom':
            processes = generate_custom_workload()
        else:
            processes = ProcessGenerator.generate_mixed_workload(num_processes)
        
        # Validate generated processes
        if not processes:
            return jsonify({'error': 'Failed to generate processes'}), 500
        
        # Create scheduler
        if scheduler_id == 'entropy' or scheduler_id == 'entropy_dynamic':
            scheduler = EntropyScheduler(window_size=10, time_quantum=time_quantum, entropy_weight=0.7, mode='dynamic')
        elif scheduler_id == 'entropy_non_preemptive':
            scheduler = EntropyScheduler(window_size=10, entropy_weight=0.7, mode='non-preemptive')
        elif scheduler_id == 'entropy_preemptive':
            scheduler = EntropyScheduler(window_size=10, entropy_weight=0.7, mode='preemptive')
        elif scheduler_id == 'fcfs':
            scheduler = FCFSScheduler()
        elif scheduler_id == 'sjf':
            scheduler = SJFScheduler()
        elif scheduler_id == 'rr':
            scheduler = RoundRobinScheduler(time_quantum=time_quantum)
        else:
            scheduler = PriorityScheduler()
        
        # Run simulation
        metrics = scheduler.schedule(processes)
        gantt = scheduler.get_gantt_chart()
        completed = scheduler.get_completed_processes()
        
        # Generate visualizations
        gantt_chart = generate_gantt_chart(gantt, scheduler_id)
        metrics_chart = generate_metrics_chart(metrics, scheduler_id)
        
        # Calculate entropy for processes if entropy scheduler
        entropy_data = []
        if 'entropy' in scheduler_id:
            calc = EntropyCalculator()
            for p in sorted(completed, key=lambda x: x.pid):
                # For non-dynamic modes, entropy is calculated once using all bursts
                # We can show the same entropy here
                if p.burst_history or (hasattr(p, 'entropy') and p.entropy > 0):
                    entropy = p.entropy
                    category = calc.get_entropy_category(entropy)
                    entropy_data.append({
                        'pid': p.pid,
                        'entropy': round(entropy, 4),
                        'category': category,
                        'bursts': p.burst_history if p.burst_history else p.burst_times
                    })
        
        # Prepare process data
        process_data = []
        for p in sorted(completed, key=lambda x: x.pid):
            process_data.append({
                'pid': p.pid,
                'arrival': p.arrival_time,
                'burst': p.total_burst_time,
                'waiting': p.waiting_time,
                'turnaround': p.turnaround_time,
                'response': p.response_time
            })
        
        return jsonify({
            'metrics': {
                'avg_waiting_time': round(metrics['avg_waiting_time'], 2),
                'avg_turnaround_time': round(metrics['avg_turnaround_time'], 2),
                'avg_response_time': round(metrics['avg_response_time'], 2),
                'cpu_utilization': round(metrics['cpu_utilization'], 2),
                'throughput': round(metrics['throughput'], 4),
                'context_switches': metrics['context_switches'],
                'total_time': metrics['total_time']
            },
            'gantt_chart': gantt_chart,
            'metrics_chart': metrics_chart,
            'processes': process_data,
            'entropy_data': entropy_data
        })
    
    except ValueError as e:
        return jsonify({'error': f'Invalid input: {str(e)}'}), 400
    except Exception as e:
        print(f"Simulation error: {str(e)}")  # Log for debugging
        return jsonify({'error': f'Simulation failed: {str(e)}'}), 500


@app.route('/api/compare', methods=['POST'])
def compare():
    """Compare all schedulers with the same workload."""
    try:
        data = request.json
        workload_id = data.get('workload', 'mixed')
        valid_workloads = ['stable', 'bursty', 'mixed', 'custom']
        if workload_id not in valid_workloads:
            return jsonify({'error': f'Invalid workload. Must be one of: {", ".join(valid_workloads)}'}), 400
            
        num_processes = data.get('num_processes', 8)
        if not isinstance(num_processes, int) or not (1 <= num_processes <= 20):
            return jsonify({'error': 'Number of processes must be an integer between 1 and 20'}), 400
        
        # Generate workload
        if workload_id == 'stable':
            processes = ProcessGenerator.generate_stable_workload(num_processes)
        elif workload_id == 'bursty':
            processes = ProcessGenerator.generate_bursty_workload(num_processes)
        elif workload_id == 'custom':
            processes = generate_custom_workload()
        else:
            processes = ProcessGenerator.generate_mixed_workload(num_processes)
            
        if not processes:
            return jsonify({'error': 'Failed to generate processes'}), 500
        
        # Run all schedulers
        schedulers = {
            'Entropy (Dynamic)': EntropyScheduler(window_size=10, time_quantum=4, entropy_weight=0.7, mode='dynamic'),
            'Entropy (Non-preemptive)': EntropyScheduler(window_size=10, entropy_weight=0.7, mode='non-preemptive'),
            'Entropy (Preemptive)': EntropyScheduler(window_size=10, entropy_weight=0.7, mode='preemptive'),
            'FCFS': FCFSScheduler(),
            'SJF': SJFScheduler(),
            'Round Robin': RoundRobinScheduler(time_quantum=4),
            'Priority': PriorityScheduler()
        }
        
        results = {}
        for name, scheduler in schedulers.items():
            metrics = scheduler.schedule(processes)
            
            results[name] = {
                'avg_waiting_time': round(metrics['avg_waiting_time'], 2),
                'avg_turnaround_time': round(metrics['avg_turnaround_time'], 2),
                'avg_response_time': round(metrics['avg_response_time'], 2),
                'cpu_utilization': round(metrics['cpu_utilization'], 2),
                'context_switches': metrics['context_switches']
            }
        
        # Calculate Overall Time Cost for all schedulers
        results = calculate_overall_time_cost(results)
        
        # Generate comparison chart
        comparison_chart = generate_comparison_chart(results)
        
        # Generate time cost chart
        time_cost_chart = generate_time_cost_chart(results)
        
        return jsonify({
            'results': results,
            'comparison_chart': comparison_chart,
            'time_cost_chart': time_cost_chart
        })

    except ValueError as e:
        return jsonify({'error': f'Invalid input: {str(e)}'}), 400
    except Exception as e:
        print(f"Comparison error: {str(e)}")
        return jsonify({'error': f'Comparison failed: {str(e)}'}), 500


def generate_custom_workload():
    """Generate custom workload for demonstration."""
    return ProcessGenerator.generate_custom_workload([
        {'pid': 0, 'arrival_time': 0, 'bursts': [10, 10, 11, 10, 10], 'priority': 2},
        {'pid': 1, 'arrival_time': 2, 'bursts': [5, 20, 8, 25, 10], 'priority': 1},
        {'pid': 2, 'arrival_time': 4, 'bursts': [8, 15, 8, 15, 8], 'priority': 3},
        {'pid': 3, 'arrival_time': 6, 'bursts': [5, 8, 11, 14, 17], 'priority': 2},
        {'pid': 4, 'arrival_time': 8, 'bursts': [12, 13, 12, 12, 13], 'priority': 1},
    ])


def generate_gantt_chart(gantt_data, scheduler_name):
    """Generate Gantt chart as base64 image."""
    fig, ax = plt.subplots(figsize=(12, 5))
    
    colors = sns.color_palette("husl", 15)
    processes = sorted(set(entry['process'] for entry in gantt_data if entry['process'] != -1))
    process_map = {pid: idx for idx, pid in enumerate(processes)}
    
    for entry in gantt_data:
        pid = entry['process']
        start = entry['start']
        duration = entry['end'] - entry['start']
        
        if pid == -1:
            ax.barh(0, duration, left=start, height=0.5, 
                   color='lightgray', edgecolor='black', alpha=0.3)
        else:
            y_pos = process_map[pid] + 1
            color_idx = pid % len(colors)
            alpha = 0.7
            if entry.get('entropy', 0) > 0:
                alpha = 0.4 + 0.6 * (1 - entry['entropy'])
            
            ax.barh(y_pos, duration, left=start, height=0.8,
                   color=colors[color_idx], edgecolor='black', 
                   linewidth=1.5, alpha=alpha)
            ax.text(start + duration/2, y_pos, f'P{pid}',
                   ha='center', va='center', fontsize=9, fontweight='bold')
    
    ax.set_xlabel('Time', fontsize=11, fontweight='bold')
    ax.set_ylabel('Process', fontsize=11, fontweight='bold')
    ax.set_title(f'{scheduler_name} - Gantt Chart', fontsize=13, fontweight='bold')
    
    y_labels = ['IDLE'] + [f'P{pid}' for pid in processes]
    ax.set_yticks(range(len(y_labels)))
    ax.set_yticklabels(y_labels)
    ax.grid(True, axis='x', alpha=0.3)
    
    plt.tight_layout()
    
    # Convert to base64
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    
    return f'data:image/png;base64,{img_base64}'


def generate_metrics_chart(metrics, scheduler_name):
    """Generate metrics bar chart as base64 image."""
    fig, ax = plt.subplots(figsize=(8, 5))
    
    metric_names = ['Avg Wait', 'Avg TAT', 'Avg Response', 'CPU Util %']
    values = [
        metrics['avg_waiting_time'],
        metrics['avg_turnaround_time'],
        metrics['avg_response_time'],
        metrics['cpu_utilization']
    ]
    
    colors = sns.color_palette("husl", 4)
    bars = ax.bar(metric_names, values, color=colors, edgecolor='black', linewidth=1.5, alpha=0.8)
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{height:.1f}',
               ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    ax.set_ylabel('Value', fontsize=11, fontweight='bold')
    ax.set_title(f'{scheduler_name} - Performance Metrics', fontsize=13, fontweight='bold')
    ax.grid(True, axis='y', alpha=0.3)
    
    plt.tight_layout()
    
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    
    return f'data:image/png;base64,{img_base64}'


def calculate_overall_time_cost(results):
    """
    Calculate Overall Time Cost for each scheduler using Min-Max Normalization.
    
    Formula:
    1. Normalize AWT, ATAT, ART across all schedulers:
       X_norm = (X - X_min) / (X_max - X_min)
    2. Overall Cost = (AWT_norm + ATAT_norm + ART_norm) / 3
    
    Lower is better.
    """
    if not results:
        return results

    schedulers = list(results.keys())
    
    # Extract raw metrics
    awt_values = [results[s]['avg_waiting_time'] for s in schedulers]
    atat_values = [results[s]['avg_turnaround_time'] for s in schedulers]
    art_values = [results[s]['avg_response_time'] for s in schedulers]
    
    # helper for min-max normalization
    def get_norm(val, min_val, max_val):
        if max_val == min_val:
            return 0.0
        return (val - min_val) / (max_val - min_val)

    min_awt, max_awt = min(awt_values), max(awt_values)
    min_atat, max_atat = min(atat_values), max(atat_values)
    min_art, max_art = min(art_values), max(art_values)
    
    for s in schedulers:
        metrics = results[s]
        
        norm_awt = get_norm(metrics['avg_waiting_time'], min_awt, max_awt)
        norm_atat = get_norm(metrics['avg_turnaround_time'], min_atat, max_atat)
        norm_art = get_norm(metrics['avg_response_time'], min_art, max_art)
        
        overall_cost = (norm_awt + norm_atat + norm_art) / 3.0
        
        # Store in results
        results[s]['overall_time_cost'] = round(overall_cost, 4)
        results[s]['normalized_metrics'] = {
            'awt': round(norm_awt, 2),
            'atat': round(norm_atat, 2),
            'art': round(norm_art, 2)
        }
    
    return results


def generate_time_cost_chart(results):
    """
    Generate a bar chart comparing Overall Time Cost.
    Lower is better.
    """
    keys = list(results.keys())
    values = [results[k]['overall_time_cost'] for k in keys]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Color mapping: Lower value (better) = Green, Higher (worse) = Red
    # Normalize values for color map
    norm = plt.Normalize(min(values), max(values))
    colors = plt.cm.RdYlGn_r(norm(values)) # Red-Yellow-Green reversed (Low=Green)
    
    bars = ax.bar(keys, values, color=colors, edgecolor='black', linewidth=1.5, alpha=0.8)
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{height:.2f}',
               ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    ax.set_ylabel('Overall Time Cost (Normalized 0-1)', fontsize=12, fontweight='bold')
    ax.set_title('Overall Time Cost Analysis (Lower is Better)', fontsize=14, fontweight='bold')
    ax.grid(True, axis='y', alpha=0.3)
    
    plt.tight_layout()
    
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    
    return f'data:image/png;base64,{img_base64}'


def generate_comparison_chart(results):
    """Generate comparison chart for all schedulers."""
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    axes = axes.flatten()
    
    metrics = ['avg_waiting_time', 'avg_turnaround_time', 'avg_response_time', 'cpu_utilization']
    titles = ['Average Waiting Time', 'Average Turnaround Time', 'Average Response Time', 'CPU Utilization (%)']
    
    colors = sns.color_palette("husl", len(results))
    
    for idx, (metric, title) in enumerate(zip(metrics, titles)):
        ax = axes[idx]
        schedulers = list(results.keys())
        values = [results[s][metric] for s in schedulers]
        
        bars = ax.bar(schedulers, values, color=colors, edgecolor='black', linewidth=1.5, alpha=0.8)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}',
                   ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        ax.set_title(title, fontsize=11, fontweight='bold')
        ax.grid(True, axis='y', alpha=0.3)
        ax.tick_params(axis='x', rotation=45)
    
    plt.suptitle('Scheduler Comparison', fontsize=14, fontweight='bold')
    plt.tight_layout()
    
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    
    return f'data:image/png;base64,{img_base64}'


if __name__ == '__main__':
    print("\n" + "="*70)
    print("Starting Entropy-Based CPU Scheduler Web Application")
    print("="*70)
    print("\nOpen your browser and navigate to: http://localhost:5001")
    print("\nFeatures:")
    print("   - Select different scheduling algorithms")
    print("   - Choose workload types")
    print("   - View real-time Gantt charts")
    print("   - Compare all schedulers")
    print("   - See entropy analysis")
    print("\n" + "="*70 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5001)
