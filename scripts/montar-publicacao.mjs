#!/usr/bin/env node
// Monta a pasta dist/ só com o que vai para o ar.
// Material de trabalho (vídeos originais, zip, README, scripts) fica de fora e não fica público.
//
// Uso:  npm run build   (depois publique o conteúdo de dist/)
// Cloudflare Pages: comando de build "npm run build", pasta de saída "dist".
// HostGator: envie o conteúdo de dist/ para public_html.

import { cpSync, rmSync, mkdirSync, existsSync, readdirSync, statSync } from 'node:fs';
import { join, dirname, basename } from 'node:path';
import { fileURLToPath } from 'node:url';

const raiz = join(dirname(fileURLToPath(import.meta.url)), '..');
const dist = join(raiz, 'dist');

// Lista do que é publicado. Arquivo novo do site? Inclua aqui.
const PUBLICAR = [
  'index.html',
  '404.html',
  'politica-de-privacidade.html',
  'termos-de-uso.html',
  'trocas-e-reembolsos.html',
  'robots.txt',
  'sitemap.xml',
  '_headers',
  '.htaccess',
  'favicon.svg',
  'favicon-32.png',
  'apple-touch-icon.png',
  'assets',
];
const IGNORAR = new Set(['LEIA-ME.txt', '.DS_Store', 'Thumbs.db', 'desktop.ini']);

rmSync(dist, { recursive: true, force: true });
mkdirSync(dist);

const faltando = [];
for (const item of PUBLICAR) {
  const origem = join(raiz, item);
  if (!existsSync(origem)) { faltando.push(item); continue; }
  cpSync(origem, join(dist, item), { recursive: true, filter: (p) => !IGNORAR.has(basename(p)) });
}
if (faltando.length) {
  console.error('Faltam arquivos que deveriam ser publicados: ' + faltando.join(', '));
  process.exit(1);
}

function tamanho(p) {
  const s = statSync(p);
  return s.isDirectory() ? readdirSync(p).reduce((t, f) => t + tamanho(join(p, f)), 0) : s.size;
}
console.log(`dist/ pronta: ${(tamanho(dist) / 1024 / 1024).toFixed(1)} MB para publicar.`);
