import sys
import os
import json
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler
from video_generator import generate_unlimited_videos
from film_maker import generate_unlimited_movies
from dashboard import get_dashboard_html
from search_engine import RealTimeSearchEngine
from task_manager import AutomatedTaskManager
from analytics import PredictiveAnalyticsEngine
from visualization import generate_chart_spec
from free_llm_connector import FreeLLMConnector
from api_gateway import StonicApiGateway
from autonomous_agent import AutonomousBrowserAndSoftwareAgent

video_gen = generate_unlimited_videos()
movie_gen = generate_unlimited_movies()
search_engine = RealTimeSearchEngine()
task_manager = AutomatedTaskManager()
analytics_engine = PredictiveAnalyticsEngine()
free_llm = FreeLLMConnector()
api_gw = StonicApiGateway()
auto_agent = AutonomousBrowserAndSoftwareAgent()

class AIBroSystemHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path
        query_params = urllib.parse.parse_qs(parsed_path.query)

        if path == '/':
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(get_dashboard_html().encode('utf-8'))
        elif path == '/generate-video':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            video_data = next(video_gen)
            response_data = {"system": "Stonic AI Bro Neural Core", "action": "unlimited_video_generation", "result": video_data}
            self.wfile.write(json.dumps(response_data, indent=2).encode('utf-8'))
        elif path == '/generate-movie':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            movie_data = next(movie_gen)
            response_data = {"system": "Stonic AI Bro Neural Core", "action": "unlimited_film_making", "result": movie_data}
            self.wfile.write(json.dumps(response_data, indent=2).encode('utf-8'))
        elif path == '/search':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            q = query_params.get('q', ['Stonic Ecosystem'])[0]
            search_res = search_engine.search(q)
            response_data = {"system": "Stonic AI Bro Neural Core", "action": "real_time_search", "result": search_res}
            self.wfile.write(json.dumps(response_data, indent=2).encode('utf-8'))
        elif path == '/tasks':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            tasks = task_manager.list_tasks()
            response_data = {"system": "Stonic AI Bro Neural Core", "action": "task_management", "tasks": tasks}
            self.wfile.write(json.dumps(response_data, indent=2).encode('utf-8'))
        elif path == '/analytics':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            forecast = analytics_engine.forecast_metrics(7)
            response_data = {"system": "Stonic AI Bro Neural Core", "action": "predictive_analytics", "result": forecast}
            self.wfile.write(json.dumps(response_data, indent=2).encode('utf-8'))
        elif path == '/visualize':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            chart = generate_chart_spec("Stonic Neural Efficiency")
            response_data = {"system": "Stonic AI Bro Neural Core", "action": "interactive_visualisation", "result": chart}
            self.wfile.write(json.dumps(response_data, indent=2).encode('utf-8'))
        elif path == '/free-llm':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            prompt = query_params.get('prompt', ['Optimize Stonic Neural Matrix'])[0]
            llm_res = free_llm.query_free_llm(prompt)
            response_data = {"system": "Stonic AI Bro Neural Core", "action": "free_llm_inference", "result": llm_res}
            self.wfile.write(json.dumps(response_data, indent=2).encode('utf-8'))
        elif path == '/browse':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            url = query_params.get('url', ['https://github.com'])[0]
            browse_res = auto_agent.navigate_website(url)
            response_data = {"system": "Stonic AI Bro Neural Core", "action": "autonomous_browsing", "result": browse_res}
            self.wfile.write(json.dumps(response_data, indent=2).encode('utf-8'))
        elif path == '/interact':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            software = query_params.get('software', ['Browser'])[0]
            action = query_params.get('action', ['Navigate & Click'])[0]
            interact_res = auto_agent.interact_with_software(software, action)
            response_data = {"system": "Stonic AI Bro Neural Core", "action": "software_interaction", "result": interact_res}
            self.wfile.write(json.dumps(response_data, indent=2).encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Endpoint not found"}, indent=2).encode('utf-8'))

def main():
    port = int(os.environ.get('PORT', 8000))
    server_address = ('', port)
    httpd = HTTPServer(server_address, AIBroSystemHandler)
    print(f"[STONIC QUANTUM CORE] Stonic Neural Dashboard with Autonomous Agent online on port {port}...")
    httpd.serve_forever()

if __name__ == '__main__':
    main()
