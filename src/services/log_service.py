from pathlib import Path

    
def write_log(service, message):
    curr_dir = Path(__file__).resolve().parent.parent.parent
    if service == 1:
        path = curr_dir / "backend_logs.txt"

        with open(path, "a") as fs:
            fs.write(message+'\n')
    
    else:
        path = curr_dir / "frontend_logs.txt"

        with open(path, "a") as fs:
            fs.write(message+'\n')
