import datetime
import json

def get_timestamp():
    return datetime.datetime.now().isoformat()

def format_response(message, status="success"):
    return json.dumps({
        "timestamp": get_timestamp(),
        "status": status,
        "message": message
    }, indent=2)
