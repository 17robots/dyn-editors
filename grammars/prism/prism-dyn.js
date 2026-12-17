// PrismJS language definition for Dyn (https://17robots.github.io/dyn/)
(function (Prism) {
  Prism.languages.dyn = {
    'shebang': {
      pattern: /^#!.*$/m,
      alias: 'important',
    },
    'comment': [
      { pattern: /\/\/\/.*/, greedy: true, alias: 'doc-comment' },
      { pattern: /\/\/.*/, greedy: true },
      { pattern: /\/\*[\s\S]*?\*\//, greedy: true },
    ],
    'string': [
      { pattern: /`[^`]*`/, greedy: true },
      { pattern: /"(?:\\(?:[nrt0\\"']|x[0-9A-Fa-f]{2}|u\{[0-9A-Fa-f]{1,6}\})|[^"\\\r\n])*"/, greedy: true },
      { pattern: /'(?:\\(?:[nrt0\\"']|x[0-9A-Fa-f]{2}|u\{[0-9A-Fa-f]{1,6}\})|[^'\\\r\n])+'/, greedy: true, alias: 'char' },
    ],
    'builtin': /#[A-Za-z_][A-Za-z0-9_]*/,
    'class-name': [
      {
        pattern: /(\b(?:struct|union|enum|type)\s+)[A-Za-z_][A-Za-z0-9_]*/,
        lookbehind: true,
      },
      /\b(?:[iu](?:8|16|32|64|128|size)|f(?:16|32|64)|bool|str|cstr|rawptr|any|u8x4|[ui](?:8x16|16x8|32x[2348]|64x2)|f32x[2348]|f64x[234])\b|\bmap(?=\[)/,
    ],
    'keyword': /\b(?:align|break|case|catch|const|continue|defer|distinct|else|enum|errdefer|export|extern|fail|fn|for|if|in|nocopy|packed|pub|region|return|struct|thread_local|try|type|union|use)\b/,
    'boolean': /\b(?:true|false)\b/,
    'constant': /\bnil\b/,
    'symbol': {
      pattern: /(^|[^A-Za-z0-9_)\]])\.[A-Za-z_][A-Za-z0-9_]*\b/,
      lookbehind: true,
    },
    'function': /\b[A-Za-z_][A-Za-z0-9_]*(?=(?:<[^<>\n]+>)?\s*\()/,
    'number': /\b(?:0[xX][0-9a-fA-F_]+|0[bB][01_]+|0[oO][0-7_]+|[0-9][0-9_]*(?:\.[0-9_]+)?(?:[eE][+-]?[0-9_]+)?)\b/,
    'operator': /:=|=>|\.\.=|\.\.\.|\.\.|\.\*|<<=|>>=|<<|>>|==|!=|<=|>=|&&|\|\||[+\-*/%&|^]=|[+\-*/%&|^~!<>?=]/,
    'punctuation': /[{}[\]();,.:]/,
  };
})(typeof Prism !== 'undefined' ? Prism : (typeof globalThis !== 'undefined' && globalThis.Prism ? globalThis.Prism : { languages: {} }));
