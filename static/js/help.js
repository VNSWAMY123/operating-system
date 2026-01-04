// Comprehensive Real-time Scheduler Education System

const schedulerExplanations = {
    'entropy': {
        title: 'Entropy-Based Scheduler',
        what: 'A novel scheduling algorithm that uses Shannon\'s entropy (from information theory) to measure how predictable each process is, then prioritizes stable processes over chaotic ones.',
        why: 'Traditional schedulers treat all processes the same. This scheduler adapts to process behavior - giving priority to predictable processes leads to better overall system performance.',
        how: 'Tracks the last 10 CPU bursts for each process, calculates entropy (unpredictability score), and assigns priority inversely - low entropy gets high priority.',
        steps: [
            {
                phase: 'initialization',
                title: 'Step 1: System Initialization',
                text: 'Setting up the entropy-based scheduler...',
                detail: 'Creating process queue, initializing entropy calculator with a window size of 10 bursts, and setting time quantum to 4 units.',
                visual: 'The scheduler prepares to track burst patterns for each process.'
            },
            {
                phase: 'analyzing',
                title: 'Step 2: Analyzing Process Behavior',
                text: 'Calculating entropy for each process...',
                detail: 'Using Shannon\'s formula H(X) = -Σ p(i) × log₂(p(i)) to measure unpredictability. A process with bursts [10,10,10,10] has LOW entropy (predictable). A process with bursts [5,25,8,30] has HIGH entropy (chaotic).',
                visual: 'Each process gets an entropy score from 0 (perfectly predictable) to 1 (completely random).'
            },
            {
                phase: 'prioritizing',
                title: 'Step 3: Dynamic Priority Assignment',
                text: 'Assigning priorities based on entropy...',
                detail: 'Priority = (0.7 × entropy) + (0.3 × burst_length). Lower entropy = Higher priority! Predictable processes get to run first because they finish quickly and reliably.',
                visual: 'Stable processes move to the front of the queue, chaotic ones wait.'
            },
            {
                phase: 'scheduling',
                title: 'Step 4: Intelligent Process Selection',
                text: 'Selecting next process to execute...',
                detail: 'The scheduler picks the process with the highest priority (lowest entropy + shortest burst). This is smarter than FCFS (which ignores behavior) or Round Robin (which treats everyone equally).',
                visual: 'The most predictable, shortest process gets the CPU.'
            },
            {
                phase: 'executing',
                title: 'Step 5: Execution with Learning',
                text: 'Running process and tracking behavior...',
                detail: 'Process executes for up to 4 time units (time quantum). The scheduler records how long it actually ran, adding this to the burst history for future entropy calculations.',
                visual: 'CPU is working, and we\'re learning the process\'s pattern.'
            },
            {
                phase: 'updating',
                title: 'Step 6: Real-time Adaptation',
                text: 'Updating entropy based on new data...',
                detail: 'After each burst, entropy is recalculated with the new information. If a process becomes more predictable, its priority increases. If it becomes chaotic, priority decreases. The system adapts in real-time!',
                visual: 'Priorities adjust dynamically - this is the "intelligence" of the algorithm.'
            }
        ],
        summary: 'Entropy-based scheduling is ADAPTIVE and INTELLIGENT. It learns process behavior and optimizes scheduling decisions in real-time. Predictable processes get priority, leading to better system performance and responsiveness.',
        keyPoints: [
            'Uses information theory (Shannon\'s entropy)',
            'Adapts to process behavior dynamically',
            'Prioritizes stable over chaotic processes',
            'Better performance than static algorithms',
            'Novel research contribution'
        ]
    },
    'fcfs': {
        title: 'First Come First Serve (FCFS)',
        what: 'The simplest CPU scheduling algorithm. Processes are executed in the exact order they arrive - like a single-file line at a store.',
        why: 'Easy to understand and implement. Fair in the sense that everyone waits their turn. But can be very inefficient if a long process arrives first.',
        how: 'Maintains a queue ordered by arrival time. When CPU is free, take the first process from the queue and run it to completion. No preemption, no priority.',
        steps: [
            {
                phase: 'initialization',
                title: 'Step 1: Queue Setup',
                text: 'Creating FCFS queue...',
                detail: 'All processes are placed in a simple queue based on their arrival time. First to arrive is at the front, last to arrive is at the back.',
                visual: 'Think of it like a line at a coffee shop - first person in line gets served first.'
            },
            {
                phase: 'queuing',
                title: 'Step 2: Ordering by Arrival',
                text: 'Sorting processes by arrival time...',
                detail: 'Process that arrived at time 0 goes first, then time 2, then time 4, etc. No consideration of how long they\'ll take or how important they are.',
                visual: 'The queue never changes order - it\'s strictly first-come, first-served.'
            },
            {
                phase: 'executing',
                title: 'Step 3: Sequential Execution',
                text: 'Running processes to completion...',
                detail: 'Take the first process, run it until it\'s completely done, then move to the next. No interruptions, no switching. Simple but can cause "convoy effect" where short processes wait behind long ones.',
                visual: 'Like waiting behind someone ordering 50 coffees when you just want one.'
            }
        ],
        summary: 'FCFS is the SIMPLEST scheduler but often INEFFICIENT. A long process can block many short ones (convoy effect). Good for batch systems where fairness matters more than speed.',
        keyPoints: [
            'Simplest scheduling algorithm',
            'No preemption - runs to completion',
            'Can suffer from convoy effect',
            'Poor average waiting time',
            'Good for batch processing'
        ]
    },
    'sjf': {
        title: 'Shortest Job First (SJF)',
        what: 'An algorithm that always executes the process with the shortest CPU burst time first. Theoretically optimal for minimizing average waiting time.',
        why: 'Short processes finish quickly, reducing the number of processes waiting. Mathematically proven to give the minimum average waiting time.',
        how: 'Examines all ready processes, picks the one with the shortest burst time, runs it to completion. Requires knowing burst times in advance (often impossible in practice).',
        steps: [
            {
                phase: 'initialization',
                title: 'Step 1: SJF Setup',
                text: 'Initializing Shortest Job First...',
                detail: 'The scheduler needs to know (or predict) how long each process will run. In our simulation, we know the burst times. In real systems, this is estimated from history.',
                visual: 'Preparing to prioritize quick tasks over long ones.'
            },
            {
                phase: 'sorting',
                title: 'Step 2: Sorting by Burst Length',
                text: 'Ordering processes by CPU burst time...',
                detail: 'Process with burst=5 goes before burst=10, which goes before burst=20. This minimizes average waiting time because short processes finish fast and leave the queue.',
                visual: 'Express lane for quick tasks, regular lane for long ones.'
            },
            {
                phase: 'executing',
                title: 'Step 3: Executing Shortest First',
                text: 'Running shortest processes first...',
                detail: 'Always pick the shortest remaining process. This is optimal for average waiting time BUT can cause starvation - a long process might never run if short ones keep arriving.',
                visual: 'Short tasks zoom through, long tasks might wait forever.'
            }
        ],
        summary: 'SJF is THEORETICALLY OPTIMAL for average waiting time but has PRACTICAL PROBLEMS: requires knowing future burst times (impossible!) and can starve long processes. Works well in simulations, hard in reality.',
        keyPoints: [
            'Optimal average waiting time',
            'Requires knowing burst times in advance',
            'Can cause starvation of long processes',
            'Non-preemptive in basic form',
            'Good for batch systems with known jobs'
        ]
    },
    'rr': {
        title: 'Round Robin (RR)',
        what: 'A time-sharing algorithm where each process gets a small time slice (quantum) in turn. After the quantum expires, the process goes to the back of the queue.',
        why: 'Provides fairness and good response time for interactive systems. Every process gets regular CPU time, preventing starvation.',
        how: 'Uses a circular queue. Each process runs for maximum "time quantum" (4 units in our case), then gets preempted and moved to the back. Cycles through all processes repeatedly.',
        steps: [
            {
                phase: 'initialization',
                title: 'Step 1: Round Robin Setup',
                text: 'Initializing time-sharing scheduler...',
                detail: 'Setting time quantum to 4 units. This is how long each process gets before being preempted. Too small = too many context switches. Too large = becomes like FCFS.',
                visual: 'Everyone gets a turn, no one hogs the CPU.'
            },
            {
                phase: 'cycling',
                title: 'Step 2: Circular Queue',
                text: 'Creating round-robin queue...',
                detail: 'Processes are arranged in a circle. After the last process runs, we go back to the first. It\'s like a carousel - everyone gets repeated turns.',
                visual: 'Musical chairs where everyone gets to sit, just not for long.'
            },
            {
                phase: 'executing',
                title: 'Step 3: Time-Sliced Execution',
                text: 'Running with time quantum...',
                detail: 'Process runs for 4 time units (or until it finishes, whichever comes first). Then PREEMPT - stop it and give the next process a turn. Fair but can be inefficient.',
                visual: 'Everyone gets exactly 4 seconds, then next person\'s turn.'
            },
            {
                phase: 'switching',
                title: 'Step 4: Context Switching',
                text: 'Switching between processes...',
                detail: 'Each time we switch, there\'s overhead - saving state, loading new state, etc. Too many switches waste CPU time. Round Robin can have HIGH context switching overhead.',
                visual: 'Like constantly switching tasks - you lose time in the switching itself.'
            }
        ],
        summary: 'Round Robin is FAIR and RESPONSIVE but can be INEFFICIENT due to frequent context switches. Great for interactive systems (like your computer running multiple apps), poor for batch processing.',
        keyPoints: [
            'Fair time-sharing algorithm',
            'Good response time for interactive systems',
            'High context switching overhead',
            'Performance depends on time quantum size',
            'Prevents starvation'
        ]
    },
    'priority': {
        title: 'Priority Scheduling',
        what: 'Each process is assigned a priority number. The CPU always executes the highest priority process. Lower number = higher priority (or vice versa, depending on system).',
        why: 'Some processes are more important than others. System processes should run before user processes. Critical tasks before background tasks.',
        how: 'Maintains a priority queue. When CPU is free, select the process with highest priority. In our implementation, priorities are static (assigned at creation).',
        steps: [
            {
                phase: 'initialization',
                title: 'Step 1: Priority Queue Setup',
                text: 'Initializing priority-based scheduler...',
                detail: 'Each process has a priority number (1, 2, 3, etc.). Lower numbers mean higher priority. Priority 1 runs before priority 2, which runs before priority 3.',
                visual: 'VIP line vs regular line - VIPs always go first.'
            },
            {
                phase: 'sorting',
                title: 'Step 2: Ordering by Priority',
                text: 'Sorting processes by priority value...',
                detail: 'High-priority processes (important system tasks, real-time processes) go to the front. Low-priority processes (background tasks, batch jobs) go to the back.',
                visual: 'Emergency room triage - critical patients treated first.'
            },
            {
                phase: 'executing',
                title: 'Step 3: VIP Execution',
                text: 'Running high-priority processes first...',
                detail: 'Always execute the highest priority ready process. Good for critical tasks BUT can cause STARVATION - low-priority processes might never run if high-priority ones keep arriving.',
                visual: 'If VIPs keep arriving, regular customers never get served.'
            }
        ],
        summary: 'Priority Scheduling is good for CRITICAL PROCESSES but can STARVE low-priority ones. Static priorities don\'t adapt to behavior. Solution: aging (gradually increase priority of waiting processes).',
        keyPoints: [
            'Processes have assigned priorities',
            'Critical tasks run first',
            'Can cause starvation of low-priority processes',
            'Static priorities don\'t adapt',
            'Solution: priority aging or dynamic priorities'
        ]
    }
};

