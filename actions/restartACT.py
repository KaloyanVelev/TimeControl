import os

def restart_pc():
    return {"status": "Restart command executed"}, 200,os.system("shutdown /r /t 0")