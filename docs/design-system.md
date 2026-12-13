# Aizaki Creative Lab

[English](#english) · [Português](#português)

<img width="100%" src="../assets/aizaki/os.svg" alt="AIZAKI OS">

## English

[Profile](../README.md) · [Playground HTML](./playground.html) · [Design tokens](../assets/aizaki/tokens.json)

The profile uses native Markdown for reading and navigation. Each illustration runs independently inside an SVG image. The four localized covers stay in pairs. Open the gallery disclosure for the full-width demos.

| Component | Design decision |
| --- | --- |
| [Cover](../assets/aizaki/anomaly-en.svg) | Keep the title and caption still while a single action explains the project. |
| [Inventory](../assets/aizaki/inventory.svg) | Eight pixel objects in two rows. The item shape and label identify each skill. |
| [Káki](../assets/aizaki/src/desk.svg.in) | Cat ears, warm shell, deep ink screen and phosphor eyes. Select the expression by time, weekday and snack. |
| [Coast](../scripts/activity.py) | One day per tile. One floor per active day in each 14-day period. Weather is illustrative. |
| [Playground](../assets/aizaki/playground.svg) | Focus stays visible across the theme change, pending state and confirmation. Download the HTML file and open it in a browser to try errors and retries. |

**Palette and motion.** The desk uses shared tokens for ink, cream, lime, pink, accent colors, time of day and timing. Short stepped loops animate the keys, while longer cycles handle blinking and breathing. The illustrations preserve a static pose with reduced motion. Use the tokens as the reference for new scenes.

**Updates.** Run `python -B scripts/activity.py` followed by `python -B scripts/companion.py` from the repository root with Python 3.11+. The first command fetches the public calendar without a token. The second uses a neutral visitor state locally without a token. GitHub Actions reads GraphQL and Issues, checks both drawings and publishes them together on the default branch. The latest 100 entries from the Issues endpoint are considered, excluding pull requests and bots. The most recent eligible vote per person from the last seven days wins that person's vote. A tie restores the classic case. A biscuit lasts 24 hours. The gold case takes precedence every 31 days.

## Português

[Perfil](../README-BR.md) · [HTML do playground](./playground.html) · [Tokens de design](../assets/aizaki/tokens.json)

A leitura e a navegação usam o Markdown do GitHub. Cada ilustração roda dentro de um SVG independente. As quatro capas localizadas formam duas duplas. O bloco expansível da galeria contém as demonstrações em largura total.

| Componente | Decisão de design |
| --- | --- |
| [Capa](../assets/aizaki/anomaly-pt.svg) | Título e legenda ficam parados enquanto uma ação explica o projeto. |
| [Inventário](../assets/aizaki/inventory.svg) | Oito objetos em duas fileiras. Forma e rótulo identificam cada habilidade. |
| [Káki](../assets/aizaki/src/desk.svg.in) | Orelhas de gato, carcaça clara, tela escura e olhos de fósforo. Horário, dia da semana e lanche mudam a expressão. |
| [Orla](../scripts/activity.py) | Uma célula por dia. Um andar por dia ativo a cada período de 14 dias. O clima é ilustrativo. |
| [Playground](../assets/aizaki/playground.svg) | O foco continua visível durante a mudança de tema, o envio e a confirmação. Baixe o HTML e abra no navegador para testar falhas e novas tentativas. |

**Paleta e movimento.** A bancada usa tokens para tinta, creme, lima, rosa, tons de destaque, horário e duração. Ciclos curtos movimentam as teclas em passos discretos. Ciclos mais longos controlam piscadas e respiração. Com movimento reduzido, as cenas exibem uma pose estática. Use os tokens como referência para novas cenas.

**Atualizações.** Na raiz do repositório, com Python 3.11 ou superior, execute `python -B scripts/activity.py` e depois `python -B scripts/companion.py`. Sem token, o primeiro comando lê o calendário público e o segundo usa o estado padrão de visitas. O GitHub Actions consulta GraphQL e Issues, valida as duas artes e publica ambas na branch padrão. O gerador examina os 100 registros mais recentes da API de Issues, descartando pull requests e bots. Conta o último voto de cada pessoa nos últimos sete dias. O empate restaura a carcaça clássica. O biscoito dura 24 horas. A edição dourada tem prioridade a cada 31 dias.
