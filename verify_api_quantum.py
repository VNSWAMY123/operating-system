
import requests
import json
import time

def test_api():
    url = "http://127.0.0.1:5001/api/simulate"
    
    # Test 1: Round Robin with quantum 2
    payload_q2 = {
        "scheduler": "rr",
        "workload": "mixed",
        "num_processes": 5,
        "time_quantum": 2
    }
    
    # Test 2: Round Robin with quantum 10
    payload_q10 = {
        "scheduler": "rr",
        "workload": "mixed",
        "num_processes": 5,
        "time_quantum": 10
    }
    
    try:
        print("Testing API with quantum=2...")
        resp_q2 = requests.post(url, json=payload_q2)
        data_q2 = resp_q2.json()
        switches_q2 = data_q2['metrics']['context_switches']
        print(f"Quantum 2 Context Switches: {switches_q2}")
        
        print("\nTesting API with quantum=10...")
        resp_q10 = requests.post(url, json=payload_q10)
        data_q10 = resp_q10.json()
        switches_q10 = data_q10['metrics']['context_switches']
        print(f"Quantum 10 Context Switches: {switches_q10}")
        
        if switches_q2 >= switches_q10:
            print("\n[SUCCESS] Context switch behavior as expected (higher for lower quantum).")
        else:
            print("\n[FAIL] Context switch behavior unexpected.")
            
        # Test validation
        print("\nTesting validation with quantum=15...")
        resp_fail = requests.post(url, json={**payload_q2, "time_quantum": 15})
        print(f"Response status: {resp_fail.status_code}")
        print(f"Error message: {resp_fail.json().get('error')}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Wait for server to be ready if needed, but assuming it's running
    test_api()
