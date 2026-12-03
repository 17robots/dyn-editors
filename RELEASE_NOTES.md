Editor support for Dyn and DCF, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.23` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.65**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

### What's new in 0.1.23

- **First-class DCF (`.dcf` / `.schema.dcf`) support** across VS Code, Zed,
  Helix, and Neovim: syntax highlighting (`tree-sitter-dcf` `v0.4.1` `9ba78279`
  and TextMate grammar), language configuration, and `dcf lsp` wiring.
- **Dyn 0.1.0-preview.65:** Faster `dyn lsp` workspace scanning, `//` and `///`
  hover docs for local and imported SDK symbols, live `dyn.dcf`/`dyn.lock`
  diagnostics/hover/completion, `dyn fmt -` stdin formatting, and stdlib
  additions; see the
  [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.65/CHANGELOG.md).
  Restart `dyn lsp` after upgrading the SDK.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
