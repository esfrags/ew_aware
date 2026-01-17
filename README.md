ew-aware-sdn/
│
├── README.md
├── docs/
│   ├── architecture.md
│   ├── ew-model.md
│   ├── metrics.md
│   └── demo-scenarios.md
│
├── controller/
│   ├── app.py                  # SDN app entry point
│   ├── ew_logic.py              # EW decision engine
│   ├── rf_telemetry.py          # RF metrics ingestion
│   ├── network_state.py         # Topology + link state
│   ├── policies.py              # EW → network actions
│   └── config.yaml
│
├── rf/
│   ├── rf_simulator.py          # Synthetic RF degradation
│   ├── gnuradio/
│   │   └── spectrum_monitor.grc
│   └── samples/
│       └── iq_capture.sigmf
│
├── network/
│   ├── mininet_topo.py
│   ├── traffic_profiles.py
│   └── netem_profiles.sh
│
├── experiments/
│   ├── baseline_static.py
│   ├── ew_attack_sim.py
│   └── ew_adaptive.py
│
├── results/
│   ├── plots/
│   └── raw_metrics/
│
├── tools/
│   ├── metrics_collector.py
│   └── visualize.py
│
└── requirements.txt
