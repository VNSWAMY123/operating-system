"""
Classical CPU scheduling algorithms for comparison.
"""

import copy


class FCFSScheduler:
    """First Come First Serve (FCFS) Scheduler."""
    
    def __init__(self):
        self.current_time = 0
        self.gantt_chart = []
        self.completed_processes = []
        self.context_switches = 0
    
    def schedule(self, processes):
        """Execute FCFS scheduling."""
        self.current_time = 0
        self.gantt_chart = []
        self.completed_processes = []
        self.context_switches = 0
        
        process_list = [copy.deepcopy(p) for p in processes]
        for p in process_list:
            p.reset()
        
        # Sort by arrival time
        process_list.sort(key=lambda x: x.arrival_time)
        
        for process in process_list:
            # If CPU is idle, advance to arrival time
            if self.current_time < process.arrival_time:
                if self.current_time < process.arrival_time:
                    self.gantt_chart.append({
                        'process': -1,
                        'start': self.current_time,
                        'end': process.arrival_time,
                        'entropy': 0
                    })
                self.current_time = process.arrival_time
            
            # Execute process
            process.start_time = self.current_time
            process.response_time = max(0, self.current_time - process.arrival_time)
            
            exec_time = process.total_burst_time
            self.gantt_chart.append({
                'process': process.pid,
                'start': self.current_time,
                'end': self.current_time + exec_time,
                'entropy': 0
            })
            
            self.current_time += exec_time
            process.completion_time = self.current_time
            process.turnaround_time = max(0, process.completion_time - process.arrival_time)
            process.waiting_time = max(0, process.turnaround_time - process.total_burst_time)
            
            self.completed_processes.append(process)
            self.context_switches += 1
        
        return self._calculate_metrics()
    
    def _calculate_metrics(self):
        """Calculate performance metrics."""
        if not self.completed_processes:
            return {}
        
        n = len(self.completed_processes)
        total_waiting = sum(p.waiting_time for p in self.completed_processes)
        total_turnaround = sum(p.turnaround_time for p in self.completed_processes)
        total_response = sum(p.response_time for p in self.completed_processes)
        total_burst = sum(p.total_burst_time for p in self.completed_processes)
        
        return {
            'avg_waiting_time': total_waiting / n,
            'avg_turnaround_time': total_turnaround / n,
            'avg_response_time': total_response / n,
            'cpu_utilization': min(100.0, (total_burst / self.current_time * 100)) if self.current_time > 0 else 0,
            'throughput': n / self.current_time if self.current_time > 0 else 0,
            'context_switches': self.context_switches,
            'total_time': self.current_time
        }
    
    def get_gantt_chart(self):
        return self.gantt_chart
    
    def get_completed_processes(self):
        return self.completed_processes