// Enhanced Help system manager
class HelpSystem {
    constructor() {
        this.helpIcon = document.getElementById('help-icon');
        this.helpTooltip = document.getElementById('help-tooltip');
        this.tooltipTitle = document.getElementById('tooltip-title');
        this.tooltipContent = document.getElementById('tooltip-content');
        this.currentScheduler = null;
        this.currentStep = 0;
        this.isSimulating = false;
        this.showingOverview = false;

        this.init();
    }

    init() {
        // Toggle tooltip on icon click
        this.helpIcon.addEventListener('click', (e) => {
            e.stopPropagation();
            if (!this.showingOverview && !this.isSimulating) {
                this.showOverview();
            }
            this.helpTooltip.classList.toggle('show');
        });

        // Close when clicking outside (but not on the tooltip itself)
        document.addEventListener('click', (e) => {
            if (!e.target.closest('.help-float') && !e.target.closest('.help-tooltip')) {
                this.helpTooltip.classList.remove('show');
            }
        });

        // Prevent clicks inside tooltip from closing it
        this.helpTooltip.addEventListener('click', (e) => {
            e.stopPropagation();
        });
    }

    showOverview(schedulerId) {
        // Use passed ID or fall back to dropdown value
        if (!schedulerId) {
            schedulerId = document.getElementById('scheduler-select')?.value || 'entropy';
        }

        console.log('=== SHOW OVERVIEW CALLED ===');
        console.log('Using scheduler ID:', schedulerId);

        const concepts = window.osConceptsLibrary?.[schedulerId];
        console.log('Concepts loaded:', concepts ? 'YES' : 'NO');
        console.log('Concepts title:', concepts?.title);

        if (!concepts) {
            console.log('ERROR: No concepts found for', schedulerId);
            return;
        }

        // Clear any ongoing simulation
        this.isSimulating = false;
        this.showingOverview = true;
        this.currentScheduler = schedulerId; // Update current scheduler

        console.log('Updated currentScheduler to:', this.currentScheduler);
        console.log('Setting tooltip title to:', concepts.title);

        this.tooltipTitle.textContent = concepts.title;

        this.tooltipContent.innerHTML = `
            <div class="concept-tagline">${concepts.tagline}</div>
            
            <div class="concept-badges">
                <span class="badge primary-badge">${concepts.concepts.primary}</span>
                ${concepts.concepts.related.slice(0, 2).map(c =>
            `<span class="badge related-badge">${c}</span>`
        ).join('')}
            </div>
            
            <!-- Tabbed Interface -->
            <div class="tabs-container">
                <div class="tabs-header">
                    <button class="tab-btn active" data-tab="theory">Theory</button>
                    <button class="tab-btn" data-tab="implementation">Implementation</button>
                    <button class="tab-btn" data-tab="examples">Examples</button>
                    <button class="tab-btn" data-tab="realworld">Real-World</button>
                </div>
                
                <div class="tabs-content">
                    <!-- Theory Tab -->
                    <div class="tab-pane active" id="theory-tab">
                        ${concepts.deepDive.theory}
                        ${concepts.deepDive.osContext}
                    </div>
                    
                    <!-- Implementation Tab -->
                    <div class="tab-pane" id="implementation-tab">
                        ${concepts.deepDive.implementation}
                        
                        <div class="pros-cons">
                            <div class="pros">
                                <h5>ADVANTAGES</h5>
                                <ul>
                                    ${concepts.deepDive.advantages.map(adv => `<li>${adv}</li>`).join('')}
                                </ul>
                            </div>
                            <div class="cons">
                                <h5>DISADVANTAGES</h5>
                                <ul>
                                    ${concepts.deepDive.disadvantages.map(dis => `<li>${dis}</li>`).join('')}
                                </ul>
                            </div>
                        </div>
                    </div>
                    
                    <!-- Examples Tab -->
                    <div class="tab-pane" id="examples-tab">
                        ${concepts.examples.map(ex => `
                            <div class="example-card">
                                <h5>${ex.title}</h5>
                                <p class="scenario"><strong>Scenario:</strong> ${ex.scenario}</p>
                                ${ex.processes ? `
                                    <div class="example-table">
                                        <table>
                                            <thead>
                                                <tr>
                                                    ${Object.keys(ex.processes[0]).map(k => `<th>${k.toUpperCase()}</th>`).join('')}
                                                </tr>
                                            </thead>
                                            <tbody>
                                                ${ex.processes.map(p => `
                                                    <tr>
                                                        ${Object.values(p).map(v => `<td>${Array.isArray(v) ? v.join(',') : v}</td>`).join('')}
                                                    </tr>
                                                `).join('')}
                                            </tbody>
                                        </table>
                                    </div>
                                ` : ''}
                                ${ex.timeline ? `<p class="timeline"><strong>Timeline:</strong> ${ex.timeline}</p>` : ''}
                                <p class="explanation">${ex.explanation}</p>
                            </div>
                        `).join('')}
                    </div>
                    
                    <!-- Real-World Tab -->
                    <div class="tab-pane" id="realworld-tab">
                        <h5>REAL-WORLD APPLICATIONS</h5>
                        ${concepts.realWorld.map(rw => `
                            <div class="realworld-card">
                                <div class="rw-domain">${rw.domain}</div>
                                <div class="rw-use"><strong>Use Case:</strong> ${rw.use}</div>
                                <div class="rw-benefit"><strong>Benefit:</strong> ${rw.benefit}</div>
                            </div>
                        `).join('')}
                    </div>
                </div>
            </div>
            
            <div class="overview-actions">
                <button class="tooltip-btn primary-btn" onclick="document.getElementById('run-btn').click(); helpSystem.closeHelp();">
                    Run Simulation
                </button>
            </div>
        `;

        // Setup tab switching
        this.setupTabs();
    }

