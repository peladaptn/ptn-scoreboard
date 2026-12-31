# ptn-scoreboard

Telão da Pelada Patronato: placar ao vivo para TV.

Resumo do projeto para retomar em qualquer conversa. Situação em 31/12/2026.

## Links

- Demonstração visual, sem Firebase: https://claude.ai/artifact/YNpL893GsPvnmGUGGFGw9X (público)
- Modo TV, com demonstração automática: https://claude.ai/artifact/YNpL893GsPvnmGUGGFGw9X#tv
- Simulador de sinais: https://github.com/peladaptn/ptn-scoreboard-sim
- Como enviar sinais: [docs/integracao.md](docs/integracao.md)
- Como configurar o Firebase: [docs/firebase.md](docs/firebase.md)

## Quem faz o quê

- **Este projeto:** o telão e a definição dos sinais que ele aceita.
- **Outro app, feito por outra pessoa:** sorteio, marcação e planilha. Só envia sinais.

## Arquitetura

1. O outro app, ou o simulador, escreve em `/placar` no Firebase Realtime Database.
2. O telão só lê e muda de tela sozinho.
3. Se a TV recarregar ou perder a internet, o telão volta do ponto atual.

Sem configuração em `telao/config.js`, o telão roda a demonstração. Com configuração, `?demo` no endereço faz o mesmo. Na TV, um clique ou uma tecla libera a campainha; o clique também abre em tela cheia.

## Regras do jogo

- 4 times: azul claro, azul escuro, amarelo e vermelho.
- Jogadores, lista de jogos, duração e pontuação chegam no sinal de preparar a noite.
- Desempate na tabela: vitórias, saldo e gols marcados.

## Dados que o telão espera

Estão em [docs/integracao.md](docs/integracao.md).

## Decisões de design

- O tempo é o principal, depois o placar, depois os gols.
- Padrão de boxes: topo e rodapé têm a mesma altura em todas as telas (11% da altura), com o escudo dentro dela. Relógio 48%, times 39%, margem interna de 4%.
- Cor quer dizer time. Relógio e fundos ficam em preto, cinza e branco.
- O fundo do relógio esvazia com o tempo. Nos últimos 30 segundos, as cores se invertem. Nos últimos 10, o número troca com um pulso, sem rolar.
- Letras: Bungee nos nomes dos times, Anybody no resto, Sofia Sans nos números.
- O gol mais recente fica em cima. Até 3 gols aparecem todos; a partir do 4º, os 2 últimos e "+N gols".
- Nome comprido é cortado com reticências.
- Cada time tem sua comemoração: ondas, noite estrelada, raios de sol e fogo.
- Ícones próprios. Escudo na abertura e no canto inferior direito da tabela e dos artilheiros.

## Pendências

- [x] Projeto no Firebase, banco, regras e os dois `config.js` (31/12/2026).
- [ ] Criar os operadores no Firebase (passos 5 e 6 de docs/firebase.md).
- [ ] Hospedar o telão e o simulador.
- [ ] Testar na TV e no monitor, a uns 10 metros.
- [ ] Confirmar pontuação e desempate.
- [ ] Na quadra: ver tomada, lugar coberto e Wi-Fi.
- [ ] Escolher a tela: TV 32" com Google TV ou monitor portátil.

## Arquivos do código

- `telao/index.html`: o telão inteiro.
- `telao/config.js`: configuração do Firebase.
- `database.rules.json`: quem pode ler e escrever, e o formato aceito.
- `telao/escudo.svg`: o escudo.
- `ptn-scoreboard.html`: demonstração em arquivo único, que abre no modo TV.
- `icones/simb.py`: gera os ícones.
