// Interactive Learning Journey - Story-driven tutorial

const learningSteps = [
    {
        number: 1,
        title: "Welcome to the Future of CPU Scheduling!",
        content: `
            <p>Imagine you're the <strong>manager of a busy restaurant kitchen</strong>. You have multiple chefs (CPUs) and lots of orders (processes) coming in. Some orders are simple and quick, others are complex and unpredictable.</p>
            
            <p>How do you decide which order to cook first? That's exactly what a <span class="highlight">CPU scheduler</span> does in your computer!</p>
            
            <div class="interactive-box">
                <h2>Your Mission</h2>
                <p>You're about to discover a <span class="success-text">revolutionary new way</span> to manage computer processes using something called <strong>entropy</strong> - a concept from information theory that measures unpredictability!</p>
            </div>
            
            <p>Ready to become a scheduling expert? Let's go!</p>
        `,
        achievement: { title: "Journey Begins!", desc: "Started the learning adventure" }
    },

    {
        number: 2,
        title: "The Problem: Traditional Schedulers Are Blind!",
        content: `
            <p>Think about it: Your computer runs hundreds of processes. Some are <span class="highlight">predictable</span> (like a clock ticking), others are <span class="highlight">chaotic</span> (like a video game responding to your moves).</p>
            
            <div class="comparison-grid">
                <div class="comparison-card">
                    <h3>FCFS</h3>
                    <p>First come, first served. Fair but slow!</p>
                </div>
                <div class="comparison-card">
                    <h3>Round Robin</h3>
                    <p>Everyone gets a turn. Democratic but inefficient!</p>
                </div>
                <div class="comparison-card">
                    <h3>Priority</h3>
                    <p>VIPs first. Fast but unfair!</p>
                </div>
            </div>
            
            <p><strong>The Big Problem:</strong> None of these schedulers actually <span class="accent">understand</span> how processes behave! They're like cooking all dishes the same way, whether it's a salad or a steak.</p>
            
            <p>We need something <span class="success-text">smarter</span>...</p>
        `,
        achievement: { title: "Problem Solver!", desc: "Identified the scheduling challenge" }
    },

    {
        number: 3,
        title: "Enter: Shannon's Entropy (The Secret Sauce!)",
        content: `
            <p>In 1948, a genius named <strong>Claude Shannon</strong> figured out how to measure <span class="highlight">unpredictability</span> in information. He called it <strong>entropy</strong>.</p>
            
            <div class="formula-display">
                H(X) = -Σ p(i) × log₂(p(i))
            </div>
            
            <p>Don't panic! Here's what it means in plain English:</p>
            
            <div class="interactive-box">
                <h2>Entropy = How Surprised You'd Be</h2>
                <p><strong>Low Entropy:</strong> Like a metronome - tick, tick, tick. Boring but predictable! ⏱️</p>
                <p><strong>High Entropy:</strong> Like a cat's behavior - totally random! Will it sleep or knock things off the table? 🐱</p>
            </div>
            
            <p>Now imagine: What if we could <span class="success-text">measure</span> how predictable each process is, and schedule them accordingly?</p>
            
            <p>That's exactly what we're doing!</p>
        `,
        achievement: { title: "Theory Master!", desc: "Understood Shannon's entropy" }
    },

    {
        number: 4,
        title: "How It Works: The Magic Formula",
        content: `
            <p>Here's the brilliant idea: <strong>Predictable processes get priority!</strong></p>
            
            <div class="interactive-box">
                <h2>The Strategy</h2>
                <ol class="step-list">
                    <li><strong>Watch</strong> each process as it runs</li>
                    <li><strong>Track</strong> its CPU burst patterns (how long it runs each time)</li>
                    <li><strong>Calculate</strong> entropy from these patterns</li>
                    <li><strong>Assign priority</strong> - Low entropy = High priority!</li>
                </ol>
            </div>
            
            <p><span class="highlight">Why does this work?</span></p>
            
            <ul class="feature-list">
                <li>Stable processes finish quickly and predictably</li>
                <li>Chaotic processes get managed without disrupting the system</li>
                <li>Overall system becomes more stable and responsive</li>
                <li>It's like giving the simple orders to your fastest chef!</li>
            </ul>
        `,
        achievement: { title: "Algorithm Expert!", desc: "Mastered the scheduling strategy" }
    },

    {
        number: 5,
        title: "Real Example: Let's See It in Action!",
        content: `
            <p>Imagine three processes arrive at your CPU:</p>
            
            <div class="interactive-box">
                <div class="demo-process stable" onclick="alert('Process A: Runs for 10ms every time. Entropy = 0.2 (Very Stable!)')">
                    PROCESS A: [10, 10, 10, 10]
                </div>
                <div class="demo-process unstable" onclick="alert('Process B: Totally random! Entropy = 0.95 (Chaos!)')">
                    PROCESS B: [5, 25, 8, 30]
                </div>
                <div class="demo-process" onclick="alert('Process C: Somewhat predictable. Entropy = 0.5 (Medium)')">
                    PROCESS C: [8, 12, 8, 12]
                </div>
            </div>
            
            <p><strong>Traditional Scheduler:</strong> Treats them all the same. Chaos!</p>
            
            <p><strong>Entropy Scheduler:</strong></p>
            <ul class="feature-list">
                <li>Process A (stable) gets <span class="success-text">highest priority</span> - finishes fast!</li>
                <li>Process C (medium) gets <span class="highlight">medium priority</span> - balanced</li>
                <li>Process B (chaotic) gets <span class="accent">lower priority</span> - managed carefully</li>
            </ul>
            
            <p>Result: <span class="success-text">Better performance, happier users!</span></p>
        `,
        achievement: { title: "Practical Genius!", desc: "Applied theory to real scenarios" }
    },

    {
        number: 6,
        title: "Why This Matters: Real-World Impact",
        content: `
            <p>This isn't just academic theory - it's <span class="highlight">solving real problems</span>!</p>
            
            <div class="comparison-grid">
                <div class="comparison-card">
                    <h3>Cloud Computing</h3>
                    <p>AWS, Google Cloud - managing millions of VMs efficiently</p>
                </div>
                <div class="comparison-card">
                    <h3>Smartphones</h3>
                    <p>Android, iOS - balancing apps while saving battery</p>
                </div>
                <div class="comparison-card">
                    <h3>AI Training</h3>
                    <p>OpenAI, DeepMind - scheduling GPU workloads</p>
                </div>
                <div class="comparison-card">
                    <h3>Databases</h3>
                    <p>PostgreSQL, MySQL - managing queries efficiently</p>
                </div>
            </div>
            
            <p>Every time you:</p>
            <ul class="feature-list">
                <li>Stream a video while browsing</li>
                <li>Run multiple apps on your phone</li>
                <li>Use cloud services</li>
                <li>Play online games</li>
            </ul>
            
            <p>A scheduler is working behind the scenes. <span class="success-text">Ours is smarter!</span></p>
        `,
        achievement: { title: "Impact Visionary!", desc: "Understood real-world applications" }
    },

    {
        number: 7,
        title: "The Web App: Your Interactive Lab",
        content: `
            <p>Now comes the fun part! We've built an <span class="highlight">interactive simulation platform</span> where you can:</p>
            
            <ol class="step-list">
                <li><strong>Choose Algorithms</strong> - Test our entropy scheduler vs. traditional ones</li>
                <li><strong>Create Workloads</strong> - Stable, chaotic, or mixed processes</li>
                <li><strong>Run Simulations</strong> - See results in real-time</li>
                <li><strong>Analyze Results</strong> - Beautiful charts and metrics</li>
                <li><strong>Compare Performance</strong> - See which scheduler wins!</li>
            </ol>
            
            <div class="interactive-box">
                <h2>What You'll See</h2>
                <p><strong>Gantt Charts:</strong> Visual timeline of process execution</p>
                <p><strong>Metrics:</strong> Waiting time, turnaround time, CPU usage</p>
                <p><strong>Entropy Analysis:</strong> See the unpredictability scores!</p>
                <p><strong>Comparisons:</strong> All algorithms side-by-side</p>
            </div>
        `,
        achievement: { title: "Lab Ready!", desc: "Prepared for hands-on experimentation" }
    },

    {
        number: 8,
        title: "How to Use the App: Quick Guide",
        content: `
            <p>Using the app is super easy! Here's your <span class="success-text">quick start guide</span>:</p>
            
            <ol class="step-list">
                <li><strong>Select a Scheduler</strong><br>Pick "Entropy-Based" to see our innovation, or try others for comparison</li>
                
                <li><strong>Choose a Workload</strong><br>Start with "Mixed Workload" to see diverse processes</li>
                
                <li><strong>Set Process Count</strong><br>Use the slider (try 8 processes first)</li>
                
                <li><strong>Click "EXECUTE SIMULATION"</strong><br>Watch the magic happen!</li>
                
                <li><strong>Analyze Results</strong><br>Check the metrics, Gantt chart, and entropy values</li>
                
                <li><strong>Try "COMPARE ALL"</strong><br>See all 5 algorithms compete!</li>
            </ol>
            
            <p><span class="highlight">Pro Tip:</span> The entropy scheduler usually wins with mixed workloads!</p>
        `,
        achievement: { title: "User Expert!", desc: "Mastered the interface" }
    },

    {
        number: 9,
        title: "Understanding the Results",
        content: `
            <p>When you run a simulation, you'll see several metrics. Here's what they mean:</p>
            
            <div class="interactive-box">
                <h2>Key Metrics Explained</h2>
                
                <p><strong>Average Waiting Time:</strong> How long processes wait in line. <span class="success-text">Lower is better!</span></p>
                
                <p><strong>Average Turnaround Time:</strong> Total time from arrival to completion. <span class="success-text">Lower is better!</span></p>
                
                <p><strong>CPU Utilization:</strong> How busy the CPU is. <span class="success-text">Higher is better!</span> (aim for 80-95%)</p>
                
                <p><strong>Entropy Values:</strong></p>
                <ul class="feature-list">
                    <li>0.0 - 0.3: Very Stable (like a clock)</li>
                    <li>0.3 - 0.6: Stable (predictable pattern)</li>
                    <li>0.6 - 0.8: Moderate (some variation)</li>
                    <li>0.8 - 1.0: Chaotic (totally random)</li>
                </ul>
            </div>
            
            <p>The <span class="highlight">Gantt chart</span> shows you exactly when each process runs. It's like a timeline of your CPU's day!</p>
        `,
        achievement: { title: "Data Analyst!", desc: "Learned to interpret results" }
    },

    {
        number: 10,
        title: "You're Ready! Let's Build the Future!",
        content: `
            <p><span class="success-text">Congratulations!</span> You've completed the learning journey!</p>
            
            <div class="interactive-box">
                <h2>What You've Learned</h2>
                <ul class="feature-list">
                    <li>Why traditional schedulers have limitations</li>
                    <li>How Shannon's entropy measures unpredictability</li>
                    <li>Why entropy-based scheduling is revolutionary</li>
                    <li>Real-world applications across industries</li>
                    <li>How to use the simulation platform</li>
                    <li>How to interpret results and metrics</li>
                </ul>
            </div>
            
            <p>Now you understand:</p>
            <ul class="feature-list">
                <li>The <strong>theory</strong> behind the algorithm</li>
                <li>The <strong>practice</strong> of using the tool</li>
                <li>The <strong>impact</strong> on real systems</li>
            </ul>
            
            <p><span class="highlight">Next Steps:</span></p>
            <ol class="step-list">
                <li>Click "SKIP TO APP" to start experimenting</li>
                <li>Try different workload types</li>
                <li>Compare all algorithms</li>
                <li>Share your findings!</li>
            </ol>
            
            <p style="text-align: center; font-size: 1.5rem; margin-top: 30px;">
                <span class="success-text">You're now a CPU Scheduling Expert!</span><br>
                Ready to revolutionize computing? 🚀
            </p>
        `,
        achievement: { title: "MASTER ACHIEVED!", desc: "Completed the entire journey!" }
    }
];

