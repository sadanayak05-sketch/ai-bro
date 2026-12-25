DASHBOARD_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Stonic AI Bro - Neural Dashboard</title>
    <style>
        body { background-color: #0b0f19; color: #00ffcc; font-family: 'Courier New', monospace; margin: 0; padding: 20px; }
        h1 { border-bottom: 2px solid #00ffcc; padding-bottom: 10px; }
        .card { background: #131b2e; border: 1px solid #1f293d; border-radius: 8px; padding: 20px; margin-bottom: 20px; box-shadow: 0 0 15px rgba(0,255,204,0.1); }
        button, input { background: #00ffcc; color: #0b0f19; border: none; padding: 10px 15px; font-weight: bold; cursor: pointer; border-radius: 4px; margin-right: 10px; margin-bottom: 10px; }
        input { background: #070a12; color: #00ffcc; border: 1px solid #00ffcc; }
        button:hover { background: #00b399; }
        pre { background: #070a12; padding: 15px; border-radius: 6px; overflow-x: auto; color: #33ff99; }
    </style>
</head>
<body>
    <h1>Stonic AI Bro &mdash; Neural & Visual Hub</h1>
    <div class="card">
        <h3>System Status: <span style="color: #33ff99;">ONLINE [99.99%]</span></h3>
        <p>Persona: Stonic Elite Tech-Forward | Version: 3.0.0-STONIC</p>
        <button onclick="fetchData('/generate-movie')">Generate Movie Script</button>
        <button onclick="fetchData('/generate-video')">Generate Quantum Video</button>
        <button onclick="fetchData('/tasks')">List Tasks</button>
        <button onclick="fetchData('/analytics')">Predictive Analytics</button>
        <button onclick="fetchData('/visualize')">Data Visualisation</button>
        <button onclick="fetchData('/browse?url=https://github.com')">Autonomous Browse</button>
    </div>
    <div class="card">
        <h3>Real-Time Search & Free LLM</h3>
        <input type="text" id="queryInput" placeholder="Enter query..." />
        <button onclick="performSearch()">Search Web</button>
        <button onclick="queryFreeLLM()">Query Free LLM</button>
    </div>
    <div class="card">
        <h3>Live Output Feed</h3>
        <pre id="output">Select an action above to initialize quantum generation...</pre>
    </div>
    <script>
        async function fetchData(endpoint) {
            document.getElementById('output').innerText = "Processing quantum request...";
            try {
                let res = await fetch(endpoint);
                let data = await res.json();
                document.getElementById('output').innerText = JSON.stringify(data, null, 2);
            } catch (err) {
                document.getElementById('output').innerText = "Error: " + err;
            }
        }
        async function performSearch() {
            let q = document.getElementById('queryInput').value || 'Stonic';
            fetchData('/search?q=' + encodeURIComponent(q));
        }
        async function queryFreeLLM() {
            let q = document.getElementById('queryInput').value || 'Hello Stonic';
            fetchData('/free-llm?prompt=' + encodeURIComponent(q));
        }
    </script>
</body>
</html>
"""

def get_dashboard_html():
    return DASHBOARD_HTML
