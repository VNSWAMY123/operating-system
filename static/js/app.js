// Enhanced JavaScript for Entropy Scheduler with Tutorial

// State
let schedulers = [];
let workloads = [];
let currentResults = null;

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
    console.log('DOM loaded, initializing app...');
    loadSchedulers();
    loadWorkloads();
    setupEventListeners();
    initTutorial();
});

// Tutorial Management
function initTutorial() {
    const showBtn = document.getElementById('show-tutorial');
    const closeBtn = document.getElementById('close-tutorial');
    const overlay = document.getElementById('tutorial-overlay');

    showBtn.addEventListener('click', () => {
        overlay.classList.add('active');
    });

    closeBtn.addEventListener('click', () => {
        overlay.classList.remove('active');
    });

    overlay.addEventListener('click', (e) => {
        if (e.target === overlay) {
            overlay.classList.remove('active');
        }
    });

    // Show tutorial on first visit
    if (!localStorage.getItem('tutorial-seen')) {
        setTimeout(() => {
            overlay.classList.add('active');
            localStorage.setItem('tutorial-seen', 'true');
        }, 1000);
    }
}

// Load schedulers from API
async function loadSchedulers() {
    try {
        const response = await fetch('/api/schedulers');
        schedulers = await response.json();

        const select = document.getElementById('scheduler-select');
        select.innerHTML = schedulers.map(s =>
            `<option value="${s.id}">${s.name}</option>`
        ).join('');

        updateSchedulerDescription();
    } catch (error) {
        console.error('Error loading schedulers:', error);
        showError('Failed to load schedulers');
    }
}

// Load workloads from API
async function loadWorkloads() {
    try {
        const response = await fetch('/api/workloads');
        workloads = await response.json();

        const select = document.getElementById('workload-select');
        select.innerHTML = workloads.map(w =>
            `<option value="${w.id}">${w.name}</option>`
        ).join('');

        updateWorkloadDescription();
    } catch (error) {
        console.error('Error loading workloads:', error);
        showError('Failed to load workloads');
    }
}

// Setup event listeners
function setupEventListeners() {
    // Scheduler selection
    document.getElementById('scheduler-select').addEventListener('change', updateSchedulerDescription);

    // Workload selection
    document.getElementById('workload-select').addEventListener('change', updateWorkloadDescription);

    // Number of processes slider
    const slider = document.getElementById('num-processes');
    const valueDisplay = document.getElementById('num-value');
    slider.addEventListener('input', (e) => {
        valueDisplay.textContent = e.target.value;
    });

    // Time quantum slider
    const quantumSlider = document.getElementById('time-quantum');
    const quantumValueDisplay = document.getElementById('quantum-value');
    quantumSlider.addEventListener('input', (e) => {
        quantumValueDisplay.textContent = e.target.value;
    });

    // Run simulation button
    document.getElementById('run-btn').addEventListener('click', runSimulation);

    // Compare all button
    document.getElementById('compare-btn').addEventListener('click', compareAll);
}

// Update scheduler description
function updateSchedulerDescription() {
    const select = document.getElementById('scheduler-select');
    const schedulerId = select.value; // Capture the value immediately
    const scheduler = schedulers.find(s => s.id === schedulerId);
    const desc = document.getElementById('scheduler-description');

    console.log('=== SCHEDULER CHANGED ===');
    console.log('Selected scheduler ID:', schedulerId);

    if (scheduler) {
        desc.textContent = scheduler.description;

        // Show/hide time quantum config
        const quantumGroup = document.getElementById('quantum-config-group');
        if (schedulerId === 'rr' || schedulerId === 'entropy_dynamic' || schedulerId === 'entropy') {
            quantumGroup.style.display = 'block';
        } else {
            quantumGroup.style.display = 'none';
        }

        // Update help system - pass scheduler ID explicitly
        if (window.helpSystem) {
            console.log('Updating help system for:', schedulerId);

            // Close tooltip
            window.helpSystem.helpTooltip.classList.remove('show');

            // Update content and reopen after brief delay
            setTimeout(() => {
                window.helpSystem.showOverview(schedulerId); // Pass ID explicitly!
                window.helpSystem.helpTooltip.classList.add('show');
            }, 150);
        } else {
            console.log('Help system not ready yet');
        }
    }
}

