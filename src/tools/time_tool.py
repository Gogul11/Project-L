from datetime import datetime

def get_time():
    return {
        "current_time": datetime.now().strftime("%I:%M:%S %p")
    }