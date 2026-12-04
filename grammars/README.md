# Syntax Highlighting Grammars for Dyn & DCF

Ready-to-use and ready-to-upstream syntax grammars for highlighting ` ```dyn ` and ` ```dcf ` code blocks across web apps, note tools, docs generators, terminals, and chat apps.

| Ecosystem | Apps Powered | Files in This Repo |
| --- | --- | --- |
| **TextMate / Shiki / Linguist** | VS Code, Shiki (VitePress, Astro, T3 Code, Obsidian Shiki plugin), GitHub | [`vscode/syntaxes/dyn.tmLanguage.json`](../vscode/syntaxes/dyn.tmLanguage.json), [`vscode/syntaxes/dcf.tmLanguage.json`](../vscode/syntaxes/dcf.tmLanguage.json), [`grammars/shiki/index.mjs`](shiki/index.mjs) |
| **Sublime / syntect** | Sublime Text, `bat`, `git-delta` | [`sublime/Dyn.sublime-syntax`](../sublime/Dyn.sublime-syntax), [`sublime/Dcf.sublime-syntax`](../sublime/Dcf.sublime-syntax) |
| **Highlight.js** | Teams, Discord, Discourse, Stack Overflow, web apps | [`grammars/highlightjs/dyn.js`](highlightjs/dyn.js), [`grammars/highlightjs/dcf.js`](highlightjs/dcf.js) |
| **PrismJS** | Obsidian (Reading View), Notion, Docusaurus, web apps | [`grammars/prism/prism-dyn.js`](prism/prism-dyn.js), [`grammars/prism/prism-dcf.js`](prism/prism-dcf.js) |
| **Chroma** | Hugo, Gitea, Forgejo, Glamour | [`grammars/chroma/dyn.xml`](chroma/dyn.xml), [`grammars/chroma/dcf.xml`](chroma/dcf.xml) |
| **Pygments** | MkDocs, Sphinx, Read the Docs, LaTeX `minted` | [`grammars/pygments/dyn.py`](pygments/dyn.py) |
| **Tree-sitter** | DNA, Zed, Helix, Neovim | [`17robots/tree-sitter-dyn`](https://github.com/17robots/tree-sitter-dyn), [`17robots/tree-sitter-dcf`](https://github.com/17robots/tree-sitter-dcf) |

---

## Use Locally Right Now

### `bat` and `git-delta`
```sh
mkdir -p "$(bat --config-dir)/syntaxes"
cp sublime/Dyn.sublime-syntax sublime/Dcf.sublime-syntax "$(bat --config-dir)/syntaxes/"
bat cache --build
bat --list-languages | grep -iE 'dyn|dcf'
```

### Shiki (Astro, VitePress, Nextra, Obsidian Shiki Plugin, custom web apps)
Import directly from `grammars/shiki/index.mjs` or pass `vscode/syntaxes/dyn.tmLanguage.json` and `vscode/syntaxes/dcf.tmLanguage.json` into Shiki's `langs` array:

```js
import { createHighlighter } from 'shiki';
import { languages } from './grammars/shiki/index.mjs';

const highlighter = await createHighlighter({
  themes: ['github-dark'],
  langs: [...languages],
});
```

In **Obsidian**, install the community **Shiki Highlighter** plugin and point its custom language folder to `vscode/syntaxes/dyn.tmLanguage.json` and `vscode/syntaxes/dcf.tmLanguage.json`.

### Highlight.js
```js
import hljs from 'highlight.js/lib/core';
import dyn from './grammars/highlightjs/dyn.js';
import dcf from './grammars/highlightjs/dcf.js';

hljs.registerLanguage('dyn', dyn);
hljs.registerLanguage('dcf', dcf);
```

---

## Upstreaming Checklist

1. **Shiki (`shikijs/textmate-grammars-themes`):** Add `dyn` and `dcf` entries in `sources-grammars.ts` pointing at `17robots/dyn-editors`'s `vscode/syntaxes/dyn.tmLanguage.json` and `vscode/syntaxes/dcf.tmLanguage.json`.
2. **Chroma (`alecthomas/chroma`):** Copy `grammars/chroma/dyn.xml` and `grammars/chroma/dcf.xml` into `v2/lexers/embedded/` and add golden tests under `v2/lexers/testdata/`.
3. **Pygments (`pygments/pygments`):** Copy `grammars/pygments/dyn.py` into `pygments/lexers/dyn.py`, run `tox -e mapfiles`, and add examplefiles/tests.
4. **Highlight.js (`highlightjs/highlight.js`):** Publish `highlightjs-dyn` and `highlightjs-dcf` as 3rd-party packages first (per Highlight.js contribution policy) and add them to `SUPPORTED_LANGUAGES.md`.
5. **PrismJS (`PrismJS/prism`):** Submit `prism-dyn.js` and `prism-dcf.js` to `components/` with entries in `components.json` and tests under `tests/languages/`.
6. **`bat` (`sharkdp/bat`):** Submit `sublime/Dyn.sublime-syntax` and `sublime/Dcf.sublime-syntax` under `assets/syntaxes/`.
7. **GitHub Linguist (`github-linguist/linguist`):** Once `.dyn`/`.dcf` reach GitHub's public repo adoption threshold, add `Dyn` and `DCF` to `lib/linguist/languages.yml` and `grammars.yml` pointing at `17robots/dyn-editors`.
