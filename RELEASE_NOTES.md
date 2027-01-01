Editor support for Dyn and DCF, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.34` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.102**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

### What's new in 0.1.34

- **Dyn 0.1.0-preview.102 & `tree-sitter-dyn` `613bdc26`:** Pins Dyn
  `0.1.0-preview.102` (pluggable type system ABI v12 with 7 pre-linked SDK
  checkers, `#file(...)` directives, `#has_meta(...)` / `#metaof(...)` cleanup,
  unified `#simd(...)`, expression `if`/`case` + `yield`, and runtime/LSP/stdlib
  performance improvements) and updates Tree-sitter queries plus TextMate,
  Sublime, Highlight.js, PrismJS, Chroma, and Pygments grammars. See the
  [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.102/CHANGELOG.md).
  Restart `dyn lsp` after upgrading.

### What's new in 0.1.33

- **Dyn 0.1.0-preview.100 & `tree-sitter-dyn` `3ae5bc80`:** Pins Dyn
  `0.1.0-preview.100` (day-1 CLI ergonomics: `dyn add`/`remove`/`doctor`, shell
  `completions`, parallel `dyn test`, plus sema/runtime/LSP fixes). See the
  [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.100/CHANGELOG.md).
  Restart `dyn lsp` after upgrading.

### What's new in 0.1.32

- **Dyn 0.1.0-preview.98 & `tree-sitter-dyn` `3ae5bc80`:** Pins Dyn
  `0.1.0-preview.98` (fixing a `dyn fix` regression on inferred struct literals
  with omitted nested default fields, plus preview 97's `dyn fix --vet` and
  comptime vet diagnostics). See the
  [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.98/CHANGELOG.md).
  Restart `dyn lsp` after upgrading.

### What's new in 0.1.31

- **Dyn 0.1.0-preview.96 & `tree-sitter-dyn` `3ae5bc80`:** Pins Dyn
  `0.1.0-preview.96` and updates the `tree-sitter-dyn` grammar and editor syntax
  highlighting for `#type`, `#field`, and `#variant` comptime reflection builtins
  (removing legacy `.(f)`/`.(v)` syntax) and the 58-builtin surface. See the
  [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.96/CHANGELOG.md).
  Restart `dyn lsp` after upgrading.

### What's new in 0.1.30

- **Dyn 0.1.0-preview.92 & `tree-sitter-dyn` `7688fbe6`:** Pins Dyn
  `0.1.0-preview.92` and updates the `tree-sitter-dyn` grammar and editor syntax
  highlighting for `#raw` file-top opt-in, `#if`/`#for`/`#case` compile-time
  control flow, inline non-capturing `fn(...)` literals, and the frozen 32-keyword /
  55-builtin surface. See the
  [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.92/CHANGELOG.md)
  and [preview 92 migration guide](https://github.com/17robots/dyn/blob/v0.1.0-preview.92/docs/migrations/0.1.0-preview.92.md).
  Restart `dyn lsp` after upgrading.

### What's new in 0.1.29

- **Dyn 0.1.0-preview.91 & `tree-sitter-dyn` `fd91e802`:** Pins Dyn
  `0.1.0-preview.91` and updates the `tree-sitter-dyn` grammar and editor support
  for paren-free error unions (`T ! E`), statement-only `if`/`case`, `nocopy`,
  and the 2-root SDK layout (`dyn` + `std`). See the
  [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.91/CHANGELOG.md).
  Restart `dyn lsp` after upgrading.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
