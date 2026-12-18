"""Pure scoring core for ARA 2042 AI Agent Workflow Designer (stdlib only)."""
AGENT = "ara2042"
PORT = 20420
VERSION = "1.0.0"
METRICS = [('automation', 0.25, False), ('checkpoints', 0.3, False), ('tool_safety', 0.25, False), ('complexity', 0.2, True)]  # (key, weight, invert)
DEMO = [{'name': 'Inbox Triage', 'automation': 78, 'checkpoints': 85, 'tool_safety': 90, 'complexity': 44}, {'name': 'Repo Publisher', 'automation': 66, 'checkpoints': 92, 'tool_safety': 74, 'complexity': 61}, {'name': 'Research Sweep', 'automation': 84, 'checkpoints': 58, 'tool_safety': 69, 'complexity': 72}, {'name': 'Invoice Parser', 'automation': 71, 'checkpoints': 80, 'tool_safety': 88, 'complexity': 38}, {'name': 'Deploy Watcher', 'automation': 59, 'checkpoints': 95, 'tool_safety': 82, 'complexity': 55}, {'name': 'Data Janitor', 'automation': 88, 'checkpoints': 47, 'tool_safety': 63, 'complexity': 67}]


def band_of(score):
    return "excellent" if score >= 80 else "good" if score >= 65 else "watch" if score >= 50 else "critical"


def score_item(item):
    if not isinstance(item, dict) or not str(item.get("name", "")).strip():
        raise ValueError("item.name is required")
    total, metrics, flags = 0.0, {}, []
    for key, weight, invert in METRICS:
        try:
            raw = float(item[key])
        except (KeyError, TypeError, ValueError):
            raise ValueError(f"metric {key} must be a number 0-100")
        if not 0 <= raw <= 100:
            raise ValueError(f"metric {key} must be 0-100")
        metrics[key] = int(raw) if raw == int(raw) else raw
        eff = 100 - raw if invert else raw
        total += weight * eff
        if eff < 40:
            flags.append(key)
    score = round(total + 1e-9, 1)
    return {"name": item["name"], "score": score, "band": band_of(score),
            "level": min(5, int(score // 20)), "flags": flags, "metrics": metrics}


def analyze(data):
    items = data if isinstance(data, list) else (data or {}).get("items")
    if not isinstance(items, list) or not items:
        raise ValueError("expected {'items': [...]} with at least one item")
    scored = [score_item(it) for it in items]
    average = round(sum(s["score"] for s in scored) / len(scored) + 1e-9, 1)
    ordered = sorted(scored, key=lambda s: -s["score"])
    recs = []
    if any(s["band"] == "critical" for s in scored):
        recs.append("rec_critical")
    if any(s["flags"] for s in scored):
        recs.append("rec_flags")
    recs.append("rec_routine" if average >= 80 else "rec_improve")
    return {"agent": AGENT, "items": scored,
            "summary": {"count": len(scored), "average": average, "best": ordered[0]["name"],
                        "worst": ordered[-1]["name"],
                        "flagged": sum(1 for s in scored if s["flags"])},
            "recommendations": recs}


def demo_result():
    return analyze({"items": DEMO})


def grafico_svg():
    result = demo_result()
    rows = []
    for i, it in enumerate(result["items"]):
        y, w = 56 + i * 44, round(it["score"] * 4.4)
        rows.append(
            f'<text x="24" y="{y + 16}" font-size="15" fill="#e5ebf5">{it["name"]}</text>'
            f'<rect x="230" y="{y}" width="440" height="20" rx="6" fill="#1c2436"/>'
            f'<rect x="230" y="{y}" width="{w}" height="20" rx="6" fill="#2dd4bf"/>'
            f'<text x="682" y="{y + 16}" font-size="15" font-weight="bold" fill="#2dd4bf">{it["score"]:.1f}</text>')
    height = 76 + len(result["items"]) * 44
    return ("<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"760\" "
            f'height="{height}" viewBox="0 0 760 {height}">\n'
            f'<rect width="760" height="{height}" fill="#07090f"/>\n'
            f'<text x="24" y="34" font-size="20" font-weight="bold" fill="#f3f6fb">ARA 2042 · AI Agent Workflow Designer — demo scores</text>\n'
            + "\n".join(rows) + "\n</svg>\n")
