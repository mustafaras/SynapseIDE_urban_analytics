# Security Policy

## Supported Versions

Synapse IDE is pre-1.0 research software. Security fixes are applied to the latest release and the default branch. Older snapshots and forks are not guaranteed to receive fixes.

## Reporting a Vulnerability

Do not open a public issue for a suspected vulnerability, exposed credential, or privacy-sensitive flaw. Use GitHub's **Report a vulnerability** private advisory flow on the repository's Security tab. If that option is unavailable, contact the maintainer privately through the verified contact channel on the `@mustafaras` GitHub profile and include `Synapse IDE security report` in the subject.

Please provide:

- affected version or commit;
- reproduction steps or a minimal proof of concept;
- impact and realistic attack scenario;
- affected configuration, browser, or provider;
- any suggested mitigation; and
- whether disclosure is time-sensitive.

Expect acknowledgement within seven calendar days when possible. The maintainer will coordinate validation, remediation, release, and disclosure. Do not exploit the issue, access data that is not yours, disrupt services, or publish details before a coordinated disclosure date.

## Security Boundaries

- AI and map-provider keys are local configuration secrets and must never be committed.
- Provider-backed behavior inherits the security and availability properties of the configured external service.
- Browser-local analysis is not a substitute for an organizational access-control or data-governance system.
- AI-generated actions require expert review; they are operator assistance, not autonomous authority.
- Sensitive or personal geospatial data should be minimized, lawfully processed, and assessed before use.

See [`.env.example`](.env.example) for configuration names and [SUPPORT.md](SUPPORT.md) for non-security questions.
