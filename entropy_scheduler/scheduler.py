"""
Entropy-based CPU Scheduler implementation.
"""

import copy
from .process import Process
from .entropy_calculator import EntropyCalculator


class EntropyScheduler:
    """
    CPU Scheduler that uses entropy to dynamically prioritize processes.
    
    Key Concept:
    - Low entropy (predictable) processes get higher priority
    - High entropy (unpredictable) processes get lower priority
    - This promotes system stability and fairness
    """
    
    def __init__(self, window_size=10, time_quantum=4, entropy_weight=0.7):
        """
        Initialize the entropy-based scheduler.
        
        Args:
            window_size (int): Number of recent bursts for entropy calculation
            time_quantum (int): Time slice for round-robin component
            entropy_weight (float): Weight for entropy in priority calculation (0-1)
        """
        self.entropy_calculator = EntropyCalculator(window_size=window_size)
        self.time_quantum = time_quantum
        self.entropy_weight = entropy_weight
        self.current_time = 0
        self.ready_queue = []
        self.completed_processes = []
        self.gantt_chart = []
        self.context_switches = 0
        
    def schedule(self, processes):
        """
        Execute the entropy-based scheduling algorithm.
        
        Args:
            processes (list): List of Process objects
            
        Returns:
            dict: Performance metrics
        """
        # Reset scheduler state
        self.current_time = 0
        self.ready_queue = []
        self.completed_processes = []
        self.gantt_chart = []
        self.context_switches = 0
        
        # Create deep copies to avoid modifying original processes
        process_list = [copy.deepcopy(p) for p in processes]
        for p in process_list:
            p.reset()
        
        # Sort by arrival time
        process_list.sort(key=lambda x: x.arrival_time)
        
        waiting_processes = process_list.copy()
        current_process = None
        
        while waiting_processes or self.ready_queue or current_process:
            # Add newly arrived processes to ready queue
            while waiting_processes and waiting_processes[0].arrival_time <= self.current_time:
                arrived = waiting_processes.pop(0)
                self.ready_queue.append(arrived)
                self._update_entropy(arrived)
            
            # If no current process, select from ready queue
            if current_process is None or current_process.is_completed:
                if current_process and current_process.is_completed:
                    current_process.completion_time = self.current_time
                    current_process.turnaround_time = max(0, current_process.completion_time - current_process.arrival_time)
                    self.completed_processes.append(current_process)
                
                if self.ready_queue:
                    current_process = self._select_next_process()
                    if current_process.start_time == -1:
                        current_process.start_time = self.current_time
                        current_process.response_time = max(0, self.current_time - current_process.arrival_time)
                    self.context_switches += 1
                else:
                    current_process = None
            
            # Execute current process
            if current_process:
                # Execute for time quantum or until completion
                exec_time = current_process.execute(self.time_quantum)
                
                # Record in Gantt chart
                self.gantt_chart.append({
                    'process': current_process.pid,
                    'start': self.current_time,
                    'end': self.current_time + exec_time,
                    'entropy': current_process.entropy
                })
                
                self.current_time += exec_time
                
                # Update waiting time for processes in ready queue
                for p in self.ready_queue:
                    p.waiting_time += exec_time
                
                # Update entropy after execution
                if not current_process.is_completed:
                    self._update_entropy(current_process)
                    # Preempt if time quantum expired and queue is not empty
                    if exec_time == self.time_quantum and self.ready_queue:
                        self.ready_queue.append(current_process)
                        current_process = None
            else:
                # CPU idle - advance time to next arrival
                if waiting_processes:
                    idle_time = waiting_processes[0].arrival_time - self.current_time
                    self.gantt_chart.append({
                        'process': -1,  # -1 indicates idle
                        'start': self.current_time,
                        'end': self.current_time + idle_time,
                        'entropy': 0
                    })
                    self.current_time = waiting_processes[0].arrival_time
        
        return self._calculate_metrics()
    
    def _select_next_process(self):
        """
        Select the next process to execute based on entropy-weighted priority.
        
        Returns:
            Process: Selected process
        """
        if not self.ready_queue:
            return None
        
        # Calculate dynamic priority for each process
        # Priority = entropy_weight * normalized_entropy + (1 - entropy_weight) * normalized_burst
        priorities = []
        for p in self.ready_queue:
            # Normalize entropy (already 0-1)
            entropy_component = p.entropy
            
            # Normalize remaining burst time (inverse - shorter is higher priority)
            max_burst = max(proc.remaining_time for proc in self.ready_queue)
            if max_burst > 0:
                burst_component = 1 - (p.remaining_time / max_burst)
            else:
                burst_component = 0
            
            # Combined priority (lower is better)
            # Low entropy + short burst = high priority (low value)
            priority = self.entropy_weight * entropy_component + (1 - self.entropy_weight) * (1 - burst_component)
            priorities.append((priority, p))
        
        # Sort by priority (ascending - lower value = higher priority)
        priorities.sort(key=lambda x: (x[0], x[1].arrival_time))
        
        selected = priorities[0][1]
        self.ready_queue.remove(selected)
        return selected
    
    def _update_entropy(self, process):
        """
        Update the entropy value for a process.
        
        Args:
            process (Process): Process to update
        """
        if process.burst_history:
            process.entropy = self.entropy_calculator.calculate_normalized_entropy(process.burst_history)
        else:
            # New process - assign medium entropy
            process.entropy = 0.5
    
    def _calculate_metrics(self):
        """
        Calculate performance metrics for completed processes.
        
        Returns:
            dict: Performance metrics
        """
        if not self.completed_processes:
            return {
                'avg_waiting_time': 0,
                'avg_turnaround_time': 0,
                'avg_response_time': 0,
                'cpu_utilization': 0,
                'throughput': 0,
                'context_switches': self.context_switches
            }
        
        total_waiting = sum(p.waiting_time for p in self.completed_processes)
        total_turnaround = sum(p.turnaround_time for p in self.completed_processes)
        total_response = sum(p.response_time for p in self.completed_processes)
        
        n = len(self.completed_processes)
        
        # Calculate CPU utilization (cap at 100%)
        total_burst_time = sum(p.total_burst_time for p in self.completed_processes)
        cpu_utilization = min(100.0, (total_burst_time / self.current_time * 100)) if self.current_time > 0 else 0
        
        # Calculate throughput (processes per unit time)
        throughput = n / self.current_time if self.current_time > 0 else 0
        
        return {
            'avg_waiting_time': total_waiting / n,
            'avg_turnaround_time': total_turnaround / n,
            'avg_response_time': total_response / n,
            'cpu_utilization': cpu_utilization,
            'throughput': throughput,
            'context_switches': self.context_switches,
            'total_time': self.current_time
        }
    
    def get_gantt_chart(self):
        """
        Get the Gantt chart data.
        
        Returns:
            list: Gantt chart entries
        """
        return self.gantt_chart
    
    def get_completed_processes(self):
        """
        Get list of completed processes with their metrics.
        
        Returns:
            list: Completed processes
        """
        return self.completed_processes
