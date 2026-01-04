import unittest
import sys
import os

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entropy_scheduler.process import Process
from entropy_scheduler.scheduler import EntropyScheduler
from entropy_scheduler.classical_schedulers import FCFSScheduler, SJFScheduler, RoundRobinScheduler, PriorityScheduler

class TestSchedulers(unittest.TestCase):
    
    def setUp(self):
        # Create a simple workload for testing
        self.processes = [
            Process(0, 0, [10], priority=1),
            Process(1, 2, [5], priority=2),
            Process(2, 4, [8], priority=1)
        ]
        
    def test_cpu_utilization_cap(self):
        """Test that CPU utilization never exceeds 100%."""
        schedulers = [
            EntropyScheduler(),
            FCFSScheduler(),
            SJFScheduler(),
            RoundRobinScheduler(time_quantum=4),
            PriorityScheduler()
        ]
        
        for scheduler in schedulers:
            # Create fresh copies of processes
            test_processes = [
                Process(p.pid, p.arrival_time, list(p.burst_times), p.priority) 
                for p in self.processes
            ]
            
            metrics = scheduler.schedule(test_processes)
            
            self.assertLessEqual(metrics['cpu_utilization'], 100.0, 
                               f"{scheduler.__class__.__name__} CPU utilization exceeded 100%: {metrics['cpu_utilization']}")
            self.assertGreaterEqual(metrics['cpu_utilization'], 0.0,
                                  f"{scheduler.__class__.__name__} CPU utilization negative: {metrics['cpu_utilization']}")

    def test_non_negative_times(self):
        """Test that time metrics are never negative."""
        schedulers = [
            EntropyScheduler(),
            FCFSScheduler(),
            SJFScheduler(),
            RoundRobinScheduler(time_quantum=4),
            PriorityScheduler()
        ]
        
        for scheduler in schedulers:
            test_processes = [
                Process(p.pid, p.arrival_time, list(p.burst_times), p.priority) 
                for p in self.processes
            ]
            
            metrics = scheduler.schedule(test_processes)
            completed = scheduler.get_completed_processes()
            
            for p in completed:
                self.assertGreaterEqual(p.waiting_time, 0, f"{scheduler.__class__.__name__} P{p.pid} negative waiting time")
                self.assertGreaterEqual(p.turnaround_time, 0, f"{scheduler.__class__.__name__} P{p.pid} negative turnaround time")
                self.assertGreaterEqual(p.response_time, 0, f"{scheduler.__class__.__name__} P{p.pid} negative response time")
                
            self.assertGreaterEqual(metrics['avg_waiting_time'], 0)
            self.assertGreaterEqual(metrics['avg_turnaround_time'], 0)
            self.assertGreaterEqual(metrics['avg_response_time'], 0)

    def test_fcfs_order(self):
        """Test FCFS execution order."""
        scheduler = FCFSScheduler()
        test_processes = [
            Process(0, 0, [10]),
            Process(1, 2, [5]),
            Process(2, 4, [8])
        ]
        
        scheduler.schedule(test_processes)
        completed = scheduler.get_completed_processes()
        
        # Should finish in order of arrival: P0, P1, P2
        self.assertEqual(completed[0].pid, 0)
        self.assertEqual(completed[1].pid, 1)
        self.assertEqual(completed[2].pid, 2)

    def test_sjf_order(self):
        """Test SJF execution order."""
        # P0: 0, 10
        # P1: 2, 5  (Shortest)
        # P2: 4, 8
        # P0 starts at 0, runs to 10.
        # At 10, P1 and P2 are waiting. P1 (5) < P2 (8).
        # So order should be P0, P1, P2.
        
        # Let's try a case where SJF reorders
        # P0: 0, 10
        # P1: 1, 2
        # P2: 2, 1
        # Non-preemptive SJF:
        # P0 runs 0-10.
        # At 10, P1(2) and P2(1) available. P2 is shorter.
        # Order: P0, P2, P1.
        
        scheduler = SJFScheduler()
        test_processes = [
            Process(0, 0, [10]),
            Process(1, 1, [2]),
            Process(2, 2, [1])
        ]
        
        scheduler.schedule(test_processes)
        completed = scheduler.get_completed_processes()
        
        self.assertEqual(completed[0].pid, 0)
        self.assertEqual(completed[1].pid, 2) # Shortest remaining
        self.assertEqual(completed[2].pid, 1)

if __name__ == '__main__':
    unittest.main()
