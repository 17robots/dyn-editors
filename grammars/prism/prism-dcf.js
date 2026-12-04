// PrismJS language definition for DCF (https://github.com/17robots/dcf)
(function (Prism) {
  Prism.languages.dcf = {
    'directive': {
      pattern: /\/\/@schema\b.*/,
      greedy: true,
      alias: 'important',
    },
    'comment': [
      { pattern: /\/\/\/.*/, greedy: true, alias: 'doc-comment' },
      { pattern: /\/\/.*/, greedy: true },
    ],
    'string': [
      { pattern: /"""(?:\\[\s\S]|(?!""")[\s\S])*"""/, greedy: true },
      { pattern: /`[^`]*`/, greedy: true },
      { pattern: /"(?:\\(?:["\\nrt]|u\{[0-9A-Fa-f]{1,6}\})|[^"\\\r\n])*"/, greedy: true },
    ],
    'class-name': [
      {
        pattern: /(^\s*type\s+)[A-Za-z_][A-Za-z0-9_]*/m,
        lookbehind: true,
      },
      /\b(?:string|bool|int|i8|i16|i32|i64|u8|u16|u32|u64|isize|usize|float|f32|f64|duration|size|any)\b/,
    ],
    'keyword': /\b(?:type|use|extend|map|min|max|format)\b/,
    'builtin': /\b(?:url|email|ip|ipv4|ipv6|host|hostport|semver|date|rfc3339|uuid)\b/,
    'boolean': /\b(?:true|false)\b/,
    'number': [
      /\b(?:0|[1-9](?:_?[0-9])*)(?:ns|us|ms|s|m|h|d|KiB|MiB|GiB|TiB|KB|MB|GB|TB|B)\b/,
      /-?0x[0-9A-Fa-f](?:_?[0-9A-Fa-f])*\b/,
      /-?0o[0-7](?:_?[0-7])*\b/,
      /-?0b[01](?:_?[01])*\b/,
      /-?(?:0|[1-9](?:_?[0-9])*)(?:\.[0-9](?:_?[0-9])*(?:[eE][+-]?[0-9](?:_?[0-9])*)?|[eE][+-]?[0-9](?:_?[0-9])*)/,
      /-?(?:0|[1-9](?:_?[0-9])*)\b/,
    ],
    'property': /[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*(?=\??\s*[:={])/,
    'operator': /[=:|?]/,
    'punctuation': /[{}[\],]/,
  };
})(typeof Prism !== 'undefined' ? Prism : (typeof globalThis !== 'undefined' && globalThis.Prism ? globalThis.Prism : { languages: {} }));
