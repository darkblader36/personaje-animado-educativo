const{chromium}=require('playwright'),fs=require('fs');
(async()=>{const[,,fn,out,k,n,tot]=process.argv;const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
const f=fs.readFileSync(__dirname+'/node_modules/@fontsource/lilita-one/files/lilita-one-latin-400-normal.woff2').toString('base64');
await p.setContent(`<style>@font-face{font-family:"Lilita One";src:url(data:font/woff2;base64,${f})}</style><p style="font-family:Lilita One">a</p>`);
for(const s of['engine.js','hosts.js',...(fn!='hostSheet'?['film.js']:[])])await p.addScriptTag({path:__dirname+'/'+s});if(fs.existsSync('ep.js'))await p.addScriptTag({path:'ep.js'});
const gg=fs.existsSync('gag/gags.js')&&!process.env.SIN_CHISTES;if(gg)for(const s of[__dirname+'/gag/lib.js','gag/gags.js'])await p.addScriptTag({path:s});
await p.evaluate(async([e,T,D,G])=>{if(typeof TM!='undefined'||typeof buildFilm=='function'){TM=T;WD=D}await init(e);buildHosts();if(typeof buildFilm=='function')buildFilm();if(typeof buildEp=='function')buildEp();if(typeof gagInit=='function')gagInit(G)},['env.json','times.json','words.json'].map((f,i)=>{const j=JSON.parse(fs.readFileSync(f));if(!i&&fs.existsSync('dur.json'))j.__D=JSON.parse(fs.readFileSync('dur.json'));return j}).concat(gg?[JSON.parse(fs.readFileSync('gag/gag.json'))]:[]));
fs.mkdirSync(out,{recursive:true});const T=k=='still'?process.argv.slice(5).map(Number):null;
for(let i=T?0:+k;i<(T?T.length:+tot);i+=T?1:+n){const t=T?T[i]:i/30;fs.writeFileSync(`${out}/${String(i).padStart(4,'0')}.jpg`,Buffer.from(await p.evaluate(([fn,t])=>{window[fn]?0:0;eval(fn)(X,t);return C.toDataURL('image/jpeg',.95).split(',')[1]},[fn,t]),'base64'))}
await b.close()})();
