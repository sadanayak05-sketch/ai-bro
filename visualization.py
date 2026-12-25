def generate_chart_spec(metric_name="Neural Efficiency"):
    """
    Generates an interactive chart JSON spec for UI visualization.
    """
    return {
        "chart_type": "interactive_quantum_line",
        "title": f"Stonic Visualizer - {metric_name}",
        "axis": {"x": "Timeline (Days)", "y": "Performance Metric (%)"},
        "data_points": [
            {"x": "Day 1", "y": 88.5},
            {"x": "Day 2", "y": 91.2},
            {"x": "Day 3", "y": 94.0},
            {"x": "Day 4", "y": 92.8},
            {"x": "Day 5", "y": 96.5},
            {"x": "Day 6", "y": 98.1},
            {"x": "Day 7", "y": 99.4}
        ]
    }
