"""Pygments lexers for Dyn and DCF.

Suitable for upstream submission to pygments/pygments (pygments/lexers/dyn.py)
or local registration as a Pygments entry point for MkDocs, Sphinx, and minted.
"""

import re

from pygments.lexer import RegexLexer, bygroups, words
from pygments.token import (
    Comment,
    Keyword,
    Name,
    Number,
    Operator,
    Punctuation,
    String,
    Whitespace,
)

__all__ = ['DynLexer', 'DcfLexer']


class DynLexer(RegexLexer):
    """Lexer for the Dyn systems programming language."""

    name = 'Dyn'
    url = 'https://17robots.github.io/dyn/'
    aliases = ['dyn']
    filenames = ['*.dyn']
    mimetypes = ['text/x-dyn']
    version_added = ''

    KEYWORDS = (
        'align', 'break', 'case', 'catch', 'const', 'continue', 'defer',
        'distinct', 'else', 'enum', 'errdefer', 'export', 'extern', 'fail',
        'fn', 'for', 'if', 'in', 'nocopy', 'packed', 'pub', 'region', 'return',
        'struct', 'thread_local', 'try', 'type', 'union', 'use',
    )

    PRIMITIVE_TYPES = (
        'any', 'bool', 'cstr',
        'f16', 'f32', 'f64', 'f32x2', 'f32x3', 'f32x4', 'f32x8', 'f64x2', 'f64x3', 'f64x4',
        'i8', 'i16', 'i32', 'i64', 'i128', 'isize',
        'i8x16', 'i16x8', 'i32x2', 'i32x3', 'i32x4', 'i32x8', 'i64x2',
        'u8', 'u16', 'u32', 'u64', 'u128', 'usize',
        'u8x4', 'u8x16', 'u16x8', 'u32x2', 'u32x3', 'u32x4', 'u32x8', 'u64x2',
        'rawptr', 'str',
    )

    tokens = {
        'root': [
            (r'\A#!.*$', Comment.Hashbang),
            (r'\s+', Whitespace),
            (r'///.*$', Comment.Special),
            (r'//.*$', Comment.Single),
            (r'/\*', Comment.Multiline, 'comment'),
            (r'`[^`]*`', String.Backtick),
            (r'"', String.Double, 'string'),
            (r"'(?:[^'\\]|\\(?:[nrt0\\\"']|x[0-9A-Fa-f]{2}|u\{[0-9A-Fa-f]{1,6}\}))+'", String.Char),
            (r'\b(fn)(\s+)([A-Za-z_][A-Za-z0-9_]*)', bygroups(Keyword.Declaration, Whitespace, Name.Function)),
            (r'\b(struct|union|enum|type)(\s+)([A-Za-z_][A-Za-z0-9_]*)', bygroups(Keyword.Declaration, Whitespace, Name.Class)),
            (words(KEYWORDS, prefix=r'\b', suffix=r'\b'), Keyword),
            (words(('true', 'false', 'nil'), prefix=r'\b', suffix=r'\b'), Keyword.Constant),
            (words(PRIMITIVE_TYPES, prefix=r'\b', suffix=r'\b'), Keyword.Type),
            (r'\bmap(?=\[)', Keyword.Type),
            (r'#[A-Za-z_][A-Za-z0-9_]*', Name.Builtin),
            (r'\b0[xX][0-9a-fA-F_]+\b', Number.Hex),
            (r'\b0[bB][01_]+\b', Number.Bin),
            (r'\b0[oO][0-7_]+\b', Number.Oct),
            (r'\b[0-9][0-9_]*\.[0-9_]+(?:[eE][+-]?[0-9_]+)?\b', Number.Float),
            (r'\b[0-9][0-9_]*[eE][+-]?[0-9_]+\b', Number.Float),
            (r'\b[0-9][0-9_]*\b', Number.Integer),
            (r'(?<![A-Za-z0-9_)\]])\.[A-Za-z_][A-Za-z0-9_]*\b', Name.Constant),
            (r'[A-Za-z_][A-Za-z0-9_]*(?=(?:<[^<>\n]+>)?\s*\()', Name.Function),
            (r'[A-Za-z_][A-Za-z0-9_]*', Name),
            (r':=|=>|\.\.=|\.\.\.|\.\.|\.\*|<<=|>>=|<<|>>|==|!=|<=|>=|&&|\|\||[+\-*/%&|^]=|[+\-*/%&|^~!<>?=]', Operator),
            (r'[{}()\[\],.;:]', Punctuation),
        ],
        'comment': [
            (r'/\*', Comment.Multiline, '#push'),
            (r'\*/', Comment.Multiline, '#pop'),
            (r'[^/*]+', Comment.Multiline),
            (r'[/*]', Comment.Multiline),
        ],
        'string': [
            (r'\\(?:[nrt0\\"\']|x[0-9A-Fa-f]{2}|u\{[0-9A-Fa-f]{1,6}\})', String.Escape),
            (r'"', String.Double, '#pop'),
            (r'[^\\"]+', String.Double),
            (r'\\', String.Double),
        ],
    }


