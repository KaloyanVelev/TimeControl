import os

def shutdown_pc():
    return {"status": "Shutdown command executed"}, 200, os.system("shutdown /s /t 0")