class SJFScheduler:
    """Shortest Job First (SJF) Scheduler - Non-preemptive."""
    
    def __init__(self):
        self.current_time = 0
        self.gantt_chart = []
        self.completed_processes = []
        self.context_switches = 0
    
    def schedule(self, processes):
        """Execute SJF scheduling."""
        self.current_time = 0
        self.gantt_chart = []
        self.completed_processes = []
        self.context_switches = 0
        
        process_list = [copy.deepcopy(p) for p in processes]
        for p in process_list:
            p.reset()
        
        waiting = process_list.copy()
        ready_queue = []
        
        while waiting or ready_queue:
            # Add arrived processes to ready queue
            while waiting and waiting[0].arrival_time <= self.current_time:
                ready_queue.append(waiting.pop(0))
            
            if ready_queue:
                # Select process with shortest burst time
                ready_queue.sort(key=lambda x: x.total_burst_time)
                process = ready_queue.pop(0)
                
                process.start_time = self.current_time
                process.response_time = max(0, self.current_time - process.arrival_time)
                
                exec_time = process.total_burst_time
                self.gantt_chart.append({
                    'process': process.pid,
                    'start': self.current_time,
                    'end': self.current_time + exec_time,
                    'entropy': 0
                })
                
                self.current_time += exec_time
                process.completion_time = self.current_time
                process.turnaround_time = max(0, process.completion_time - process.arrival_time)
                process.waiting_time = max(0, process.turnaround_time - process.total_burst_time)
                
                self.completed_processes.append(process)
                self.context_switches += 1
            else:
                # CPU idle
                if waiting:
                    next_arrival = waiting[0].arrival_time
                    self.gantt_chart.append({
                        'process': -1,
                        'start': self.current_time,
                        'end': next_arrival,
                        'entropy': 0
                    })
                    self.current_time = next_arrival
        
        return self._calculate_metrics()
    
    def _calculate_metrics(self):
        """Calculate performance metrics."""
        if not self.completed_processes:
            return {}
        
        n = len(self.completed_processes)
        total_waiting = sum(p.waiting_time for p in self.completed_processes)
        total_turnaround = sum(p.turnaround_time for p in self.completed_processes)
        total_response = sum(p.response_time for p in self.completed_processes)
        total_burst = sum(p.total_burst_time for p in self.completed_processes)
        
        return {
            'avg_waiting_time': total_waiting / n,
            'avg_turnaround_time': total_turnaround / n,
            'avg_response_time': total_response / n,
            'cpu_utilization': min(100.0, (total_burst / self.current_time * 100)) if self.current_time > 0 else 0,
            'throughput': n / self.current_time if self.current_time > 0 else 0,
            'context_switches': self.context_switches,
            'total_time': self.current_time
        }
    
    def get_gantt_chart(self):
        return self.gantt_chart
    
    def get_completed_processes(self):
        return self.completed_processes


class RoundRobinScheduler:
    """Round Robin Scheduler."""
    
    def __init__(self, time_quantum=4):
        self.time_quantum = time_quantum
        self.current_time = 0
        self.gantt_chart = []
        self.completed_processes = []
        self.context_switches = 0
    
    def schedule(self, processes):
        """Execute Round Robin scheduling."""
        self.current_time = 0
        self.gantt_chart = []
        self.completed_processes = []
        self.context_switches = 0
        
        process_list = [copy.deepcopy(p) for p in processes]
        for p in process_list:
            p.reset()
        
        process_list.sort(key=lambda x: x.arrival_time)
        
        waiting = process_list.copy()
        ready_queue = []
        
        while waiting or ready_queue:
            # Add arrived processes
            while waiting and waiting[0].arrival_time <= self.current_time:
                ready_queue.append(waiting.pop(0))
            
            if ready_queue:
                process = ready_queue.pop(0)
                
                if process.start_time == -1:
                    process.start_time = self.current_time
                    process.response_time = max(0, self.current_time - process.arrival_time)
                
                # Use process.execute to handle multi-burst logic correctly
                exec_time = process.execute(self.time_quantum)
                
                self.gantt_chart.append({
                    'process': process.pid,
                    'start': self.current_time,
                    'end': self.current_time + exec_time,
                    'entropy': 0
                })
                
                self.current_time += exec_time
                
                # Add newly arrived processes during the execution time
                while waiting and waiting[0].arrival_time <= self.current_time:
                    ready_queue.append(waiting.pop(0))
                
                if not process.is_completed:
                    ready_queue.append(process)
                else:
                    process.completion_time = self.current_time
                    process.turnaround_time = max(0, process.completion_time - process.arrival_time)
                    process.waiting_time = max(0, process.turnaround_time - process.total_burst_time)
                    self.completed_processes.append(process)
                
                self.context_switches += 1
            else:
                # CPU idle
                if waiting:
                    next_arrival = waiting[0].arrival_time
                    self.gantt_chart.append({
                        'process': -1,
                        'start': self.current_time,
                        'end': next_arrival,
                        'entropy': 0
                    })
                    self.current_time = next_arrival
        
        return self._calculate_metrics()
    
    def _calculate_metrics(self):
        """Calculate performance metrics."""
        if not self.completed_processes:
            return {}
        
        n = len(self.completed_processes)
        total_waiting = sum(p.waiting_time for p in self.completed_processes)
        total_turnaround = sum(p.turnaround_time for p in self.completed_processes)
        total_response = sum(p.response_time for p in self.completed_processes)
        total_burst = sum(p.total_burst_time for p in self.completed_processes)
        
        return {
            'avg_waiting_time': total_waiting / n,
            'avg_turnaround_time': total_turnaround / n,
            'avg_response_time': total_response / n,
            'cpu_utilization': min(100.0, (total_burst / self.current_time * 100)) if self.current_time > 0 else 0,
            'throughput': n / self.current_time if self.current_time > 0 else 0,
            'context_switches': self.context_switches,
            'total_time': self.current_time
        }
    
    def get_gantt_chart(self):
        return self.gantt_chart
    
    def get_completed_processes(self):
        return self.completed_processes


