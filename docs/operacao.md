# Operação e custos

## Usar na TV

1. Abra https://ptn-scoreboard.vercel.app no navegador da TV.
2. Clique uma vez na tela. Isso abre em tela cheia e libera a buzina: o navegador só toca som depois de um clique.
3. Se a vinheta do sorteio engasgar, ligue o contador de quadros: seta para cima 3 vezes, 3 toques no canto superior esquerdo ou `?fps` no endereço. O modo leve liga sozinho quando os quadros caem e fica guardado no aparelho; `?leve` liga à mão e `?leve=0` desliga.
4. Sem nenhuma noite preparada, o telão mostra "Aguardando sorteio". Para voltar a essa tela antes de uma nova noite, o outro app limpa o placar.

Se a internet cair, o relógio continua contando e, depois de 5 segundos, aparece "Sem conexão". Quando ela volta, o telão se atualiza sozinho.

## Publicar uma mudança

- **Telão e simulador:** cada push na `main` publica sozinho na Vercel, no time `patronato`. O projeto do telão usa a pasta `telao` como raiz.
- **Regras do banco:** o push não publica. Rode, nesta pasta, `npx firebase-tools deploy --only database` com a conta da pelada.

## Custos

Tudo está em planos gratuitos. Não é preciso desligar nada entre uma pelada e outra. Valores conferidos em 31/12/2026.

| Serviço | Plano | Limite que importa | Se passar |
|---|---|---|---|
| Vercel | Hobby | 100 GB e 1 milhão de requisições por mês, 100 publicações por dia | pausa o recurso |
| Firebase | Spark | 100 conexões ao mesmo tempo; cada aba aberta conta uma | recusa novas conexões |
| GitHub | gratuito | nenhum relevante | |

Não mude para o plano Blaze do Firebase nem para o Pro da Vercel. Evite mandar o link do telão em grupos grandes durante a pelada, por causa das 100 conexões.

## Erros do telão (Sentry)

Os erros aparecem em https://pelada-ptn.sentry.io, no projeto `ptn-scoreboard`, com a linha do código e a gravação da tela. A configuração fica em `telao/sentry.js`.

- No ar, 10% das visitas enviam desempenho e gravação. Toda visita com erro é gravada.
- A gravação mostra os textos da tela, inclusive os nomes dos jogadores.
- Se o Sentry estiver fora do ar, o telão funciona igual.

## Problemas comuns

| O que aparece | O que verificar |
|---|---|
| O simulador não entra | E-mail e senha em Authentication, no Firebase |
| "Recusado" ao enviar um sinal | UID igual em `operadores` e valor `true` do tipo boolean; formato do dado |
| "Sem permissão para ler o placar" | Se as regras de `database.rules.json` estão publicadas |
| A buzina não toca | Se alguém clicou na tela depois de abrir a página |
| A mudança publicada não aparece | Recarregar a página do telão |
