"""Common shape of measurements."""


def source(file, x, y, w, h):
    return {"file": file, "box": [int(x), int(y), int(w), int(h)]}


def measured(value, unit, sources, occurrences, screens, confidence, **extra):
    d = {
        "value": value,
        "unit": unit,
        "occurrences": occurrences,
        "screens": screens,
        "confidence": round(float(confidence), 2),
        "sources": list(sources)[:8],
    }
    d.update(extra)
    return d


def not_measured(reason):
    return {"value": None, "status": "not measured", "reason": reason}
