
def calculate_stability_metrics(completed_processes):
    """
    Calculate stability metrics (standard deviation of WT, TAT, RT) 
    and a composite Stability Score.
    """
    if not completed_processes or len(completed_processes) < 2:
        return {
            'std_waiting_time': 0,
            'std_turnaround_time': 0,
            'std_response_time': 0,
            'stability_score': 0
        }
    
    # Extract metrics
    waiting_times = [p.waiting_time for p in completed_processes]
    turnaround_times = [p.turnaround_time for p in completed_processes]
    response_times = [p.response_time for p in completed_processes]
    
    # Calculate population standard deviation
    std_wt = statistics.pstdev(waiting_times)
    std_tat = statistics.pstdev(turnaround_times)
    std_rt = statistics.pstdev(response_times)
    
    # Calculate Stability Score
    # Higher score = more stable (lower variance)
    # Formula: 1 / (sum of sigmas + epsilon)
    epsilon = 0.001
    total_deviation = std_wt + std_tat + std_rt
    stability_score = 100 / (total_deviation + epsilon) # Scale up for readability
    
    return {
        'std_waiting_time': round(std_wt, 2),
        'std_turnaround_time': round(std_tat, 2),
        'std_response_time': round(std_rt, 2),
        'stability_score': round(stability_score, 2)
    }

def generate_stability_chart(results):
    """
    Generate a bar chart comparing the Standard Deviation of Waiting Time across algorithms.
    Lower is better (more stable).
    """
    # Use Agg backend for non-interactive plotting
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import seaborn as sns
    
    schedulers = list(results.keys())
    std_wt_values = [results[s]['stability']['std_waiting_time'] for s in schedulers]
    
    # Find the most stable (lowest std dev)
    min_std = min(std_wt_values) if std_wt_values else 0
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plot bars
    colors = sns.color_palette("viridis_r", len(schedulers)) # viridis_r so lower values get "cooler" colors? actually strictly based on index
    # Let's map color intensity to value: lower value = greener (good), higher = redder (bad) if possible
    # For now, just a nice palette
    
    bars = ax.bar(schedulers, std_wt_values, color=colors, edgecolor='black', linewidth=1.5, alpha=0.8)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
               f'{height:.2f}',
               ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # Highlight the best one
    best_idx = std_wt_values.index(min_std)
    # Maybe add a star or annotation?
    
    ax.set_ylabel('Std Dev of Waiting Time (σ)', fontsize=12, fontweight='bold')
    ax.set_title('Scheduling Stability Analysis (Lower is Better)', fontsize=14, fontweight='bold')
    ax.grid(True, axis='y', alpha=0.3)
    
    # Add stability score annotation below x-axis labels execution
    # Actually just render chart
    
    plt.tight_layout()
    
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    
    return f'data:image/png;base64,{img_base64}'