// Update workload description
function updateWorkloadDescription() {
    const select = document.getElementById('workload-select');
    const workload = workloads.find(w => w.id === select.value);
    const desc = document.getElementById('workload-description');
    if (workload) {
        desc.textContent = workload.description;
    }
}

// Run simulation
async function runSimulation() {
    const schedulerId = document.getElementById('scheduler-select').value;
    const workloadId = document.getElementById('workload-select').value;
    const numProcesses = parseInt(document.getElementById('num-processes').value);

    // Show loading
    showLoading();

    // Start help system explanation
    if (window.helpSystem) {
        window.helpSystem.startSimulation(schedulerId);
    }

    try {
        const response = await fetch('/api/simulate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                scheduler: schedulerId,
                workload: workloadId,
                num_processes: numProcesses,
                time_quantum: parseInt(document.getElementById('time-quantum').value)
            })
        });

        const data = await response.json();
        currentResults = data;
        displayResults(data, schedulerId);
    } catch (error) {
        console.error('Error running simulation:', error);
        showError('Failed to run simulation');
        if (window.helpSystem) {
            window.helpSystem.stopSimulation();
        }
    }
}

// Compare all schedulers
async function compareAll() {
    const workloadId = document.getElementById('workload-select').value;
    const numProcesses = parseInt(document.getElementById('num-processes').value);

    // Show loading
    showLoading();

    try {
        const response = await fetch('/api/compare', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                workload: workloadId,
                num_processes: numProcesses
            })
        });

        const data = await response.json();
        displayComparison(data);
    } catch (error) {
        console.error('Error comparing schedulers:', error);
        showError('Failed to compare schedulers');
    }
}

