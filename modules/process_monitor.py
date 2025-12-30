import psutil

def get_active_processes():
    processes = []

    for proc in psutil.process_iter(['pid', 'ppid', 'name', 'exe']):
        try:
            processes.append({
                "pid": proc.info['pid'],
                "ppid": proc.info['ppid'],
                "name": proc.info['name'],
                "path": proc.info['exe']
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return processes
