import json, os, statistics, datetime

MOCK_PATH = os.path.join(os.path.dirname(__file__), "../mock_data/job_history.json")

def load_history() -> list:
    with open(MOCK_PATH) as f:
        return json.load(f)["history"]

def detect_anomalies(history: list, threshold_std: float = 2.0) -> list:
    """Detecta jobs com tempo de execução anômalo (> threshold_std desvios padrão)."""
    from collections import defaultdict
    job_durations = defaultdict(list)

    for entry in history:
        if entry.get("duration_min"):
            job_durations[entry["job_id"]].append(entry["duration_min"])

    anomalies = []
    for job_id, durations in job_durations.items():
        if len(durations) < 3:
            continue
        mean = statistics.mean(durations)
        std = statistics.stdev(durations)
        latest = durations[-1]

        if std > 0 and abs(latest - mean) > threshold_std * std and len(durations) >= 3:
            anomalies.append({
                "job_id": job_id,
                "latest_duration_min": latest,
                "mean_duration_min": round(mean, 2),
                "std_dev": round(std, 2),
                "deviation_factor": round(abs(latest - mean) / std, 2),
                "alert": "SLOW" if latest > mean else "FAST"
            })

    return anomalies

def run():
    history = load_history()
    anomalies = detect_anomalies(history)
    print(f"📊 {len(history)} execuções analisadas")
    if not anomalies:
        print("✅ Nenhuma anomalia detectada.")
    else:
        print(f"🚨 {len(anomalies)} anomalia(s) detectada(s):")
        for a in anomalies:
            print(f"  [{a['alert']}] {a['job_id']} | Atual: {a['latest_duration_min']}min | Média: {a['mean_duration_min']}min | Desvio: {a['deviation_factor']}x")
    return anomalies

if __name__ == "__main__":
    run()