// State
let currentStep = 0;
const totalSteps = learningSteps.length;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('total-steps').textContent = totalSteps;
    loadStep(currentStep);
    setupNavigation();
});

// Load a step
function loadStep(stepIndex) {
    const step = learningSteps[stepIndex];
    const container = document.getElementById('story-container');

    container.innerHTML = `
        <div class="story-step">
            <div class="step-number">STEP ${step.number}</div>
            <h1>${step.title}</h1>
            ${step.content}
        </div>
    `;

    // Update progress
    document.getElementById('current-step').textContent = stepIndex + 1;
    const progress = ((stepIndex + 1) / totalSteps) * 100;
    document.getElementById('progress-fill').style.width = progress + '%';

    // Update navigation buttons
    document.getElementById('prev-btn').disabled = stepIndex === 0;
    document.getElementById('next-btn').textContent = stepIndex === totalSteps - 1 ? 'GO TO APP' : 'NEXT';

    // Show achievement
    if (stepIndex > 0) {
        showAchievement(step.achievement);
    }

    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Setup navigation
function setupNavigation() {
    document.getElementById('prev-btn').addEventListener('click', () => {
        if (currentStep > 0) {
            currentStep--;
            loadStep(currentStep);
        }
    });

    document.getElementById('next-btn').addEventListener('click', () => {
        if (currentStep < totalSteps - 1) {
            currentStep++;
            loadStep(currentStep);
        } else {
            goToApp();
        }
    });

    document.getElementById('skip-btn').addEventListener('click', goToApp);

    // Keyboard navigation
    document.addEventListener('keydown', (e) => {
        if (e.key === 'ArrowRight' && currentStep < totalSteps - 1) {
            currentStep++;
            loadStep(currentStep);
        } else if (e.key === 'ArrowLeft' && currentStep > 0) {
            currentStep--;
            loadStep(currentStep);
        }
    });
}

// Show achievement
function showAchievement(achievement) {
    const popup = document.getElementById('achievement-popup');
    document.getElementById('achievement-title').textContent = achievement.title;
    document.getElementById('achievement-desc').textContent = achievement.desc;

    popup.classList.add('show');

    setTimeout(() => {
        popup.classList.remove('show');
    }, 3000);
}

// Go to main app
function goToApp() {
    localStorage.setItem('tutorial-completed', 'true');
    window.location.href = '/';
}
