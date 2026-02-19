import subprocess

def start_stutter():
    """Executes the PowerShell command to choke the bandwidth."""
    subprocess.run("powershell New-NetQosPolicy -Name 'FocusMode' -Default -ThrottleRateActionBitsPerSecond 10000", shell=True)
    return {"status": "WiFi Stutter activated"}, 200

def stop_stutter():
    """Executes the PowerShell command to remove the bandwidth choke."""
    subprocess.run("powershell Remove-NetQosPolicy -Name 'FocusMode' -Confirm:$false", shell=True)
    return {"status": "WiFi Stutter stopped"}, 200