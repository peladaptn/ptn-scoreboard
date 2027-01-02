# ptn-scoreboard

Telão da Pelada Patronato: placar ao vivo para TV.

Resumo do projeto para retomar em qualquer conversa. Situação em 31/12/2026.

## Links

- **Telão:** https://ptn-scoreboard.vercel.app
- **Demonstração, sem Firebase:** https://ptn-scoreboard.vercel.app/?demo
- **Simulador:** https://ptn-scoreboard-sim.vercel.app ([código](https://github.com/peladaptn/ptn-scoreboard-sim))

## Documentação

- [Referência interativa dos sinais](https://ptn-scoreboard.vercel.app/docs/), feita com o Scalar a partir de `telao/docs/openapi.yaml`.
- [Como enviar sinais](docs/integracao.md): para quem faz o app que controla o placar.
- [Como configurar o Firebase](docs/firebase.md): banco, regras e operadores.
- [Operação e custos](docs/operacao.md): publicar, usar na TV, limites e problemas comuns.
- [Histórico e decisões](docs/historico.md): o que foi feito e por quê.

## Quem faz o quê

- **Este projeto:** o telão e a definição dos sinais que ele aceita.
- **Outro app, feito por outra pessoa:** sorteio, marcação e planilha. Só envia sinais.

## Arquitetura

1. O outro app, ou o simulador, escreve em `/placar` no Firebase Realtime Database.
2. O telão só lê e muda de tela sozinho.
3. Se a TV recarregar ou perder a internet, o telão volta do ponto atual.

Sem configuração em `telao/config.js`, o telão roda a demonstração. Com configuração, `?demo` no endereço faz o mesmo. Na TV, um clique ou uma tecla libera a buzina; o clique também abre em tela cheia.

## Regras do jogo

- 3 ou 4 times por noite, conforme quantos jogadores vão: azul claro, azul escuro, amarelo e vermelho.
- Jogadores, lista de jogos, duração e pontuação chegam no sinal de preparar a noite.
- Gol contra vale para o time que ganhou o gol e não conta na artilharia.
- Desempate na tabela: vitórias, saldo, confronto direto (pontos, saldo e gols) e gols marcados. Empate em tudo: os dois são campeões.

## Dados que o telão espera

- [Guia para quem faz o app de controle](docs/guia-do-app.md), com [código de exemplo](docs/exemplos/placar.js).
- [Referência de cada sinal](docs/integracao.md).

## Decisões de design

- O tempo é o principal, depois o placar, depois os gols.
- Padrão de boxes: topo e rodapé têm a mesma altura em todas as telas (11% da altura). Relógio 48%, times 39%, margem interna de 4%.
- Cor quer dizer time. A exceção é o relógio, em que a cor diz a situação: cinza parado, verde com a bola rolando, vermelho alaranjado nos últimos 30 segundos. No zero, fundo preto e número alaranjado.
- O fundo do relógio esvazia com o tempo. Nos últimos 10, o número troca com um pulso, sem rolar.
- Letras: Bungee nos nomes dos times, Anybody no resto, Sofia Sans nos números.
- O gol mais recente fica em cima. Até 3 gols aparecem todos; a partir do 4º, os 2 últimos e "+N gols".
- Nome comprido é cortado com reticências.
- Cada time tem sua comemoração: ondas, noite estrelada, raios de sol e fogo.
- Ícones próprios. Escudo só na tela com os times; "Aguardando sorteio" não tem. Quando o sorteio chega, a vinheta oficial faz a passagem. O rodapé da tabela, dos gols e das assistências tem só o próximo jogo. Em "Aguardando sorteio", o rodapé mostra o dia e a hora (horário de Brasília). Nessas telas, uma linha sobre o rodapé esvazia até a próxima troca; um clique ou o OK do controle adianta a troca, e segurar pausa a contagem. Gols e assistências têm fundo branco, com o time no colete.

## Pendências

- [ ] Testar na TV e no monitor, a uns 10 metros.
- [ ] Entregar a especificação e o acesso de operador a quem faz o outro app.
- [ ] Na quadra: ver tomada, lugar coberto e Wi-Fi.
- [ ] Escolher a tela: TV 32" com Google TV ou monitor portátil.

## Arquivos do código

- `telao/index.html`: o telão inteiro.
- `telao/config.js`: configuração do Firebase.
- `telao/docs/`: a referência interativa. Mudou um sinal? Atualize `openapi.yaml` junto com `docs/integracao.md` e `database.rules.json`.
- `firebase.json` e `.firebaserc`: usados para publicar as regras.
- `database.rules.json`: quem pode ler e escrever, e o formato aceito.
- `telao/escudo.svg`: o escudo.
- `telao/vinheta.js`: a vinheta oficial, com som, em arquivo único para reaproveitar em outros apps. `icones/vinheta.py` atualiza o desenho se o escudo mudar, e `icones/vinheta-video.py` exporta em MP4, a partir de `icones/vinheta-quadro.js`, a versão quadro a quadro.
- `ptn-scoreboard.html`: demonstração em arquivo único, que abre no modo TV.
- `teste/`: ambiente de teste, com telão e simulador na mesma página e sem Firebase. `python3 teste/montar.py PASTA_DO_SIMULADOR PASTA_DE_SAIDA` monta a partir do código atual dos dois.
- `icones/simb.py`: gera os ícones.
