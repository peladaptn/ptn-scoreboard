// Sentry: avisa quando o telão dá erro, com desempenho, logs e gravação de tela.
// O endereço (DSN) abaixo só permite enviar eventos e pode ficar público.
// Carrega sem travar a página: se o Sentry estiver fora do ar, o telão funciona igual.
{
const V='https://browser.sentry-cdn.com/11.30.0/';
// Ao trocar a versão, troque também os códigos de integridade: https://docs.sentry.io/platforms/javascript/install/cdn/
const ARQ=[['bundle.tracing.replay.logs.metrics.min.js','sha384-jds1oRPbDEryMDM/mi5+CbE4LVak84gW++oAI6fCV/CV97cPE6B6BopDnnfbtVv0'],
  ['contextlines.min.js','sha384-oSjtxJYx43fCAGypV1FPQHT4iGE4qNVPvwLwwcgEfzg584btDSgICeuPr02N73zP']];
const noAr=location.hostname==='ptn-scoreboard.vercel.app';
// O que acontece antes de o Sentry carregar fica guardado e é enviado depois
let fila=[],pronto=false;
const relata=window.relata=f=>{if(pronto)try{f(window.Sentry)}catch{}else if(fila.length<20)fila.push(f)};
const noErro=e=>{if(e.error)relata(s=>s.captureException(e.error))},naPromessa=e=>relata(s=>s.captureException(e.reason));
addEventListener('error',noErro);addEventListener('unhandledrejection',naPromessa);
const baixa=([a,i])=>new Promise((ok,falha)=>{const s=document.createElement('script');s.src=V+a;s.integrity=i;s.crossOrigin='anonymous';s.onload=ok;s.onerror=falha;document.head.append(s)});
baixa(ARQ[0]).then(()=>baixa(ARQ[1]).catch(()=>{})).then(()=>{
  const S=window.Sentry;
  S.init({
    dsn:'https://36d61d208f2ed46aebe18dbc5592aea4@o4512705038778368.ingest.us.sentry.io/4512705058701312',
    environment:noAr?'production':location.hostname.endsWith('.vercel.app')?'preview':'development',
    integrations:[S.browserTracingIntegration(),
      // Os textos aparecem na gravação: o placar é público, e sem eles não dá para entender a tela
      S.replayIntegration({maskAllText:false,blockAllMedia:false}),
      ...S.contextLinesIntegration?[S.contextLinesIntegration()]:[]],
    // No ar: 10% das visitas têm desempenho e gravação. Toda visita com erro é gravada
    tracesSampleRate:noAr?.1:1,replaysSessionSampleRate:noAr?.1:1,replaysOnErrorSampleRate:1,
    enableLogs:true});
  S.setTag('modo',window.PTN_FIREBASE&&!new URLSearchParams(location.search).has('demo')?'vivo':'demo');
  // Daqui em diante o próprio Sentry escuta os erros
  removeEventListener('error',noErro);removeEventListener('unhandledrejection',naPromessa);
  pronto=true;fila.forEach(relata);fila=[];
}).catch(()=>{fila=[]});
}
