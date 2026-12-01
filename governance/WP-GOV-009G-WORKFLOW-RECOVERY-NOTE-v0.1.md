# Stage 009G — Glossary Review and Branch-Safe Workflow Note (v0.1)

**Status:** Process note and review proposal; not a Charter amendment.
**Context:** The Stage 009G glossary proposal was inadvertently committed directly to `main` on 2026-12-01 in commit `0cf443a2e13d04c90738a364dc11d7ea96428cc3`. This note records the incident transparently and provides a safer workflow for subsequent review.
**Scope:** Repository process only; no production site, institutional, legal, or operational activation.

## 1. Incident record
- The glossary proposal is present on `main` as a draft and is not approved merely by being committed.
- No PR #85 was created for that commit.
- The direct commit was not reverted or amended in this process.
- Any future decision to remove, revise, or ratify the glossary must be handled through a separate reviewable change.

## 2. Safer Git data workflow
When the Contents API's branch-target behavior is uncertain, use the Git data sequence:
1. Read the current base commit and tree.
2. Create a dedicated branch from the exact base commit SHA.
3. Create a blob for the proposed file content.
4. Create a tree based on the base tree, adding/updating only the intended path.
5. Create a commit with the exact base commit as parent.
6. Move the dedicated branch ref to that commit, using expected SHA/lease where available.
7. Verify branch head and compare branch against base.
8. Open a PR; verify its head/base and changed files before reporting.
9. Never merge on behalf of the project owner.

## 3. Verification checklist
- [ ] Branch exists and is not `main`.
- [ ] Branch head contains the intended commit.
- [ ] PR base is `main`; head is the dedicated branch.
- [ ] PR diff contains only intended files.
- [ ] PR status is accurately reported (open/draft/merged).
- [ ] No changes to website, DNS, hosting, or institutional activation.

## 4. Glossary review boundaries
The glossary remains a proposed editorial aid. Items marked REVIEW require author/editor decisions. It does not silently amend the Charter, establish institutions, or imply authority or jurisdiction.

## 5. Next audit sequence
After process verification: reliable Persian source extraction for Part VIII, PDF visual collation, scientific/source verification, and explicit editorial decisions. Audit results remain documentary and do not activate any institution or service.
