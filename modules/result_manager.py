def aggregate_results(results):
    for r in results:
        if not r["pass"]:
            return "NG"
    return "OK"


def build_signal_summary(results):
    """Group ROI results into ordered model/class signal slots."""
    grouped = {}

    for result in results:
        key = (
            result.get("model_name", ""),
            result.get("class_id", 0),
        )
        if key not in grouped:
            grouped[key] = {
                "model_name": result.get("model_name", ""),
                "class_id": result.get("class_id", 0),
                "class_name": result.get("class_name", ""),
                "passed": True,
                "roi_results": [],
            }

        group = grouped[key]
        group["passed"] = group["passed"] and bool(result.get("pass", False))
        group["roi_results"].append(result)

    signal_summary = []
    for signal_index, key in enumerate(sorted(grouped.keys(), key=lambda item: (item[0], item[1])), start=1):
        group = grouped[key]
        status = "OK" if group["passed"] else "NG"
        signal_summary.append({
            "signal_index": signal_index,
            "signal_code": f"{status}{signal_index}",
            "status": status,
            "passed": group["passed"],
            "model_name": group["model_name"],
            "class_id": group["class_id"],
            "class_name": group["class_name"],
            "roi_count": len(group["roi_results"]),
            "roi_results": group["roi_results"],
        })

    return signal_summary


def build_signal_payload(results):
    """Return compact COM payload as comma-separated bits like 1,1,0 where 1=OK and 0=NG."""
    return ",".join("1" if item["passed"] else "0" for item in build_signal_summary(results))
