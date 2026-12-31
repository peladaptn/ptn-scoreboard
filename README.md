# ptn-scoreboard

Telão da Pelada Patronato: placar ao vivo para TV.

Resumo do projeto para retomar em qualquer conversa. Situação em 30/12/2026.

## Links

- Telão: https://claude.ai/artifact/YNpL893GsPvnmGUGGFGw9X (público)
- Modo TV, com demonstração automática: https://claude.ai/artifact/YNpL893GsPvnmGUGGFGw9X#tv
- Planilha Sorteador: link só no projeto do Claude, porque este repositório é público.

## Quem faz o quê

- **Causa Ganha:** app de marcação, no estilo do Copa Fácil. Cadastra os times, controla o tempo e registra gol e passe.
- **Pedro:** telão, a tela que todos veem.

## Arquitetura

1. O **Sorteador** (Apps Script sobre Google Sheets) sorteia os times. Precisa de internet.
2. O **app de marcação**, no tablet ou celular, é o único que escreve. Salva primeiro no aparelho.
3. O **Firebase** guarda o estado ao vivo.
4. O **telão** só lê do Firebase e muda de tela sozinho.
5. No encerramento, os resultados vão para a planilha, em duas abas novas a criar: Partidas e Gols.

## Regras do jogo

- 4 times: azul claro, azul escuro, amarelo e vermelho.
- Todos contra todos, 6 minutos por jogo, cronômetro regressivo.
- Registra gol e passe.
- Suposição ainda não confirmada: vitória 3, empate 1. Desempate por vitórias, saldo e gols marcados.

## Dados que o telão espera

```json
{
  "jogo": 0,
  "fase": "jogo",
  "inicio": 1798675072000,
  "gasto": 0,
  "gols": [
    {"jogo": 0, "time": "ac", "autor": "TG", "passe": "Bizzo", "seg": 70}
  ]
}
```

- `jogo`: posição na tabela, começando em 0.
- `fase`: `abre` (abertura da noite), `jogo` ou `fim` (tabela e artilheiros).
- `inicio`: hora em milissegundos em que o relógio começou a correr, ou `null` se está parado.
- `gasto`: segundos já jogados antes de `inicio`.
- `time`: `ac`, `ae`, `am` ou `vm`.
- `passe`: nome ou `null`.
- Placar, tabela e artilharia são sempre calculados a partir da lista de gols.

## Decisões de design

- O tempo é o principal, depois o placar, depois os gols.
- Cor quer dizer time. Relógio e fundos ficam em preto, cinza e branco.
- O fundo do relógio esvazia com o tempo. Nos últimos 30 segundos, as cores se invertem.
- Letras: Bungee nos nomes dos times, Anybody no resto, Sofia Sans nos números.
- O gol mais recente fica em cima. Até 3 gols aparecem todos; a partir do 4º, os 2 últimos e "+N gols".
- Nome comprido é cortado com reticências.
- Cada time tem sua comemoração: ondas, noite estrelada, raios de sol e fogo.
- Ícones próprios. Escudo na abertura, na tabela e nos artilheiros.

## Pendências

- [ ] Ordem dos jogos da tabela fixa. Todos contra todos com 4 times dá 6 jogos, mas o combinado é 8 rodadas.
- [ ] Confirmar pontuação e desempate.
- [ ] Testar na TV e no monitor, a uns 10 metros.
- [ ] Ligar o telão ao Firebase e hospedá-lo fora do Claude.
- [ ] Trocar os times de exemplo pelos do Sorteador.
- [ ] Mandar o código do Apps Script para fazer a integração.
- [ ] Na quadra: ver tomada, lugar coberto e Wi-Fi.
- [ ] Escolher a tela: TV 32" com Google TV ou monitor portátil.

## Arquivos do código

- `telao/index.html`: o telão inteiro.
- `telao/escudo.svg`: o escudo.
- `ptn-scoreboard.html`: versão em arquivo único, que abre no modo TV.
- `icones/simb.py`: gera os ícones.
