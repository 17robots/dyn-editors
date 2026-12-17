Editor support for Dyn and DCF, licensed under MIT.

- VS Code/forks: download the VSIX and use **Install from VSIX**.
- Zed: use **Install Dev Extension** on the repository's `zed/` directory until a registry listing is available.
- Helix/Neovim: use the configuration and queries in the source tree or release archives.
- Sublime: install LSP using Package Control, add the repository URL from the README, then install Dyn.
- Mason: add `github:17robots/dyn-editors@v0.1.26` to your registries and install `dyn`.

The compiler SDK is installed separately. This release pins Dyn **0.1.0-preview.78**
with verified checksums for Linux x64, macOS ARM64, and Windows x64. Mise and
Mason install the complete SDK.

### What's new in 0.1.26

- **Dyn 0.1.0-preview.78:** Pins Dyn `0.1.0-preview.78`. Previews 74–78 introduce
  first-class `str` and `cstr`, inferred struct literals (`.{ ... }`), expression
  `if`/`case`, fallible `main()`, native lexical `region` / `in region` / struct-owned
  regions, built-in `[..]T` dynamic slices and `map[K]V` maps, explicit iterators,
  and unblessed stdlib/region primitives (`#tie`, `#try_alloc`, `#race_sync`,
  `#no_race_check`, `region(small_pages: true)`), along with AVX2 vectorization and
  region runtime optimizations. See the
  [Dyn changelog](https://github.com/17robots/dyn/blob/v0.1.0-preview.78/CHANGELOG.md).
  Restart `dyn lsp` after upgrading.
- **`tree-sitter-dyn` `b7f2feb1` & editor/web grammars:** Pins `tree-sitter-dyn`
  `b7f2feb1` and updates Tree-sitter queries (`highlights.scm`, `locals.scm`) and
  TextMate, Sublime, Highlight.js, PrismJS, Chroma, and Pygments grammars for native
  `region` syntax, `[..]T`, `map[K]V`, `cstr`, updated SIMD vector types, and new
  region/container builtins.

See the README for installation steps and supported platforms. Marketplace listings
are separate from this GitHub release. `SHA256SUMS` covers the downloadable packages.
