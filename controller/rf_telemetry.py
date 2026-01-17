# controller/rf_telemetry.py

class RFTelemetry:
    def __init__(self):
        self.metrics = {
            "noise_floor": None,
            "snr": None,
            "interference_score": None,
            "channel_occupancy": None
        }

    def update(self, rf_sample):
        self.metrics["noise_floor"] = rf_sample.noise
        self.metrics["snr"] = rf_sample.snr
        self.metrics["interference_score"] = rf_sample.interference
        self.metrics["channel_occupancy"] = rf_sample.occupancy

    def get_metrics(self):
        return self.metrics
