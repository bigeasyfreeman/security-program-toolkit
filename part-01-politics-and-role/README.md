# Part 1: Politics, Mandate & Role — Agent Prompts

Companion prompts for **Security Programs Are Fucked: Part 1 — Being right won't get your security program built**.

## Before you run these
Connect read-only MCP servers (or drop scoped local exports) for the systems that hold the historical record of how decisions actually get made at your company:
- Org charts / team charters / hiring or handoff notes
- Git history and PR approval trails
- Change management logs (especially in larger orgs)
- Ticket queues, backlogs, and operating docs (Jira, Linear, ServiceNow, Notion)
- Audit trails and incident/postmortem logs

Always verify the agent's cited evidence and confirm owners with a human before assigning work or changing a control.

---

## 1. Mandate and ownership audit
```markdown
Connect via read-only MCP (or ingest scoped exports) to our job description or internal handoff notes, org chart, git history, change management logs, audit trails, and ticket/operating doc systems (such as Jira, Linear, ServiceNow, and Notion). Build a map of how security and infrastructure decisions have historically been made and who made them. Separate product security responsibilities from corporate security (identity, email, endpoints, vendors, incident response). List every domain with no clear owner, cite the exact source for each claim, and draft a one-page mandate for the executive who hired me or handed me this scope that flags: (1) the top three ownership gaps, (2) three candidate security invariants that need a named exception approver, and (3) who currently controls engineering capacity and budget for each.
```
**Next move:** Take that one page to the executive who hired you or mandated the move this week. Lock the first priority, owner, and escalation path within 30 days.

---

## 2. Decision trail on one exposure
```markdown
Using read-only MCP access or scoped exports across git history, PRs, access-change tickets, change management logs, and operating docs (Jira, Linear, ServiceNow, Notion) for [specific system/exposure], reconstruct the decision trail. Return: (1) the original rationale and constraints behind the design, (2) who approved it and whose comments carried the decision, (3) the current operating owner and downstream dependencies, (4) gaps where ownership or rationale is missing, and (5) a proposed list of approvers, implementers, and operators to confirm with the system owner. Separate confirmed roles from inferences, mark missing history as unknown, and cite every finding with links.
```
**Next move:** Verify roles directly with the system owner before going to a wider group, then walk the verified exposure (with dependencies, staffing, and upkeep priced in) through the approval chain.

---

## 3. Pilot proposal from existing telemetry
```markdown
Review these scoped exports (or read-only MCP sources) of recent customer/fraud complaints alongside the event schemas already collected by [marketing/product/support]. Identify whether existing telemetry supports one high-signal detection rule or identity-check trigger for a problem customers already feel. Output: (1) concrete examples from the data, (2) missing fields or blind spots, (3) a bounded pilot proposal naming who builds, operates, and evaluates it, and (4) metrics for both recurring incident reduction and legitimate customer friction.
```
**Next move:** Put product, security, and the data-owning team in the same meeting to schedule a bounded pilot. If deferred, log the risk in your [Living Risk Register](../living-risk-register/) with a named risk acceptor and revisit date.

---

## 4. CI friction cleanup and safe-rollout check
```markdown
Inspect these read-only CI configs, recent build-duration logs, and the last 30 days of security scan findings. Identify: (1) one verified speedup or cleanup that removes developer build friction today, (2) where one high-signal security check could run in shadow mode first without blocking merges, (3) the false-positive rate from reviewed findings (if findings have not been reviewed, return a validation plan instead of a rate) plus the rollback path required before turning on enforcement, and (4) a draft ticket with a proposed findings owner to confirm and ongoing maintenance expectations.
```
**Next move:** Ship the build speedup and shadow-mode check with the pipeline owner first. Measure build time and false-positive rate before asking to block merges.

---

## 5. Remediation wait-time audit (last critical fix)
```markdown
Using read-only MCP access or scoped exports of our last resolved critical security ticket, its linked PRs, and deployment records (Jira, Linear, ServiceNow, GitHub/GitLab), reconstruct the timeline from discovery to verified remediation. Break down every delay by what the work was waiting on (triage, owner assignment, approval, code review, testing, or deploy) and cite the evidence. Separate confirmed causes from unknowns, then propose one concrete change to cut the longest wait, including who owns it, what authority it needs, and how we test it safely.
```
**Next move:** Point your next automation or process fix at the single longest wait, not at generating more findings.
