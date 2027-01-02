# Histórico e decisões

## 30/12/2026

- Primeira versão do telão, como demonstração, com as telas de abertura, jogo, comemoração de gol, tabela e artilheiros.

## 31/12/2026

**Separação total do outro app.** O placar não conhece sorteio, planilha nem app de marcação: só recebe sinais. Times, jogos, duração e pontuação deixaram de ser fixos no código. Assim, qualquer formato de noite funciona sem mexer no telão.

**Firebase direto, sem API própria.** O telão recebe cada mudança na hora, volta do ponto certo se cair, e não há servidor para manter. Uma API pode entrar na frente depois, se for preciso validar regras.

**O banco guarda a situação atual, não uma fila de eventos.** Placar, tabela e artilharia são sempre calculados da lista de gols. Cada gol tem um ID, então reenviar não duplica e desfazer é apagar.

**Hora do servidor no relógio.** A hora dos aparelhos pode estar errada. Por isso o início usa a hora do Firebase, e o telão corrige a diferença do próprio relógio.

**Só operadores escrevem.** Ler o placar é público. Para escrever, é preciso ter login e estar na lista `operadores`, que só se altera pelo console.

**Simulador em repositório próprio.** Faz o papel do outro app nos testes e mostra cada sinal enviado, servindo de exemplo.

**Hospedagem na Vercel**, ligada ao GitHub.

**Ajustes de layout**
- Escudo no canto inferior direito da tabela e dos artilheiros.
- Altura padrão para topo e rodapé em todas as telas. Relógio e escudo menores.
- Números centralizados nos boxes.
- Nos últimos 10 segundos, o número troca com um pulso, sem rolar: uma animação só por evento.

**Cores do relógio**
- Verde (`#0a8f55` sobre `#063527`) com a bola rolando, cinza parado, vermelho alaranjado (`#ff5a1f`) nos últimos 30 segundos. No zero, fundo preto e número alaranjado.
- O fundo da tabela e dos artilheiros é o azul escuro do escudo (`#08122a`). O rodapé fica sempre branco.
- Tabela e artilheiros não têm título: começam direto nos nomes das colunas.
- Gols e assistências em telas separadas, com até 5 jogadores cada. Fundo branco, com o time indicado pelo colete ao lado do nome. A chuteira de ouro saiu, e o líder em dourado foi testado e descartado.
- Empate nos gols: na frente quem tem mais assistências; depois, quem chegou primeiro ao número. Nas assistências, o contrário.
- Na tabela, a seta é verde para quem subiu e vermelho alaranjado para quem desceu. Na campanha, vitória e derrota usam as mesmas cores; empate é cinza.
- Nos últimos 10 segundos, um "tim" por segundo, mais agudo nos 3 finais. Com o relógio parado, silêncio.
- Buzina de 2 segundos quando o cronômetro zera. O navegador só libera som depois de um toque ou de uma tecla no aparelho do telão; fora do jogo, um aviso lembra disso.
- Rosa, roxo e vermelho só no número foram testados no protótipo e não escolhidos.

**Aguardando sorteio**
- Sem noite preparada, a abertura mostra os quatro coletes e "Aguardando sorteio", na letra dos nomes dos times (Bungee) e em duas linhas. O rodapé mostra o dia e a hora, no horário de Brasília. Quando os times chegam, eles entram no lugar. `DELETE /placar` volta para essa espera.

**Troca de tela**
- Na tabela, nos gols e nas assistências, uma linha sobre o rodapé esvazia nos 10 segundos até a próxima tela.
- Segurar o clique, o toque ou o OK pausa a contagem, como em um story. Ao soltar, ela continua de onde parou, sem trocar de tela.
- Descartados: anel com número no lugar do escudo (parecia contar para o próximo jogo), traços no topo, ícones no rodapé e anel no topo.
- Clique, toque ou OK do controle vai para a próxima tela e recomeça a contagem. Nessas telas, o clique não abre mais a tela cheia; na abertura e no jogo, continua abrindo.

**Rodapé sem escudo**
- O escudo saiu do rodapé da tabela, dos gols e das assistências: pequeno, não era reconhecido de longe. O canto ficou vazio, e o escudo aparece só na abertura.
- Descartadas: as três listras do escudo em azul, inclinadas e retas.

**Gol contra**
- Vale para o time que ganhou o gol, no placar e na tabela, e não entra na artilharia nem nas assistências.
- O sinal leva `contra: true`, em vez de um nome especial no autor, para o telão nunca confundir com um jogador.
- A comemoração é do time que ganhou o gol, com "Gol contra" em destaque e o nome de quem fez embaixo. O nome é opcional.

**Fim da noite**
- Depois do último jogo, a primeira tela é a do campeão: cor e comemoração do time, taça e jogadores em cima; artilheiro e líder de assistências embaixo. Ela entra no revezamento com a tabela, os gols e as assistências.
- Depois do último jogo, nenhuma tela tem rodapé, porque não há próximo jogo a anunciar. A linha da contagem desce para a borda.
- O app de controle pode informar o campeão e encerrar a noite em qualquer jogo, porque só ele sabe de pênaltis, de outro desempate ou de uma noite que acabou antes.
- Sem essa informação, com final fora da tabela, o campeão é quem venceu a final. Empate na final não mostra campeão, porque o telão não sabe quem ganhou. Empate em todos os critérios da tabela mostra os dois campeões, lado a lado (regra confirmada pelo Pedro em 01/01/2027).

