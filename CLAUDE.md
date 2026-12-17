# Portfólio — Rafael de Oliveira

Instruções para o Claude (Claude Code no VS Code) ler, rodar e continuar este projeto.
Leia este arquivo inteiro antes de editar qualquer coisa.

## O que é

Site de portfólio de **Rafael de Oliveira**, jornalista, assessor de imprensa, redator publicitário, copywriter e psicólogo, em Palmas (TO).
É uma página única, estática, em HTML, CSS e JavaScript puros, **sem framework e sem etapa de build**. Todo o texto é em **português do Brasil**.

Objetivo da página: apresentar o Rafael a recrutadores e clientes, mostrar trabalhos publicados, dar acesso ao currículo em PDF e levar o contato para o WhatsApp.

## Estrutura de arquivos

```
portfolio-rafael-de-oliveira/
├── CLAUDE.md                          ← este arquivo
├── index.html                         ← o site (HTML + CSS + JS num arquivo só)
├── curriculo-rafael-de-oliveira.pdf   ← currículo baixado pelo cartão azul
├── assets/
│   ├── foto-capa.webp                 ← foto recortada (sem fundo) da roda do topo
│   ├── foto-sobre.webp                ← foto recortada com contorno laranja ("Quem sou eu?")
│   ├── capa-revista-maxima.jpg        ← capa da Revista Máxima
│   └── capa-revista-bourbon.jpg       ← capa da revista de Natal do Bourbon Shopping
├── standalone/
│   └── index.html                     ← mesma página com todas as imagens embutidas em base64 (versão publicada no claude.ai)
└── tools/
    └── recortar_foto.py               ← script para recortar o fundo de novas fotos
```

**Edite sempre `index.html` da raiz.** A pasta `standalone/` é só uma cópia de referência da versão publicada; não edite lá. Se precisar gerar uma nova versão de arquivo único, veja "Gerar a versão standalone" abaixo.

## Como rodar

Não há dependências. Qualquer uma destas opções funciona:

```bash
# opção 1: abrir direto no navegador
open index.html            # macOS  (Windows: start index.html)

# opção 2: servidor local (recomendado, simula hospedagem real)
python3 -m http.server 8000      # depois abra http://localhost:8000
# ou
npx serve .
```

A fonte **Archivo** vem do Google Fonts, então precisa de internet para carregar. Sem internet, o navegador usa a fonte do sistema.

## Mapa da página (ordem de cima para baixo)

| Seção | Seletor / id | O que tem |
|---|---|---|
| Topo | `header.hero` | Menu (Trabalhos, Sobre, Currículo, Contato), palavra **"Portfólio"** em 3D girando para cima e para baixo sobre um bloco azulado com filete laranja, linha "Jornalista · Assessor de imprensa", nome **RAFAEL DE OLIVEIRA**, frase e link **"Ver mais ↓"** (rola até `#trabalhos`). |
| Roda giratória | `section.wheel#roda` | Cartões em arco que balançam para os lados. No centro, a foto recortada sobre cartão com degradê azul, com a cabeça "saindo" pela borda de cima. Setas ◀ ▶ trocam o cartão em destaque. Clicar num cartão filtra os trabalhos e rola até eles. Abaixo, o destaque **+8 anos** centralizado. |
| Trabalhos publicados | `section.work#trabalhos` | Título, frase em negrito ("Comunicar bem é entender o público antes de escrever para ele."), abas de filtro e a grade de cartões (`#grid`). |
| Quem sou eu? | `section.about#sobre` | Fundo em degradê azul-claro, foto recortada com contorno laranja e etiqueta "Jornalista e psicólogo", título "Olá! Sou **Rafael** de Oliveira" e texto em duas colunas com trechos em negrito. |
| Experiência profissional | `section.exp#curriculo` | Lista de cargos (cargo em laranja, empresa e período em cinza), Competências (etiquetas pequenas), Formação e, no fim, o cartão azul **"Veja o currículo completo"** que baixa o PDF. |
| Contato | `section.contact#contato` | Fundo escuro, "Tem um projeto? **Vamos conversar.**" (segunda parte em laranja), botão azul **"Clique aqui e fale comigo"** (abre o WhatsApp), e-mail com botão copiar, LinkedIn e rodapé. |

