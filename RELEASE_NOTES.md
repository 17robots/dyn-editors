Editor support for Dyn, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.14` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.48**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

The Tree-sitter grammar is unchanged since 0.1.11: previews 42 to 48 changed no
syntax. Preview 48 is the std layout cleanup: duplicate and wrapper modules
are gone or merged, and `dyn check` and the language server name the
replacement for every moved or removed module and member, with `dyn fix` (and
an LSP quick fix) applying the mechanical ones. See the
[migration guide](https://github.com/17robots/dyn/blob/v0.1.0-preview.48/docs/migrations/0.1.0-preview.48.md)
and the [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.48/CHANGELOG.md).
Restart `dyn lsp` after upgrading the SDK.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
