# controller/policies.py

class EWPolicies:

    def apply(self, ew_state, controller, net_state):
        if ew_state == "SEVERE_INTERFERENCE":
            controller.activate_redundant_paths()
            controller.prioritize_critical_flows()

        elif ew_state == "BURST_JAMMING":
            controller.increase_flow_redundancy()
            controller.enable_fast_reroute()

        elif ew_state == "SPECTRUM_CONGESTION":
            controller.rate_limit_non_critical()
            controller.shift_traffic()

        else:
            controller.restore_default_policies()
