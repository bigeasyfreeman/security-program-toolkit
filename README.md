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

### [Part 1: Politics, Mandate & Role Prompts](./part-01-politics-and-role/) ([Read Part 1](https://x.com/efree_security/status/2128196938155614440))
Five scoped, read-only agent prompts for anyone who just got hired to run security or just got mandated to take it on:
1. Mandate and ownership gap audit
2. Decision trail on a single real exposure
3. Pilot proposal from existing business telemetry
4. CI friction cleanup and shadow-mode rollout plan
5. Remediation wait-time audit on your last critical fix

### [Part 2: First 30 Days as an IC (Discovery & Cleanup Prompts)](./part-02-first-30-days/) ([Read Part 2](https://x.com/efree_security/status/2130753411939439038))
Five read-only discovery and staged-cleanup prompts covering Google Workspace/Okta/AWS/GCP/macOS and Microsoft 365/Entra ID/Azure/Intune/Windows:
1. Outside-in recon, daily diff, and WAF cleanup
2. IdP, OAuth/shadow-AI, and staged cleanup pack
3. Cloud IAM, IaC `0.0.0.0/0`, and prod-vault cleanup
4. Repo posture, secret triage, and first-PR prep
5. Check for compromise and find recurring problems

### [Part 3: SWE vs. Non-SWE Security (Cross-Training & Translation Prompts)](./part-03-swe-vs-non-swe/) ([Read Part 3](https://x.com/efree_security/status/2133240473783267501))
Five read-only prompts to close blind spots on both sides of the SWE vs. non-SWE divide:
1. For non-SWEs: read a repo and auth flow like an engineer
2. For SWEs entering security: audit the non-code company you usually miss
3. For SWE execs and hiring managers: build a real security hiring scorecard
4. For both sides: translate risk before a design review turns into a turf war
5. Audit your repos for developer friction trends that breed bugs and risk

### [Part 4: Security Operations (Watcher on the Wall Prompts)](./part-04-security-operations/)
Six read-only prompts to cut the SIEM cost-center tax, hunt first-seen anomalies and insider-threat outliers, expose noisy infra rot, turn a 120-day CloudTrail/Okta baseline into zero-standing-access JIT, and hunt malicious traffic at the edge in WAF logs:
1. Audit your log coverage, SIEM spend, and bucket-migration plan
2. Hunt first-seen anomalies across endpoints, cloud, and deploys
3. Catch insider-threat and dormancy outliers across IdP, Drive/SharePoint, and GitHub
4. Kill noisy SIEM alerts and expose unfixed operational rot
5. Turn a 120-day CloudTrail/Okta baseline into a zero-standing-access JIT plan
6. Hunt shit traffic at the edge (WAF log triage and autonomous-attacker probes)

## Upcoming series modules
New prompts and templates will land here alongside each installment:
- Part 5: Infrastructure, first principles, and defense in depth
- Part 6: Legal and compliance as its scope changes
- Part 7: Managing your attack surface
- Part 8: Insider threat
- Part 9: Red teaming and attacking
- Part 10: Trust and safety
- Part 11: Incident management and the disaster that will be

## License
MIT. Knowledge should be free.
