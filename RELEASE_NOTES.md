Editor support for Dyn and DCF, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.28` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.79**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

### What's new in 0.1.28

- **VS Code extension hardening:** Restricts `dyn.server.path` and `dyn.server.args`
  to `machine` scope and resolves only `globalValue`/`defaultValue` via `inspect()`
  so workspace settings cannot override the executable. Adds
  `onDidGrantWorkspaceTrust` activation, uses the active file's parent directory
  when no workspace folder is open, isolates per-folder `client.start()` failures,
  and removes unused `onLanguage:dcf` activation.
- **Release & packaging scripts:** Validates `https://` download URLs in
  `scripts/update-release.py` and packages only the current version's `.vsix` in
  `scripts/package.py`.

### What's new in 0.1.27

- **Dyn 0.1.0-preview.79:** Pins Dyn `0.1.0-preview.79`, which fixes `--race`
  loop-condition and short-circuit (`&&`/`||`) lowering so race read hooks are not
  hoisted out of loops or past guards, and fixes macOS Apple Silicon 16 KiB
  virtual-lane page alignment in the region runtime. See the
  [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.79/CHANGELOG.md).
  Restart `dyn lsp` after upgrading.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