## Onde mudar o conteúdo (dados no JavaScript)

Quase todo o conteúdo dinâmico está em três arrays no `<script>` no fim do `index.html`.

### `const C` — cartões da roda giratória

Ordem atual: Jornalista, Assessor de imprensa, **foto**, Redator publicitário, Copywriter. A foto deve ficar no meio, e `let sel` deve apontar para o índice dela (hoje `sel=2`).

Campos:
- `k`: estilo do cartão: `'w'` (branco), `'w lines'` (branco pautado), `'k'` (grafite), `'r'` (cinza-escuro), `'ph'` (foto).
- `opt`: título do cartão. Use `|` para forçar quebra de linha (ex.: `'Assessor|de imprensa'`). O tamanho da letra se ajusta sozinho à largura do cartão (função `fit()`).
- `sm`: frase curta no pé do cartão, **em primeira pessoa**. Acima de 50 caracteres ela fica menor automaticamente (classe `sm-l`).
- `t` e `p`: título e frase que aparecem embaixo do nome quando o cartão é selecionado.
- `go`: âncora para onde o clique rola (`'#trabalhos'`).
- `f`: filtro aplicado ao clicar (`'ass'`, `'jor'`, `'copy'`, `'rev'`).

### `const W` — cartões de trabalhos publicados

Mantenha em **ordem cronológica, do mais recente para o mais antigo**.

Campos:
- `t`: categoria(s) para os filtros, separadas por espaço (`'ass'`, `'jor'`, `'copy'`, `'rev'`).
- `r`: rótulo pequeno em cima, à esquerda (ex.: `'Mineração'`, `'Redação publicitária'`).
- `d`: data ou detalhe em laranja, à direita (ex.: `'nov 2026'`).
- `h`: título. `p`: descrição.
- `s`: nome do veículo no rodapé ("Ler em …"). `u`: link. **Sem `u`, o cartão não é clicável e mostra a descrição completa**; com `u`, a descrição fica limitada a 2 linhas.
- `cv`: caminho da capa (só revistas, ex.: `'assets/capa-revista-maxima.jpg'`). Cartões com capa ganham a classe `mag`.

Para a grade não ficar com buraco: no desktop são 3 colunas, no tablet 2 e no celular 1. Hoje são 12 cartões (4 linhas de 3).

### `const F` — abas de filtro

Ordem combinada com o Rafael: **Tudo, Assessoria, Blogs e landing pages, Redator, Revistas**. Não existe aba "Campanha": o cartão da Campanha ao Senado fica em Assessoria.

### Textos fixos no HTML

Títulos de seção, texto do "Quem sou eu?", lista de experiência profissional, competências, formação e contatos estão escritos direto no HTML. Procure pelo texto e edite no lugar.

## Identidade visual

Tokens em `:root` no começo do `<style>`:

| Token | Valor | Uso |
|---|---|---|
| `--bg` | `#f2f1ed` | fundo base (claro, levemente quente) |
| `--sky` | `#cfe2f5` | azul-claro do degradê do fundo |
| `--ink` | `#16181b` | texto principal (grafite) |
| `--mute` | `#5d636b` | texto secundário |
| `--red` | `#e85a2c` | laranja de destaque: detalhes, cargos, "Vamos conversar." |
| `--navy` | `#14171b` | fundos escuros (contato) |

Degradês azuis usados em pontos de clique: `linear-gradient(135deg,#0d2f63 0%,#1f6fd6 55%,#7fb4ee 100%)` (cartão do currículo e fundo da foto da roda) e `#1a5fc0 → #2f7fe0` (botão do WhatsApp).

