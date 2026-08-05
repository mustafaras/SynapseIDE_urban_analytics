# Release Process

Synapse IDE uses evidence-based releases. A version number or successful build alone is not a scientific validation claim.

## Release Criteria

A release candidate should have:

- an agreed version and scope;
- an updated changelog and roadmap status;
- `npm run validate:rc` passing in a browser-capable environment;
- reviewed accessibility, performance, security, and dependency results;
- updated scientific methods, limitations, and validation evidence;
- verified screenshots and public documentation where affected;
- a valid `CITATION.cff`; and
- no unresolved release-blocking security reports.

## Procedure

1. Create a release branch from the protected default branch.
2. Confirm package, in-app, README, and citation version consistency.
3. Run the full release-candidate validation ladder.
4. Review [`docs/release/known-risks-and-limitations.md`](docs/release/known-risks-and-limitations.md) and record changes.
5. Update `CHANGELOG.md` with user-facing changes and explicit scientific caveats.
6. Obtain maintainer review of the exact release commit.
7. Create a signed or verified annotated tag where available, using `vMAJOR.MINOR.PATCH`.
8. Publish GitHub release notes from the changelog and attach only necessary, reproducible artifacts.
9. Verify the GitHub Pages deployment and citation metadata after publication.

Do not publish from an unreviewed working tree. Do not silently waive a failed scientific, security, or accessibility gate; document an exceptional waiver, its owner, rationale, impact, and follow-up.

## Versioning

The project is pre-1.0. Minor releases may change experimental interfaces, but compatibility impacts must be documented. Patch releases should contain compatible fixes and documentation corrections. A 1.0 release requires stable public contracts, an explicit support policy, and a reviewed scientific validation baseline.

Canonical validation records remain in [`docs/release/`](docs/release/); detailed testing standards remain in [`docs/implementation/testing-and-validation.md`](docs/implementation/testing-and-validation.md).
