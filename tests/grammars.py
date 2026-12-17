#!/usr/bin/env python3
"""Validate every syntax grammar in dyn-editors (TextMate, Sublime, Highlight.js,
PrismJS, Chroma XML, Pygments, and Shiki loader)."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

DYN_SAMPLE = r'''#!/usr/bin/env dyn
use "std/console"

/// Computes a greeting count.
struct Counter {
  value: usize,
  mem: region,
  nums: [..]f32x4,
  counts: map[str]i32,
}

fn bump(c: *Counter) u64! in region out {
  if c.value == 0 { fail }
  c.value += 1
  in out {
    _ = #alloc(i32)
  }
  return #cast(u64, c.value)
}

fn main() {
  region scratch {
    nums: [..]f32x4
    #push(&nums, f32x4{ x: 1.0, y: 2.0, z: 3.0, w: 4.0 })
    defer _ = nums
    console.println("hello\n{}", true && !false)
  }
}
'''

DCF_SAMPLE = r'''//@schema config.schema.dcf
/// Primary service configuration
type Port = u16 min 1 max 65535

server {
  host = "127.0.0.1"
  port = 8080
  timeout = 5s
  max_body = 4MiB
  tls = true
  note = """
  multi-line\nstring
  """
}

// Schema rules
endpoint?: string format url
tags: map (string min 1) { string }
'''

# 1. TextMate JSON grammars & Shiki loader
for name in ('dyn.tmLanguage.json', 'dcf.tmLanguage.json'):
    data = json.loads((ROOT / 'vscode/syntaxes' / name).read_text())
    assert data['scopeName'].startswith('source.'), name
    assert data['patterns'], name

subprocess.run(
    ['node', '--input-type=module', '-e',
     f"import {{ dynLanguage, dcfLanguage, languages }} from '{(ROOT / 'grammars/shiki/index.mjs').as_uri()}';"
     "if (languages.length !== 2 || dynLanguage.id !== 'dyn' || dcfLanguage.id !== 'dcf') process.exit(1);"],
    check=True,
)
print('PASS TextMate & Shiki grammars')

# 2. Highlight.js grammars (JS syntax + runtime definition contract)
hljs_check = r'''
import dyn from './grammars/highlightjs/dyn.js';
import dcf from './grammars/highlightjs/dcf.js';
const fakeHljs = {
  COMMENT: (b, e, opts) => ({ scope: 'comment', begin: b, end: e, ...(opts || {}) }),
  C_LINE_COMMENT_MODE: { scope: 'comment', begin: '//', end: '$' },
};
for (const [fn, expectedName, expectedAlias] of [[dyn, 'Dyn', 'dyn'], [dcf, 'DCF', 'dcf']]) {
  const def = fn(fakeHljs);
  if (def.name !== expectedName) throw new Error('bad name: ' + def.name);
  if (!def.aliases.includes(expectedAlias)) throw new Error('missing alias');
  if (!def.keywords || !Array.isArray(def.contains) || def.contains.length < 5) throw new Error('incomplete def');
}
'''
subprocess.run(['node', '--input-type=module', '-e', hljs_check], cwd=ROOT, check=True)
print('PASS Highlight.js grammars (dyn, dcf)')

# 3. PrismJS grammars (registration + regex matching against real samples)
prism_check = f'''
const fs = require('node:fs');
const vm = require('node:vm');
const Prism = {{ languages: {{}} }};
vm.runInNewContext(fs.readFileSync('grammars/prism/prism-dyn.js', 'utf8'), {{ Prism }});
vm.runInNewContext(fs.readFileSync('grammars/prism/prism-dcf.js', 'utf8'), {{ Prism }});
const dyn = Prism.languages.dyn;
const dcf = Prism.languages.dcf;
if (!dyn || !dcf) throw new Error('Prism languages not registered');
const dynSample = {json.dumps(DYN_SAMPLE)};
const dcfSample = {json.dumps(DCF_SAMPLE)};
if (!dyn.keyword.test(dynSample)) throw new Error('dyn keyword failed');
if (!dyn.keyword.test('region scratch')) throw new Error('dyn region keyword failed');
if (!dyn.builtin.test(dynSample)) throw new Error('dyn builtin failed');
if (!dyn.builtin.test('#alloc(i32) #push(&xs, 1)')) throw new Error('dyn container builtins failed');
if (!dyn['class-name'][1].test(dynSample)) throw new Error('dyn primitive type failed');
if (!dyn['class-name'][1].test('map[str]i32')) throw new Error('dyn map type failed');
if (!dcf.directive.pattern.test(dcfSample)) throw new Error('dcf directive failed');
if (!dcf.keyword.test(dcfSample)) throw new Error('dcf keyword failed');
if (!dcf.number[0].test(dcfSample)) throw new Error('dcf unit number failed');
'''
subprocess.run(['node', '-e', prism_check], cwd=ROOT, check=True)
print('PASS PrismJS grammars (dyn, dcf)')

# 4. Chroma XML lexers (valid XML + all regexes compile)
for name in ('dyn.xml', 'dcf.xml'):
    tree = ET.parse(ROOT / 'grammars/chroma' / name)
    root = tree.getroot()
    assert root.tag == 'lexer', name
    rules = root.findall('.//rule')
    assert len(rules) >= 15, (name, len(rules))
    for rule in rules:
        pat = rule.attrib['pattern']
        re.compile(pat)
print('PASS Chroma XML lexers (dyn, dcf)')

# 5. Pygments lexers (syntax + live tokenization if pygments installed, else AST/regex check)
pygments_path = ROOT / 'grammars/pygments/dyn.py'
subprocess.run([sys.executable, '-m', 'py_compile', str(pygments_path)], check=True)
try:
    import importlib.util
    import pygments  # noqa: F401
    spec = importlib.util.spec_from_file_location('dyn_pygments', pygments_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    dyn_tokens = list(mod.DynLexer().get_tokens(DYN_SAMPLE))
    dcf_tokens = list(mod.DcfLexer().get_tokens(DCF_SAMPLE))
    assert any(t[1] == 'defer' for t in dyn_tokens), 'DynLexer missed defer'
    assert any(t[1] == 'region' for t in dyn_tokens), 'DynLexer missed region'
    assert any(t[1] == 'map' for t in dyn_tokens), 'DynLexer missed map'
    assert any(t[1] == '#cast' for t in dyn_tokens), 'DynLexer missed #cast'
    assert any(t[1] == '#push' for t in dyn_tokens), 'DynLexer missed #push'
    assert any(t[1] == '5s' for t in dcf_tokens), 'DcfLexer missed 5s'
    print(f'PASS Pygments lexers (live tokenization: {len(dyn_tokens)} dyn, {len(dcf_tokens)} dcf tokens)')
except ImportError:
    print('PASS Pygments lexers (py_compile verified; install pygments for live tokenization)')

# 6. Sublime / syntect syntax files (verify structure + live `bat` build if installed)
for name in ('Dyn.sublime-syntax', 'Dcf.sublime-syntax'):
    text = (ROOT / 'sublime' / name).read_text()
    assert text.startswith('%YAML 1.2'), name
    assert 'scope: source.' in text and 'contexts:' in text, name

bat = shutil.which('bat')
if bat:
    with tempfile.TemporaryDirectory(prefix='dyn-bat-') as tmp:
        cfg = Path(tmp) / 'cfg'
        cache = Path(tmp) / 'cache'
        syn = cfg / 'syntaxes'
        syn.mkdir(parents=True)
        shutil.copy2(ROOT / 'sublime/Dyn.sublime-syntax', syn / 'Dyn.sublime-syntax')
        shutil.copy2(ROOT / 'sublime/Dcf.sublime-syntax', syn / 'Dcf.sublime-syntax')
        env = dict(**__import__('os').environ, BAT_CONFIG_DIR=str(cfg), BAT_CACHE_DIR=str(cache))
        subprocess.run([bat, 'cache', '--build'], env=env, check=True, capture_output=True, text=True)
        langs = subprocess.run([bat, '--list-languages'], env=env, check=True, capture_output=True, text=True).stdout
        assert 'Dyn:dyn' in langs and 'DCF:dcf' in langs, langs
        # Highlight both samples live through bat!
        for lang, sample in (('dyn', DYN_SAMPLE), ('dcf', DCF_SAMPLE)):
            out = subprocess.run([bat, '--color=always', '--style=plain', '-l', lang],
                                 input=sample, env=env, check=True, capture_output=True, text=True).stdout
            assert '\x1b[' in out, f'bat did not emit ANSI colors for {lang}'
        print('PASS Sublime / syntect grammars (live bat cache + ANSI highlighting verified)')
else:
    print('PASS Sublime syntax files (structural check; bat not on PATH)')