    setupTabs() {
        const tabBtns = this.tooltipContent.querySelectorAll('.tab-btn');
        const tabPanes = this.tooltipContent.querySelectorAll('.tab-pane');

        tabBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                const tabName = btn.dataset.tab;

                // Remove active class from all
                tabBtns.forEach(b => b.classList.remove('active'));
                tabPanes.forEach(p => p.classList.remove('active'));

                // Add active to clicked
                btn.classList.add('active');
                document.getElementById(`${tabName}-tab`).classList.add('active');
            });
        });
    }

    startSimulation(schedulerId) {
        this.currentScheduler = schedulerId;
        this.currentStep = 0;
        this.isSimulating = true;
        this.showingOverview = false;

        const explanation = schedulerExplanations[schedulerId];
        if (!explanation) return;

        this.tooltipTitle.textContent = explanation.title + ' - Live Simulation';
        this.showStep(0);

        // Auto-show tooltip
        setTimeout(() => {
            this.helpTooltip.classList.add('show');
        }, 500);

        // Cycle through steps
        this.cycleSteps();
    }

    showStep(stepIndex) {
        const explanation = schedulerExplanations[this.currentScheduler];
        if (!explanation || stepIndex >= explanation.steps.length) {
            this.showSummary();
            return;
        }

        const step = explanation.steps[stepIndex];
        this.tooltipContent.innerHTML = `
            <div class="step-indicator">Step ${stepIndex + 1} of ${explanation.steps.length}</div>
            <h5>${step.title}</h5>
            <p><strong>${step.text}</strong></p>
            <p class="step-detail">${step.detail}</p>
            <div class="visual-note">${step.visual}</div>
            <div class="progress-dots">
                ${explanation.steps.map((_, i) => `
                    <span class="dot ${i === stepIndex ? 'active' : i < stepIndex ? 'completed' : ''}"></span>
                `).join('')}
            </div>
        `;
    }

    cycleSteps() {
        if (!this.isSimulating) return;

        const explanation = schedulerExplanations[this.currentScheduler];
        if (!explanation) return;

        const interval = setInterval(() => {
            if (!this.isSimulating || this.currentStep >= explanation.steps.length) {
                clearInterval(interval);
                this.showSummary();
                return;
            }

            this.showStep(this.currentStep);
            this.currentStep++;
        }, 3000); // 3 seconds per step for reading
    }

    showSummary() {
        const explanation = schedulerExplanations[this.currentScheduler];
        if (!explanation) return;

        this.tooltipContent.innerHTML = `
            <div class="summary-badge">SIMULATION COMPLETE</div>
            <h5>Summary: ${explanation.title}</h5>
            <p>${explanation.summary}</p>
            <div class="key-points">
                <h5>Remember:</h5>
                <ul>
                    ${explanation.keyPoints.map(point => `<li>${point}</li>`).join('')}
                </ul>
            </div>
            <div class="summary-actions">
                <button class="tooltip-btn" onclick="helpSystem.replayExplanation()">Replay</button>
                <button class="tooltip-btn" onclick="helpSystem.showOverview()">Overview</button>
            </div>
        `;

        this.isSimulating = false;
    }

    replayExplanation() {
        if (this.currentScheduler) {
            this.startSimulation(this.currentScheduler);
        }
    }

    closeHelp() {
        this.helpTooltip.classList.remove('show');
        this.showingOverview = false;
    }

    stopSimulation() {
        this.isSimulating = false;
    }
}

// Initialize help system
let helpSystem;
document.addEventListener('DOMContentLoaded', () => {
    helpSystem = new HelpSystem();
});

// Export for use in main app.js
window.helpSystem = helpSystem;
