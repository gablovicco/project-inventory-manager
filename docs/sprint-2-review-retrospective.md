
# Sprint 2 Review and Retrospective

## Sprint 2 Goal

The Sprint 2 goal was to implement the core stock-management workflow by allowing the inventory manager to view current stock, record stock increases and decreases, prevent negative stock, and preserve each successful stock change as a stock movement.

The selected backlog items were:

- US-02 — View Products and Current Stock
- US-04 — Record Stock Increase
- US-05 — Record Stock Decrease

## Sprint 2 Review

Sprint 2 successfully achieved its planned functional goal.

The application now supports stock increases and decreases through the browser interface.

Successful stock operations update the current product quantity and create a corresponding Stock Movement record within the same database transaction.

Stock-out operations are rejected when the requested quantity exceeds the available stock.

The product list reflects completed stock operations and displays an explicit empty-state message when no products exist.

The implementation follows architecture decision D-010 and the documented domain model.

## Working Increment

Sprint 2 was implemented through two Pull Requests:

- [PR #19 — Implement stock increase workflow with movement tracking](https://github.com/gablovicco/project-inventory-manager/pull/19)
- [PR #20 — Implement stock decrease workflow and current stock view](https://github.com/gablovicco/project-inventory-manager/pull/20)

Both Pull Requests were merged into `main` on 14 December 2026.

The Sprint 2 implementation snapshot is available at:

[Working Increment](https://github.com/gablovicco/project-inventory-manager/tree/af069b893d6a8fdd47dfa82a51ea95f5583e16d3)

## Testing and Acceptance

The automated test suite increased from 8 to 20 tests.

The final local development test result was:

`20 passed, 1 warning`

Automated tests cover successful stock operations, movement recording, invalid quantities, insufficient stock, exact stock depletion, nonexistent products and current stock retrieval.

Manual API and browser testing were also performed.

The empty-state behavior was verified using an isolated temporary database.

| User Story | Acceptance Criteria | Status |
|---|---|---|
| US-02 | 5/5 | Done |
| US-04 | 7/7 | Done |
| US-05 | 8/8 | Done |

All 20 acceptance criteria were marked as completed in the corresponding GitHub issues.

Both implementation Pull Requests passed GitHub Actions CI.

CI evidence:

- [PR #19 CI](https://github.com/gablovicco/project-inventory-manager/actions/runs/49308878426)
- [PR #20 CI](https://github.com/gablovicco/project-inventory-manager/actions/runs/49324839143)
- [Post-merge CI — Run #35](https://github.com/gablovicco/project-inventory-manager/actions/runs/49326067159)

The final integrated Sprint 2 increment passed post-merge CI with `20 passed, 1 warning`.

## Technical Enabler Verification

All four P1 technical enablers were completed and verified by the end of Sprint 2.

| Technical Enabler | Acceptance Criteria | Status |
|---|---|---|
| [TE-01 — REST API](https://github.com/gablovicco/project-inventory-manager/issues/9) | 9/9 | Done |
| [TE-02 — Persistent Database](https://github.com/gablovicco/project-inventory-manager/issues/10) | 6/6 | Done |
| [TE-03 — Automated Tests](https://github.com/gablovicco/project-inventory-manager/issues/11) | 6/6 | Done |
| [TE-04 — Continuous Integration](https://github.com/gablovicco/project-inventory-manager/issues/12) | 7/7 | Done |

Manual persistence testing confirmed that product quantities and stock movement records remained available after restarting the application.

A controlled local test failure confirmed that the automated test suite detects incorrect results.

A separate CI verification experiment confirmed both failure detection and successful recovery:

- [Verification PR #21](https://github.com/gablovicco/project-inventory-manager/pull/21)
- [Failed CI — 19 passed, 1 failed](https://github.com/gablovicco/project-inventory-manager/actions/runs/49384038372)
- [Successful CI — 20 passed, 1 warning](https://github.com/gablovicco/project-inventory-manager/actions/runs/49384552681)

The correct test assertion was restored, and PR #21 was closed without merging.

All 28 technical enabler acceptance criteria were verified.

The technical enabler issues were closed and moved to Done on the Project Board.

## Completed and Incomplete Work

All selected Sprint 2 user stories were completed.

The project now supports all four P1 product stories.

The following functionality remains incomplete:

- US-03 — Edit Product Information
- US-06 — Identify Low-Stock Products
- US-07 — View Stock Movement History
- US-08 — Search or Filter Products

Stock Movement records are already stored, but their history is not yet displayed in the browser interface.

## Code Review Feedback

Both Sprint 2 Pull Requests included self-review before being merged.

Review evidence:

- [PR #19 Self-Review](https://github.com/gablovicco/project-inventory-manager/pull/19#issuecomment-7702431695)
- [PR #20 Self-Review](https://github.com/gablovicco/project-inventory-manager/pull/20#issuecomment-7704707414)

The reviews focused on business rules, database consistency, frontend integration and automated test coverage.

The implementation satisfies the defined functional scope.

The explicit empty-state message addresses a finding from the Sprint 1 review.

Additional concurrency protection and improved frontend error handling remain possible future improvements.




## Peer Review Feedback

An external peer review was performed after Sprint 2 by the same reviewer who reviewed Sprint 1.

The reviewer examined the implementation, automated tests, CI workflow, documentation and development history.

### Positive Findings

The reviewer positively noted:

- clear traceability between user stories, acceptance criteria, issues, Pull Requests and CI results;
- simple architecture appropriate for individual development;
- consistent recording of stock quantities and movements within one database transaction;
- preservation of movement history from the beginning of stock operations;
- improved automated test coverage, including unchanged data after rejected operations;
- successful controlled CI failure verification through PR #21.

### Areas for Improvement

The reviewer identified the following improvement opportunities:

- concurrency protection for simultaneous stock operations;
- consideration of opening balances when implementing movement history;
- improved frontend error handling and repeatable browser test instructions;
- clearer documentation of the existing test warning;

### Comparison with Sprint 1

The empty-state issue identified during Sprint 1 was resolved.

Persistence verification was partially improved through manual restart testing, although automated restart testing remains incomplete.

Other previous findings remain open, including numeric limits, stricter input validation, relative application paths, unpinned dependencies and generic product-creation error messages.

The reviewer recommended recording these improvements explicitly in the backlog or documenting the reasons for deferring them.

### Review Outcome

The reviewer considered the core inventory workflow correct and well tested within the current project scope.

For Sprint 3, the reviewer recommended prioritizing dependency version pinning and improved frontend error messages before continuing with the remaining P2 functionality.


## Backlog Changes

The following backlog items were completed during Sprint 2:

- US-02 — View Products and Current Stock
- US-04 — Record Stock Increase
- US-05 — Record Stock Decrease
- All four P1 technical enablers (TE-01 to TE-04) were also verified, closed and moved to Done.

The remaining P2 and P3 user stories retain their existing priorities.

No product-scope expansion was required during implementation.


Following peer review, two P2 technical improvements were added to the backlog: [TE-05 — Dependency Pinning](https://github.com/gablovicco/project-inventory-manager/issues/22) and [TE-06 — Frontend Error Handling](https://github.com/gablovicco/project-inventory-manager/issues/23).


## Project Board and Development History

Development progress was tracked using the GitHub Project Board.

| Development Stage | Evidence |
|---|---|
| Sprint planning | [Planning commit](https://github.com/gablovicco/project-inventory-manager/commit/5eb9c0839db0d49fa92285c68ac447e7761ce752) |
| First working increment | [PR #19](https://github.com/gablovicco/project-inventory-manager/pull/19) |
| Second working increment | [PR #20](https://github.com/gablovicco/project-inventory-manager/pull/20) |
| Technical enabler verification | [TE-01](https://github.com/gablovicco/project-inventory-manager/issues/9), [TE-02](https://github.com/gablovicco/project-inventory-manager/issues/10), [TE-03](https://github.com/gablovicco/project-inventory-manager/issues/11), [TE-04](https://github.com/gablovicco/project-inventory-manager/issues/12) |
| Controlled CI verification | [PR #21](https://github.com/gablovicco/project-inventory-manager/pull/21) |

### Board Status at the End of Sprint 2

| Status | Number of Items |
|---|---:|
| Backlog | 4 |
| Ready | 0 |
| In Progress | 0 |
| Review | 0 |
| Done | 10 |
| Total | 14 |

All P1 user stories and technical enablers were completed.

The remaining four product stories retain their existing priorities and remain in the backlog.

The issue closure records and Pull Request timelines provide historical development evidence alongside the final board state.

[GitHub Project Board](https://github.com/users/gablovicco/projects/2)

## Retrospective

### What Went Well

- All planned Sprint 2 user stories were implemented.
- Dividing implementation into two increments kept the work manageable and reviewable.
- The StockMovement model was reused for both stock-in and stock-out operations.
- Automated tests verified successful operations and important rejection scenarios.
- Frontend refactoring reduced code duplication.
- Both implementation Pull Requests passed CI.

### Difficulties and Lessons Learned

Stock operations introduced a new consistency requirement between the Product and StockMovement models.

Updating both records within a single database transaction provided a simple approach to addressing this requirement.

Another lesson was that passing backend tests does not automatically demonstrate correct browser behavior.

Manual browser testing was therefore used to verify frontend integration and empty-state behavior.

Additional robustness improvements remain possible even when the defined acceptance criteria have been satisfied.

### Sprint 1 Improvement Experiment

The Sprint 1 retrospective identified repeated push rejections caused by mixing local implementation changes with GitHub web edits on the same active branch.

During Sprint 2:

- implementation changes were made locally in PyCharm;
- documentation changes were grouped before or after feature development;
- remote changes were pulled before starting new local implementation work.

Both Sprint 2 feature branches were pushed successfully without repeating the previous branch-divergence problem.

The experiment achieved its intended result during Sprint 2 implementation.

This development workflow will be continued during Sprint 3.

## Sprint 3 Improvement Action

During Sprint 3, each user story will have its acceptance tests identified before implementation.

Backend and browser behavior will be verified separately where applicable.

Before merging a feature, the developer will check that the acceptance criteria, automated tests, manual verification and CI results are consistent.

The improvement will be considered successful if each completed Sprint 3 user story has clear verification evidence before its Pull Request is merged.

## Related Documents

- [Sprint 2 Plan](sprint-2-plan.md)
- [Domain Model](domain-model.md)
- [Architecture](architecture.md)
- [Decision Log](decision-backlog.md)
- [Living Report](living-report.md)
- [Project Board](https://github.com/users/gablovicco/projects/2)
