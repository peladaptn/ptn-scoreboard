# Como enviar sinais para o ptn-scoreboard

O telão só lê. O seu app escreve no Firebase Realtime Database, no caminho `/placar`, e o telão reage na hora. Placar, tabela e artilharia são calculados pelo telão a partir da lista de gols.

Vai fazer o app de controle? Comece pelo [guia do app](guia-do-app.md). Este documento é a referência de cada sinal.

Para ver cada sinal funcionando, use o [ptn-scoreboard-sim](https://github.com/peladaptn/ptn-scoreboard-sim): ele mostra o que cada botão envia.

## Acesso

Você vai receber do Pedro a configuração do projeto Firebase e um usuário de operador (e-mail e senha). Não coloque a senha no código nem no GitHub.

**Com a biblioteca do Firebase:** entre com `signInWithEmailAndPassword` e use `set` (PUT), `update` (PATCH) e `remove` (DELETE).

**Com HTTP:** peça um token e envie-o em cada chamada. O token vale 1 hora.

```
POST https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key=API_KEY
{"email": "...", "password": "...", "returnSecureToken": true}
```

A resposta traz `idToken`. Depois, acrescente `.json` ao caminho:

```
PUT https://SEU-PROJETO-default-rtdb.firebaseio.com/placar/relogio.json?auth=ID_TOKEN
```

## Sinais

Times: `ac` (azul claro), `ae` (azul escuro), `am` (amarelo), `vm` (vermelho). Os jogos são numerados a partir de 0.

### Aguardar o sorteio

Envie ao chegar na quadra. Apaga a noite anterior, e o telão mostra "Aguardando sorteio" até receber os times.

```
DELETE /placar
```

### Preparar a noite

Envie assim que o sorteio sair: o telão troca a espera pelos times.

Substitui tudo, inclusive os gols da noite anterior.

```
PUT /placar
{
  "noite": {
    "id": "2027-01-05",
    "duracao": 360,
    "pontos": {"vitoria": 3, "empate": 1},
    "times": {
      "ac": {"jogadores": ["Arthur", "TG"]},
      "ae": {"jogadores": ["Marins", "PL"]},
      "am": {"jogadores": ["Betto", "André"]},
      "vm": {"jogadores": ["Isaque", "Nathan"]}
    },
    "jogos": [
      {"a": "ac", "b": "ae"},
      {"a": "am", "b": "vm"},
      {"a": "ac", "b": "am", "tabela": false}
    ]
  },
  "tela": {"fase": "abre", "jogo": 0},
  "relogio": {"gasto": 0}
}
```

- `id`: um valor diferente a cada noite.
- `times`: envie só os times que vão jogar, 3 ou 4. Com 3, qualquer cor pode ficar de fora, e o telão se ajusta. Os `jogos` só podem usar times enviados aqui.
- `sairam`: opcional, ao lado de `jogadores` em cada time. Quem jogou pelo time e foi embora ou se machucou. Não aparece na escalação, mas conta no ranking e no campeão.
- `duracao`: segundos por jogo.
- `pontos`: opcional. Sem ele, vitória vale 3 e empate vale 1.
- `jogos`: na ordem em que serão jogados. Pode ter qualquer quantidade e repetir confrontos.
- `tabela: false`: opcional. O jogo não conta pontos na tabela, como uma final. Os gols contam para a artilharia.

### Mudar a tela

| `fase` | O que o telão mostra |
|---|---|
| `abre` | escudo, os times da noite e, no rodapé, o primeiro jogo; sem noite preparada, "Aguardando sorteio". Na passagem da espera para os times toca a vinheta, de uns 6 segundos |
| `jogo` | relógio e placar do jogo indicado |
| `fim` | tabela, gols e assistências, trocando a cada 10 segundos ou com um clique no telão; sem gols ou sem passes, a tela correspondente é pulada |

Ir para um jogo, com o relógio zerado:

```
PATCH /placar
{"tela": {"fase": "jogo", "jogo": 1}, "relogio": {"gasto": 0}}
```

Encerrar o jogo. Em `gasto`, envie os segundos jogados:

```
PATCH /placar
{"tela": {"fase": "fim", "jogo": 1}, "relogio": {"gasto": 360}}
```

A tabela considera os jogos de 0 até o jogo indicado.

Para acrescentar uma final, envie-a no mesmo sinal, com o próximo número da lista:

```
PATCH /placar
{"tela": {"fase": "fim", "jogo": 7}, "relogio": {"gasto": 360}, "noite/jogos/8": {"a": "ac", "b": "vm", "tabela": false}}
```

Ao encerrar o último jogo da lista `jogos`, o telão abre com o campeão da noite, o artilheiro e o líder de assistências, e depois reveza com as outras telas. O campeão é o líder da tabela; se dois times empatarem em todos os critérios, os dois aparecem como campeões. Se o último jogo tiver `tabela: false`, é quem venceu esse jogo; se ele empatar, a tela do campeão só aparece com o sinal `campeao`, abaixo.

### Encerrar a noite e informar o campeão

Opcional. Acrescente `campeao` ao encerrar:

```
PATCH /placar
{"tela": {"fase": "fim", "jogo": 5, "campeao": "vm"}, "relogio": {"gasto": 360}}
```

Use quando só o seu app sabe quem ganhou ou que a noite acabou: final decidida nos pênaltis, desempate por outro critério, ou noite que terminou antes do último jogo da lista. O telão mostra o campeão informado, mesmo que ele não seja o líder da tabela. Sem esse campo, vale a regra acima.

### Relógio

| Ação | Sinal |
|---|---|
| Iniciar | `PUT /placar/relogio` com `{"gasto": 0, "inicio": {".sv": "timestamp"}}` |
| Pausar | `PUT /placar/relogio` com `{"gasto": 95.4}` |
| Retomar | `PUT /placar/relogio` com `{"gasto": 95.4, "inicio": {".sv": "timestamp"}}` |
| Zerar | `PUT /placar/relogio` com `{"gasto": 0}` |

- `gasto`: segundos já jogados antes de `inicio`.
- `inicio`: use sempre `{".sv": "timestamp"}`, que grava a hora do servidor. A hora do aparelho pode estar errada.
- Não envie um sinal por segundo: o telão conta sozinho.
- Na primeira saída do relógio em cada jogo, o telão toca um apito. Retomar depois de uma pausa não apita.
- Nos últimos 10 segundos, o telão toca um "tim" por segundo. Quando o tempo acaba, para em 0:00 e toca a buzina. Mudar de tela continua sendo um sinal seu.

### Gol

```
PUT /placar/gols/ID_DO_GOL
{"jogo": 0, "time": "ac", "autor": "TG", "passe": "Bizzo", "seg": 70}
```

- `ID_DO_GOL`: criado por você e único. Se o envio falhar, repita com o mesmo ID: o gol não conta duas vezes. Use letras, números, `-` e `_`.
- `time`: o time que ganha o gol.
- `passe`: opcional. Sem passe, não envie o campo.
- `seg`: segundos de jogo no momento do gol.
- Escreva o nome sempre igual, porque a artilharia soma por nome. Quem fez gol por dois times aparece em uma linha só, com o colete do time em que está na lista. Quem não está em nenhum time, como goleiro de rodízio, aparece sem colete.

### Gol contra

```
PUT /placar/gols/ID_DO_GOL
{"jogo": 0, "time": "ac", "contra": true, "autor": "Marins", "seg": 95}
```

- `time`: o time que **ganha** o gol, como em qualquer gol. No exemplo, o gol vale para o azul claro.
- `contra`: `true`. Em gol normal, não envie.
- `autor`: opcional. É o jogador do **outro** time, que fez contra. Sem ele, o telão mostra só "Gol contra".
- Não envie `passe`: o banco recusa.

O gol vale no placar e na tabela, mas não conta na artilharia nem nas assistências de ninguém. Para transformar um gol normal em contra, ou o inverso, envie de novo com o mesmo ID.

### Desfazer ou corrigir um gol

```
DELETE /placar/gols/ID_DO_GOL
```

Para corrigir, envie de novo o `PUT` com o mesmo ID e os dados certos.

## Quando algo é recusado

O Firebase responde `permission denied` em dois casos: o usuário não é operador, ou o dado está fora do formato acima (campo desconhecido, time inexistente, gol normal sem autor, gol contra com passe). Nomes têm até 40 caracteres. As regras completas estão em `database.rules.json`.
