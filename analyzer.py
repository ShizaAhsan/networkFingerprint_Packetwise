from collections import Counter

def analyze(packets):
    total = len(packets)

    sizes = [p["length"] for p in packets]
    protos = [p["proto"] for p in packets]

    avg = sum(sizes)/total if total else 0
    proto_count = Counter(protos)

    # timeline idea (packets per second approx)
    timeline = {}
    for p in packets:
        sec = int(p["time"])
        timeline[sec] = timeline.get(sec, 0) + 1

    fingerprint = f"{total}-{int(avg)}-{proto_count.get('TCP',0)}"

    return {
        "total": total,
        "avg": avg,
        "protocols": dict(proto_count),
        "fingerprint": fingerprint,
        "timeline": timeline
    }