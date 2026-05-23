import numpy as np
import sys

# Check for required libraries
try:
    import numpy
except ImportError as e:
    print(f"Error: {e}. Run setup_env.py to install dependencies.")
    sys.exit(1)

class ContextCollector:
    def __init__(self):
        """Initialize context collector with predefined signal confidence values."""
        self.signal_confidence_map = {
            "bluetooth_handoff": 0.9,
            "wifi_change": 0.5,
            "location_change": 0.7
        }

    def process_signals(self, signals):
        """Process contextual signals and compute total confidence score."""
        confidence = 0.0
        for signal in signals:
            signal_type = signal.get("type")
            signal_conf = signal.get("confidence", self.signal_confidence_map.get(signal_type, 0.1))
            confidence += signal_conf
        # Cap confidence at 1.0
        return min(confidence, 1.0)

    def simulate_signal(self, signal_type):
        """Simulate a contextual signal with predefined confidence."""
        if signal_type in self.signal_confidence_map:
            return {"type": signal_type, "confidence": self.signal_confidence_map[signal_type]}
        return {"type": signal_type, "confidence": 0.1}

if __name__ == "__main__":
    # Example usage
    collector = ContextCollector()
    signals = [
        {"type": "bluetooth_handoff"},
        {"type": "wifi_change", "confidence": 0.6}
    ]
    confidence = collector.process_signals(signals)
    print(f"Total Confidence: {confidence:.2f}")