// Display simulation results
function displayResults(data, schedulerId) {
    // Hide loading, show results
    document.getElementById('loading-state').style.display = 'none';
    document.getElementById('results-content').style.display = 'block';
    document.getElementById('comparison-section').style.display = 'none';

    // Update metrics
    document.getElementById('metric-wait').textContent = data.metrics.avg_waiting_time.toFixed(2);
    document.getElementById('metric-tat').textContent = data.metrics.avg_turnaround_time.toFixed(2);
    document.getElementById('metric-response').textContent = data.metrics.avg_response_time.toFixed(2);
    document.getElementById('metric-cpu').textContent = data.metrics.cpu_utilization.toFixed(1) + '%';

    // Update charts
    document.getElementById('gantt-chart').src = data.gantt_chart;
    document.getElementById('metrics-chart').src = data.metrics_chart;

    // Update process table
    const tbody = document.getElementById('process-table-body');
    tbody.innerHTML = data.processes.map(p => `
        <tr>
            <td><strong>P${p.pid}</strong></td>
            <td>${p.arrival}</td>
            <td>${p.burst}</td>
            <td>${p.waiting}</td>
            <td>${p.turnaround}</td>
            <td>${p.response}</td>
        </tr>
    `).join('');

    // Show entropy section if entropy scheduler
    const entropySection = document.getElementById('entropy-section');
    const isEntropy = schedulerId === 'entropy' || schedulerId.startsWith('entropy_');
    if (isEntropy && data.entropy_data && data.entropy_data.length > 0) {
        entropySection.style.display = 'block';
        const entropyTbody = document.getElementById('entropy-table-body');
        entropyTbody.innerHTML = data.entropy_data.map(e => `
            <tr>
                <td><strong>P${e.pid}</strong></td>
                <td><span style="color: ${getEntropyColor(e.entropy)}">${e.entropy}</span></td>
                <td><span style="color: ${getEntropyColor(e.entropy)}">${e.category}</span></td>
                <td><code style="color: var(--text-dim)">${JSON.stringify(e.bursts)}</code></td>
            </tr>
        `).join('');
    } else {
        entropySection.style.display = 'none';
    }

    // Scroll to results
    document.getElementById('results-content').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Display comparison results
function displayComparison(data) {
    // Hide loading, show results
    document.getElementById('loading-state').style.display = 'none';
    document.getElementById('results-content').style.display = 'block';

    // Hide single scheduler sections
    document.getElementById('metric-wait').closest('.metrics-dashboard').style.display = 'none';
    document.querySelectorAll('.chart-card').forEach(card => card.style.display = 'none');
    document.getElementById('process-table-body').closest('.card').style.display = 'none';
    document.getElementById('entropy-section').style.display = 'none';

    // Show comparison section
    const comparisonSection = document.getElementById('comparison-section');
    comparisonSection.style.display = 'block';

    // Update comparison chart
    document.getElementById('comparison-chart').src = data.comparison_chart;

    // Update comparison table
    const tbody = document.getElementById('comparison-table-body');
    tbody.innerHTML = Object.entries(data.results).map(([name, metrics]) => `
        <tr>
            <td><strong>${name}</strong></td>
            <td>${metrics.avg_waiting_time}</td>
            <td>${metrics.avg_turnaround_time}</td>
            <td>${metrics.avg_response_time}</td>
            <td>${metrics.cpu_utilization}%</td>
            <td>${metrics.context_switches}</td>
        </tr>
    `).join('');

    // --- OVERALL TIME COST SECTION ---
    const timeCostSection = document.getElementById('time-cost-section');
    if (data.time_cost_chart) {
        timeCostSection.style.display = 'block';

        // Update chart
        document.getElementById('time-cost-chart').src = data.time_cost_chart;

        // Update table and find best (lowest cost)
        const timeCostBody = document.getElementById('time-cost-table-body');
        let minCost = Infinity;
        let bestAlgo = '';

        // Sort by cost ASCENDING (Lower is better)
        const costEntries = Object.entries(data.results)
            .map(([name, m]) => ({ name, ...m }))
            .sort((a, b) => a.overall_time_cost - b.overall_time_cost);

        timeCostBody.innerHTML = costEntries.map(s => {
            if (s.overall_time_cost < minCost) {
                minCost = s.overall_time_cost;
                bestAlgo = s.name;
            }
            return `
            <tr>
                <td><strong>${s.name}</strong></td>
                <td><strong style="color: var(--primary)">${s.overall_time_cost}</strong></td>
                <td>${s.avg_waiting_time}</td>
                <td>${s.avg_turnaround_time}</td>
                <td>${s.avg_response_time}</td>
            </tr>
            `;
        }).join('');

        // Update summary
        document.getElementById('best-cost-algo').textContent = bestAlgo;
        document.getElementById('best-cost-value').textContent = minCost;
    } else {
        timeCostSection.style.display = 'none';
    }

    // Scroll to results
    comparisonSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Show loading state
function showLoading() {
    document.getElementById('loading-state').style.display = 'block';
    document.getElementById('results-content').style.display = 'none';

    // Update loading text
    const loadingText = document.querySelector('.loading-text');
    loadingText.textContent = 'PROCESSING SIMULATION';

    const loadingSubtext = document.querySelector('.loading-subtext');
    loadingSubtext.textContent = 'Analyzing process behavior and calculating metrics...';

    // Reset visibility for single scheduler view
    document.getElementById('metric-wait').closest('.metrics-dashboard').style.display = 'grid';
    document.querySelectorAll('.chart-card').forEach(card => card.style.display = 'block');
    document.getElementById('process-table-body').closest('.card').style.display = 'block';
}

// Show error message
function showError(message) {
    const loadingState = document.getElementById('loading-state');
    loadingState.innerHTML = `
        <div class="loading-animation">
            <div style="color: var(--accent); font-size: 3rem;">⚠</div>
        </div>
        <p class="loading-text" style="color: var(--accent);">SYSTEM ERROR</p>
        <p class="loading-subtext">${message}</p>
        <p class="loading-subtext" style="margin-top: 10px;">Check console for details or try again</p>
    `;
}

// Get color based on entropy value
function getEntropyColor(entropy) {
    if (entropy < 0.3) return 'var(--success)';
    if (entropy < 0.6) return 'var(--primary)';
    if (entropy < 0.8) return 'var(--warning)';
    return 'var(--accent)';
}

// Add smooth scroll behavior
document.documentElement.style.scrollBehavior = 'smooth';
