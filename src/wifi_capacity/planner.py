from __future__ import annotations


def classify_ap(ap: dict) -> dict:
    client_ratio = ap["clients"] / ap["max_clients"]
    risk = "low"
    actions = []

    if client_ratio >= 0.9:
        risk = "high"
        actions.append("redistribute clients or add access point")
    elif client_ratio >= 0.75:
        risk = "medium"
        actions.append("monitor client density")

    if ap["channel_utilization"] >= 80:
        risk = "high"
        actions.append("review channel plan")
    elif ap["channel_utilization"] >= 65 and risk == "low":
        risk = "medium"
        actions.append("watch channel utilization")

    if ap["avg_rssi"] <= -70:
        risk = "high"
        actions.append("review coverage and roaming")

    return {
        "name": ap["name"],
        "risk": risk,
        "client_ratio": round(client_ratio, 2),
        "actions": actions or ["no immediate action"],
    }


def build_plan(payload: dict) -> dict:
    access_points = [classify_ap(ap) for ap in payload.get("access_points", [])]
    return {
        "summary": {
            "total_access_points": len(access_points),
            "high_risk": sum(1 for ap in access_points if ap["risk"] == "high"),
            "medium_risk": sum(1 for ap in access_points if ap["risk"] == "medium"),
        },
        "access_points": access_points,
    }
