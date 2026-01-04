"""
Entropy calculation module using Shannon's entropy formula.
"""

import numpy as np
from collections import Counter


class EntropyCalculator:
    """
    Calculates Shannon entropy for process CPU burst patterns.
    
    Shannon's Entropy Formula: H(X) = -Σ p(i) * log2(p(i))
    where p(i) is the probability of each unique burst value.
    """
    
    def __init__(self, window_size=10, discretization_bins=5):
        """
        Initialize entropy calculator.
        
        Args:
            window_size (int): Number of recent bursts to consider (default: 10)
            discretization_bins (int): Number of bins for discretizing continuous burst values (default: 5)
        """
        self.window_size = window_size
        self.discretization_bins = discretization_bins
    
    def calculate_entropy(self, burst_history):
        """
        Calculate Shannon entropy for a process's burst history.
        
        Args:
            burst_history (list): List of completed CPU burst times
            
        Returns:
            float: Entropy value (0 = perfectly predictable, higher = more random)
        """
        if not burst_history or len(burst_history) < 2:
            # Not enough data to calculate entropy
            # Return medium entropy for new processes
            return 1.0
        
        # Use only the most recent bursts (sliding window)
        recent_bursts = burst_history[-self.window_size:]
        
        # Discretize burst values into bins to handle continuous values
        discretized = self._discretize_bursts(recent_bursts)
        
        # Calculate probability distribution
        total = len(discretized)
        counts = Counter(discretized)
        probabilities = [count / total for count in counts.values()]
        
        # Calculate Shannon entropy
        entropy = -sum(p * np.log2(p) for p in probabilities if p > 0)
        
        return entropy
    
    def _discretize_bursts(self, bursts):
        """
        Discretize continuous burst values into bins.
        
        This helps in calculating meaningful probabilities for entropy.
        
        Args:
            bursts (list): List of burst times
            
        Returns:
            list: Discretized burst values
        """
        if not bursts:
            return []
        
        bursts_array = np.array(bursts)
        
        # If all bursts are the same, return them as-is
        if np.std(bursts_array) == 0:
            return [bursts[0]] * len(bursts)
        
        # Create bins based on the range of burst values
        min_burst = np.min(bursts_array)
        max_burst = np.max(bursts_array)
        
        # Create equal-width bins
        bins = np.linspace(min_burst, max_burst, self.discretization_bins + 1)
        
        # Assign each burst to a bin
        discretized = np.digitize(bursts_array, bins)
        
        return discretized.tolist()
    
    def calculate_normalized_entropy(self, burst_history):
        """
        Calculate normalized entropy (0 to 1 scale).
        
        Args:
            burst_history (list): List of completed CPU burst times
            
        Returns:
            float: Normalized entropy value (0 = perfectly predictable, 1 = maximum randomness)
        """
        entropy = self.calculate_entropy(burst_history)
        
        # Maximum possible entropy for our discretization
        max_entropy = np.log2(self.discretization_bins)
        
        # Normalize to 0-1 range
        if max_entropy > 0:
            normalized = entropy / max_entropy
        else:
            normalized = 0.0
        
        return min(normalized, 1.0)  # Ensure it doesn't exceed 1.0
    
    def get_entropy_category(self, entropy):
        """
        Categorize entropy into descriptive labels.
        
        Args:
            entropy (float): Entropy value
            
        Returns:
            str: Category label
        """
        if entropy < 0.3:
            return "Very Stable"
        elif entropy < 0.6:
            return "Stable"
        elif entropy < 0.8:
            return "Moderate"
        elif entropy < 0.95:
            return "Unpredictable"
        else:
            return "Highly Unpredictable"
    
    def calculate_variance(self, burst_history):
        """
        Calculate variance of burst times (alternative measure of unpredictability).
        
        Args:
            burst_history (list): List of completed CPU burst times
            
        Returns:
            float: Variance value
        """
        if not burst_history or len(burst_history) < 2:
            return 0.0
        
        recent_bursts = burst_history[-self.window_size:]
        return np.var(recent_bursts)
    
    def calculate_coefficient_of_variation(self, burst_history):
        """
        Calculate coefficient of variation (CV = std_dev / mean).
        
        This is a normalized measure of variability.
        
        Args:
            burst_history (list): List of completed CPU burst times
            
        Returns:
            float: Coefficient of variation
        """
        if not burst_history or len(burst_history) < 2:
            return 0.0
        
        recent_bursts = burst_history[-self.window_size:]
        mean = np.mean(recent_bursts)
        
        if mean == 0:
            return 0.0
        
        std_dev = np.std(recent_bursts)
        return std_dev / mean
