# AIZAKI Creative Lab

Este repositório apresenta Isaac Lima de Andrade (Isaac Andrade, Aizaki) no GitHub. Isaac atua como Product Designer na ilegra e trabalha entre Product Design, UX Engineering e desenvolvimento front-end. O perfil deve demonstrar essas competências na própria experiência. Portfólio público em https://aizaki.space.

## Escopo e conteúdo

- `README.md` é o perfil público em inglês. `README-BR.md` é a versão em português brasileiro. Preserve paridade de navegação, fatos, projetos, links e alternativas textuais com redação natural em cada idioma.
- `assets/aizaki/` contém a identidade visual atual. Káki é um monitor retrô com orelhas de gato. Preserve sua silhueta e trate expressões e poses como parte da identidade.
- Dê precedência à identidade de Isaac, às decisões de projeto e às demonstrações de uso. O visual pode combinar arcade, retrofuturismo, pixel art e composição editorial. Use referências para identificar soluções, com desenho e código autorais.
- Verifique afirmações, tecnologias e destinos nos projetos públicos. Use somente informações profissionais autorizadas. O perfil pode mencionar atuação e responsabilidades públicas sem expor telas, dados ou resultados confidenciais.
- Isaac escolheu o Laboratório Arcade. Consulte `docs/evolucao.md` e `docs/previas.html` para o histórico das propostas. As duas versões do perfil compartilham as artes em `assets/aizaki/`.
- Mantenha as quatro capas localizadas em duas fileiras de dois projetos, com largura de 49% por capa, como na versão original. As demonstrações ampliadas ficam no bloco expansível da galeria. As animações se repetem em loop e respeitam a preferência por movimento reduzido.

## GitHub e acessibilidade

- Use Markdown para papel profissional, conteúdo essencial, títulos, datas e links de ação. Use SVG autocontido em `<img>` para arte. Mantenha uma composição legível quando imagens ou movimento estiverem indisponíveis.
- Planeje a leitura em telas estreitas, descrições alternativas localizadas, contraste em tema claro e escuro e alternativa estática para `prefers-reduced-motion`. Toda imagem animada deve ter um quadro significativo sem movimento.
- O workflow `.github/workflows/profile-activity.yml` atualiza o jardim diariamente. Edite `scripts/activity.py` e execute `python scripts/activity.py` para regenerar `assets/aizaki/world.svg`. Sem token, o script lê o calendário público. No Actions, usa GraphQL. Preserve o último resultado válido se a coleta falhar.
- Prefira uma fonte compartilhada para cenas e conteúdo bilíngue. Mantenha edições manuais nas fontes e gere os derivados de forma reproduzível quando essa arquitetura estiver implantada.
- Valide links, arquivos SVG e a paridade dos READMEs. Antes de publicar, verifique o resultado no GitHub em largura estreita e larga, com temas claro e escuro e com movimento reduzido. Registre limites de verificação quando houver.
