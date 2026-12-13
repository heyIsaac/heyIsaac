# AIZAKI Creative Lab

Estudo de direção para o GitHub de Isaac Andrade · Dezembro de 2026

**Recomendação.** Evoluir o **Laboratório Arcade** que já existe. Káki dá unidade ao perfil. As demonstrações de projeto mostram o trabalho de Design Engineering. O mundo de contribuições vira a descoberta visual depois da galeria, quando a pessoa já entendeu quem é Isaac e o que ele faz.

[Abrir o comparador de direções](./previas.html). As pranchas usam diagramas, arte e dados ilustrativos. A primeira reúne as cinco evoluções. As outras duas dão uma amostra do que mudaria na abertura e na hierarquia. As animações tocam uma vez quando a respectiva arte entra na tela e podem ser pausadas pelo controle no topo. A prévia foi aberta no Chrome em desktop e em 320 px.

## Auditoria do perfil atual

A auditoria partiu do checkout `main` em `27eb2aa`. Os dois READMEs e os dez SVGs coincidem com os blobs públicos. No perfil publicado, em uma viewport de 360 × 800, os seis SVGs carregaram, o banner apresentou movimento, a trajetória abriu com Enter e o link de idioma abriu o README em português. Os cards ficaram lado a lado com cerca de 129 px cada. A verificação de tema e redução de movimento no perfil atual se limitou à inspeção do código. [Perfil público](https://github.com/heyIsaac) · [README público](https://github.com/heyIsaac/heyIsaac/blob/main/README.md).

| Área | O que o perfil já faz | Oportunidade |
| --- | --- | --- |
| Abertura | O banner de 1200 × 460 apresenta um laboratório CRT, e o texto abaixo esclarece atuação, localização e links. O exemplo da tecla Tab conecta design e engenharia. | Dar ao nome um H1 em Markdown e deixar o banner carregar a expressão visual. O texto do banner vem de contornos vetoriais e encolhe junto com a imagem. |
| Galeria | Quatro cards clicáveis em pares de largura de 49%. Molduras CRT e gradientes se repetem. Pulso, estrelas, rota e brilhos dão atmosfera. | Fazer cada card registrar uma transformação do produto. Testar uma coluna visual no mobile e manter nome, pergunta e link como texto nativo. |
| Experiência | Quatro marcos preservam datas e responsabilidades, dentro de um `<details>` fechado. | Exibir a rota profissional no fluxo principal. Escolher uma imagem panorâmica curta de apoio e manter datas, organizações e contribuições como lista visível. |
| Bancada | Quatro grupos de competências e uma frase concreta sobre foco, carregamento e erros. | Usar quatro grupos como compartimentos do inventário. Preservar a descrição de cada grupo em texto e incorporar “Atualmente explorando” à bancada. |
| Káki | Flutua e pisca no hero. No rodapé, corre em um ciclo de 18 segundos e pula a cada segundo. | Três expressões reconhecíveis, um gesto breve por aparição. Guardar a corrida para uma revelação opcional na fase bônus. |
| Atividade | `.github/workflows/cobrinha.yml` gera duas cobrinhas, claro e escuro, via Platane e publica na branch `output`. O workflow dispara à meia-noite UTC, manualmente e em pushes na `main`. Nenhum README referencia sua saída. | Trocar a geração na etapa de atividade, após validar o novo mapa. Preservar o calendário nativo como fonte consultável. |
| Manutenção e idiomas | Os dez SVGs são XML bem formado, autocontidos, com `viewBox`, `role`, `title`, animações CSS e regra de redução de movimento. Os quatro cards duplicam cenas para EN/PT. Terrain tem 503 paths e cerca de 86 kB por idioma. O rodapé repete 475 retângulos. O alt do hero em PT ainda está em inglês. | Extrair cenas, sprites, padrões e animações compartilhados. Simplificar a geometria onde a aparência permitir. Localizar alts e manter links, ordem e fatos sincronizados. |

Os arquivos atuais trazem cerca de 381 kB de SVG no total. O README em inglês referencia 236 kB e o em português, 240 kB, antes de compressão e cache. O maior retorno inicial vem de reduzir a geometria repetitiva de Terrain e do rodapé e de mover texto pequeno para Markdown.

## Benchmark visual

| Referência | O que observar e levar para o perfil |
| --- | --- |
| **Awwwards & Landing Love** | O portfólio de Bruno Simon indica zonas com trilhas, letreiros e pontos de referência. A edição atual inspira os marcos de carreira e a fase bônus. O registro da premiação de 2019 e a análise da versão de 2025 foram consultados por fontes alternativas devido ao bloqueio direto da ficha da Awwwards. [Hall da Awwwards](https://awwwards-2020.tubikstudio.com/hall-of-fame/) · [Portfólio](https://bruno-simon.com/) · [Clipes na Landing Love](https://www.landing.love/sites/bruno-simon-2/) |
| **21st.dev** | Orbiting Circles concentra o movimento em um objeto. Para Órbita, uma única transição de check-in para radar cria foco dentro de uma área pequena. [Orbiting Circles](https://dev.21st.dev/%40dillionverma/components/orbiting-circles) |
| **HorizonX** | A máscara fosfórica e a varredura do CRT ganham sentido dentro do vidro. Reservar a textura para a tela de Káki e dar superfícies sólidas aos textos e dados. [Retro CRT Effects](https://horizonx.so/collections/retro-crt-effects) |
| **Curated Design** | As cenas de Jorge Martínez ganham contraste em uma interface contida. Manter fundo imersivo dentro dos SVGs e deixar títulos e descrições respirarem no Markdown. [Jorge Martínez](https://curated.design/sites/s/261266/) |
| **Hoverstat.es** | Soft Labor usa desfoque e foco tipográfico. Andrew Trousdale combina conexões visuais com um índice textual. No perfil, a rota gráfica pode acompanhar uma lista cronológica sempre legível. [Hoverstat.es](https://www.hoverstat.es/) · [Andrew Trousdale](https://andrewtrousdale.com/) |
| **Godly / Recent** | A Recent documenta a sucessão da Godly. A coleção de vídeos de lançamento serve para estudar ritmo. Cada card pode ter abertura, uma transformação e quadro final. [Sobre a Recent](https://recent.design/info) · [Launch Videos](https://recent.design/launch-videos) |
| **Siteinspire** | O portfólio de Dylan Blaty, catalogado em dezembro de 2026, oferece um contraponto de curadoria editorial para a galeria. A organização da página pode ser sóbria mesmo quando a arte usa cores intensas. [Dylan Blaty](https://www.siteinspire.com/website/13699-dylan-blaty) |
| **Realtime Colors** | Aplicar a paleta sobre superfícies e texto reais, incluindo entorno claro e escuro. Medir contraste dos pares efetivamente usados em títulos, links e legendas. [Realtime Colors](https://www.realtimecolors.com/) |

**Demonstração de produto.** Emil Kowalski usa estados concretos para explicar o comportamento de um componente. Rauno Freiberg descreve como ritmo e feedback orientam uma interação. Tomo Oyamada explora terminal, voxels e descoberta no portfólio, reconhecido com Special Kudos em 2026. Esses exemplos sugerem um perfil com movimento localizado e uma recompensa opcional depois dos projetos. [Building a Toast Component](https://emilkowal.ski/ui/building-a-toast-component) · [Interaction Design](https://rauno.me/craft/interaction-design) · [CSS Design Awards](https://www.cssdesignawards.com/sites/portfolio/49595/).

**README em movimento.** Snake e Pacman demonstram geração de SVG agendada e versões de tema. Skyline e Monkey Civilization demonstram como dados viram paisagem, e a curadoria de perfis mostra a abundância de terminais e cards de métricas. A autoria do AIZAKI virá da relação entre sprite, biomas e calendário legível. [Platane/snk](https://github.com/Platane/snk) · [Pacman Contribution Graph](https://github.com/abozanona/pacman-contribution-graph) · [Skyline](https://github.com/pinkpixel-dev/skyline) · [Monkey Civilization](https://github.com/jihoo12/monkeys) · [Awesome GitHub Profile README](https://github.com/abhisheknaiidu/awesome-github-profile-readme).

## Três direções criativas

### A · Laboratório Arcade

**Conceito e jornada.** Um laboratório de experimentos onde Isaac mostra o que desenha e como faz funcionar. Káki recebe a visita. A primeira escolha é abrir um projeto. Inventário, mapa de carreira e mundo pixel completam o perfil. A fase bônus reúne Káki, Linux e o encerramento.

**Identidade.** Preto berinjela `#171027`, base violeta `#251743`, lavanda `#C6ADFF`, fósforo lima `#D0FF77` e papel quente `#FFF2DA`. Archivo Black ou peso equivalente nos títulos de arte, IBM Plex Mono nas legendas curtas e fonte nativa do GitHub na leitura. Káki mantém carcaça creme e traços largos. Cards ganham uma cor e uma gramática próprias dentro do sistema.

**Movimento e entrega.** Sorriso e piscada no hero, atenção na bancada, salto na fase bônus. Cada demonstração mostra uma mudança em até quatro segundos e repousa em uma imagem que explica o resultado. Uma ação gera o mapa, os demais SVGs podem ser versionados diretamente. [HorizonX](https://horizonx.so/collections/retro-crt-effects) · [Emil Kowalski](https://emilkowal.ski/ui/building-a-toast-component).

**Diferencial.** Preserva os sinais mais reconhecíveis do perfil e põe evidência de design e implementação na visita inicial. A atenção principal está em evitar que todos os módulos repitam o mesmo CRT e compitam pelo mesmo movimento.

### B · Atlas do Káki

**Conceito e jornada.** Um mapa que situa a trajetória e os projetos antes de entrar em cada um. O mundo ocupa a abertura. Quatro marcos cronológicos levam aos capítulos, o inventário vira equipamento de campo, e Káki aparece como guia de expedição.

**Identidade.** Verde escuro `#253123`, musgo `#516C3E`, erva `#90A361`, pergaminho `#E4DDAD` e amarelo `#F7DD8B`. Instrument Serif nos títulos de arte e Space Mono para coordenadas e datas. Sprites em grade e trilhas segmentadas. Uma legenda distingue a rota de carreira das células diárias de contribuição.

**Movimento e entrega.** Káki avança alguns pixels até o primeiro marco. O calendário muda com os dados a cada geração. Pontos desenhados no SVG acompanham links e listas em Markdown. [Bruno Simon](https://bruno-simon.com/) · [Andrew Trousdale](https://andrewtrousdale.com/) · [Skyline](https://github.com/pinkpixel-dev/skyline).

**Diferencial.** Faz o mapa ser a peça mais autoral do perfil. A abertura cartográfica precisa de rótulos grandes e de uma apresentação profissional em texto logo ao lado na composição editorial do README.

### C · Arquivo de Protótipos

**Conceito e jornada.** Um caderno de trabalho aberto em um experimento. Os projetos aparecem como pares de problema e transformação. A bancada vira índice de métodos, a trajetória entra como notas datadas e o calendário vira uma pequena estampa de pixels. Káki deixa marcas à margem e encerra a visita.

**Identidade.** Papel `#F4EEE5`, tinta `#211E1D`, carmim `#A12F25`, fundo de desenho `#ECE0CF` e dourado `#E7AC63`. Instrument Serif ou Georgia para títulos, IBM Plex Mono para materiais e anotações. Ilustração com linhas, recortes e vistas técnicas.

**Movimento e entrega.** Um traço vira relevo no cartão Terrain. Guias e traços se revelam uma vez. Uma imagem por projeto com o texto abaixo simplifica a leitura em telas estreitas. [Dylan Blaty](https://www.siteinspire.com/website/13699-dylan-blaty) · [Curated Design](https://curated.design/sites/s/261266/) · [Interaction Design](https://rauno.me/craft/interaction-design).

**Diferencial.** Dá mais espaço para mostrar o raciocínio por trás dos projetos e oferece a leitura mobile mais direta. Káki e o jogo assumem papel secundário.

## Recorte de projetos e seções

A listagem pública do perfil mostrava 48 repositórios, contando forks. Os READMEs dos candidatos guiaram o recorte abaixo. Conservar os quatro projetos atuais, com cada card explicando uma ação distinta. Confirmar créditos e participação individual antes de detalhar autoria. [Repositórios públicos de Isaac](https://github.com/heyIsaac?tab=repositories).

| Projeto | Demonstração ilustrativa | Fonte |
| --- | --- | --- |
| **ANOMALY** | Posicionar um preço na régua de quartis e exibir que ficou acima da faixa. A comparação abre uma investigação. O link Vercel consta no README atual e deve ser retestado antes de ganhar destaque. | [Repositório e documentação](https://github.com/heyIsaac/Anomaly/blob/main/README.md) |
| **Órbita** | Um check-in de voz ou texto entra no diário e aparece no radar das dimensões de bem-estar. | [Repositório e documentação](https://github.com/heyIsaac/Orbita/blob/main/README.md) |
| **Guia Flui** | Selecionar dois pontos de recarga e mostrar os atributos lado a lado. O repositório cita um APK de prévia cuja disponibilidade não foi verificada. | [Repositório e documentação](https://github.com/heyIsaac/Guia-Flui/blob/main/README.md) |
| **Terrain 3D** | Um traço 2D vira uma malha de relevo 3D. | [Repositório e documentação](https://github.com/heyIsaac/cpp-terrain-project/blob/main/README.md) |

Manter **Super Brasil Telessaúde** como marco profissional com descrição autorizada. Levar **myDotfiles** para a fase bônus. **Farol** é uma opção futura se houver prova visual pública e clareza sobre a autoria. Integrar “Atualmente explorando” à bancada e contato junto à apresentação e ao encerramento. “Além do código”, fase secreta e rodapé cabem no mesmo bloco. [myDotfiles](https://github.com/heyIsaac/myDotfiles/blob/main/README.md) · [Farol](https://github.com/heyIsaac/Farol/blob/main/README.md).

## Viabilidade no GitHub

| Recurso | Caminho proposto e limite |
| --- | --- |
| Composição | Markdown com headings, links, lista cronológica, imagens relativas e `<details>` para extras. O GitHub sanitiza HTML, scripts e estilos da página. As pranchas locais usam CSS próprio, portanto a composição final será montada em blocos compatíveis com o GitHub. [Markdown do GitHub](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) · [GitHub Markup](https://github.com/github/markup#github-markup) |
| Animação | CSS `@keyframes` dentro do SVG autocontido é a primeira escolha. SVG em contexto de imagem tem restrições a scripts e recursos externos. SMIL serve como alternativa para casos pontuais, com estado estático explícito. GIF cabe em captura de produto, mas precisa de versão estática se usado com redução de movimento. Evitar depender de hover, clique interno ou fonte externa. [SVG como imagem](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/SVG_as_an_image) · [Restrições do SVG](https://www.w3.org/TR/svg-integration/#secure-animated-mode) |
| Temas e acesso | `<picture>` pode despachar arte por tema e largura, com `<img>` de fallback. Validar tema explícito do GitHub versus tema do sistema, inclusive se divergirem. Alts em EN/PT, legenda em Markdown e nenhum texto crítico só na arte. Usar quadros legíveis com `prefers-reduced-motion` e limitar o autoplay não essencial sem controle a cinco segundos. [Temas para imagens no GitHub](https://github.blog/changelog/2022-05-19-specify-theme-context-for-images-in-markdown-beta/) · [WCAG 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) |
| Calendário | Consultar `user(login).contributionsCollection(from,to).contributionCalendar` com `date`, `weekday`, `contributionLevel` e `contributionCount`. Respeitar visibilidade e datas retornadas. Uma célula por dia, cinco níveis com forma e cor, colunas por semana, dias vazios mantidos, período e legenda visíveis. Uma vista de 53 semanas deixa menos de seis pixels por semana em tela estreita. Usar resumo curto junto à imagem ou uma janela recente explicitamente rotulada e link para o calendário nativo. [Schema GraphQL](https://docs.github.com/en/graphql/reference/users#contributioncalendarday) · [Visibilidade e datas de atividade](https://docs.github.com/en/account-and-profile/concepts/contributions-on-your-profile) |
| Geração | Workflow semanal em minuto fora do início da hora e disparo manual. Começar validando a consulta pública com `GITHUB_TOKEN`. Restringir escrita ao job que publica, serializar disparos, publicar só SVG completo e válido e preservar a última geração em caso de erro. Usar autor bot e só versionar se houver mudança nos dados ou no desenho. Jobs agendados podem atrasar e ser desativados após inatividade. [Autenticação GraphQL](https://docs.github.com/en/graphql/guides/forming-calls-with-graphql#authenticating-with-graphql) · [Token do Actions](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token) · [Agendamento do Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) |

Antes de publicar a evolução, conferir a prévia no renderizador do próprio GitHub em 320/390 px e desktop, temas claro e escuro, estados normal e reduzido, foco de teclado, imagens ausentes, links e `<details>`. Em caso de dúvida sobre sanitização, usar o endpoint de Markdown com fonte pública e contexto GFM como teste complementar. Verificar o perfil publicado e o README da branch separadamente. [API de Markdown](https://docs.github.com/en/rest/markdown/markdown#render-a-markdown-document).

## Arquitetura proposta

```text
README.md / README-BR.md
assets/aizaki/
  src/          tokens, sprites do Káki e cenas compartilhadas
  generated/    SVGs finais para os READMEs, com variantes quando necessárias
content/profile/
  en.json       textos localizados das artes
  pt-BR.json
scripts/profile/
  render.mjs    renderização local a partir das fontes
  activity.mjs  consulta e transformação do calendário
  verify.mjs    paridade, validação de arte e consistência de dados
.github/workflows/
  profile-activity.yml
docs/
  evolucao.md
  previas.html
```

Começar com os dois READMEs editáveis e componentes das artes compartilhados. Adotar geração para o que efetivamente duplica dados e cenas. Usar uma amostra de calendário determinística nos testes e manter a consulta autenticada fora do renderizador.

## Roadmap após a escolha

1. **Prova técnica e composição.** Fazer um SVG pequeno com Káki e um card de ANOMALY. Conferir a entrega pelo GitHub, o formato das imagens em mobile, o quadro sem movimento e o ambiente claro/escuro.
2. **Identidade e galeria.** Fechar paleta e tipografia. Criar estados de Káki e os quatro microdemos. Revisar créditos, links e alts bilíngues. Abrir a galeria com ANOMALY.
3. **Bancada e trajetória.** Montar inventário em quatro categorias e uma rota profissional de quatro etapas. Confirmar datas e nível de detalhe permitido. Integrar estudos atuais à bancada.
4. **Mundo de contribuições.** Construir tiles com uma amostra, validar correspondência entre dias e intensidade e adicionar coleta real. Migrar a publicação somente depois de validar o workflow manual e confirmar que a saída anterior sobrevive a falhas.
5. **Acabamento e publicação.** Revisar as duas versões no GitHub em vários tamanhos e leitores. Verificar pesos e legibilidade. Publicar depois da revisão da direção e do conteúdo.
