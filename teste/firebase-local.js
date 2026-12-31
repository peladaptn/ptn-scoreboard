// Substitui o Firebase no ambiente de teste: as leituras e gravações vão para a página que junta telão e simulador.
{
const ouve=[];let P,tem=false;
const caminho=r=>'/'+r.split('/').filter(Boolean).join('/'),foto=v=>({val:()=>v});
const envia=(op,c,v)=>{parent.postMessage({ptn:1,op,c:caminho(c),v},'*');return Promise.resolve()};
addEventListener('message',({data:d,source})=>{if(source!==parent||!d?.ptn)return;P=d.placar;tem=true;for(const f of ouve)f(foto(P))});
window.PTN_FIREBASE={teste:true};
window.PTN_LOCAL={initializeApp:()=>1,getDatabase:()=>1,ref:(_,c)=>c,
  onValue(c,f){if(c==='placar'){ouve.push(f);if(tem)f(foto(P));else envia('le',c)}else f(foto(c.endsWith('connected')?true:0))},
  set:(c,v)=>envia('set',c,v),update:(c,v)=>envia('update',c,v),remove:c=>envia('remove',c),
  push:()=>({key:'g'+Date.now().toString(36)+Math.random().toString(36).slice(2,6)}),
  getAuth:()=>1,onAuthStateChanged:(_,f)=>f({uid:'teste'}),signOut:()=>Promise.resolve()};
}
