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
- `duracao`: segundos por jogo.
- `pontos`: opcional. Sem ele, vitória vale 3 e empate vale 1.
- `jogos`: na ordem em que serão jogados. Pode ter qualquer quantidade e repetir confrontos.
- `tabela: false`: opcional. O jogo não conta pontos na tabela, como uma final. Os gols contam para a artilharia.

### Mudar a tela

| `fase` | O que o telão mostra |
|---|---|
| `abre` | escudo e os times da noite; sem noite preparada, "Aguardando sorteio" |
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

Ao encerrar o último jogo da lista `jogos`, o telão abre com o campeão da noite, o artilheiro e o líder de assistências, e depois reveza com as outras telas. O campeão é o líder da tabela. Se o último jogo tiver `tabela: false`, é quem venceu esse jogo; se ele empatar, a tela do campeão não aparece.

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
- Escreva o nome sempre igual, porque a artilharia soma por time e nome.

### Desfazer ou corrigir um gol

```
DELETE /placar/gols/ID_DO_GOL
```

Para corrigir, envie de novo o `PUT` com o mesmo ID e os dados certos.

## Quando algo é recusado

O Firebase responde `permission denied` em dois casos: o usuário não é operador, ou o dado está fora do formato acima (campo desconhecido, time inexistente, gol sem autor). Nomes têm até 40 caracteres. As regras completas estão em `database.rules.json`.
