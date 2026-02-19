import json
from .core import run_agent

if __name__ == "__main__":
    email = "Dynatrace alert: problemID=123, severity=High, host=azure-vm-01 down."
    result = run_agent(email)
    print(json.dumps(result, indent=2))
