/*
Language: DCF
Description: Dyn Configuration Format (data and schema files).
Website: https://github.com/17robots/dcf
Category: config
*/

export default function dcf(hljs) {
  const KEYWORDS = {
    keyword: ['type', 'use', 'extend', 'map', 'min', 'max', 'format'],
    literal: ['true', 'false'],
    type: [
      'string', 'bool', 'int',
      'i8', 'i16', 'i32', 'i64', 'isize',
      'u8', 'u16', 'u32', 'u64', 'usize',
      'float', 'f32', 'f64',
      'duration', 'size', 'any',
    ],
    built_in: [
      'url', 'email', 'ip', 'ipv4', 'ipv6',
      'host', 'hostport', 'semver', 'date', 'rfc3339', 'uuid',
    ],
  };

  const ESCAPE = {
    scope: 'char.escape',
    match: /\\(["\\nrt]|u\{[0-9A-Fa-f]{1,6}\})/,
  };

  return {
    name: 'DCF',
    aliases: ['dcf'],
    keywords: KEYWORDS,
    contains: [
      { scope: 'meta', match: /\/\/@schema\b.*$/ },
      hljs.COMMENT('///', '$', { relevance: 0 }),
      hljs.C_LINE_COMMENT_MODE,
      {
        begin: [/^\s*type\b/, /\s+/, /[A-Za-z_][A-Za-z0-9_]*/],
        beginScope: { 1: 'keyword', 3: 'title.class' },
      },
      {
        scope: 'string',
        begin: '"""',
        end: '"""',
        contains: [ESCAPE],
      },
      {
        scope: 'string',
        begin: '"',
        end: '"',
        contains: [ESCAPE],
      },
      {
        scope: 'string',
        begin: '`',
        end: '`',
      },
      {
        scope: 'number',
        variants: [
          { match: /\b(?:0|[1-9](?:_?[0-9])*)(?:ns|us|ms|s|m|h|d|KiB|MiB|GiB|TiB|KB|MB|GB|TB|B)\b/ },
          { match: /-?0x[0-9A-Fa-f](?:_?[0-9A-Fa-f])*\b/ },
          { match: /-?0o[0-7](?:_?[0-7])*\b/ },
          { match: /-?0b[01](?:_?[01])*\b/ },
          { match: /-?(?:0|[1-9](?:_?[0-9])*)(?:\.[0-9](?:_?[0-9])*(?:[eE][+-]?[0-9](?:_?[0-9])*)?|[eE][+-]?[0-9](?:_?[0-9])*)/ },
          { match: /-?(?:0|[1-9](?:_?[0-9])*)\b/ },
        ],
      },
      {
        match: [/([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*)(\?)?/, /(?=\s*[:={])/],
        scope: { 1: 'attr', 2: 'operator' },
      },
    ],
  };
}
