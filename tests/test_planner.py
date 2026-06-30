from wifi_capacity.planner import build_plan, classify_ap


def test_classify_ap_marks_overloaded_access_point_as_high_risk():
    result = classify_ap({"name": "AP-01", "clients": 95, "max_clients": 100, "channel_utilization": 40, "avg_rssi": -55})

    assert result["risk"] == "high"


def test_classify_ap_marks_bad_signal_as_high_risk():
    result = classify_ap({"name": "AP-02", "clients": 10, "max_clients": 100, "channel_utilization": 30, "avg_rssi": -72})

    assert result["risk"] == "high"
    assert "review coverage and roaming" in result["actions"]


def test_build_plan_counts_risk_levels():
    report = build_plan({"access_points": [
        {"name": "AP-01", "clients": 95, "max_clients": 100, "channel_utilization": 40, "avg_rssi": -55},
        {"name": "AP-02", "clients": 10, "max_clients": 100, "channel_utilization": 70, "avg_rssi": -55},
    ]})

    assert report["summary"]["high_risk"] == 1
    assert report["summary"]["medium_risk"] == 1
