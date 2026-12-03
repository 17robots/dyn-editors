Editor support for Dyn, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.20` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.64**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

Syntax highlighting and queries are updated to `tree-sitter-dyn` `b74da434`.
While code is half typed, statement keywords on the next line keep their
colors: `counts.` followed by Enter no longer turns the next line's `if` into
a field name. A field name must now follow its dot on the same line, which the
preview 64 compiler also requires. Preview 64 also adds frame signals and
presentation timing to `vendor/window`; see the
[Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.64/CHANGELOG.md).
Restart `dyn lsp` after upgrading the SDK.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
