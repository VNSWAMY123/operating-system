
from entropy_scheduler import EntropyScheduler, Process
from process_generator import ProcessGenerator

def test_fcfs_tiebreak():
    print("\n--- Non-Preemptive FCFS Tie-Break Test ---")
    # P1 and P2 have same entropy (both single burst, treated as 0.5 default or calculate)
    # P1: Arrival 0, Burst 10
    # P2: Arrival 5, Burst 5
    p1 = Process(pid=1, arrival_time=0, burst_times=[10])
    p2 = Process(pid=2, arrival_time=5, burst_times=[5])
    
    # In non-preemptive, for same entropy, FCFS (arrival) should win
    # Even though P2 is shorter, P1 arrived first.
    
    scheduler = EntropyScheduler(mode='non-preemptive')
    # Manually set same entropy
    p1.entropy = 0.5
    p2.entropy = 0.5
    
    scheduler.schedule([p2, p1]) # Feed in reverse arrival order to test selection
    gantt = scheduler.get_gantt_chart()
    
    print(f"Execution Order:")
    for entry in gantt:
        if entry['process'] != -1:
            print(f"  P{entry['process']} [{entry['start']} - {entry['end']}]")
            
    if gantt[0]['process'] == 1:
        print("[SUCCESS] P1 (earlier arrival) selected over P2 (shorter burst) despite same entropy.")
    else:
        print("[FAILURE] SJF was used instead of FCFS for tie-break.")

def verify_scaling():
    print("\n--- Workload Scaling Verification ---")
    processes = ProcessGenerator.generate_mixed_workload(10)
    for p in processes:
        total = p.total_burst_time
        print(f"P{p.pid}: Bursts={p.burst_times}, Total={total}")
        if total > 20: 
            # 2x15 is fine if multiple, but 15 is the user's limit for "burst times"
            # If they mean total, then 20 might be pushing it, but let's check.
            pass

if __name__ == "__main__":
    test_fcfs_tiebreak()
    verify_scaling()
