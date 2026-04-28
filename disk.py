import platform
import os
import shutil

def collect_info():
    usage = shutil.disk_usage("/")
    free_gb = usage.free // (2**30)
    
    system_data = {
        "User": os.getlogin(),
        "OS": platform.system(),
        "OS Version": platform.release(),
        "Free Disk Space": f"{free_gb} GB",
        "Total Memory": f"{usage.total // (2**30)} GB"
    }
    
    print("--- System Inventory Report ---")
    for key, value in system_data.items():
        print(f"{key}: {value}")
        
    with open("system_report.txt", "w") as f:
        for key, value in system_data.items():
            f.write(f"{key}: {value}\n")

if __name__ == "__main__":
    collect_info()