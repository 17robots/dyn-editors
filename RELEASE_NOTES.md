Editor support for Dyn, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.17` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.51**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

Preview 51 is the language freeze release, and the Tree-sitter grammar follows it
(tree-sitter-dyn 3aad2e92). Highlighting and queries cover `#asm` blocks,
`export fn`, `#volatile_load` and `#volatile_store`, and the reserved 128-bit vector
type names. `str`, `#step` and `#syscall` are gone from the language and from the
grammar, and a `use` names one module. Run `dyn fix` on existing code to migrate it.
See the
[Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.51/CHANGELOG.md).
Restart `dyn lsp` after upgrading the SDK.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
