
from entropy_scheduler import EntropyScheduler, Process
import numpy as np

def test_preemptive_trace():
    print("\n--- Final Preemptive Entropy Trace Test ---")
    # P0: Arrival 0, Burst 8. Entropy 1.0 (new)
    # P1: Arrival 2, Burst 2. Entropy 1.0 (new)
    
    # Priority = 0.7 * (Entropy*5) + 0.3 * Remaining
    # t=0: P0 starts. P0 Priority = 0.7 * 5 + 0.3 * 8 = 3.5 + 2.4 = 5.9
    
    # t=2: P1 arrives.
    # P0 Priority = 3.5 + 0.3 * 6 = 3.5 + 1.8 = 5.3
    # P1 Priority = 3.5 + 0.3 * 2 = 3.5 + 0.6 = 4.1
    # P1 (4.1) < P0 (5.3) -> PREEMPT
    
    p0 = Process(pid=0, arrival_time=0, burst_times=[8])
    p1 = Process(pid=1, arrival_time=2, burst_times=[2])
    
    # Forces same entropy
    p0.entropy = 1.0
    p1.entropy = 1.0
    
    scheduler = EntropyScheduler(mode='preemptive', entropy_weight=0.7)
    
    # Override entropy calc to prevent dynamic updates during this trace
    # (since we are testing the scheduling logic itself)
    scheduler._update_entropy = lambda p: None 
    
    metrics = scheduler.schedule([p0, p1])
    gantt = scheduler.get_gantt_chart()
    
    print(f"Gantt Chart (should be consolidated):")
    for entry in gantt:
        print(f"  P{entry['process']} [{entry['start']} - {entry['end']}]")
    
    completed = sorted(scheduler.get_completed_processes(), key=lambda x: x.pid)
    for p in completed:
        print(f"P{p.pid}: Wait={p.waiting_time}, TAT={p.turnaround_time}, Start={p.start_time}, Finish={p.completion_time}, RT={p.response_time}")

    # Expected: 
    # 0-2: P0
    # 2-4: P1
    # 4-10: P0 (Wait 2)
    
    if len(gantt) == 3 and gantt[1]['process'] == 1:
        print("\n[SUCCESS] Preemption and Consolidation verified!")
    else:
        print("\n[DEBUG] Check Gantt structure...")

if __name__ == "__main__":
    test_preemptive_trace()