Regras combinadas com o Rafael:
- Laranja é **detalhe**, nunca fundo de botão. O azul indica "onde clicar".
- Fonte principal: **Archivo** (larguras e pesos variáveis). A Courier Prime também é carregada pelo Google Fonts.
- Animações: a roda balança, a palavra "Portfólio" gira e os cartões crescem ou levantam ao passar o mouse, **inclusive os sem link**. O cartão do currículo tem uma retinha animada e um sublinhado que aparece no hover.
- A página deve funcionar bem no celular (testar em ~390px de largura) e nunca ter rolagem horizontal.

## Preferências de texto do Rafael (importante)

- Português do Brasil, linguagem direta e profissional.
- **Não repetir palavras** próximas. Revise antes de entregar.
- **Não inventar** experiências, números, datas ou resultados. Use só o que o Rafael informou. Na dúvida, pergunte.
- Cartões da roda em **primeira pessoa** ("Escrevo…", "Cuido…", "Crio…").
- Copywriter usa linguagem de marketing (conversão, SEO, resultado para o cliente).
- Redator publicitário: "Crio textos para campanhas e marcas" (ele cria **textos** para campanhas, não as campanhas).
- No "Quem sou eu?", o texto começa direto em "Jornalista e assessor de imprensa…" (sem "Sou").

## Dados de contato (já públicos no site)

- WhatsApp: (63) 98512-0651 → `https://wa.me/5563985120651`
- E-mail: raafaeljornalista@gmail.com
- LinkedIn: https://www.linkedin.com/in/rafael-oliveira-374234318

## Fotos

As fotos de `assets/` já estão recortadas. Para trocar ou melhorar uma foto:

```bash
pip install rembg onnxruntime pymatting pillow opencv-python
python tools/recortar_foto.py foto-original.jpg assets/foto-capa.webp 640
```

Use a foto original na maior resolução possível. O script tira o fundo, refina a borda de barba e cabelo e evita halo branco.
A foto do "Quem sou eu?" (`foto-sobre.webp`) também tem um contorno laranja irregular, feito ampliando a máscara do recorte. Se trocar essa foto, recrie o contorno no mesmo estilo.

## Código específico do claude.ai (pode ficar ou sair)

O site foi criado como página publicada no claude.ai. Alguns trechos só fazem efeito lá e não atrapalham fora dele:
- `<meta name="claude:…">` no `<head>`.
- No clique do cartão do currículo, o código tenta `window.claude?.use?.('downloads')`. Fora do claude.ai isso não existe, e o link funciona normalmente (o atributo `download` faz o navegador baixar o PDF).

Se for hospedar em outro lugar, esses trechos podem ser removidos com segurança.

## Publicar o site

Qualquer hospedagem estática serve: GitHub Pages, Netlify (arrastar a pasta) ou Vercel. Envie a pasta inteira (`index.html`, `assets/` e o PDF).

## Gerar a versão standalone (arquivo único)

Para ter um HTML só, com as imagens dentro (necessário para publicar como artifact no claude.ai), troque cada `assets/arquivo` pelo conteúdo em base64:

```bash
python3 - <<'PY'
import base64, re, mimetypes
s = open('index.html', encoding='utf-8').read()
def emb(m):
    p = m.group(1); mt = mimetypes.guess_type(p)[0] or 'image/webp'
    return 'data:%s;base64,%s' % (mt, base64.b64encode(open(p,'rb').read()).decode())
s = re.sub(r"(assets/[\w\-.]+\.(?:webp|jpg|png))", emb, s)
open('standalone/index.html', 'w', encoding='utf-8').write(s)
PY
```

## Checklist antes de entregar qualquer mudança

1. Abrir a página e ver o console do navegador sem erros.
2. Testar em largura de desktop (~1280px) e de celular (~390px).
3. Conferir que a roda gira, as setas funcionam e o clique num cartão filtra os trabalhos.
4. Conferir que cada aba de filtro mostra os cartões certos e que "Tudo" mostra todos.
5. Conferir que a grade de trabalhos não tem buraco.
6. Conferir os links: matérias, PDF do currículo, WhatsApp e LinkedIn.
7. Reler os textos alterados procurando palavras repetidas e erros de português.
