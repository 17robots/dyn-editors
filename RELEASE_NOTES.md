Editor support for Dyn and DCF, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.24` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.68**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

### What's new in 0.1.24

- **Dyn 0.1.0-preview.68 & `tree-sitter-dyn` `7a19aac4`:** Pins Dyn `0.1.0-preview.68`
  (x86-64/AArch64 SIMD promotion, stdlib hardening, `MIT OR Apache-2.0` license) and
  updates the Dyn Tree-sitter grammar to parse `[_]T` inferred array-length wildcards;
  see the [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.68/CHANGELOG.md).
- **DCF 0.5 grammar updates (`tree-sitter-dcf` `246c7d99`):** Adds `use`, `extend`,
  and `any` highlighting across editors and DCF Sublime grammar.
- **Web/docs syntax grammars:** Adds Highlight.js, PrismJS, Chroma, Pygments, and
  Shiki grammars for Dyn and DCF.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
