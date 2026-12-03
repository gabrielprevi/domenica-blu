# Domenica Blu

Site da pizzaria Domenica Blu: pizzas napolitanas artesanais congeladas.

Site estático em um único arquivo (`index.html`, com CSS e JS embutidos), sem build nem dependências.

## Rodar localmente

Na pasta do projeto:

```bash
python -m http.server 5500
```

Depois abra http://localhost:5500.

## Estrutura

- `index.html`: o site completo (estilos no `<style>`, script no final do `<body>`)
- `assets/pizzas/`: fotos recortadas (fundo transparente) dos 7 sabores, usadas no carrossel e no combo
- `assets/hero/`: quadros da animação de rolagem do hero
- `assets/pizzas/`: fotos dos sabores (ver `LEIA-ME.txt` na pasta)
- `hero-pizza.mp4`: vídeo original de onde saíram os quadros do hero
- `Claude outputs/`: imagens de apoio (congelador, forno)
