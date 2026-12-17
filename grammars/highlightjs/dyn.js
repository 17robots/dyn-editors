/*
Language: Dyn
Description: Small systems programming language with explicit memory and arenas.
Website: https://17robots.github.io/dyn/
Category: system
*/

export default function dyn(hljs) {
  const KEYWORDS = {
    keyword: [
      'align',
      'break',
      'case',
      'catch',
      'const',
      'continue',
      'defer',
      'distinct',
      'else',
      'enum',
      'errdefer',
      'export',
      'extern',
      'fail',
      'fn',
      'for',
      'if',
      'in',
      'nocopy',
      'packed',
      'pub',
      'region',
      'return',
      'struct',
      'thread_local',
      'try',
      'type',
      'union',
      'use',
    ],
    literal: [
      'true',
      'false',
      'nil',
    ],
    type: [
      'any',
      'bool',
      'cstr',
      'f16', 'f32', 'f64',
      'f32x2', 'f32x3', 'f32x4', 'f32x8', 'f64x2', 'f64x3', 'f64x4',
      'i8', 'i16', 'i32', 'i64', 'i128', 'isize',
      'i8x16', 'i16x8', 'i32x2', 'i32x3', 'i32x4', 'i32x8', 'i64x2',
      'map',
      'u8', 'u16', 'u32', 'u64', 'u128', 'usize',
      'u8x4', 'u8x16', 'u16x8', 'u32x2', 'u32x3', 'u32x4', 'u32x8', 'u64x2',
      'rawptr', 'str',
    ],
  };

  const CHAR_ESCAPE = {
    scope: 'char.escape',
    match: /\\([nrt0\\"']|x[0-9A-Fa-f]{2}|u\{[0-9A-Fa-f]{1,6}\})/,
  };

  const BLOCK_COMMENT = hljs.COMMENT('/\\*', '\\*/', {
    contains: ['self'],
  });

  const NUMBERS = {
    scope: 'number',
    variants: [
      { match: /\b0[xX][0-9a-fA-F][0-9a-fA-F_]*\b/ },
      { match: /\b0[bB][01][01_]*\b/ },
      { match: /\b0[oO][0-7][0-7_]*\b/ },
      { match: /\b[0-9][0-9_]*(?:\.[0-9_]+)?(?:[eE][+-]?[0-9_]+)?\b/ },
    ],
  };

  const BUILTIN = {
    scope: 'built_in',
    match: /#[A-Za-z_][A-Za-z0-9_]*/,
  };

  const ENUM_VARIANT = {
    scope: 'symbol',
    match: /(?<![A-Za-z0-9_)\]])\.[A-Za-z_][A-Za-z0-9_]*\b/,
  };

  const FUNCTION_DECL = {
    begin: [/\bfn\b/, /\s+/, /[A-Za-z_][A-Za-z0-9_]*/],
    beginScope: {
      1: 'keyword',
      3: 'title.function',
    },
  };

  const TYPE_DECL = {
    begin: [/\b(?:struct|union|enum|type)\b/, /\s+/, /[A-Za-z_][A-Za-z0-9_]*/],
    beginScope: {
      1: 'keyword',
      3: 'title.class',
    },
  };

  const FUNCTION_CALL = {
    match: [/\b[A-Za-z_][A-Za-z0-9_]*/, /(?=(?:<[^<>\n]+>)?\s*\()/],
    scope: { 1: 'title.function.invoke' },
  };

  return {
    name: 'Dyn',
    aliases: ['dyn'],
    keywords: KEYWORDS,
    contains: [
      { scope: 'meta', match: /^#!.*$/ },
      hljs.COMMENT('///', '$', { relevance: 0 }),
      hljs.C_LINE_COMMENT_MODE,
      BLOCK_COMMENT,
      {
        scope: 'string',
        begin: '"',
        end: '"',
        contains: [CHAR_ESCAPE],
      },
      {
        scope: 'string',
        begin: '`',
        end: '`',
      },
      {
        scope: 'string',
        begin: "'",
        end: "'",
        contains: [CHAR_ESCAPE],
      },
      FUNCTION_DECL,
      TYPE_DECL,
      BUILTIN,
      NUMBERS,
      ENUM_VARIANT,
      FUNCTION_CALL,
    ],
  };
}
