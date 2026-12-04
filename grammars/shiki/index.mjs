// Shiki / TextMate language definitions for Dyn and DCF.
// Usage with Shiki:
//   import { createHighlighter } from 'shiki';
//   import { languages } from './grammars/shiki/index.mjs';
//   const highlighter = await createHighlighter({ themes: ['github-dark'], langs: [...languages] });

import { readFileSync } from 'node:fs';

function loadGrammar(relativePath) {
  return JSON.parse(readFileSync(new URL(relativePath, import.meta.url), 'utf8'));
}

export const dynLanguage = {
  ...loadGrammar('../../vscode/syntaxes/dyn.tmLanguage.json'),
  id: 'dyn',
  name: 'dyn',
  displayName: 'Dyn',
  aliases: ['dyn'],
};

export const dcfLanguage = {
  ...loadGrammar('../../vscode/syntaxes/dcf.tmLanguage.json'),
  id: 'dcf',
  name: 'dcf',
  displayName: 'DCF',
  aliases: ['dcf'],
};

export const languages = [dynLanguage, dcfLanguage];
export default languages;
