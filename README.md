# Domenica Blu

Site da pizzaria Domenica Blu: pizzas napolitanas artesanais congeladas.

Site estático (`index.html`, com CSS e JS embutidos). Os pedidos ainda são feitos na loja da Anota AI.

## Rodar localmente

Na pasta do projeto:

```bash
python3 -m http.server 5500
```

Depois abra http://localhost:5500.

## Publicar

```bash
npm run build
```

Monta a pasta `dist/` só com o que vai para o ar (site, páginas legais, imagens, fontes e arquivos de segurança). Os vídeos originais, o zip e este README ficam de fora e não ficam públicos.

- Cloudflare Pages: comando de build `npm run build`, pasta de saída `dist`.
- HostGator: envie o conteúdo de `dist/` para `public_html`.

Arquivo novo que deve ir para o ar? Inclua na lista `PUBLICAR` em `scripts/montar-publicacao.mjs`.

## Estrutura

- `index.html`: o site completo (estilos no `<style>`, script no final do `<body>`)
- `assets/hero/`: quadros da animação de rolagem do hero
- `assets/pizzas/`: fotos recortadas (fundo transparente) dos 7 sabores, usadas no carrossel e no combo
- `assets/fonts/`: Fraunces e Manrope, hospedadas no próprio site
- `assets/og-image.jpg`: imagem que aparece ao compartilhar o link (1200×630)
- `assets/legal.css`: estilo das páginas legais
- `politica-de-privacidade.html`, `termos-de-uso.html`, `trocas-e-reembolsos.html`: páginas legais
- `404.html`, `robots.txt`, `sitemap.xml`, `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`
- `_headers` (Cloudflare Pages) e `.htaccess` (Apache/HostGator): cabeçalhos de segurança e cache
- `scripts/montar-publicacao.mjs`: monta a pasta `dist/`
- `hero-congelador-forno.mp4` e `hero-pizza.mp4`: vídeos originais (não vão para o ar)
- `Claude outputs/`: imagens de apoio (fora do git)

## Domínio

As tags de prévia (`og:image`, `og:url`, `canonical`), o `robots.txt` e o `sitemap.xml` usam `https://domenicablu.com.br`. Se o site for para outro domínio, troque nesses lugares.

## Pendências com o cliente

- [ ] Razão social, CNPJ, endereço e e-mail no rodapé e nas 3 páginas legais (procure por `pendente` e `provisorio`)
- [ ] Nas páginas legais: prazo de cancelamento, prazo do reembolso por Pix, horário de atendimento, forno e temperatura, tempo máximo fora do freezer
- [ ] Revisão das 3 páginas legais por um advogado
- [ ] WhatsApp real, área de entrega e texto de eventos (cards provisórios)
- [ ] Confirmar os ingredientes da Domenica Blu e os alérgenos de cada sabor
- [ ] Confirmar "250 °C" e "8 min" e os selos "Mais pedida"
