Editor support for Dyn, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.20` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.56**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

Syntax highlighting and queries are updated to `tree-sitter-dyn` `bdaea702` with
support for `align(N)`, `union`, `packed` bitfields, `thread_local`, `i128`/`u128`/`f16`,
`str`, and 128/256-bit SIMD vector types (`f32x8`, `f64x4`, `i32x8`, etc.). Preview 56
also adds work-stealing fibers, pure-Dyn TLS 1.3 / Postgres / Redis, Windows PDB symbols,
and the 3-layer `core`/`heap`/`std` split; see the
[Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.56/CHANGELOG.md).
Restart `dyn lsp` after upgrading the SDK.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
