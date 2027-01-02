# Guia para o app de controle

Para quem faz o app que sorteia os times e registra as partidas. Ao final, cada toque no seu app aparece no telão na hora.

- **Telão:** https://ptn-scoreboard.vercel.app
- **Formato de cada sinal:** [referência interativa](https://ptn-scoreboard.vercel.app/docs/) ou [integracao.md](integracao.md)
- **Código pronto para adaptar:** [exemplos/placar.js](exemplos/placar.js)
- **Para ver os sinais funcionando:** [simulador](https://ptn-scoreboard-sim.vercel.app)

## São dois aplicativos

| | App de controle (o seu) | Telão (ptn-scoreboard) |
|---|---|---|
| Papel | Decide e registra tudo | Só mostra |
| Onde abre | Celular ou tablet de quem marca | TV ou monitor da quadra |
| Sorteio, times, jogadores, ordem dos jogos | Cria e envia | Mostra |
| Início, pausa e fim de cada jogo | Comanda | Obedece |
| Gols e passes | Registra, corrige e apaga | Calcula placar, tabela e artilharia |
| Histórico, planilha, estatísticas do ano | Guarda para sempre | Não guarda nada |

Os dois só se falam pelo Firebase, no caminho `/placar`. Você não precisa mexer no código do telão.

**O registro oficial é o do seu app.** `/placar` guarda apenas a noite atual, e preparar a noite seguinte apaga a anterior. Salve primeiro no seu app e depois envie o sinal. Nunca use `/placar` como banco de dados.

## O que você precisa receber do Pedro

1. E-mail e senha de operador. Sem isso, o banco recusa qualquer envio.
2. A configuração do Firebase, que é pública e está em [telao/config.js](../telao/config.js).

Peça o login ao operador na primeira vez que ele abrir o app. Não deixe a senha no código, na planilha nem no GitHub.

## O que guardar no seu app

| Registro | Campos |
|---|---|
| Noite | `id` (por exemplo, a data), duração do jogo, pontos por vitória e empate |
| Time da noite | cor (`ac`, `ae`, `am`, `vm`) e jogadores |
| Jogo | número a partir de 0, time A, time B, se conta na tabela, segundos jogados, se terminou |
| Gol | `id` único, jogo, time que ganha o gol, autor, passe, se foi contra, segundo do jogo |

- São **3 ou 4 times** por noite. Envie só os que jogam.
- Crie o `id` do gol no momento do toque, e nunca o reaproveite para outro gol.
- Escreva o nome do jogador sempre igual. O telão soma os gols por time e nome.

## A noite, passo a passo

| Na quadra | O operador faz no app | Função do exemplo | O telão mostra |
|---|---|---|---|
| Chegada | Abre a noite | `aguardarSorteio()` | "Aguardando sorteio", com dia e hora |
| Sorteio feito | Confirma os times | `prepararNoite(noite)` | Os times e os jogadores |
| Times em campo | Abre o jogo 1 | `irParaJogo(0)` | Relógio parado, placar 0 a 0, escalação |
| Bola rolando | Iniciar | `iniciar()` | Apito no começo do jogo; relógio verde, contando |
| Parou o jogo | Pausar, depois Iniciar | `pausar()`, `iniciar()` | Relógio cinza, depois verde |
| Gol | Escolhe autor e passe | `gol(id, g)` | Comemoração do time e placar |
| Gol contra | No time que ganhou o gol, escolhe quem fez contra | `gol(id, {..., contra: true})` | "Gol contra" nas cores do time que ganhou |
| Marcou errado | Corrige ou apaga | `gol(mesmoId, g)`, `apagarGol(id)` | Placar corrigido, sem nova comemoração |
| Acabou o tempo | Nada | | Buzina e 0:00; o telão espera o seu sinal |
| Fim do jogo | Encerrar | `encerrarJogo(0)` | Tabela, gols e assistências, em revezamento |
| Próximo jogo | Avançar | `irParaJogo(1)` | O jogo seguinte |
| Fim do último jogo | Encerrar | `encerrarJogo(7)` | Campeão, artilheiro e líder de assistências |
| Pênaltis, ou a noite acabou antes | Escolhe o campeão | `encerrarNoite(5, 'vm')` | O mesmo, com o campeão informado |

O telão faz sozinho o que é visual: animações, buzina, contagem dos 10 segundos finais e troca de telas. Não envie um sinal por segundo.

## Telas que o seu app precisa ter

1. **Entrar:** login do operador, uma vez por aparelho.
2. **Sorteio:** times, jogadores, ordem dos jogos, duração. Botão para enviar ao telão.
3. **Jogo:** relógio, placar, botões Iniciar, Pausar e Encerrar, e um botão grande de gol para cada time.
4. **Gol:** autor e passe, só com os jogadores daquele time. "Sem passe" precisa ser uma opção. No fim da lista de autores, um grupo "Gol contra" com os jogadores do outro time e a opção "Não sei quem foi". Ao escolher um deles, o passe some.
5. **Lista de gols:** corrigir e apagar, inclusive de jogos anteriores.
6. **Jogos e tabela:** lista da noite, com o jogo atual e os resultados.
7. **Situação da conexão:** conectado ou não, e um botão "Atualizar o telão", que chama `sincronizar`.

## Relógio

O telão calcula o tempo com dois números: `gasto`, os segundos jogados antes do último início, e `inicio`, a hora do servidor em que a bola rolou.

- Mostre no app o valor de `jogados()`, e os dois relógios andam juntos.
- Use `jogados()` também no campo `seg` do gol.
- Quando o tempo acaba, o telão para em 0:00. Quem decide encerrar o jogo é o operador.

## Tabela e artilharia iguais nos dois

O telão refaz as contas a partir dos gols. Se o seu app também mostrar a tabela, use a função `tabela` do exemplo ou esta mesma regra:

- **Pontos:** os de `pontos`; sem esse campo, vitória 3 e empate 1.
- **Desempate:** vitórias, saldo de gols, confronto direto (pontos, saldo e gols nos jogos entre os empatados), gols marcados.
- **Artilharia:** gols; no empate, mais assistências; depois, quem chegou primeiro ao número. Nas assistências, a regra é a mesma, com os gols no desempate.
- **Gol contra:** vale no placar e na tabela para o time que ganhou o gol. Não conta na artilharia nem nas assistências. Nas estatísticas do ano, siga a mesma regra.
- **Campeão da noite:** o que o seu app informar em `encerrarNoite`. Sem isso, o líder da tabela depois do último jogo da lista. Se o último jogo tiver `tabela: false`, é quem venceu esse jogo.

## Final ou jogo extra

O telão entende que a noite acabou quando o **último jogo da lista** é encerrado. Se houver uma final entre os dois primeiros, ela precisa entrar na lista no mesmo sinal que encerra o último jogo da fase de pontos. Assim o telão não anuncia o campeão antes da hora:

```js
const [um, dois] = tabela(noite, gols, 8);
placar.encerrarJogo(7, {indice: 8, jogo: {a: um.time, b: dois.time, tabela: false}});
```

Depois, siga com `irParaJogo(8)`. Lembre de acrescentar a final também à noite salva no seu app.

## Quando algo dá errado na quadra

| Situação | O que o app deve fazer |
|---|---|
| Internet caiu | Continuar registrando localmente. A biblioteca do Firebase reenvia sozinha enquanto a página estiver aberta |
| O app fechou ou recarregou | Ler o que está salvo nele e chamar `sincronizar` |
| O telão não bate com o app | `sincronizar`: envia a noite inteira de novo, sem duplicar gols |
| Sinal recusado (`permission denied`) | Mostrar o erro ao operador. Ou o usuário não é operador, ou há dado fora do formato |
| A TV desligou ou recarregou | Nada. O telão volta sozinho ao ponto atual |

Em `sincronizar`, se a bola estiver rolando, envie os segundos jogados até agora em `gasto` e uma hora nova em `inicio` (`{".sv": "timestamp"}`). Não junte o `gasto` atual com um `inicio` antigo: o telão contaria o mesmo tempo duas vezes. Com a bola parada, envie só o `gasto`.

Use um só aparelho para comandar por vez. Dois operadores ao mesmo tempo podem trocar a tela um do outro.

## Como conectar

Em uma página web:

```js
import {conecta} from './placar.js';

const placar = await conecta(firebaseConfig);
await placar.entrar(email, senha);
placar.aoConectar(ok => mostraConexao(ok));

await placar.prepararNoite({
  id: '2027-01-05',
  duracao: 360,
  pontos: {vitoria: 3, empate: 1},
  times: {ac: {jogadores: ['Arthur', 'TG']}, ae: {jogadores: ['Marins', 'PL']}, am: {jogadores: ['Betto', 'André']}},
  jogos: [{a: 'ac', b: 'ae'}, {a: 'ac', b: 'am'}, {a: 'ae', b: 'am'}],
});
await placar.irParaJogo(0);
await placar.iniciar();
await placar.gol(crypto.randomUUID(), {jogo: 0, time: 'ac', autor: 'TG', passe: 'Arthur', seg: placar.jogados()});
```

Se o app for em Apps Script, use esse código na página HTML, e não no servidor: passar cada toque pelo `google.script.run` atrasa o placar. O servidor continua cuidando da planilha. Teste o login cedo, porque o Apps Script abre a página dentro de um quadro restrito. Em qualquer outra linguagem, use as chamadas HTTP de [integracao.md](integracao.md#acesso).

Com a internet fora, as Promises só terminam quando a conexão volta. Não trave a tela esperando por elas.

## Ordem sugerida

1. Login e `aguardarSorteio`: prova que o acesso funciona.
2. `prepararNoite` com os times do sorteio.
3. Jogo e relógio.
4. Gols, com correção e exclusão.
5. Encerrar, avançar e fim da noite.
6. `sincronizar` e a situação da conexão.
7. Histórico e planilha, que não dependem do telão.

## Testes antes de usar na pelada

Deixe o telão aberto em uma tela e o seu app em outra. O banco é o mesmo do placar oficial: não teste durante uma pelada.

- [ ] Noite com 4 times e noite com 3 times.
- [ ] Iniciar, pausar e retomar: os dois relógios mostram o mesmo tempo.
- [ ] Gol com passe e sem passe.
- [ ] Gol contra, com e sem o nome: o placar sobe para o time certo e ninguém ganha gol na artilharia.
- [ ] Corrigir o autor de um gol: o placar não muda e não há nova comemoração.
- [ ] Apagar um gol de um jogo anterior: a tabela muda.
- [ ] Deixar o tempo acabar: buzina, 0:00 e o telão esperando.
- [ ] Desligar a internet do celular, marcar um gol e ligar de novo: o gol aparece uma vez só.
- [ ] Fechar o app no meio do jogo, abrir e sincronizar: placar e relógio continuam certos.
- [ ] Encerrar o último jogo: aparecem o campeão e os líderes.
- [ ] Encerrar a noite antes do último jogo, informando o campeão.
- [ ] Preparar outra noite: o telão recomeça vazio, e o histórico continua no seu app.

## Ainda sem sinal próprio

- **Cartões, faltas e substituições:** o telão não mostra. Guarde no seu app, se precisar.
