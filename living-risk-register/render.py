#!/usr/bin/env python3
"""Render risk_register.yaml into risk_register.csv and RISK_SUMMARY.md.

Deterministically recomputes composite_risk and action buckets so scores stay
consistent across human and agent edits.
"""

from __future__ import annotations

import csv
from datetime import date
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parent
YAML_PATH = ROOT / "risk_register.yaml"
CSV_PATH = ROOT / "risk_register.csv"
SUMMARY_PATH = ROOT / "RISK_SUMMARY.md"

BUCKET_ORDER = ["ship_now", "strategic_bet", "quick_win", "monitor_or_accept"]
BUCKET_LABELS = {
    "ship_now": "Ship Now (High Risk · Low/Med Friction)",
    "strategic_bet": "Strategic Bets (High Risk · High Friction — Guardrail First)",
    "quick_win": "Quick Wins (Medium Risk · Low Friction)",
    "monitor_or_accept": "Monitor or Explicitly Accept",
}


def compute_scores(scores: dict) -> tuple[float, str]:
    likelihood = float(scores.get("likelihood", 0))
    impact = float(scores.get("impact", 0))
    friction = float(scores.get("engineering_friction", 0))
    composite = round((likelihood + impact) / 2.0, 1)

    if composite >= 7.0 and friction <= 5.0:
        bucket = "ship_now"
    elif composite >= 7.0 and friction >= 6.0:
        bucket = "strategic_bet"
    elif 4.0 <= composite < 7.0 and friction <= 4.0:
        bucket = "quick_win"
    else:
        bucket = "monitor_or_accept"
    return composite, bucket


def main() -> int:
    if not YAML_PATH.exists():
        print(f"Missing {YAML_PATH}", file=sys.stderr)
        return 1

    data = yaml.safe_load(YAML_PATH.read_text(encoding="utf-8")) or {}
    profile = data.get("company_profile", {})
    threat_groups = {t["code"]: t for t in data.get("threat_groups", [])}
    risks = data.get("risks", [])

    # Normalize calculated fields
    for r in risks:
        scores = r.setdefault("scores", {})
        composite, bucket = compute_scores(scores)
        scores["composite_risk"] = composite
        scores["bucket"] = bucket

    # Write CSV for spreadsheets / leadership
    fieldnames = [
        "ID",
        "Bucket",
        "Status",
        "Title",
        "Threat Group",
        "Threat Avenue",
        "Crown Jewel",
        "Scope",
        "Likelihood",
        "Impact",
        "Engineering Friction",
        "Composite Risk",
        "Owner",
        "Risk Acceptor",
        "Revisit Date",
        "Control Mappings",
        "Compensating Guardrails",
        "Remediation Steps",
        "Evidence",
        "Last Verified",
    ]
    with CSV_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in sorted(
            risks,
            key=lambda x: (
                BUCKET_ORDER.index(x["scores"]["bucket"]),
                -x["scores"]["composite_risk"],
                x["scores"]["engineering_friction"],
            ),
        ):
            s = r["scores"]
            tg_code = r.get("threat_group", "")
            tg_name = threat_groups.get(tg_code, {}).get("name", tg_code)
            writer.writerow(
                {
                    "ID": r.get("id", ""),
                    "Bucket": s["bucket"],
                    "Status": r.get("status", ""),
                    "Title": r.get("title", ""),
                    "Threat Group": f"{tg_code} ({tg_name})" if tg_code else "",
                    "Threat Avenue": r.get("threat_avenue", ""),
                    "Crown Jewel": r.get("crown_jewel", ""),
                    "Scope": r.get("scope", ""),
                    "Likelihood": s.get("likelihood", ""),
                    "Impact": s.get("impact", ""),
                    "Engineering Friction": s.get("engineering_friction", ""),
                    "Composite Risk": s["composite_risk"],
                    "Owner": r.get("owner", ""),
                    "Risk Acceptor": r.get("risk_acceptor", ""),
                    "Revisit Date": r.get("revisit_date", ""),
                    "Control Mappings": ", ".join(r.get("control_mappings", [])),
                    "Compensating Guardrails": " | ".join(r.get("compensating_guardrails", [])),
                    "Remediation Steps": " | ".join(r.get("remediation_steps", [])),
                    "Evidence": " | ".join(r.get("evidence", [])),
                    "Last Verified": r.get("last_verified", ""),
                }
            )

    # Write 1-page executive summary Markdown
    today = date.today().isoformat()
    active_risks = [r for r in risks if r.get("status") != "closed"]
    needs_decision = [
        r
        for r in active_risks
        if not r.get("owner")
        or (r.get("revisit_date") and r["revisit_date"] < today)
        or (r["scores"]["bucket"] == "monitor_or_accept" and not r.get("risk_acceptor"))
    ]

    lines = [
        f"# Risk Register Summary — {profile.get('name', 'Company')}",
        "",
        f"- **Industry / DBIR Vertical:** {profile.get('industry', 'TBD')} ({profile.get('dbir_vertical', 'TBD')})",
        f"- **Control Framework:** {profile.get('control_framework', 'none')}",
        f"- **Last Updated:** {profile.get('last_updated', today)} · **Active Risks:** {len(active_risks)}",
        "",
    ]

    if needs_decision:
        lines.append("## Decisions Needed Now (Unowned, Missing Acceptor, or Past Revisit Date)")
        lines.append("")
        for r in needs_decision:
            flags = []
            if not r.get("owner"):
                flags.append("missing owner")
            if r.get("revisit_date") and r["revisit_date"] < today:
                flags.append(f"past revisit date ({r['revisit_date']})")
            if r["scores"]["bucket"] == "monitor_or_accept" and not r.get("risk_acceptor"):
                flags.append("missing risk acceptor")
            lines.append(f"- **{r['id']} — {r['title']}** ({', '.join(flags)})")
        lines.append("")

    for bucket in BUCKET_ORDER:
        items = [r for r in active_risks if r["scores"]["bucket"] == bucket]
        if not items:
            continue
        items.sort(key=lambda x: (-x["scores"]["composite_risk"], x["scores"]["engineering_friction"]))
        lines.append(f"## {BUCKET_LABELS[bucket]}")
        lines.append("")
        lines.append("| ID | Risk | Risk Score | Friction | Status | Owner | Revisit |")
        lines.append("| :--- | :--- | :---: | :---: | :--- | :--- | :--- |")
        for r in items:
            s = r["scores"]
            lines.append(
                f"| {r['id']} | {r['title']} | {s['composite_risk']} | {s['engineering_friction']} | {r.get('status', '')} | {r.get('owner', 'TBD')} | {r.get('revisit_date', 'TBD')} |"
            )
        lines.append("")

    SUMMARY_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Rendered {CSV_PATH.name} and {SUMMARY_PATH.name} ({len(risks)} risks).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
