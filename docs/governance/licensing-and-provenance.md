# Licensing and Provenance

Synapse IDE is distributed under the Apache License 2.0 unless an individual file or directory states otherwise. This document explains how maintainers preserve license clarity without assigning unsupported ownership to third-party material.

## Repository-authored Material

Repository-level documentation, community-health files, CI configuration, and the synthetic examples under `examples/` are covered by the aggregate annotations in `REUSE.toml`. Python source files may also carry inline SPDX headers. The matching license text is available at `LICENSES/Apache-2.0.txt`; the root `LICENSE` remains the human-facing project license.

## Dependencies

Package manifests and lockfiles describe third-party dependencies but do not relicense them. Each dependency remains governed by its upstream license. Review dependency license metadata before distribution, especially for bundled browser assets, WebAssembly modules, container images, pretrained models, basemap styles, fonts, and provider SDKs.

## Data, Models, and Media

Do not assume that public availability permits redistribution. Every externally sourced dataset, model, image, font, basemap, or other media asset must have a recorded source, version or retrieval date, license or terms, attribution requirements, transformation history, and redistribution decision. Store that metadata beside the asset when practical.

Synthetic fixtures must be clearly labelled as synthetic and must not imply observed conditions. Generated screenshots of Synapse IDE should record the application version or commit and identify any external basemap or data attribution visible in the image.

## Contributor Responsibilities

Contributors confirm that they have the right to submit their changes under the project license. A contribution containing third-party material must identify it in the pull request and preserve all required notices. Maintainers should reject ambiguous provenance rather than infer permission.

## Release Check

Before a release, maintainers should:

1. run the REUSE linter;
2. review dependency-license reports for production and distributed development dependencies;
3. inspect new binary, data, model, and media files for provenance records;
4. verify that required attributions are included in release artifacts; and
5. record exceptions and unresolved redistribution questions in the release notes.

This policy documents repository practice; it is not legal advice.
