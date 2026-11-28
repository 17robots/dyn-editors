Editor support for Dyn, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.13` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.47**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

The Tree-sitter grammar is unchanged since 0.1.11: previews 42 to 47 changed no
syntax. `dyn lsp` from preview 42 on no longer reports used parameters and
variables as unused in functions that use `try`, `catch`, `fail`, `errdefer` or
return `T!E`, completes `.Variant` where an enum is expected, and hover prints
`str` for `[]const u8`. Previews 43 to 46 add `#target(family: unix)`, enum kinds
for `std/encoding/json` and `std/fs` directory entries, and portable `std/fs`,
`std/process`, `std/process/pty`, `std/terminal` and `std/text` additions, and preview 47 fixes child signal masks and `std/fs` on aarch64 and riscv64 Linux; see the
[Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.47/CHANGELOG.md).
Restart `dyn lsp` after upgrading the SDK.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
