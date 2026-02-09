"""
Quick test to verify metric calculations are correct and non-negative.
"""

from entropy_scheduler import (
    EntropyScheduler,
    FCFSScheduler,
    SJFScheduler,
    RoundRobinScheduler,
    PriorityScheduler
)
from process_generator import ProcessGenerator

def test_metrics():
    """Test that all schedulers produce non-negative metrics."""
    print("=" * 70)
    print("TESTING METRIC CALCULATIONS")
    print("=" * 70)
    
    # Generate a simple stable workload
    processes = ProcessGenerator.generate_stable_workload(5)
    
    schedulers = {
        'Entropy-Based': EntropyScheduler(window_size=10, time_quantum=4, entropy_weight=0.7),
        'FCFS': FCFSScheduler(),
        'SJF': SJFScheduler(),
        'Round Robin': RoundRobinScheduler(time_quantum=4),
        'Priority': PriorityScheduler()
    }
    
    all_passed = True
    
    for name, scheduler in schedulers.items():
        print(f"\nTesting {name}...")
        metrics = scheduler.schedule(processes)
        completed = scheduler.get_completed_processes()
        
        # Check average metrics
        issues = []
        if metrics['avg_waiting_time'] < 0:
            issues.append(f"  FAIL: Avg Waiting Time is negative: {metrics['avg_waiting_time']:.2f}")
        if metrics['avg_turnaround_time'] < 0:
            issues.append(f"  FAIL: Avg Turnaround Time is negative: {metrics['avg_turnaround_time']:.2f}")
        if metrics['avg_response_time'] < 0:
            issues.append(f"  FAIL: Avg Response Time is negative: {metrics['avg_response_time']:.2f}")
        if metrics['cpu_utilization'] > 100:
            issues.append(f"  FAIL: CPU Utilization > 100%: {metrics['cpu_utilization']:.2f}")
        
        # Check individual process metrics
        for p in completed:
            if p.waiting_time < 0:
                issues.append(f"  FAIL: Process P{p.pid} has negative waiting time: {p.waiting_time}")
            if p.turnaround_time < 0:
                issues.append(f"  FAIL: Process P{p.pid} has negative turnaround time: {p.turnaround_time}")
            if p.response_time < 0:
                issues.append(f"  FAIL: Process P{p.pid} has negative response time: {p.response_time}")
            
            # Check logical consistency: Turnaround = Waiting + Burst
            expected_waiting = p.turnaround_time - p.total_burst_time
            if abs(p.waiting_time - expected_waiting) > 0.01:  # Allow small floating point error
                issues.append(f"  FAIL: Process P{p.pid} waiting time inconsistent. "
                            f"Expected {expected_waiting:.2f}, got {p.waiting_time:.2f}")
        
        if issues:
            all_passed = False
            print(f"  FAILED with {len(issues)} issues:")
            for issue in issues:
                print(issue)
        else:
            print(f"  PASSED - All metrics are valid")
            print(f"    Avg Wait: {metrics['avg_waiting_time']:.2f}")
            print(f"    Avg TAT: {metrics['avg_turnaround_time']:.2f}")
            print(f"    Avg Response: {metrics['avg_response_time']:.2f}")
            print(f"    CPU Util: {metrics['cpu_utilization']:.2f}%")
    
    print("\n" + "=" * 70)
    if all_passed:
        print("ALL TESTS PASSED - No negative values found!")
    else:
        print("SOME TESTS FAILED - See details above")
    print("=" * 70)
    
    return all_passed

if __name__ == '__main__':
    success = test_metrics()
    exit(0 if success else 1)
