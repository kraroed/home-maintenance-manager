# Home Maintenance Manager 1.0 Readiness Roadmap

Last reviewed: 2026-11-28

This is the coordinated production-readiness roadmap for the Home Maintenance Manager integration and its companion Lovelace card.

## Current published baseline

| Component | Published version | Repository |
|---|---:|---|
| Home Maintenance Manager integration | 0.15.1 | [kraroed/home-maintenance-manager](https://github.com/kraroed/home-maintenance-manager) |
| Home Maintenance Manager card | 1.8.1 | [kraroed/lovelace-home-maintenance-manager-card](https://github.com/kraroed/lovelace-home-maintenance-manager-card) |

The feature set is mature. Version 1.0 is a reliability, compatibility, and supportability milestone—not a requirement to add more features.

## Delivered feature milestones

These capabilities are present in the published implementation:

- Recurring built-in and custom maintenance tasks, including interval, annual, monthly weekday-pattern, and seasonal schedules.
- A 120-task starter library with inspection guidance and safety notes.
- Completion history, rescheduling history, notes, and property-aware records.
- Household equipment records, task associations, and lifespan-based replacement scheduling.
- Home Assistant area-aware organization and multi-property support.
- Individual reminders, daily summaries, mobile completion actions, and snoozing.
- JSON backups, restore preview, explicit restore confirmation, pre-restore safety copies, automatic backups, and update-triggered backups.
- Maintenance insights, backlog trends, calendar, agenda, areas, equipment, and history views.

## 1.0 readiness work

### A. Integration reliability

**Status: In progress**

- [ ] Add regression coverage for failed mobile-notification delivery and retry (PR #58).
- [ ] Prevent overlapping reminder checks from sending duplicate reminders (PR #58).
- [ ] Declare the integration as config-entry-only for Home Assistant validation (PR #58).
- [ ] Upgrade the integration brand icon to the required 256 × 256 dimensions (PR #58).
- [ ] Exercise notification delivery against a real mobile app target and an unavailable target.
- [ ] Verify backup creation under interrupted/failed writes and confirm the previous valid backup remains usable.
- [ ] Verify restore failure boundaries, pre-restore recovery, and restart persistence.
- [ ] Verify storage/config migrations from supported earlier releases.
- [ ] Align CI with the official version-matched `pytest-homeassistant` package, Python 3.14.2, and Home Assistant 2026.11.2 (PR #58).
- [ ] Complete and verify the final CI run on Home Assistant 2026.11.2.

### B. Card interaction stability

**Status: In progress**

- [ ] Preserve scroll positions for scrollable ancestors and the document viewport during card rerenders (PR #23).
- [ ] Cover scroll restoration across a Home Assistant shadow-root boundary (PR #23).
- [ ] Preserve focus and caret selection in task/history search fields during Home Assistant state updates (PR #23).
- [ ] Verify fast scrolling on a real iPhone with normal Home Assistant state updates.
- [ ] Verify task-list and history-list behavior with large datasets.
- [ ] Verify focus, selection, and keyboard/date-picker stability during state updates.
- [ ] Verify repeated actions, failed service calls, and navigation while an action is pending.
- [ ] Add browser-level interaction coverage when a contained Home Assistant frontend/browser fixture is available.

### C. Integration/card compatibility

**Status: Planned**

- [ ] Define the minimum supported integration version for each card release.
- [ ] Verify every card action uses the current integration service contract.
- [ ] Verify entity discovery and graceful fallbacks across supported integration versions.
- [ ] Verify multiple properties with colliding task IDs across list, equipment, calendar, completion history, and schedule history.
- [ ] Verify install, upgrade, reload, and restart behavior for the integration and card independently.

### D. Packaging, documentation, and supportability

**Status: In progress**

- [x] Keep integration and card releases independently versioned.
- [x] Run Home Assistant/Hassfest and HACS validation for the integration.
- [ ] Move integration CI to current Node 24-compatible GitHub Actions runners (PR #58).
- [x] Run JavaScript syntax, card regression, and HACS dashboard validation for the card.
- [ ] Move card CI to current Node 24-compatible GitHub Actions runners (PR #23).
- [ ] Document the tested Home Assistant version range and minimum compatible integration/card pair.
- [ ] Document backup recovery and upgrade procedures in phone-friendly steps.
- [ ] Reconcile stale development branches after confirming their changes are already represented or intentionally abandoned.
- [ ] Review release notes, manifest metadata, branding, and installation instructions.

### E. Release candidates and 1.0

**Status: Not started**

- [ ] Complete the integration and card reliability passes.
- [ ] Resolve all high-priority findings and classify remaining limitations.
- [ ] Complete real Home Assistant installation, upgrade, restart, backup/restore, and mobile interaction checks.
- [ ] Publish independent release candidates for the integration and card.
- [ ] Validate the release candidates through HACS Marketplace installation.
- [ ] Publish integration 1.0.0 and a compatible card release only after explicit maintainer approval.

## Release acceptance criteria

A 1.0 release is ready only when all of the following are true:

1. Integration regression tests, Hassfest, and HACS validation pass.
2. Card syntax checks, regression tests, and HACS dashboard validation pass.
3. Backup and restore have been exercised with both successful and controlled-failure cases.
4. Notification delivery failures do not prevent integration setup, and failed reminders remain retryable.
5. Multiple-property isolation and card/service compatibility are verified.
6. The card retains scroll position and usable controls during normal and rapid state updates on a real supported device.
7. Installation, upgrade, restart, and recovery instructions are complete and usable without requiring manual YAML for routine tasks.
8. No unresolved high-severity defect remains.
9. The maintainer explicitly approves each release.

## Working rules

- Keep the integration and card in separate repositories with independent versions and release notes.
- Prefer reliability and compatibility work over new features until 1.0.
- Keep fixes in focused pull requests and require CI before merging.
- Do not delete stale branches until their unique changes have been checked against `main`.
- Do not claim live-device validation from source tests or a simulated browser.
- Do not publish or merge a release candidate without maintainer approval.