**Desempate e buzina, depois que o app de controle ficou pronto**
- O confronto direto entra antes dos gols marcados, para a ordem ser a mesma do app de controle. Com três ou mais times iguais, vale a tabela só dos jogos entre eles.
- O app encerra o jogo sozinho no zero. Se o sinal chegar até 3 segundos antes do zero do telão, a buzina toca do mesmo jeito.

**Apito no começo do jogo**
- Um apito de juiz quando o relógio sai pela primeira vez em cada jogo. Voltar de uma pausa, recarregar a página ou sincronizar no meio do jogo não apita.
- Sinal que chega mais de 3 segundos atrasado também não apita.

**Três ou quatro times**
- A noite pode ter 3 times, quando vão uns 15 jogadores. O telão mostra só os times que chegam no sinal; a espera do sorteio continua com os quatro coletes.
- A campanha mostra os 5 últimos jogos de cada time. Com 3 times, cada um joga mais, e a lista inteira quebrava a linha da tabela.

**Celular em pé**
- Os jogadores abrem o mesmo link. Com o celular em pé (até 700 px de largura) aparece uma tela própria, com as abas Jogo, Tabela, Gols e Assistências. Deitado, na TV e no monitor, aparece o telão, sem mudança.
- A aba só muda com o toque. Fora da aba Jogo, uma barra no alto mostra o placar e o tempo, e a comemoração do gol fica só nela.
- No meio do jogo, a tabela já conta o placar do momento, com um aviso. Gols e assistências mostram todos os jogadores.
- Celular usado em pé fica sem som, para a buzina sair só do telão.

**Abertura da página**
- Ao abrir o site, os botões de teste e "Aguardando sorteio" apareciam por um instante antes do placar. Agora a página já nasce em tela cheia, e os botões só existem com `?demo`.
- Enquanto o placar não chega, aparece um esqueleto no formato do jogo, só se a espera passar de 0,3 segundo. Sem resposta em 4 segundos, entra o último placar guardado no aparelho.
- A troca de telas e as abas não têm carregamento, porque os dados já estão no aparelho.

**Telão igual à Prancheta (02/01/2027)**
- O app de controle é quem manda. Artilharia e assistências somam por pessoa, com o colete do time atual; antes, quem trocava de time aparecia em duas linhas.
- `sairam`, em cada time, diz quem já saiu: fora da escalação, dentro do ranking e do campeão. Goleiro de rodízio aparece sem colete.
- Times iguais em tudo ficam na mesma ordem nos dois. Na tabela, V (vitórias) no lugar de J (jogos), porque vitória é o primeiro desempate.

**Vinheta do sorteio (02/01/2027)**
- Quando o sorteio chega, as cores dos quatro times entram por cima de "Aguardando sorteio", se chocam, e o escudo sai do clarão e vai para o lugar dele enquanto os times entram. São 5,9 segundos, com som.
- Só nessa passagem. Refazer o sorteio, recarregar e as outras trocas continuam como antes, e um sinal novo no meio corta a vinheta. Não toca no celular em pé nem com movimento reduzido.
- No fim, blocos inclinados nas cores dos times deslizam e travam em volta do escudo, e recuam quando os times entram. Os dois lados têm o mesmo peso: com só duas faixas, o escudo parecia fora do centro. Não escolhidos: duas faixas, mosaico reto e parede inteira de peças.
- O fundo é liso, na cor da tela dos times (`#0d0e11`). O brilho azul atrás do escudo saiu, a pedido do Pedro, para não haver troca de cor na saída.
- "Aguardando sorteio" ficou sem o escudo, com os coletes e o texto maiores, no centro.
- A primeira versão redesenhava a tela inteira a cada quadro e engasgava em TV com 4 núcleos A55. A segunda, com umas 100 camadas de CSS e um modo leve, dava 31 FPS na TCL: o peso era administrar as camadas, não pintar. A atual é uma camada só, em WebGL, com o visual completo e sem modo leve. Imagens e som são preparados durante a espera, e a tela dos times é montada com o escudo parado.
- Testadas e não escolhidas: câmera saindo das listras, janelas das torres acendendo, bola, troféu e versões em 3D.

**Comemoração de gol leve (02/01/2027)**
- Às vezes engasgava na TV ao começar. Três causas no mesmo instante: o placar inteiro era refeito junto, a abertura usava `clip-path`, que repinta a cada quadro, e as comemorações eram SVG redesenhado sem parar.
- Agora ondas, estrelas, raios e fogo são poucas imagens prontas, montadas no começo do jogo, e só transform e opacity mudam. A comemoração é montada parada, começa três quadros depois, e o placar novo entra por baixo, já coberto. O visual é o mesmo. A tela do campeão usa as mesmas imagens; o celular em pé ficou como estava.

**Base do design system (02/01/2027)**
- Cores, letras e medidas vêm de https://github.com/peladaptn/design-system, entre os marcadores `base-patronato` do `<style>`. Para atualizar, `npm run aplicar -- CAMINHO/telao/index.html`, naquele repositório. Não editar o trecho aqui.
- No celular em pé, abas, espaços e números da tabela ficaram iguais aos da Prancheta. Na TV, só mudou a letra de V, E e D.

**Testes**
- Telão e simulador juntos, em um banco local: noites de 8 e de 16 jogos, pausa, recarga, reenvio e desfazer gol.
- Regras de acesso: 16 casos, incluindo anônimo, conta fora da lista e dados fora do formato.
- No Firebase real: login no simulador, preparar a noite e iniciar a partida.
