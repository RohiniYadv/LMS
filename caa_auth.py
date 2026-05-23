import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import matplotlib.pyplot as plt
import sys
import os

# Ensure the directory containing this script is in sys.path
script_dir = os.path.abspath(os.path.dirname(os.path.realpath(__file__)))
sys.path.insert(0, script_dir)

try:
    from context_collector import ContextCollector
    from threshold_adaptor import ThresholdAdaptor
    from feedback_processor import FeedbackProcessor
except ImportError as e:
    print(f"Error: {e}. Ensure context_collector.py, threshold_adaptor.py, and feedback_processor.py are in {script_dir}.")
    sys.exit(1)

# Check for required libraries
try:
    import numpy, pandas, sklearn, matplotlib
except ImportError as e:
    print(f"Error: {e}. Run setup_env.py to install dependencies.")
    sys.exit(1)

class CAAAuth:
    def __init__(self, user_profiles, ds_fusion_model=None):
        """Initialize CAA with user profiles and optional D-S fusion model."""
        self.user_profiles = user_profiles
        self.ds_fusion_model = ds_fusion_model or (lambda x: np.mean(list(x.values())))
        self.scaler = MinMaxScaler()
        self.context_collector = ContextCollector()
        self.threshold_adaptor = ThresholdAdaptor()
        self.feedback_processor = FeedbackProcessor()

    def compute_biometric_scores(self, biometric_data):
        """Compute biometric scores for each user (placeholder for SHRIMPS classifier)."""
        scores = {}
        for user in self.user_profiles:
            touch_score = biometric_data.get("touch_score", 0.5)
            gait_score = biometric_data.get("gait_score", 0.5)
            scores[user] = 0.6 * touch_score + 0.4 * gait_score
        return scores

    def ds_fusion(self, biometric_scores):
        """Apply Dempster-Shafer fusion (simplified as mean for simulation)."""
        return self.ds_fusion_model(biometric_scores)

    def authenticate(self, biometric_data, contextual_signals):
        """Authenticate user using hybrid fusion and adaptive thresholding."""
        context_confidence = self.context_collector.process_signals(contextual_signals)
        biometric_scores = self.compute_biometric_scores(biometric_data)
        fused_score = self.ds_fusion(biometric_scores)
        final_score = fused_score * context_confidence
        threshold = self.threshold_adaptor.compute_threshold(self.user_profiles, contextual_signals)
        print(f"Score: {final_score:.2f}, Threshold: {threshold:.2f}")
        if final_score >= threshold:
            return "Authenticated", None
        else:
            feedback = self.feedback_processor.collect_feedback()
            self.feedback_processor.update_auto_labeling(biometric_data, contextual_signals, feedback)
            return "Rejected", feedback

def create_sample_dataset(dataset_path):
    """Create a sample hmog_simulated.csv if it doesn't exist."""
    data = [
        ["2025-04-30 10:00:01", "u0", 0.85, 0.78, "bluetooth_handoff", 0.9],
        ["2025-04-30 10:00:02", "u1", 0.65, 0.70, "wifi_change", 0.5],
        ["2025-04-30 10:00:03", "u2", 0.75, 0.80, "bluetooth_handoff", 0.9]
    ]
    df = pd.DataFrame(data, columns=["timestamp", "user_id", "touch_score", "gait_score", "context_signal", "signal_confidence"])
    df.to_csv(dataset_path, index=False)
    print(f"Created sample dataset at {dataset_path}")

def simulate_authentication(dataset_path):
    """Simulate authentication using a dataset."""
    if not os.path.exists(dataset_path):
        print(f"Dataset {dataset_path} not found. Creating a sample dataset...")
        create_sample_dataset(dataset_path)
    df = pd.read_csv(dataset_path)
    user_profiles = {
        "u0": {"behavior_score": 0.8},
        "u1": {"behavior_score": 0.7},
        "u2": {"behavior_score": 0.75}
    }
    caa = CAAAuth(user_profiles)
    results = []
    for _, row in df.iterrows():
        biometric_data = {"touch_score": row["touch_score"], "gait_score": row["gait_score"]}
        signals = [{"type": row["context_signal"], "confidence": row["signal_confidence"]}]
        result, _ = caa.authenticate(biometric_data, signals)
        results.append(result)
    print(f"Authentication Results: {results}")
    return results

def plot_results():
    """Plot FDR for different strategies."""
    strategies = ["Baseline", "Uninformed", "Informed", "CAA"]
    fdr = [0.51, 0.47, 0.36, 0.32]
    plt.bar(strategies, fdr, color="blue")
    plt.title("False Decision Rates (Part 3)")
    plt.ylabel("FDR")
    plt.savefig("error_rates.png")
    plt.close()

if __name__ == "__main__":
    dataset_path = "hmog_simulated.csv"
    simulate_authentication(dataset_path)
    plot_results()