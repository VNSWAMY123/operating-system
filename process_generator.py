"""
Process workload generator for testing scheduling algorithms.
"""

import random
import numpy as np
from entropy_scheduler import Process


class ProcessGenerator:
    """Generate test workloads with various burst patterns."""
    
    @staticmethod
    def generate_stable_process(pid, arrival_time, base_burst=8, num_bursts=1, variation=2):
        """
        Generate a process with stable, predictable burst times (low entropy).
        """
        bursts = [base_burst + random.randint(-variation, variation) for _ in range(num_bursts)]
        return Process(pid, arrival_time, bursts)
    
    @staticmethod
    def generate_bursty_process(pid, arrival_time, min_burst=2, max_burst=15, num_bursts=1):
        """
        Generate a process with highly variable burst times (high entropy).
        """
        bursts = [random.randint(min_burst, max_burst) for _ in range(num_bursts)]
        return Process(pid, arrival_time, bursts)
    
    @staticmethod
    def generate_periodic_process(pid, arrival_time, burst_values, num_cycles=2):
        """
        Generate a process with periodic burst pattern (medium entropy).
        
        Args:
            pid (int): Process ID
            arrival_time (int): Arrival time
            burst_values (list): Pattern of burst values to repeat
            num_cycles (int): Number of times to repeat the pattern
            
        Returns:
            Process: Process with periodic burst pattern
        """
        bursts = burst_values * num_cycles
        return Process(pid, arrival_time, bursts)
    
    @staticmethod
    def generate_increasing_process(pid, arrival_time, start_burst=4, increment=4, num_bursts=2):
        """
        Generate a process with increasing burst times.
        """
        bursts = [start_burst + i * increment for i in range(num_bursts)]
        return Process(pid, arrival_time, bursts)
    
    @staticmethod
    def generate_decreasing_process(pid, arrival_time, start_burst=12, decrement=4, num_bursts=2):
        """
        Generate a process with decreasing burst times.
        """
        bursts = [max(2, start_burst - i * decrement) for i in range(num_bursts)]
        return Process(pid, arrival_time, bursts)
    
    @staticmethod
    def generate_mixed_workload(num_processes=10):
        """
        Generate a mixed workload with various process types.
        
        Args:
            num_processes (int): Total number of processes
            
        Returns:
            list: List of Process objects
        """
        processes = []
        arrival_time = 0
        
        for i in range(num_processes):
            process_type = random.choice(['stable', 'bursty', 'periodic', 'increasing', 'decreasing'])
            
            if process_type == 'stable':
                p = ProcessGenerator.generate_stable_process(i, arrival_time, base_burst=8, num_bursts=1)
            elif process_type == 'bursty':
                p = ProcessGenerator.generate_bursty_process(i, arrival_time, min_burst=2, max_burst=15, num_bursts=1)
            elif process_type == 'periodic':
                p = ProcessGenerator.generate_periodic_process(i, arrival_time, [5, 10], num_cycles=1)
            elif process_type == 'increasing':
                p = ProcessGenerator.generate_increasing_process(i, arrival_time, start_burst=5, increment=5, num_bursts=2)
            else:  # decreasing
                p = ProcessGenerator.generate_decreasing_process(i, arrival_time, start_burst=10, decrement=5, num_bursts=2)
            
            processes.append(p)
            arrival_time += random.randint(2, 5)
        
        return processes
    
    @staticmethod
    def generate_stable_workload(num_processes=10):
        """
        Generate workload with mostly stable processes.
        """
        processes = []
        arrival_time = 0
        
        for i in range(num_processes):
            p = ProcessGenerator.generate_stable_process(i, arrival_time, base_burst=8, num_bursts=4, variation=2)
            processes.append(p)
            arrival_time += random.randint(1, 4)
        
        return processes
    
    @staticmethod
    def generate_bursty_workload(num_processes=10):
        """
        Generate workload with mostly unpredictable processes.
        """
        processes = []
        arrival_time = 0
        
        for i in range(num_processes):
            p = ProcessGenerator.generate_bursty_process(i, arrival_time, min_burst=2, max_burst=15, num_bursts=4)
            processes.append(p)
            arrival_time += random.randint(1, 4)
        
        return processes
    
    @staticmethod
    def generate_custom_workload(process_specs):
        """
        Generate custom workload from specifications.
        
        Args:
            process_specs (list): List of dicts with 'pid', 'arrival_time', 'bursts', 'priority'
            
        Returns:
            list: List of Process objects
        """
        processes = []
        for spec in process_specs:
            p = Process(
                pid=spec.get('pid', len(processes)),
                arrival_time=spec.get('arrival_time', 0),
                burst_times=spec.get('bursts', [10]),
                priority=spec.get('priority', 0)
            )
            processes.append(p)
        
        return processes
    
    @staticmethod
    def print_workload_summary(processes):
        """
        Print a summary of the workload.
        
        Args:
            processes (list): List of Process objects
        """
        print(f"\n{'='*60}")
        print(f"Workload Summary: {len(processes)} processes")
        print(f"{'='*60}")
        print(f"{'PID':<5} {'Arrival':<10} {'Bursts':<30} {'Total':<8}")
        print(f"{'-'*60}")
        
        for p in processes:
            bursts_str = str(p.burst_times[:5])
            if len(p.burst_times) > 5:
                bursts_str = bursts_str[:-1] + ", ...]"
            print(f"{p.pid:<5} {p.arrival_time:<10} {bursts_str:<30} {p.total_burst_time:<8}")
        
        print(f"{'='*60}\n")