class PriorityScheduler:
    """Priority Scheduling (Non-preemptive)."""
    
    def __init__(self):
        self.current_time = 0
        self.gantt_chart = []
        self.completed_processes = []
        self.context_switches = 0
    
    def schedule(self, processes):
        """Execute Priority scheduling."""
        self.current_time = 0
        self.gantt_chart = []
        self.completed_processes = []
        self.context_switches = 0
        
        process_list = [copy.deepcopy(p) for p in processes]
        for p in process_list:
            p.reset()
        
        waiting = process_list.copy()
        ready_queue = []
        
        while waiting or ready_queue:
            # Add arrived processes
            while waiting and waiting[0].arrival_time <= self.current_time:
                ready_queue.append(waiting.pop(0))
            
            if ready_queue:
                # Select highest priority (lowest priority number)
                ready_queue.sort(key=lambda x: (x.priority, x.arrival_time))
                process = ready_queue.pop(0)
                
                process.start_time = self.current_time
                process.response_time = max(0, self.current_time - process.arrival_time)
                
                exec_time = process.total_burst_time
                self.gantt_chart.append({
                    'process': process.pid,
                    'start': self.current_time,
                    'end': self.current_time + exec_time,
                    'entropy': 0
                })
                
                self.current_time += exec_time
                process.completion_time = self.current_time
                process.turnaround_time = max(0, process.completion_time - process.arrival_time)
                process.waiting_time = max(0, process.turnaround_time - process.total_burst_time)
                
                self.completed_processes.append(process)
                self.context_switches += 1
            else:
                # CPU idle
                if waiting:
                    next_arrival = waiting[0].arrival_time
                    self.gantt_chart.append({
                        'process': -1,
                        'start': self.current_time,
                        'end': next_arrival,
                        'entropy': 0
                    })
                    self.current_time = next_arrival
        
        return self._calculate_metrics()
    
    def _calculate_metrics(self):
        """Calculate performance metrics."""
        if not self.completed_processes:
            return {}
        
        n = len(self.completed_processes)
        total_waiting = sum(p.waiting_time for p in self.completed_processes)
        total_turnaround = sum(p.turnaround_time for p in self.completed_processes)
        total_response = sum(p.response_time for p in self.completed_processes)
        total_burst = sum(p.total_burst_time for p in self.completed_processes)
        
        return {
            'avg_waiting_time': total_waiting / n,
            'avg_turnaround_time': total_turnaround / n,
            'avg_response_time': total_response / n,
            'cpu_utilization': min(100.0, (total_burst / self.current_time * 100)) if self.current_time > 0 else 0,
            'throughput': n / self.current_time if self.current_time > 0 else 0,
            'context_switches': self.context_switches,
            'total_time': self.current_time
        }
    
    def get_gantt_chart(self):
        return self.gantt_chart
    
    def get_completed_processes(self):
        return self.completed_processes
