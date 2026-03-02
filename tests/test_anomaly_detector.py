import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))
from anomaly_detector import detect_anomalies, load_history

NORMAL_HISTORY = [
    {"job_id": "J1", "duration_min": 10},
    {"job_id": "J1", "duration_min": 12},
    {"job_id": "J1", "duration_min": 11},
    {"job_id": "J1", "duration_min": 10},
    {"job_id": "J1", "duration_min": 11},
]

ANOMALOUS_HISTORY = [
    {"job_id": "J2", "duration_min": 10},
    {"job_id": "J2", "duration_min": 12},
    {"job_id": "J2", "duration_min": 11},
    {"job_id": "J2", "duration_min": 10},
    {"job_id": "J2", "duration_min": 200},
]

def test_no_anomaly_on_normal_data():
    result = detect_anomalies(NORMAL_HISTORY, threshold_std=1.5)
    assert len(result) == 0

def test_anomaly_detected_on_spike():
    result = detect_anomalies(ANOMALOUS_HISTORY, threshold_std=1.5)
    assert len(result) == 1
    assert result[0]["alert"] == "SLOW"

def test_load_history_not_empty():
    history = load_history()
    assert len(history) > 0

def test_anomaly_has_required_fields():
    result = detect_anomalies(ANOMALOUS_HISTORY)
    for key in ["job_id", "latest_duration_min", "mean_duration_min", "alert"]:
        assert key in result[0]
