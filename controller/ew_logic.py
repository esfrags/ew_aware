# controller/ew_logic.py

class EWClassifier:
    def classify(self, rf_metrics):
        if rf_metrics["snr"] < 5:
            return "SEVERE_INTERFERENCE"

        if rf_metrics["interference_score"] > 0.7:
            return "BURST_JAMMING"

        if rf_metrics["channel_occupancy"] > 80:
            return "SPECTRUM_CONGESTION"

        return "NORMAL"
