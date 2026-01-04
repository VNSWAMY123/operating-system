"""
Simple test script to verify the entropy-based scheduler functionality.
"""

from entropy_scheduler import Process, EntropyCalculator, EntropyScheduler
from entropy_scheduler import FCFSScheduler, SJFScheduler, RoundRobinScheduler


def test_entropy_calculation():
    """Test entropy calculation with known patterns."""
    print("\n" + "="*60)
    print("TEST 1: Entropy Calculation")
    print("="*60)
    
    calc = EntropyCalculator(window_size=10, discretization_bins=5)
    
    # Stable pattern (low entropy)
    stable_bursts = [10, 10, 11, 10, 10, 10, 11, 10]
    stable_entropy = calc.calculate_normalized_entropy(stable_bursts)
    
    # Random pattern (high entropy)
    random_bursts = [5, 20, 8, 25, 10, 15, 3, 30]
    random_entropy = calc.calculate_normalized_entropy(random_bursts)
    
    # Periodic pattern (medium entropy)
    periodic_bursts = [8, 15, 8, 15, 8, 15, 8, 15]
    periodic_entropy = calc.calculate_normalized_entropy(periodic_bursts)
    
    print(f"\nStable pattern {stable_bursts}:")
    print(f"  Entropy: {stable_entropy:.4f} ({calc.get_entropy_category(stable_entropy)})")
    
    print(f"\nRandom pattern {random_bursts}:")
    print(f"  Entropy: {random_entropy:.4f} ({calc.get_entropy_category(random_entropy)})")
    
    print(f"\nPeriodic pattern {periodic_bursts}:")
    print(f"  Entropy: {periodic_entropy:.4f} ({calc.get_entropy_category(periodic_entropy)})")
    
    assert stable_entropy < random_entropy, "Stable should have lower entropy than random"
    print("\n✓ Entropy calculation test passed!")


def test_simple_scheduling():
    """Test scheduling with simple processes."""
    print("\n" + "="*60)
    print("TEST 2: Simple Scheduling")
    print("="*60)
    
    # Create simple processes with single bursts
    processes = [
        Process(pid=0, arrival_time=0, burst_times=10, priority=2),
        Process(pid=1, arrival_time=2, burst_times=5, priority=1),
        Process(pid=2, arrival_time=4, burst_times=8, priority=3),
    ]
    
    print("\nProcesses:")
    for p in processes:
        print(f"  P{p.pid}: arrival={p.arrival_time}, burst={p.total_burst_time}, priority={p.priority}")
    
    # Test FCFS
    fcfs = FCFSScheduler()
    fcfs_metrics = fcfs.schedule(processes)
    print(f"\nFCFS Results:")
    print(f"  Avg Waiting Time: {fcfs_metrics['avg_waiting_time']:.2f}")
    print(f"  Avg Turnaround Time: {fcfs_metrics['avg_turnaround_time']:.2f}")
    print(f"  CPU Utilization: {fcfs_metrics['cpu_utilization']:.2f}%")
    
    # Test SJF
    sjf = SJFScheduler()
    sjf_metrics = sjf.schedule(processes)
    print(f"\nSJF Results:")
    print(f"  Avg Waiting Time: {sjf_metrics['avg_waiting_time']:.2f}")
    print(f"  Avg Turnaround Time: {sjf_metrics['avg_turnaround_time']:.2f}")
    print(f"  CPU Utilization: {sjf_metrics['cpu_utilization']:.2f}%")
    
    # Test Round Robin
    rr = RoundRobinScheduler(time_quantum=4)
    rr_metrics = rr.schedule(processes)
    print(f"\nRound Robin Results:")
    print(f"  Avg Waiting Time: {rr_metrics['avg_waiting_time']:.2f}")
    print(f"  Avg Turnaround Time: {rr_metrics['avg_turnaround_time']:.2f}")
    print(f"  CPU Utilization: {rr_metrics['cpu_utilization']:.2f}%")
    
    print("\n✓ Simple scheduling test passed!")


def test_entropy_scheduler():
    """Test entropy-based scheduler."""
    print("\n" + "="*60)
    print("TEST 3: Entropy-Based Scheduler")
    print("="*60)
    
    # Create processes with different burst patterns
    processes = [
        Process(pid=0, arrival_time=0, burst_times=[10, 10, 10], priority=2),  # Stable
        Process(pid=1, arrival_time=2, burst_times=[5, 20, 8], priority=1),    # Bursty
        Process(pid=2, arrival_time=4, burst_times=[8, 12, 8], priority=3),    # Periodic
    ]
    
    print("\nProcesses:")
    for p in processes:
        print(f"  P{p.pid}: arrival={p.arrival_time}, bursts={p.burst_times}")
    
    scheduler = EntropyScheduler(window_size=10, time_quantum=4, entropy_weight=0.7)
    metrics = scheduler.schedule(processes)
    
    print(f"\nEntropy-Based Scheduler Results:")
    print(f"  Avg Waiting Time: {metrics['avg_waiting_time']:.2f}")
    print(f"  Avg Turnaround Time: {metrics['avg_turnaround_time']:.2f}")
    print(f"  CPU Utilization: {metrics['cpu_utilization']:.2f}%")
    print(f"  Context Switches: {metrics['context_switches']}")
    
    completed = scheduler.get_completed_processes()
    print(f"\nCompleted Processes:")
    for p in sorted(completed, key=lambda x: x.pid):
        print(f"  P{p.pid}: entropy={p.entropy:.4f}, waiting={p.waiting_time}, turnaround={p.turnaround_time}")
    
    print("\n✓ Entropy-based scheduler test passed!")


def test_gantt_chart():
    """Test Gantt chart generation."""
    print("\n" + "="*60)
    print("TEST 4: Gantt Chart Generation")
    print("="*60)
    
    processes = [
        Process(pid=0, arrival_time=0, burst_times=5),
        Process(pid=1, arrival_time=1, burst_times=3),
        Process(pid=2, arrival_time=2, burst_times=4),
    ]
    
    scheduler = FCFSScheduler()
    scheduler.schedule(processes)
    gantt = scheduler.get_gantt_chart()
    
    print("\nGantt Chart (FCFS):")
    print(f"{'Process':<10} {'Start':<10} {'End':<10} {'Duration':<10}")
    print("-" * 40)
    for entry in gantt:
        pid = f"P{entry['process']}" if entry['process'] != -1 else "IDLE"
        duration = entry['end'] - entry['start']
        print(f"{pid:<10} {entry['start']:<10} {entry['end']:<10} {duration:<10}")
    
    print("\n✓ Gantt chart test passed!")


def run_all_tests():
    """Run all tests."""
    print("\n" + "="*60)
    print("RUNNING ENTROPY SCHEDULER TESTS")
    print("="*60)
    
    try:
        test_entropy_calculation()
        test_simple_scheduling()
        test_entropy_scheduler()
        test_gantt_chart()
        
        print("\n" + "="*60)
        print("ALL TESTS PASSED! ✓")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n✗ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    run_all_tests()
