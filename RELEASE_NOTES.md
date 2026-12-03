Editor support for Dyn, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.20` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.63**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

Syntax highlighting and queries are updated to `tree-sitter-dyn` `64bbe1b5`, which
parses `break value` in catch blocks. Preview 63 also brings:
- literals that take distinct types;
- printing of enums with a payload;
- `{:<N}`/`{:>N}` alignment;
- run-time template markers such as `{!missing}`;
- named hints for other languages' spellings;
- isolated `dyn test` runs;
- a portable index rule.

See the
[Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.63/CHANGELOG.md).
Restart `dyn lsp` after upgrading the SDK.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
