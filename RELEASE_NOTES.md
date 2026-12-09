Editor support for Dyn and DCF, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.25` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.72**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

### What's new in 0.1.25

- **Dyn 0.1.0-preview.72:** Pins Dyn `0.1.0-preview.72`. Preview 71 made integer
  overflow panic and gave containers their own memory; preview 72 lets containers
  hold `nocopy` values, teaches `dyn fix` the preview 71 renames and quiets
  `--check-memory` for clean programs. Code written for preview 70 or older needs the
  [preview 71 migration](https://github.com/17robots/dyn/blob/v0.1.0-preview.71/docs/migrations/0.1.0-preview.71.md);
  see the [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.72/CHANGELOG.md).
  Restart `dyn lsp` after upgrading.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
