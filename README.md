# Security Program Toolkit

Free, practical agent prompts, templates, and lightweight scripts for building security teams and programs inside a real business. Companion repository to the 11-part series **Security Programs Are Fucked** by Eric Freeman.

Most security writing stops at high-level frameworks or vendor pitches. Everything here is built to be handed directly to a coding/security agent (with approved read-only MCP access or scoped exports) to surface real findings, map ownership, and force clear decisions.

## What's inside

### [Living Risk Register](./living-risk-register/)
A git-native YAML risk register (`risk_register.yaml`) that balances **likelihood**, **impact**, and **engineering friction** so everything stops being a P0.
- **Mode 1 (`PROMPT.md`):** Quiet recon, a 6-question intake, latest Verizon DBIR lookup to derive industry-specific threat groups, and interchangeable control-framework mapping (NIST 800-53, SOC 2, ISO 27001, CIS, HIPAA, PCI-DSS, or none).
- **Mode 2 (`inbox.md`):** Low-friction scratchpad where engineers, IT, and PMs drop raw 2-line risks for the agent to decipher, deduplicate, and score with human review.
- **Mode 3 (Drift loop):** Weekly or biweekly read-only sweep across PRs, tickets, and configs to catch new risks, friction changes, and expired risk acceptances.
- **`render.py`:** Deterministically recomputes scores and action buckets (`ship_now`, `strategic_bet`, `quick_win`, `monitor_or_accept`) and outputs `risk_register.csv` + `RISK_SUMMARY.md`.

### [Part 1: Politics, Mandate & Role Prompts](./part-01-politics-and-role/)
Five scoped, read-only agent prompts for anyone who just got hired to run security or just got mandated to take it on:
1. Mandate and ownership gap audit
2. Decision trail on a single real exposure
3. Pilot proposal from existing business telemetry
4. CI friction cleanup and shadow-mode rollout plan
5. Remediation wait-time audit on your last critical fix

### [Part 2: First 30 Days as an IC (Discovery & Cleanup Prompts)](./part-02-first-30-days/)
Five read-only discovery and staged-cleanup prompts covering Google Workspace/Okta/AWS/GCP/macOS and Microsoft 365/Entra ID/Azure/Intune/Windows:
1. Outside-in recon, daily diff, and WAF cleanup
2. IdP, OAuth/shadow-AI, and staged cleanup pack
3. Cloud IAM, IaC `0.0.0.0/0`, and prod-vault cleanup
4. Repo posture, secret triage, and first-PR prep
5. 30-incident patterns, Day-20 threat hunt, and pain-mining

## Upcoming series modules
New prompts and templates will land here alongside each installment:
- Part 3: A SWE's take on security vs. a non-SWE's take
- Part 4: Security operations (the ugly part)
- Part 5: Infrastructure, first principles, and defense in depth
- Part 6: Legal and compliance as its scope changes
- Part 7: Managing your attack surface
- Part 8: Insider threat
- Part 9: Red teaming and attacking
- Part 10: Trust and safety
- Part 11: Incident management and the disaster that will be

## License
MIT. Knowledge should be free.
