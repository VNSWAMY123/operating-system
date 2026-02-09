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
    
    def __init__(self, window_size=10, time_quantum=4, entropy_weight=0.7, mode='dynamic'):
        """
        Initialize the entropy-based scheduler.
        
        Args:
            window_size (int): Number of recent bursts for entropy calculation
            time_quantum (int): Time slice for round-robin component (used in dynamic mode)
            entropy_weight (float): Weight for entropy in priority calculation (0-1)
            mode (str): 'dynamic', 'non-preemptive', or 'preemptive'
        """
        self.entropy_calculator = EntropyCalculator(window_size=window_size)
        self.time_quantum = time_quantum
        self.entropy_weight = entropy_weight
        self.mode = mode # 'dynamic', 'non-preemptive', 'preemptive'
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
                # Calculate entropy once upon arrival for static modes
                if self.mode != 'dynamic':
                    self._calculate_static_entropy(arrived)
                else:
                    self._update_entropy(arrived)
                self.ready_queue.append(arrived)
            
            # Selection and Preemption Logic
            if current_process is None or current_process.is_completed:
                if current_process and current_process.is_completed:
                    current_process.completion_time = self.current_time
                    current_process.turnaround_time = max(0, current_process.completion_time - current_process.arrival_time)
                    current_process.waiting_time = max(0, current_process.turnaround_time - current_process.total_burst_time)
                    self.completed_processes.append(current_process)
                    current_process = None
                
                if self.ready_queue:
                    current_process = self._select_next_process()
                    if current_process.start_time == -1:
                        current_process.start_time = self.current_time
                        current_process.response_time = max(0, self.current_time - current_process.arrival_time)
                    self.context_switches += 1
            
            # Preemption check for preemptive mode
            if self.mode == 'preemptive' and current_process and not current_process.is_completed:
                # Check if a higher priority process has arrived
                next_p = self._peek_next_process()
                if next_p and self._calculate_priority(next_p) < self._calculate_priority(current_process):
                    # Preempt
                    self.ready_queue.append(current_process)
                    current_process = self._select_next_process()
                    if current_process.start_time == -1:
                        current_process.start_time = self.current_time
                        current_process.response_time = max(0, self.current_time - current_process.arrival_time)
                    self.context_switches += 1

            # Execution Logic
            if current_process:
                if self.mode == 'non-preemptive':
                    # Run until ALL bursts are completed
                    exec_time = 0
                    while not current_process.is_completed:
                        burst_exec = current_process.execute(current_process.remaining_time)
                        exec_time += burst_exec
                        # Note: In this simulation, we assume no I/O wait between bursts
                    
                    self._record_gantt(current_process.pid, self.current_time, exec_time, current_process.entropy)
                    self.current_time += exec_time
                elif self.mode == 'preemptive':
                    # Run for 1 time unit and check for arrivals/preemption
                    exec_time = current_process.execute(1)
                    self._record_gantt(current_process.pid, self.current_time, exec_time, current_process.entropy)
                    self.current_time += exec_time
                else: # dynamic mode (original RR-based)
                    exec_time = current_process.execute(self.time_quantum)
                    self._record_gantt(current_process.pid, self.current_time, exec_time, current_process.entropy)
                    self.current_time += exec_time
            
            # Mode-specific state updates after execution
            if current_process:
                if self.mode == 'dynamic':
                    if not current_process.is_completed:
                        self._update_entropy(current_process)
                        # Preempt if there are other processes waiting (Round Robin behavior)
                        # Only keep running if ready queue is empty
                        if self.ready_queue:
                            self.ready_queue.append(current_process)
                            current_process = None
                elif self.mode == 'preemptive':
                    if not current_process.is_completed:
                        self._update_entropy(current_process)
            
            # CPU idle - advance time to next arrival if no one is running
            if not current_process and waiting_processes:
                if waiting_processes[0].arrival_time > self.current_time:
                    idle_time = waiting_processes[0].arrival_time - self.current_time
                    self._record_gantt(-1, self.current_time, idle_time, 0)
                    self.current_time = waiting_processes[0].arrival_time
        
        return self._calculate_metrics()
    
    def _record_gantt(self, pid, start, duration, entropy):
        """Append to Gantt chart, consolidating contiguous segments for the same process."""
        if duration <= 0:
            return
            
        # Check if we can merge with the previous entry
        if self.gantt_chart and self.gantt_chart[-1]['process'] == pid:
            # Update the end time of the existing block
            self.gantt_chart[-1]['end'] = start + duration
        else:
            # Create a new block
            self.gantt_chart.append({
                'process': pid,
                'start': start,
                'end': start + duration,
                'entropy': entropy
            })
    
    def _calculate_static_entropy(self, process):
        """Calculate entropy once using the full burst profile."""
        if process.burst_times:
            process.entropy = self.entropy_calculator.calculate_normalized_entropy(process.burst_times)
        else:
            process.entropy = 0.5

    def _calculate_priority(self, process):
        """
        Calculate combined priority (lower is better).
        Favors low entropy (predictable) and short remaining time (SJF).
        """
        # Entropy component (0-1)
        # Normalize entropy so it has a similar magnitude to typical small workloads
        # Scaling by 5 makes it a strong factor compared to burst times of 2-12
        entropy_factor = process.entropy * 5
        
        # Remaining work component
        remaining_work = process.remaining_time
        if self.mode != 'dynamic':
            # For static modes, include future bursts if known
            remaining_work += sum(process.burst_times[process.current_burst_index+1:])
            
        # Total priority: Lower is better
        return (self.entropy_weight * entropy_factor) + ((1 - self.entropy_weight) * remaining_work)

    def _peek_next_process(self):
        """Peek at the highest priority process in the ready queue."""
        if not self.ready_queue:
            return None
        
        # Determine sorting keys based on mode
        if self.mode == 'non-preemptive':
            # Use entropy as primary, and arrival time as tie-breaker (FCFS)
            # This follows the user's specific rule for non-preemptive mode
            priorities = [(p.entropy, p.arrival_time, p) for p in self.ready_queue]
            priorities.sort(key=lambda x: (x[0], x[1]))
        else:
            # For dynamic/preemptive, use the weighted priority formula
            # Tie-break with arrival time
            priorities = [(self._calculate_priority(p), p.arrival_time, p) for p in self.ready_queue]
            priorities.sort(key=lambda x: (x[0], x[1]))
            
        return priorities[0][-1]

    def _select_next_process(self):
        """Select and remove the next process from the ready queue."""
        selected = self._peek_next_process()
        if selected:
            self.ready_queue.remove(selected)
        return selected

    def _update_entropy(self, process):
        """Original dynamic entropy update logic."""
        if process.burst_history:
            process.entropy = self.entropy_calculator.calculate_normalized_entropy(process.burst_history)
        else:
            process.entropy = 0.5
    
    def _calculate_metrics(self):
        """Calculate performance metrics for completed processes."""
        if not self.completed_processes:
            return {
                'avg_waiting_time': 0,
                'avg_turnaround_time': 0,
                'avg_response_time': 0,
                'cpu_utilization': 0,
                'throughput': 0,
                'context_switches': self.context_switches
            }
        
        # Ensure all metrics are non-negative
        total_waiting = sum(max(0, p.waiting_time) for p in self.completed_processes)
        total_turnaround = sum(max(0, p.turnaround_time) for p in self.completed_processes)
        total_response = sum(max(0, p.response_time) for p in self.completed_processes)
        
        n = len(self.completed_processes)
        
        # Calculate CPU utilization (cap at 100%)
        total_burst_time = sum(p.total_burst_time for p in self.completed_processes)
        cpu_utilization = min(100.0, (total_burst_time / self.current_time * 100)) if self.current_time > 0 else 0
        
        # Calculate throughput (processes per unit time)
        throughput = n / self.current_time if self.current_time > 0 else 0
        
        return {
            'avg_waiting_time': max(0, total_waiting / n),
            'avg_turnaround_time': max(0, total_turnaround / n),
            'avg_response_time': max(0, total_response / n),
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