class DcfLexer(RegexLexer):
    """Lexer for DCF (Dyn Configuration Format) data and schema files."""

    name = 'DCF'
    url = 'https://github.com/17robots/dcf'
    aliases = ['dcf']
    filenames = ['*.dcf']
    mimetypes = ['text/x-dcf']
    version_added = ''
    flags = re.MULTILINE

    SCHEMA_TYPES = (
        'string', 'bool', 'int',
        'i8', 'i16', 'i32', 'i64', 'isize',
        'u8', 'u16', 'u32', 'u64', 'usize',
        'float', 'f32', 'f64',
        'duration', 'size',
    )

    FORMATS = (
        'url', 'email', 'ip', 'ipv4', 'ipv6',
        'host', 'hostport', 'semver', 'date', 'rfc3339', 'uuid',
    )

    tokens = {
        'root': [
            (r'\s+', Whitespace),
            (r'//@schema\b.*$', Comment.Preproc),
            (r'///.*$', Comment.Special),
            (r'//.*$', Comment.Single),
            (r'^(\s*)(type)(\s+)([A-Za-z_][A-Za-z0-9_]*)(\s*)(=)',
             bygroups(Whitespace, Keyword.Declaration, Whitespace, Name.Class, Whitespace, Operator)),
            (r'"""', String.Doc, 'triple_string'),
            (r'"', String.Double, 'string'),
            (r'`[^`]*`', String.Backtick),
            (words(('true', 'false'), prefix=r'\b', suffix=r'\b'), Keyword.Constant),
            (r'\b(?:0|[1-9](?:_?[0-9])*)(?:ns|us|ms|s|m|h|d|KiB|MiB|GiB|TiB|KB|MB|GB|TB|B)\b', Number),
            (r'-?0x[0-9A-Fa-f](?:_?[0-9A-Fa-f])*\b', Number.Hex),
            (r'-?0o[0-7](?:_?[0-7])*\b', Number.Oct),
            (r'-?0b[01](?:_?[01])*\b', Number.Bin),
            (r'-?(?:0|[1-9](?:_?[0-9])*)(?:\.[0-9](?:_?[0-9])*(?:[eE][+-]?[0-9](?:_?[0-9])*)?|[eE][+-]?[0-9](?:_?[0-9])*)', Number.Float),
            (r'-?(?:0|[1-9](?:_?[0-9])*)\b', Number.Integer),
            (r'\b(format)(\s+)(' + '|'.join(FORMATS) + r')\b', bygroups(Keyword, Whitespace, Name.Builtin)),
            (words(('map', 'min', 'max', 'format'), prefix=r'\b', suffix=r'\b'), Keyword),
            (words(SCHEMA_TYPES, prefix=r'\b', suffix=r'\b'), Keyword.Type),
            (r'([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*)(\?)?(?=\s*[:={])',
             bygroups(Name.Attribute, Operator)),
            (r'[A-Za-z_][A-Za-z0-9_]*', Name),
            (r'[=:|?]', Operator),
            (r'[{}[\],]', Punctuation),
        ],
        'triple_string': [
            (r'\\(?:["\\nrt]|u\{[0-9A-Fa-f]{1,6}\})', String.Escape),
            (r'"""', String.Doc, '#pop'),
            (r'[^\\"]+', String.Doc),
            (r'[\\"]', String.Doc),
        ],
        'string': [
            (r'\\(?:["\\nrt]|u\{[0-9A-Fa-f]{1,6}\})', String.Escape),
            (r'"', String.Double, '#pop'),
            (r'[^\\"]+', String.Double),
            (r'\\', String.Double),
        ],
    }
