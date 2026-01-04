"""
Process data structure for CPU scheduling simulation.
"""

class Process:
    """
    Represents a process in the scheduling system.
    
    Attributes:
        pid (int): Process ID
        arrival_time (int): Time when process arrives in the ready queue
        burst_times (list): List of CPU burst durations
        current_burst_index (int): Index of current burst being executed
        priority (int): Static priority (lower value = higher priority)
        remaining_time (int): Remaining time for current burst
        waiting_time (int): Total time spent waiting
        turnaround_time (int): Total time from arrival to completion
        completion_time (int): Time when process completes
        start_time (int): Time when process first gets CPU
        burst_history (list): History of completed burst times for entropy calculation
        entropy (float): Calculated entropy value
        response_time (int): Time from arrival to first execution
    """
    
    def __init__(self, pid, arrival_time, burst_times, priority=0):
        """
        Initialize a new process.
        
        Args:
            pid (int): Process ID
            arrival_time (int): Arrival time in the system
            burst_times (list): List of CPU burst durations
            priority (int): Static priority (default: 0)
        """
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_times = burst_times if isinstance(burst_times, list) else [burst_times]
        self.current_burst_index = 0
        self.priority = priority
        self.remaining_time = self.burst_times[0] if self.burst_times else 0
        
        # Metrics
        self.waiting_time = 0
        self.turnaround_time = 0
        self.completion_time = 0
        self.start_time = -1
        self.response_time = 0
        
        # Entropy-related
        self.burst_history = []
        self.entropy = 0.0
        
    @property
    def current_burst(self):
        """Get the current burst time."""
        if self.current_burst_index < len(self.burst_times):
            return self.burst_times[self.current_burst_index]
        return 0
    
    @property
    def is_completed(self):
        """Check if process has completed all bursts."""
        return self.current_burst_index >= len(self.burst_times)
    
    @property
    def total_burst_time(self):
        """Calculate total burst time across all bursts."""
        return sum(self.burst_times)
    
    def execute(self, time_slice):
        """
        Execute the process for a given time slice.
        
        Args:
            time_slice (int): Amount of time to execute
            
        Returns:
            int: Actual time executed (may be less than time_slice if burst completes)
        """
        if self.is_completed:
            return 0
        
        executed = min(time_slice, self.remaining_time)
        self.remaining_time -= executed
        
        # If current burst is complete, move to next burst
        if self.remaining_time == 0 and not self.is_completed:
            self.burst_history.append(self.current_burst)
            self.current_burst_index += 1
            if not self.is_completed:
                self.remaining_time = self.current_burst
        
        return executed
    
    def reset(self):
        """Reset process to initial state (useful for running multiple simulations)."""
        self.current_burst_index = 0
        self.remaining_time = self.burst_times[0] if self.burst_times else 0
        self.waiting_time = 0
        self.turnaround_time = 0
        self.completion_time = 0
        self.start_time = -1
        self.response_time = 0
        self.burst_history = []
        self.entropy = 0.0
    
    def __repr__(self):
        return f"Process(pid={self.pid}, arrival={self.arrival_time}, bursts={self.burst_times}, priority={self.priority})"
    
    def __str__(self):
        return f"P{self.pid}"
