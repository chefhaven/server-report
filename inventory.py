import json
import csv

def load_servers(filename="servers.json"):
    try:
        with open(filename) as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
        return []

def count_status(servers):
    running = sum(1 for s in servers if s["status"] == "running")
    stopped = sum(1 for s in servers if s["status"] == "stopped")
    return running, stopped

def missing_owner(servers):
    return [s["name"] for s in servers if "owner" not in s.get("tags", {})]

def high_cpu(servers, limit=80):
    return [s for s in servers if s["cpu"] >= limit]

def save_report(flagged, filename="report.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "env", "status", "cpu"])
        writer.writeheader()
        for s in flagged:
            writer.writerow({"name": s["name"], "env": s["env"], "status": s["status"], "cpu": s["cpu"]})
    print(f"Report saved to {filename}")

def main():
    servers = load_servers()
    if not servers:
        return
    running, stopped = count_status(servers)
    no_owner = missing_owner(servers)
    flagged = high_cpu(servers)
    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    print(f"Missing owner tag: {', '.join(no_owner)}")
    print(f"High CPU (80%+): {', '.join(s['name'] for s in flagged)}")
    save_report(flagged)

if __name__ == "__main__":
    main()
