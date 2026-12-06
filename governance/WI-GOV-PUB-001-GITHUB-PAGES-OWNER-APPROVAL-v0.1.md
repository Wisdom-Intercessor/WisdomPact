# GitHub Pages Owner-Approval Publication Control

**Document ID:** WI-GOV-PUB-001  
**Version:** 0.1 (proposal for review)  
**Decision date:** 2026-12-06  
**Status:** Owner policy approved; technical enforcement pending PR review, Pages source switch, and verification.

## 1. Scope and separation

This control applies only to the public GitHub Pages surface of the WisdomPact repository:

- Public URL: https://wisdom-intercessor.github.io/WisdomPact/
- Source repository: https://github.com/Wisdom-Intercessor/WisdomPact

It does not authorize or change WordPress, wisdomintercessor.com, wisdomland.ir, DNS, hosting, or any other production website. GitHub source repositories and versioned documentation may continue to evolve independently of website publication.

## 2. Approved owner policy

The repository owner selected the following policy on 2026-12-06:

1. GitHub Pages remains an authorized public documentation surface.
2. Every public deployment requires an explicit, traceable owner action.
3. Ordinary pushes, pull-request merges, and updates to main must not deploy automatically.
4. The WisdomPact Charter release-candidate status remains independently governed. This Pages policy does not approve the Charter RC, its contents, or any release artifact.
5. Existing WordPress pages remain online and unchanged. New website content is held until the site is reasonably functional and usable.
6. A staging-first workflow is not mandatory; staging is not a prerequisite for the website workstream.

## 3. Fail-closed deployment workflow

The companion workflow `.github/workflows/publish-pages-owner-approved.yml` is manual-only and requires all of the following:

- The workflow is dispatched from `main`.
- The triggering GitHub actor is exactly `WisdomIntercessor`.
- The owner explicitly selects `PUBLISH`; the default is `NO`.
- The workflow builds the current repository-root Jekyll site and deploys only that artifact.

If any condition is false, both build and deploy jobs are skipped. The workflow has no push, pull-request, schedule, or release trigger.

## 4. Required one-time repository setting

Before merging this control PR, the owner must change the repository setting:

**Settings → Pages → Build and deployment → Source → GitHub Actions**

This source-mode change is required to stop GitHub's legacy branch-based Pages deployment and allow the manual workflow to become the only deployment path. The connector used for this change does not expose a Pages-settings write operation, so the setting must be changed directly by the repository owner.

Do not merge this PR while Pages still uses the legacy branch source. First verify the source setting, then merge the workflow, then perform the first owner-authorized deployment.

## 5. Verification and audit record

Before the first public deployment:

- Verify that Pages source is set to GitHub Actions.
- Run the workflow from `main` with `NO`; confirm that no deployment job runs and no new Pages deployment is created.
- Verify that a dispatch from any actor other than `WisdomIntercessor` cannot run build/deploy jobs.
- Review the site artifact and destination before selecting `PUBLISH`.
- After an authorized run, record the workflow run URL, source commit SHA, actor, timestamp, and deployment URL.

A successful workflow build is not evidence that the Charter RC has passed its separate content, bilingual, source-provenance, or governance gates.

## 6. Current state and limitations

As of 2026-12-06, the repository has recorded successful automatic Pages deployments after main-branch merges. The legacy deployment source has not yet been switched. Therefore this document records an approved policy and a proposed technical control; it does not claim the gate is active.

No WordPress, DNS, hosting, or live website content is changed by this PR.
