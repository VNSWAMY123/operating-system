
from entropy_scheduler import EntropyScheduler
from process_generator import ProcessGenerator
from entropy_scheduler.process import Process

def verify_modes():
    print("="*60)
    print("VERIFYING ENTROPY SCHEDULER MODES")
    print("="*60)

    # 1. Verify Non-preemptive runs until completion
    print("\n[1] Testing Non-preemptive (Static Priority)")
    # P0: Unstable (high entropy), P1: Stable (low entropy)
    p0 = Process(pid=0, arrival_time=0, burst_times=[5, 15, 5, 15]) # Total 40
    p1 = Process(pid=1, arrival_time=2, burst_times=[10, 10, 10, 10]) # Total 40
    
    scheduler = EntropyScheduler(mode='non-preemptive', entropy_weight=1.0)
    scheduler.schedule([p0, p1])
    gantt = scheduler.get_gantt_chart()
    
    print("Gantt Chart:")
    p0_segments = []
    for entry in gantt:
        print(f"  P{entry['process']}: {entry['start']} -> {entry['end']}")
        if entry['process'] == 0:
            p0_segments.append(entry)
    
    if len(p0_segments) == 1 and p0_segments[0]['start'] == 0 and p0_segments[0]['end'] == 40:
        print("[SUCCESS] Non-preemptive: P0 ran until completion without being preempted by high-priority P1.")
    else:
        print("[FAIL] Non-preemptive: P0 was interrupted or timing is wrong.")

    # 2. Verify Preemptive mode
    print("\n[2] Testing Preemptive (Static Priority)")
    p0 = Process(pid=0, arrival_time=0, burst_times=[5, 15, 5, 15]) 
    p1 = Process(pid=1, arrival_time=2, burst_times=[10, 10, 10, 10])
    
    scheduler = EntropyScheduler(mode='preemptive', entropy_weight=1.0)
    scheduler.schedule([p0, p1])
    gantt = scheduler.get_gantt_chart()
    
    print("Gantt Chart:")
    p0_first_stop = -1
    p1_start = -1
    for entry in gantt:
        print(f"  P{entry['process']}: {entry['start']} -> {entry['end']}")
        if entry['process'] == 0 and p0_first_stop == -1:
            # We look for the FIRST segment of P0
            pass
        if entry['process'] == 1 and p1_start == -1:
            p1_start = entry['start']
            # The previous entry should be P0 stopping
            idx = gantt.index(entry)
            if idx > 0:
                p0_first_stop = gantt[idx-1]['end']
            
    if p0_first_stop == 2 and p1_start == 2:
        print("[SUCCESS] Preemptive: P0 was successfully preempted by higher-priority P1 at time 2.")
    else:
        print("[FAIL] Preemptive: P0 was not preempted at the expected time (Time 2).")

    print("\n" + "="*60)

if __name__ == '__main__':
    verify_modes()
