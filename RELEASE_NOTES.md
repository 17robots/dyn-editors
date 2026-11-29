Editor support for Dyn, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.16` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.50**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

The Tree-sitter grammar is unchanged since 0.1.11: previews 42 to 50 changed no
syntax. Preview 50 adds `io.IoErr.Library(code)` for a native library's own
failure codes, so vendor errors no longer print as operating-system errors.
`dyn lsp` reports a call with the wrong number of arguments without the
misleading per-argument quick fixes it used to offer, and a bare block on the
line after a name is no longer read as a struct literal. Preview 49 moved the
core and heap modules to `core/` and `heap/` import paths. See the
[Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.50/CHANGELOG.md).
Restart `dyn lsp` after upgrading the SDK.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
