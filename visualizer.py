"""
Visualization module for scheduling results.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.patches import Rectangle
import pandas as pd


class SchedulerVisualizer:
    """Visualize scheduling algorithm results."""
    
    def __init__(self, style='seaborn-v0_8-darkgrid'):
        """Initialize visualizer with plotting style."""
        plt.style.use('default')
        sns.set_palette("husl")
        self.colors = sns.color_palette("husl", 15)
    
    def plot_gantt_chart(self, gantt_data, title="Gantt Chart", filename=None):
        """
        Plot Gantt chart showing process execution timeline.
        
        Args:
            gantt_data (list): List of dicts with 'process', 'start', 'end', 'entropy'
            title (str): Chart title
            filename (str): Optional filename to save the plot
        """
        fig, ax = plt.subplots(figsize=(14, 6))
        
        # Get unique processes
        processes = sorted(set(entry['process'] for entry in gantt_data if entry['process'] != -1))
        process_map = {pid: idx for idx, pid in enumerate(processes)}
        
        # Plot each execution block
        for entry in gantt_data:
            pid = entry['process']
            start = entry['start']
            duration = entry['end'] - entry['start']
            
            if pid == -1:  # Idle time
                ax.barh(0, duration, left=start, height=0.5, 
                       color='lightgray', edgecolor='black', alpha=0.3)
                ax.text(start + duration/2, 0, 'IDLE', 
                       ha='center', va='center', fontsize=8, style='italic')
            else:
                y_pos = process_map[pid] + 1
                color_idx = pid % len(self.colors)
                
                # Color intensity based on entropy if available
                alpha = 0.7
                if entry.get('entropy', 0) > 0:
                    alpha = 0.4 + 0.6 * (1 - entry['entropy'])  # Lower entropy = more opaque
                
                ax.barh(y_pos, duration, left=start, height=0.8,
                       color=self.colors[color_idx], edgecolor='black', 
                       linewidth=1.5, alpha=alpha)
                ax.text(start + duration/2, y_pos, f'P{pid}',
                       ha='center', va='center', fontsize=9, fontweight='bold')
        
        # Formatting
        ax.set_xlabel('Time', fontsize=12, fontweight='bold')
        ax.set_ylabel('Process', fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        # Set y-axis labels
        y_labels = ['IDLE'] + [f'P{pid}' for pid in processes]
        ax.set_yticks(range(len(y_labels)))
        ax.set_yticklabels(y_labels)
        
        ax.grid(True, axis='x', alpha=0.3)
        plt.tight_layout()
        
        if filename:
            plt.savefig(filename, dpi=300, bbox_inches='tight')
            print(f"Gantt chart saved to {filename}")
        
        plt.show()
    
    def plot_metrics_comparison(self, results_dict, filename=None):
        """
        Plot comparison of metrics across different schedulers.
        
        Args:
            results_dict (dict): Dict mapping scheduler names to their metrics
            filename (str): Optional filename to save the plot
        """
        metrics = ['avg_waiting_time', 'avg_turnaround_time', 'avg_response_time', 'context_switches']
        metric_labels = ['Avg Waiting Time', 'Avg Turnaround Time', 'Avg Response Time', 'Context Switches']
        
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        axes = axes.flatten()
        
        for idx, (metric, label) in enumerate(zip(metrics, metric_labels)):
            ax = axes[idx]
            
            schedulers = list(results_dict.keys())
            values = [results_dict[sched].get(metric, 0) for sched in schedulers]
            
            bars = ax.bar(schedulers, values, color=self.colors[:len(schedulers)], 
                         edgecolor='black', linewidth=1.5, alpha=0.8)
            
            # Add value labels on bars
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.2f}',
                       ha='center', va='bottom', fontsize=10, fontweight='bold')
            
            ax.set_ylabel(label, fontsize=11, fontweight='bold')
            ax.set_title(f'{label} Comparison', fontsize=12, fontweight='bold')
            ax.grid(True, axis='y', alpha=0.3)
            
            # Rotate x-axis labels if needed
            if len(max(schedulers, key=len)) > 10:
                ax.tick_params(axis='x', rotation=45)
        
        plt.suptitle('Scheduler Performance Comparison', fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        if filename:
            plt.savefig(filename, dpi=300, bbox_inches='tight')
            print(f"Metrics comparison saved to {filename}")
        
        plt.show()
    
    def plot_entropy_evolution(self, processes, filename=None):
        """
        Plot how entropy evolves for each process over time.
        
        Args:
            processes (list): List of completed Process objects with burst_history
            filename (str): Optional filename to save the plot
        """
        from entropy_scheduler import EntropyCalculator
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        calc = EntropyCalculator()
        
        for process in processes:
            if len(process.burst_history) > 1:
                entropies = []
                for i in range(2, len(process.burst_history) + 1):
                    entropy = calc.calculate_normalized_entropy(process.burst_history[:i])
                    entropies.append(entropy)
                
                ax.plot(range(2, len(process.burst_history) + 1), entropies,
                       marker='o', label=f'P{process.pid}', linewidth=2, markersize=6)
        
        ax.set_xlabel('Number of Completed Bursts', fontsize=12, fontweight='bold')
        ax.set_ylabel('Normalized Entropy', fontsize=12, fontweight='bold')
        ax.set_title('Entropy Evolution Over Time', fontsize=14, fontweight='bold', pad=20)
        ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax.grid(True, alpha=0.3)
        ax.set_ylim(0, 1.1)
        
        plt.tight_layout()
        
        if filename:
            plt.savefig(filename, dpi=300, bbox_inches='tight')
            print(f"Entropy evolution plot saved to {filename}")
        
        plt.show()
    
    def plot_process_metrics_table(self, processes, scheduler_name, filename=None):
        """
        Create a table visualization of individual process metrics.
        
        Args:
            processes (list): List of completed Process objects
            scheduler_name (str): Name of the scheduler
            filename (str): Optional filename to save the plot
        """
        fig, ax = plt.subplots(figsize=(12, max(6, len(processes) * 0.4)))
        ax.axis('tight')
        ax.axis('off')
        
        # Prepare data
        data = []
        for p in sorted(processes, key=lambda x: x.pid):
            data.append([
                f'P{p.pid}',
                p.arrival_time,
                p.total_burst_time,
                p.waiting_time,
                p.turnaround_time,
                p.response_time,
                f'{p.entropy:.3f}' if hasattr(p, 'entropy') else 'N/A'
            ])
        
        headers = ['Process', 'Arrival', 'Burst', 'Waiting', 'Turnaround', 'Response', 'Entropy']
        
        table = ax.table(cellText=data, colLabels=headers, cellLoc='center',
                        loc='center', bbox=[0, 0, 1, 1])
        
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        table.scale(1, 2)
        
        # Style header
        for i in range(len(headers)):
            table[(0, i)].set_facecolor('#4CAF50')
            table[(0, i)].set_text_props(weight='bold', color='white')
        
        # Alternate row colors
        for i in range(1, len(data) + 1):
            for j in range(len(headers)):
                if i % 2 == 0:
                    table[(i, j)].set_facecolor('#f0f0f0')
        
        plt.title(f'{scheduler_name} - Process Metrics', 
                 fontsize=14, fontweight='bold', pad=20)
        
        if filename:
            plt.savefig(filename, dpi=300, bbox_inches='tight')
            print(f"Process metrics table saved to {filename}")
        
        plt.show()
    
    def plot_cpu_utilization(self, results_dict, filename=None):
        """
        Plot CPU utilization comparison.
        
        Args:
            results_dict (dict): Dict mapping scheduler names to their metrics
            filename (str): Optional filename to save the plot
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        schedulers = list(results_dict.keys())
        utilizations = [results_dict[sched].get('cpu_utilization', 0) for sched in schedulers]
        
        bars = ax.bar(schedulers, utilizations, color=self.colors[:len(schedulers)],
                     edgecolor='black', linewidth=1.5, alpha=0.8)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}%',
                   ha='center', va='bottom', fontsize=11, fontweight='bold')
        
        ax.set_ylabel('CPU Utilization (%)', fontsize=12, fontweight='bold')
        ax.set_title('CPU Utilization Comparison', fontsize=14, fontweight='bold', pad=20)
        ax.set_ylim(0, 110)
        ax.grid(True, axis='y', alpha=0.3)
        
        # Add reference line at 100%
        ax.axhline(y=100, color='red', linestyle='--', linewidth=2, alpha=0.5, label='Maximum')
        ax.legend()
        
        plt.tight_layout()
        
        if filename:
            plt.savefig(filename, dpi=300, bbox_inches='tight')
            print(f"CPU utilization plot saved to {filename}")
        
        plt.show()
    
    def create_comprehensive_report(self, results_dict, workload_name, output_dir='results'):
        """
        Create a comprehensive visualization report.
        
        Args:
            results_dict (dict): Dict with scheduler results (must include 'gantt' and 'metrics')
            workload_name (str): Name of the workload
            output_dir (str): Directory to save outputs
        """
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        print(f"\n{'='*60}")
        print(f"Generating Comprehensive Report: {workload_name}")
        print(f"{'='*60}\n")
        
        # Extract metrics
        metrics_dict = {name: data['metrics'] for name, data in results_dict.items()}
        
        # 1. Metrics comparison
        self.plot_metrics_comparison(
            metrics_dict,
            filename=f'{output_dir}/{workload_name}_metrics_comparison.png'
        )
        
        # 2. CPU utilization
        self.plot_cpu_utilization(
            metrics_dict,
            filename=f'{output_dir}/{workload_name}_cpu_utilization.png'
        )
        
        # 3. Gantt charts for each scheduler
        for scheduler_name, data in results_dict.items():
            self.plot_gantt_chart(
                data['gantt'],
                title=f"{scheduler_name} - {workload_name}",
                filename=f'{output_dir}/{workload_name}_{scheduler_name}_gantt.png'
            )
        
        # 4. Process metrics tables
        for scheduler_name, data in results_dict.items():
            if 'processes' in data:
                self.plot_process_metrics_table(
                    data['processes'],
                    scheduler_name,
                    filename=f'{output_dir}/{workload_name}_{scheduler_name}_table.png'
                )
        
        print(f"\n{'='*60}")
        print(f"Report generated successfully in '{output_dir}/' directory")
        print(f"{'='*60}\n")
