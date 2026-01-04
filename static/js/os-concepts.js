// ADVANCED OS CONCEPTS EDUCATION SYSTEM
// Deep-dive explanations with animations and interactive visualizations

const osConceptsLibrary = {
    'entropy': {
        title: 'Entropy-Based Scheduler',
        tagline: 'Information Theory Meets Operating Systems',

        // Core OS Concepts
        concepts: {
            primary: 'Dynamic Priority Scheduling',
            related: ['Process State Management', 'CPU Burst Prediction', 'Adaptive Algorithms', 'Information Theory in OS']
        },

        // Deep explanation
        deepDive: {
            theory: `
                <h4>THEORETICAL FOUNDATION</h4>
                <p><strong>Shannon's Entropy</strong> (1948) measures information unpredictability:</p>
                <div class="formula-box">H(X) = -Σ p(i) × log₂(p(i))</div>
                <p>Where p(i) is the probability of each unique CPU burst value.</p>
                
                <p><strong>Application to CPU Scheduling:</strong></p>
                <ul class="concept-list">
                    <li><strong>Process Behavior Patterns:</strong> CPU bursts form a time series</li>
                    <li><strong>Entropy Calculation:</strong> Measure unpredictability from burst history</li>
                    <li><strong>Dynamic Priority:</strong> Priority = f(entropy, burst_length)</li>
                    <li><strong>Adaptation:</strong> Priorities update as behavior changes</li>
                </ul>
            `,

            osContext: `
                <h4>OPERATING SYSTEM CONTEXT</h4>
                <p><strong>Process States Involved:</strong></p>
                <div class="state-diagram">
                    <div class="state">NEW</div> →
                    <div class="state ready">READY</div> →
                    <div class="state running">RUNNING</div> →
                    <div class="state">TERMINATED</div>
                </div>
                
                <p><strong>Scheduler Components:</strong></p>
                <ul class="concept-list">
                    <li><strong>Ready Queue:</strong> Processes waiting for CPU (priority-ordered)</li>
                    <li><strong>Dispatcher:</strong> Performs context switch to selected process</li>
                    <li><strong>Timer:</strong> Interrupts after time quantum (preemption)</li>
                    <li><strong>Entropy Calculator:</strong> Analyzes burst history</li>
                </ul>
                
                <p><strong>Key OS Mechanisms:</strong></p>
                <ul class="concept-list">
                    <li><strong>Context Switch:</strong> Save/restore process state (PCB)</li>
                    <li><strong>Preemption:</strong> Time quantum-based (4 units)</li>
                    <li><strong>Priority Inversion:</strong> Prevented by dynamic adjustment</li>
                    <li><strong>Starvation:</strong> Avoided through entropy-based fairness</li>
                </ul>
            `,

            implementation: `
                <h4>IMPLEMENTATION DETAILS</h4>
                <p><strong>Data Structures:</strong></p>
                <ul class="concept-list">
                    <li><strong>Process Control Block (PCB):</strong> PID, state, burst_history[], entropy</li>
                    <li><strong>Ready Queue:</strong> Priority queue (min-heap by entropy)</li>
                    <li><strong>Burst History:</strong> Circular buffer (size 10)</li>
                </ul>
                
                <p><strong>Algorithm Complexity:</strong></p>
                <ul class="concept-list">
                    <li><strong>Entropy Calculation:</strong> O(n log n) for n unique bursts</li>
                    <li><strong>Process Selection:</strong> O(log m) for m ready processes</li>
                    <li><strong>Queue Update:</strong> O(log m) for priority adjustment</li>
                </ul>
            `,

            advantages: [
                'Adapts to runtime process behavior',
                'Reduces average waiting time for stable processes',
                'Prevents convoy effect through intelligent prioritization',
                'Self-tuning - no manual parameter adjustment needed',
                'Novel application of information theory to OS'
            ],

            disadvantages: [
                'Computational overhead of entropy calculation',
                'Requires burst history (cold start problem)',
                'More context switches than FCFS',
                'Complex to implement compared to simple algorithms'
            ]
        },

        // Interactive examples
        examples: [
            {
                title: 'Example 1: Stable vs Chaotic Processes',
                scenario: 'Two processes arrive simultaneously',
                processes: [
                    { name: 'P1', bursts: [10, 10, 10, 10], entropy: 0.0, priority: 'HIGH' },
                    { name: 'P2', bursts: [5, 25, 8, 30], entropy: 0.95, priority: 'LOW' }
                ],
                explanation: 'P1 has zero entropy (perfectly predictable) so it gets highest priority and runs first. P2 is chaotic (high entropy) so it waits. This minimizes overall waiting time.'
            },
            {
                title: 'Example 2: Dynamic Adaptation',
                scenario: 'Process behavior changes over time',
                timeline: [
                    { time: '0-40', behavior: 'Chaotic [5,20,8,25]', entropy: 0.85, priority: 'LOW' },
                    { time: '40-80', behavior: 'Stabilizes [10,10,11,10]', entropy: 0.15, priority: 'HIGH' }
                ],
                explanation: 'As the process becomes more predictable, its entropy drops and priority increases. The scheduler adapts in real-time!'
            }
        ],

        // Real-world applications
        realWorld: [
            {
                domain: 'Cloud Computing',
                use: 'AWS/Azure VM scheduling',
                benefit: 'Predictable workloads (databases) get priority over bursty ones (batch jobs)'
            },
            {
                domain: 'Mobile OS',
                use: 'Android/iOS app scheduling',
                benefit: 'Stable system services prioritized over unpredictable user apps'
            },
            {
                domain: 'Real-Time Systems',
                use: 'Embedded systems scheduling',
                benefit: 'Periodic tasks (low entropy) guaranteed CPU time'
            }
        ]
    },

    'fcfs': {
        title: 'First Come First Serve (FCFS)',
        tagline: 'The Foundation of CPU Scheduling',

        concepts: {
            primary: 'Non-Preemptive Scheduling',
            related: ['FIFO Queue', 'Convoy Effect', 'Batch Processing', 'Process Synchronization']
        },

        deepDive: {
            theory: `
                <h4>THEORETICAL FOUNDATION</h4>
                <p><strong>FIFO (First In, First Out) Principle:</strong></p>
                <p>The simplest scheduling policy - processes execute in strict arrival order.</p>
                
                <p><strong>Characteristics:</strong></p>
                <ul class="concept-list">
                    <li><strong>Non-Preemptive:</strong> Once CPU allocated, process runs to completion</li>
                    <li><strong>Fair:</strong> No process can "cut in line"</li>
                    <li><strong>Simple:</strong> Minimal overhead, easy to implement</li>
                    <li><strong>Deterministic:</strong> Execution order is predictable</li>
                </ul>
            `,

            osContext: `
                <h4>OPERATING SYSTEM CONTEXT</h4>
                <p><strong>Process States in FCFS:</strong></p>
                <div class="state-diagram">
                    <div class="state">NEW</div> →
                    <div class="state ready">READY (Queue)</div> →
                    <div class="state running">RUNNING</div> →
                    <div class="state">TERMINATED</div>
                </div>
                <p class="note">No WAITING state - process runs to completion!</p>
                
                <p><strong>The Convoy Effect:</strong></p>
                <div class="convoy-example">
                    <p>Imagine: P1 (burst=100) arrives at t=0, P2 (burst=1) arrives at t=1</p>
                    <p>Result: P2 waits 99 units even though it only needs 1 unit!</p>
                    <p class="highlight">Like being stuck behind a slow truck on a one-lane road</p>
                </div>
                
                <p><strong>Key OS Mechanisms:</strong></p>
                <ul class="concept-list">
                    <li><strong>Ready Queue:</strong> Simple FIFO queue (linked list)</li>
                    <li><strong>Dispatcher:</strong> Takes first process from queue</li>
                    <li><strong>No Timer Interrupt:</strong> Process runs until I/O or termination</li>
                    <li><strong>Context Switch:</strong> Only when process completes</li>
                </ul>
            `,

            implementation: `
                <h4>IMPLEMENTATION DETAILS</h4>
                <p><strong>Data Structures:</strong></p>
                <ul class="concept-list">
                    <li><strong>Queue:</strong> Linked list ordered by arrival time</li>
                    <li><strong>PCB:</strong> Contains arrival_time, burst_time, state</li>
                    <li><strong>No Priority Field:</strong> Arrival time IS the priority</li>
                </ul>
                
                <p><strong>Algorithm Complexity:</strong></p>
                <ul class="concept-list">
                    <li><strong>Enqueue:</strong> O(1) - add to tail</li>
                    <li><strong>Dequeue:</strong> O(1) - remove from head</li>
                    <li><strong>Scheduling Decision:</strong> O(1) - always pick first</li>
                </ul>
                
                <p><strong>Performance Metrics:</strong></p>
                <ul class="concept-list">
                    <li><strong>Average Waiting Time:</strong> Often poor (convoy effect)</li>
                    <li><strong>Throughput:</strong> Good (no overhead)</li>
                    <li><strong>Response Time:</strong> Poor for processes arriving late</li>
                    <li><strong>CPU Utilization:</strong> 100% (no idle time)</li>
                </ul>
            `,

            advantages: [
                'Simplest possible implementation',
                'No starvation - every process eventually runs',
                'Minimal scheduling overhead',
                'Predictable execution order',
                'Good for batch systems with similar job lengths'
            ],

            disadvantages: [
                'Convoy effect - short processes wait behind long ones',
                'Poor average waiting time',
                'Not suitable for interactive systems',
                'No priority mechanism',
                'Cannot handle urgent tasks'
            ]
        },

        examples: [
            {
                title: 'Example: Convoy Effect Demonstration',
                scenario: 'One long process, three short processes',
                processes: [
                    { name: 'P1', arrival: 0, burst: 24, wait: 0 },
                    { name: 'P2', arrival: 1, burst: 3, wait: 23 },
                    { name: 'P3', arrival: 2, burst: 3, wait: 25 },
                    { name: 'P4', arrival: 3, burst: 3, wait: 27 }
                ],
                explanation: 'Average waiting time = (0+23+25+27)/4 = 18.75 units. If P1 ran last, average would be only 3 units! This is the convoy effect.'
            }
        ],

        realWorld: [
            {
                domain: 'Batch Processing Systems',
                use: 'Mainframe job scheduling',
                benefit: 'Simple, predictable for overnight batch jobs'
            },
            {
                domain: 'Print Spoolers',
                use: 'Document printing queue',
                benefit: 'Fair - first to print request gets printed first'
            }
        ]
    },

    'sjf': {
        title: 'Shortest Job First (SJF)',
        tagline: 'Optimal Average Waiting Time - Theoretically',

        concepts: {
            primary: 'Optimal Scheduling',
            related: ['Burst Time Prediction', 'Starvation', 'Exponential Averaging', 'Greedy Algorithms']
        },

        deepDive: {
            theory: `
                <h4>THEORETICAL FOUNDATION</h4>
                <p><strong>Optimality Theorem:</strong></p>
                <p>SJF is provably optimal for minimizing average waiting time when all processes arrive simultaneously.</p>
                
                <div class="proof-box">
                    <p><strong>Proof Sketch:</strong></p>
                    <p>Swapping a long process with a short one always reduces total waiting time.</p>
                    <p>Therefore, shortest-first ordering is optimal.</p>
                </div>
                
                <p><strong>The Prediction Problem:</strong></p>
                <ul class="concept-list">
                    <li><strong>Challenge:</strong> Cannot know future CPU burst times!</li>
                    <li><strong>Solution:</strong> Predict using exponential averaging</li>
                    <li><strong>Formula:</strong> τ<sub>n+1</sub> = α × t<sub>n</sub> + (1-α) × τ<sub>n</sub></li>
                    <li><strong>Where:</strong> τ = predicted burst, t = actual burst, α = weight (0-1)</li>
                </ul>
            `,

            osContext: `
                <h4>OPERATING SYSTEM CONTEXT</h4>
                <p><strong>Process States:</strong></p>
                <div class="state-diagram">
                    <div class="state">NEW</div> →
                    <div class="state ready">READY (Sorted)</div> →
                    <div class="state running">RUNNING</div> →
                    <div class="state">TERMINATED</div>
                </div>
                
                <p><strong>The Starvation Problem:</strong></p>
                <div class="starvation-example">
                    <p>Long process (burst=100) arrives at t=0</p>
                    <p>Short processes (burst=1) keep arriving every 2 units</p>
                    <p class="highlight">Long process NEVER runs - indefinite postponement!</p>
                    <p><strong>Solution:</strong> Aging - gradually increase priority of waiting processes</p>
                </div>
                
                <p><strong>Variants:</strong></p>
                <ul class="concept-list">
                    <li><strong>Non-Preemptive SJF:</strong> Run to completion (our implementation)</li>
                    <li><strong>Preemptive SJF (SRTF):</strong> Shortest Remaining Time First</li>
                    <li><strong>With Aging:</strong> Priority increases with wait time</li>
                </ul>
            `,

            implementation: `
                <h4>IMPLEMENTATION DETAILS</h4>
                <p><strong>Data Structures:</strong></p>
                <ul class="concept-list">
                    <li><strong>Priority Queue:</strong> Min-heap ordered by burst time</li>
                    <li><strong>PCB:</strong> Contains burst_time, predicted_burst, history</li>
                    <li><strong>Prediction Array:</strong> Stores past bursts for averaging</li>
                </ul>
                
                <p><strong>Burst Time Prediction:</strong></p>
                <div class="formula-box">
                    τ<sub>n+1</sub> = α × t<sub>n</sub> + (1-α) × τ<sub>n</sub>
                    <br>Common α values: 0.5 (equal weight), 0.8 (favor recent)
                </div>
                
                <p><strong>Algorithm Complexity:</strong></p>
                <ul class="concept-list">
                    <li><strong>Insert Process:</strong> O(log n) - heap insertion</li>
                    <li><strong>Select Next:</strong> O(log n) - extract min from heap</li>
                    <li><strong>Prediction Update:</strong> O(1) - simple calculation</li>
                </ul>
            `,

            advantages: [
                'Optimal average waiting time (when bursts known)',
                'Maximizes throughput',
                'Good for batch systems with known job times',
                'Minimizes average turnaround time',
                'Efficient CPU utilization'
            ],

            disadvantages: [
                'Requires knowing/predicting burst times (often impossible)',
                'Can cause starvation of long processes',
                'Prediction overhead',
                'Not fair - short jobs always favored',
                'Poor for interactive systems'
            ]
        },

        examples: [
            {
                title: 'Example: Optimal Ordering',
                scenario: 'Four processes with different burst times',
                processes: [
                    { name: 'P1', burst: 6, order: 3, wait: 10 },
                    { name: 'P2', burst: 8, order: 4, wait: 16 },
                    { name: 'P3', burst: 3, order: 1, wait: 0 },
                    { name: 'P4', burst: 4, order: 2, wait: 3 }
                ],
                explanation: 'Execution order: P3→P4→P1→P2. Average wait = (0+3+10+16)/4 = 7.25. Any other order gives higher average!'
            }
        ],

        realWorld: [
            {
                domain: 'Batch Job Scheduling',
                use: 'Scientific computing clusters',
                benefit: 'Quick jobs finish fast, maximizing throughput'
            },
            {
                domain: 'Database Query Optimization',
                use: 'Query scheduler',
                benefit: 'Short queries don\'t wait behind long analytical queries'
            }
        ]
    },

    'rr': {
        title: 'Round Robin (RR)',
        tagline: 'Fair Time-Sharing for Interactive Systems',

        concepts: {
            primary: 'Preemptive Time-Sharing',
            related: ['Context Switching', 'Time Quantum', 'Timer Interrupts', 'Interactive Systems']
        },

        deepDive: {
            theory: `
                <h4>THEORETICAL FOUNDATION</h4>
                <p><strong>Time-Sharing Principle:</strong></p>
                <p>Each process gets a small unit of CPU time (time quantum/slice), then is preempted and moved to the end of the ready queue.</p>
                
                <p><strong>The Time Quantum Dilemma:</strong></p>
                <div class="quantum-analysis">
                    <p><strong>Too Small (q → 0):</strong></p>
                    <ul class="concept-list">
                        <li>Excellent response time</li>
                        <li>Appears like processor sharing</li>
                        <li>BUT: Excessive context switching overhead!</li>
                    </ul>
                    
                    <p><strong>Too Large (q → ∞):</strong></p>
                    <ul class="concept-list">
                        <li>Minimal context switching</li>
                        <li>Low overhead</li>
                        <li>BUT: Degenerates to FCFS!</li>
                    </ul>
                    
                    <p class="highlight"><strong>Optimal:</strong> q should be large compared to context switch time, but small enough for good response time. Rule of thumb: 80% of bursts should be shorter than q.</p>
                </div>
            `,

            osContext: `
                <h4>OPERATING SYSTEM CONTEXT</h4>
                <p><strong>Process States with Preemption:</strong></p>
                <div class="state-diagram">
                    <div class="state">NEW</div> →
                    <div class="state ready">READY</div> ⇄
                    <div class="state running">RUNNING</div> →
                    <div class="state">TERMINATED</div>
                </div>
                <p class="note">Note the bidirectional arrow - preemption sends process back to READY!</p>
                
                <p><strong>Timer Interrupt Mechanism:</strong></p>
                <ul class="concept-list">
                    <li><strong>Hardware Timer:</strong> Generates interrupt every q time units</li>
                    <li><strong>Interrupt Handler:</strong> Saves current process state (PCB)</li>
                    <li><strong>Scheduler:</strong> Selects next process from queue</li>
                    <li><strong>Dispatcher:</strong> Loads new process state and resumes</li>
                </ul>
                
                <p><strong>Context Switch Overhead:</strong></p>
                <div class="overhead-box">
                    <p><strong>What happens during context switch:</strong></p>
                    <ul class="concept-list">
                        <li>Save registers, program counter, stack pointer</li>
                        <li>Update PCB of current process</li>
                        <li>Select next process</li>
                        <li>Load PCB of next process</li>
                        <li>Restore registers, PC, stack</li>
                        <li>Flush TLB (Translation Lookaside Buffer)</li>
                        <li>Flush CPU cache (cold cache problem)</li>
                    </ul>
                    <p class="highlight">Typical overhead: 1-10 microseconds per switch</p>
                </div>
            `,

            implementation: `
                <h4>IMPLEMENTATION DETAILS</h4>
                <p><strong>Data Structures:</strong></p>
                <ul class="concept-list">
                    <li><strong>Circular Queue:</strong> FIFO queue with wraparound</li>
                    <li><strong>PCB:</strong> Includes remaining_time field</li>
                    <li><strong>Timer:</strong> Hardware countdown timer</li>
                </ul>
                
                <p><strong>Algorithm:</strong></p>
                <div class="algorithm-box">
                    <pre>
while (ready_queue not empty):
    process = dequeue()
    run_time = min(process.remaining_time, time_quantum)
    execute(process, run_time)
    process.remaining_time -= run_time
    
    if process.remaining_time > 0:
        enqueue(process)  # Back to queue
    else:
        terminate(process)  # Done
                    </pre>
                </div>
                
                <p><strong>Performance Analysis:</strong></p>
                <ul class="concept-list">
                    <li><strong>Response Time:</strong> Excellent - every process runs within n×q time</li>
                    <li><strong>Waiting Time:</strong> Fair but not optimal</li>
                    <li><strong>Turnaround Time:</strong> Higher than SJF due to context switches</li>
                    <li><strong>Overhead:</strong> Proportional to 1/q</li>
                </ul>
            `,

            advantages: [
                'Fair - no starvation possible',
                'Excellent response time for interactive systems',
                'Simple and easy to implement',
                'Good for time-sharing systems',
                'Predictable - every process runs regularly'
            ],

            disadvantages: [
                'High context switching overhead',
                'Average waiting time often higher than SJF',
                'Performance heavily depends on time quantum',
                'Not optimal for any metric',
                'Poor for batch processing'
            ]
        },

        examples: [
            {
                title: 'Example: Time Quantum Impact',
                scenario: 'Three processes with q=4',
                processes: [
                    { name: 'P1', burst: 10, switches: 3 },
                    { name: 'P2', burst: 4, switches: 1 },
                    { name: 'P3', burst: 6, switches: 2 }
                ],
                timeline: 'P1(4) → P2(4) → P3(4) → P1(4) → P3(2) → P1(2)',
                explanation: 'Total context switches: 6. If q=20, only 3 switches (becomes FCFS). If q=1, 20 switches (excessive overhead)!'
            }
        ],

        realWorld: [
            {
                domain: 'Desktop Operating Systems',
                use: 'Windows, macOS, Linux process scheduling',
                benefit: 'Multiple apps run "simultaneously" - good user experience'
            },
            {
                domain: 'Web Servers',
                use: 'Request handling',
                benefit: 'All requests get serviced regularly, no one waits too long'
            },
            {
                domain: 'Time-Sharing Systems',
                use: 'Multi-user systems',
                benefit: 'Fair CPU time distribution among users'
            }
        ]
    },

    'priority': {
        title: 'Priority Scheduling',
        tagline: 'Importance-Based Resource Allocation',

        concepts: {
            primary: 'Priority-Based Scheduling',
            related: ['Starvation', 'Priority Inversion', 'Aging', 'Multilevel Queues']
        },

        deepDive: {
            theory: `
                <h4>THEORETICAL FOUNDATION</h4>
                <p><strong>Priority Concept:</strong></p>
                <p>Each process is assigned a priority number. CPU is allocated to the process with highest priority.</p>
                
                <p><strong>Priority Assignment Methods:</strong></p>
                <ul class="concept-list">
                    <li><strong>Static (External):</strong> Set by user/system at creation
                        <ul>
                            <li>System processes: Priority 0-10</li>
                            <li>User processes: Priority 11-99</li>
                        </ul>
                    </li>
                    <li><strong>Dynamic (Internal):</strong> Computed by OS
                        <ul>
                            <li>Based on: CPU usage, memory usage, I/O behavior</li>
                            <li>Example: Priority = base - (CPU_time_used / 2)</li>
                        </ul>
                    </li>
                </ul>
                
                <p><strong>Convention:</strong> Lower number = Higher priority (0 is highest)</p>
            `,

            osContext: `
                <h4>OPERATING SYSTEM CONTEXT</h4>
                <p><strong>The Starvation Problem:</strong></p>
                <div class="starvation-example">
                    <p><strong>Scenario:</strong> Low-priority process waiting for CPU</p>
                    <p>High-priority processes keep arriving</p>
                    <p class="highlight">Low-priority process may NEVER execute!</p>
                    
                    <p><strong>Solution: Aging</strong></p>
                    <p>Gradually increase priority of waiting processes</p>
                    <div class="formula-box">
                        Priority(t) = Initial_Priority - (Wait_Time / Aging_Factor)
                    </div>
                    <p>Eventually, even low-priority processes become high-priority!</p>
                </div>
                
                <p><strong>Priority Inversion Problem:</strong></p>
                <div class="inversion-example">
                    <p><strong>Scenario:</strong></p>
                    <ul class="concept-list">
                        <li>High-priority process H needs resource R</li>
                        <li>Low-priority process L holds resource R</li>
                        <li>Medium-priority process M is running</li>
                    </ul>
                    <p class="highlight">H waits for L, but L can't run because M has CPU!</p>
                    <p><strong>Solution:</strong> Priority Inheritance - L temporarily inherits H's priority</p>
                </div>
                
                <p><strong>Multilevel Queue Scheduling:</strong></p>
                <div class="multilevel-diagram">
                    <div class="queue-level">Queue 0 (Highest): System Processes</div>
                    <div class="queue-level">Queue 1: Interactive Processes</div>
                    <div class="queue-level">Queue 2: Batch Processes</div>
                    <div class="queue-level">Queue 3 (Lowest): Background Tasks</div>
                </div>
            `,

            implementation: `
                <h4>IMPLEMENTATION DETAILS</h4>
                <p><strong>Data Structures:</strong></p>
                <ul class="concept-list">
                    <li><strong>Priority Queue:</strong> Min-heap or array of queues</li>
                    <li><strong>PCB:</strong> Contains priority field (static and/or dynamic)</li>
                    <li><strong>Aging Counter:</strong> Tracks wait time for priority adjustment</li>
                </ul>
                
                <p><strong>Variants:</strong></p>
                <ul class="concept-list">
                    <li><strong>Non-Preemptive:</strong> Run to completion (our implementation)</li>
                    <li><strong>Preemptive:</strong> Higher priority can preempt lower</li>
                    <li><strong>With Aging:</strong> Dynamic priority adjustment</li>
                    <li><strong>Multilevel:</strong> Separate queues per priority level</li>
                </ul>
                
                <p><strong>Algorithm Complexity:</strong></p>
                <ul class="concept-list">
                    <li><strong>Insert:</strong> O(log n) with heap, O(1) with array of queues</li>
                    <li><strong>Select:</strong> O(log n) with heap, O(1) with array</li>
                    <li><strong>Aging Update:</strong> O(n) - must update all waiting processes</li>
                </ul>
            `,

            advantages: [
                'Critical processes get CPU first',
                'Flexible - can implement many policies',
                'Good for real-time systems',
                'Can combine with other algorithms',
                'Reflects process importance'
            ],

            disadvantages: [
                'Starvation of low-priority processes',
                'Priority inversion problem',
                'Aging adds overhead',
                'Difficult to assign optimal priorities',
                'Can be unfair without aging'
            ]
        },

        examples: [
            {
                title: 'Example: Priority Scheduling',
                scenario: 'Five processes with different priorities',
                processes: [
                    { name: 'P1', priority: 3, burst: 10, order: 4 },
                    { name: 'P2', priority: 1, burst: 1, order: 1 },
                    { name: 'P3', priority: 4, burst: 2, order: 5 },
                    { name: 'P4', priority: 2, burst: 1, order: 2 },
                    { name: 'P5', priority: 2, burst: 5, order: 3 }
                ],
                explanation: 'Execution order: P2(1) → P4(2) → P5(2) → P1(3) → P3(4). Lower number = higher priority!'
            }
        ],

        realWorld: [
            {
                domain: 'Operating Systems',
                use: 'Process scheduling in Windows/Linux',
                benefit: 'System processes get priority over user processes'
            },
            {
                domain: 'Real-Time Systems',
                use: 'Embedded control systems',
                benefit: 'Critical tasks (safety) run before non-critical'
            },
            {
                domain: 'Network Routers',
                use: 'Packet scheduling',
                benefit: 'VoIP packets prioritized over file downloads'
            }
        ]
    }
};

// Export for use
window.osConceptsLibrary = osConceptsLibrary;
