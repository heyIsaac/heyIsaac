# AIZAKI Creative Lab

Este repositório apresenta Isaac Lima de Andrade (Isaac Andrade, Aizaki) no GitHub. Isaac atua como Product Designer na ilegra e trabalha entre Product Design, UX Engineering e desenvolvimento front-end. O perfil deve demonstrar essas competências na própria experiência. Portfólio público em https://aizaki.space.

## Escopo e conteúdo

- `README.md` é o perfil público em inglês. `README-BR.md` é a versão em português brasileiro. Preserve paridade de navegação, fatos, projetos, links e alternativas textuais com redação natural em cada idioma.
- `assets/aizaki/` contém a identidade visual atual. Káki é um monitor retrô com orelhas de gato. Preserve sua silhueta e trate expressões e poses como parte da identidade.
- Dê precedência à identidade de Isaac, às decisões de projeto e às demonstrações de uso. O visual pode combinar arcade, retrofuturismo, pixel art e composição editorial. Use referências para identificar soluções, com desenho e código autorais.
- Verifique afirmações, tecnologias e destinos nos projetos públicos. Use somente informações profissionais autorizadas. O perfil pode mencionar atuação e responsabilidades públicas sem expor telas, dados ou resultados confidenciais.
- Isaac escolheu o Laboratório Arcade. Consulte `docs/evolucao.md` e `docs/previas.html` para o histórico das propostas. As duas versões do perfil compartilham as artes em `assets/aizaki/`.
- Mantenha as quatro capas localizadas em duas fileiras de dois projetos, com largura de 49% por capa, como na versão original. As demonstrações ampliadas ficam abertas logo abaixo das capas, sem blocos expansíveis, cada uma com um parágrafo em primeira pessoa. O texto corre em prosa, sem títulos de seção. As animações se repetem em loop e respeitam a preferência por movimento reduzido.

## GitHub e acessibilidade

- Use Markdown para papel profissional, conteúdo essencial, títulos, datas e links de ação. Use SVG autocontido em `<img>` para arte. Mantenha uma composição legível quando imagens ou movimento estiverem indisponíveis.
- Planeje a leitura em telas estreitas, descrições alternativas localizadas, contraste em tema claro e escuro e alternativa estática para `prefers-reduced-motion`. Toda imagem animada deve ter um quadro significativo sem movimento.
- O workflow `.github/workflows/profile-activity.yml` atualiza a orla e a bancada quatro vezes por dia, no horário de Fortaleza. Execute `python -B scripts/activity.py` e depois `python -B scripts/companion.py` para regenerar `world.svg` e `kaki.svg`. A segunda arte lê o calendário da primeira, `assets/aizaki/src/desk.svg.in` e `assets/aizaki/tokens.json`. Sem token, os scripts usam o calendário público e a bancada sem votos. No Actions, usam GraphQL e a API de Issues. Preserve o último resultado válido se a coleta falhar.
- A aventura em Markdown começa em `docs/os-pt.md` e `docs/os-en.md`. Mantenha as duas rotas, os links de retorno e a recompensa em paridade. O playground em `docs/playground.html` funciona offline nos dois idiomas. Consulte `docs/design-system.md` para as regras de animação e dos comandos públicos.
- Prefira uma fonte compartilhada para cenas e conteúdo bilíngue. Mantenha edições manuais nas fontes e gere os derivados de forma reproduzível quando essa arquitetura estiver implantada.
- Valide links, arquivos SVG e a paridade dos READMEs. Antes de publicar, verifique o resultado no GitHub em largura estreita e larga, com temas claro e escuro e com movimento reduzido. Registre limites de verificação quando houver.
