import numpy as np
import sys
import os

# Ensure current directory is in sys.path
sys.path.append(os.path.dirname(__file__))

try:
    from context_collector import ContextCollector
except ImportError as e:
    print(f"Error: {e}. Ensure context_collector.py is in the same directory.")
    sys.exit(1)

# Check for required libraries
try:
    import numpy
except ImportError as e:
    print(f"Error: {e}. Run setup_env.py to install dependencies.")
    sys.exit(1)

class ThresholdAdaptor:
    def __init__(self):
        """Initialize threshold adaptor with context collector."""
        self.context_collector = ContextCollector()
        self.base_threshold = 0.7

    def compute_threshold(self, user_profiles, contextual_signals):
        """Compute adaptive threshold based on user behavior and context."""
        behavior_variance = np.var([p["behavior_score"] for p in user_profiles.values()])
        context_stability = self.context_collector.process_signals(contextual_signals)
        threshold = self.base_threshold * (1 - 0.2 * context_stability + 0.1 * behavior_variance)
        return max(0.5, min(threshold, 0.9))

if __name__ == "__main__":
    adaptor = ThresholdAdaptor()
    user_profiles = {
        "u0": {"behavior_score": 0.8},
        "u1": {"behavior_score": 0.7},
        "u2": {"behavior_score": 0.75}
    }
    signals = [{"type": "bluetooth_handoff"}]
    threshold = adaptor.compute_threshold(user_profiles, signals)
    print(f"Computed Threshold: {threshold:.2f}")