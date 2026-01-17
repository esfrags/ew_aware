# controller/network_state.py

class NetworkState:
    def __init__(self):
        self.links = {}
        self.flows = {}

    def update_link(self, link_id, loss, latency):
        self.links[link_id] = {
            "loss": loss,
            "latency": latency
        }

    def degraded_links(self):
        return [
            l for l, m in self.links.items()
            if m["loss"] > 5 or m["latency"] > 50
        ]
