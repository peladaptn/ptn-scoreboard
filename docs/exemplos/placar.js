// Exemplo de conexão do app de controle com o ptn-scoreboard. Guia: docs/guia-do-app.md
// Uso no navegador: import {conecta} from './placar.js'; const placar = await conecta(firebaseConfig);
//
// noite = {id, duracao, pontos, times: {ac: {jogadores: []}, ...}, jogos: [{a, b, tabela?}]}
// gol   = {jogo, time, autor, passe?, seg}
// gol contra = {jogo, time, contra: true, autor?, seg}: time é quem ganha o gol; autor é o jogador do outro time

const VERSAO = 'https://www.gstatic.com/firebasejs/13.5.1/';
const AGORA = {'.sv': 'timestamp'}; // hora do servidor, nunca a do aparelho

export async function conecta(config) {
  const [app, bd, login] = await Promise.all(['app', 'database', 'auth'].map(m => import(`${VERSAO}firebase-${m}.js`)));
  const a = app.initializeApp(config, 'ptn-scoreboard'), db = bd.getDatabase(a), auth = login.getAuth(a);
  const p = cria({
    set: (c, v) => bd.set(bd.ref(db, c), v),
    update: (c, v) => bd.update(bd.ref(db, c), v),
    remove: c => bd.remove(bd.ref(db, c)),
  });
  bd.onValue(bd.ref(db, '.info/serverTimeOffset'), s => p.desvio = s.val() || 0);
  bd.onValue(bd.ref(db, 'placar/relogio'), s => p.relogio = s.val() || {gasto: 0});
  bd.onValue(bd.ref(db, 'placar/noite/duracao'), s => p.duracao = s.val() || p.duracao);
  p.entrar = (email, senha) => login.signInWithEmailAndPassword(auth, email, senha);
  p.aoConectar = f => bd.onValue(bd.ref(db, '.info/connected'), s => f(s.val() === true));
  return p;
}

// Todos os sinais. Cada função devolve uma Promise: se ela falhar, o sinal foi recusado.
export function cria({set, update, remove}) {
  const p = {
    desvio: 0, relogio: {gasto: 0}, duracao: 360,

    // Segundos já jogados. Use para mostrar no app o mesmo tempo do telão e para preencher o "seg" do gol.
    jogados() {
      const r = p.relogio, rolando = r.inicio ? Math.max(0, Date.now() + p.desvio - r.inicio) / 1000 : 0;
      return Math.min(p.duracao, (r.gasto || 0) + rolando);
    },

    aguardarSorteio: () => remove('placar'),
    prepararNoite(noite) {
      p.duracao = noite.duracao;
      return set('placar', {noite, tela: {fase: 'abre', jogo: 0}, relogio: {gasto: 0}});
    },
    irParaJogo: jogo => update('placar', {tela: {fase: 'jogo', jogo}, relogio: {gasto: 0}}),
    // "final" é opcional e acrescenta um jogo à lista no mesmo envio: {indice: 8, jogo: {a, b, tabela: false}}
    encerrarJogo: (jogo, final) => update('placar', {
      tela: {fase: 'fim', jogo}, relogio: {gasto: p.jogados()},
      ...(final ? {['noite/jogos/' + final.indice]: final.jogo} : {}),
    }),

    // Encerra a noite em qualquer jogo e informa o campeão: pênaltis, outro desempate ou noite interrompida
    encerrarNoite: (jogo, campeao) => update('placar', {tela: {fase: 'fim', jogo, campeao}, relogio: {gasto: p.jogados()}}),

    iniciar: () => set('placar/relogio', {gasto: p.jogados(), inicio: AGORA}), // também retoma
    pausar: () => set('placar/relogio', {gasto: p.jogados()}),
    zerar: () => set('placar/relogio', {gasto: 0}),

    // O id é do seu app e nunca muda. Repetir o envio, ou corrigir o gol, usa o mesmo id.
    gol: (id, g) => set('placar/gols/' + id, limpa(g)),
    apagarGol: id => remove('placar/gols/' + id),

    // Refaz o telão inteiro a partir do que está salvo no seu app. gols = {id: gol}
    sincronizar({noite, gols, tela, relogio}) {
      p.duracao = noite.duracao;
      return set('placar', {noite, tela, relogio, gols: Object.fromEntries(Object.entries(gols).map(([id, g]) => [id, limpa(g)]))});
    },
  };
  return p;
}

const limpa = ({jogo, time, autor, passe, contra, seg}) => ({
  jogo, time, ...(autor ? {autor} : {}), ...(contra ? {contra: true} : passe ? {passe} : {}), seg: Math.floor(seg),
});

// A mesma conta da tabela do telão. gols = lista de gols; n = quantos jogos já terminaram
export function tabela(noite, gols, n) {
  const {vitoria = 3, empate = 1} = noite.pontos || {}, r = {};
  for (const time in noite.times) r[time] = {time, pontos: 0, jogos: 0, vitorias: 0, saldo: 0, marcados: 0};
  noite.jogos.slice(0, n).forEach(({a, b, tabela}, i) => {
    if (tabela === false) return;
    const x = gols.filter(g => g.jogo === i && g.time === a).length, y = gols.filter(g => g.jogo === i && g.time === b).length;
    for (const [t, f, c] of [[a, x, y], [b, y, x]]) {
      const o = r[t]; o.jogos++; o.marcados += f; o.saldo += f - c;
      if (f > c) { o.vitorias++; o.pontos += vitoria } else if (f === c) o.pontos += empate;
    }
  });
  // Confronto direto: só os jogos entre os times iguais em pontos, vitórias e saldo
  const times = Object.values(r), base = o => [o.pontos, o.vitorias, o.saldo].join();
  for (const o of times) {
    const iguais = times.filter(x => base(x) === base(o)).map(x => x.time);
    o.direto = [0, 0, 0]; // pontos, saldo e gols
    if (iguais.length < 2) continue;
    noite.jogos.slice(0, n).forEach(({a, b, tabela}, i) => {
      if (tabela === false || !iguais.includes(a) || !iguais.includes(b) || (o.time !== a && o.time !== b)) return;
      const f = gols.filter(g => g.jogo === i && g.time === o.time).length;
      const c = gols.filter(g => g.jogo === i && g.time === (o.time === a ? b : a)).length;
      o.direto[0] += f > c ? vitoria : f === c ? empate : 0; o.direto[1] += f - c; o.direto[2] += f;
    });
  }
  const ordem = o => [o.pontos, o.vitorias, o.saldo, ...o.direto, o.marcados];
  return times.sort((a, b) => { const x = ordem(a), y = ordem(b), i = x.findIndex((v, i) => v !== y[i]); return i < 0 ? 0 : y[i] - x[i] });
}
