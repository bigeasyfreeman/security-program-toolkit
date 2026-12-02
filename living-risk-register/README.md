# Living Security Risk Register

A minimal, git-native security risk register built for teams and agents to maintain together.

When everything in security is a P0, you have no strategy for solving pain. Most risk spreadsheets die in a quarterly slide deck because they only multiply likelihood by impact, ignoring how hard a fix is to ship inside an actual engineering org.

This repo treats the risk register as a living prioritization algorithm:
- **YAML (`risk_register.yaml`)** is the git-native source of truth so changes review cleanly in pull requests.
- **Your team dumps raw risks** into `inbox.md` (or connects read-only MCPs to Jira, Linear, ServiceNow, GitHub, and Notion).
- **Your agent deciphers them** using `PROMPT.md`, pulls the latest current-year Verizon DBIR to tailor threat groups to your industry, maps to whichever control framework you actually care about (NIST 800-53, SOC 2, ISO 27001, CIS, HIPAA, PCI-DSS, or none), and proposes structured diffs for human sign-off.
- **`render.py`** deterministically recomputes scores and action buckets, outputting `risk_register.csv` (for Google Sheets / finance / leadership) and `RISK_SUMMARY.md` (a one-page executive view).

## Action buckets (how it avoids "everything is P0")

Every risk is scored 1 to 10 on three axes:
- **Likelihood** (1-10)
- **Impact** (1-10)
- **Engineering Friction** (1-10) -- how big the change or operational disruption is (e.g., rotating an unused key is a 2; rewriting auth across the entire product to eliminate systemic IDOR is a 9)

`composite_risk = (likelihood + impact) / 2`

| Bucket | Rule | What it means |
| :--- | :--- | :--- |
| `ship_now` | `composite_risk >= 7` and `friction <= 5` | High risk, reasonable blast radius. Fix directly. |
| `strategic_bet` | `composite_risk >= 7` and `friction >= 6` | High risk, major rewrite or high operational need. Ship compensating guardrails now while funding the roadmap fix. |
| `quick_win` | `composite_risk 4.0-6.9` and `friction <= 4` | Low-friction cleanup. Bundle into work engineering already wants. |
| `monitor_or_accept` | Everything else | Log a named `risk_acceptor` and a `revisit_date`. |

## Quickstart

1. Clone this repo.
2. Open your coding agent (Claude Code, Codex, Cursor, Antigravity, etc.) and give it `PROMPT.md`.
3. Run **Mode 1** to answer 6 short questions, pull the latest Verizon DBIR, and generate your initial `risk_register.yaml`.
4. Whenever anyone on your team spots something risky, have them drop two messy lines or a ticket link into `inbox.md`, then run **Mode 2** to decipher, score, and propose a clean update.
5. Run **Mode 3** weekly or biweekly against read-only MCPs or exports to catch new risks, friction changes, and expired risk acceptances.
6. Regenerate the CSV and executive summary after every approved update:

```bash
python3 render.py
```

## Files

- `PROMPT.md` -- The 3-mode agent prompt (Initial Build, Team Intake Decipher, Continuous Drift Loop).
- `risk_register.yaml` -- Git-native source of truth.
- `inbox.md` -- Low-friction scratchpad where humans drop raw risks, links, or Slack dumps for the agent to decipher.
- `render.py` -- Validates scores/buckets and generates `risk_register.csv` and `RISK_SUMMARY.md`.
- `sources/` -- Optional folder for downloaded Verizon DBIR PDFs/summaries or read-only exports.

Built as a companion to *Security Programs Are Fucked* (Part 1).
