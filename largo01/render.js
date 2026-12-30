// node ../render.js <salida> <inicio> <paso> <total> | node ../render.js <salida> still t1 t2 ...   (desde largo01/pN; VERT=1 = version vertical)
const{chromium}=require('playwright'),fs=require('fs'),R=__dirname+'/../';
(async()=>{const[,,out,k,n,tot]=process.argv,V=process.env.VERT,w=V?1080:1920,h=V?1920:1080,b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.log('ERR',e.message);process.exitCode=1});
await p.addInitScript(`globalThis.ANCHO=${w};globalThis.ALTO=${h}`);await p.goto('about:blank');
const f=fs.readFileSync(R+'node_modules/@fontsource/lilita-one/files/lilita-one-latin-400-normal.woff2').toString('base64');
await p.setContent(`<style>@font-face{font-family:"Lilita One";src:url(data:font/woff2;base64,${f})}</style><p style="font-family:Lilita One">a</p>`);await p.evaluate(`globalThis.ANCHO=${w};globalThis.ALTO=${h}`);
for(const s of[R+'engine.js',R+'hosts.js',R+'film.js',__dirname+'/base.js',__dirname+'/fondos.js'])if(fs.existsSync(s))await p.addScriptTag({path:s});
const J=f=>JSON.parse(fs.readFileSync(f)),dat=[J('env.json'),J('times.json'),J('words.json'),J('dur.json')];await p.evaluate(([e,T,D,d])=>{TM=T;WD=D;DUR=d;SH=1e9},dat);
for(const s of['../extra.js','parte.js'])if(fs.existsSync(s))await p.addScriptTag({path:s});
await p.evaluate(async([e])=>{await init(e);buildHosts();buildFilm();baseInit()},dat);
fs.mkdirSync(out,{recursive:true});const T=k=='still'?process.argv.slice(4).map(Number):null;
for(let i=T?0:+k;i<(T?T.length:+tot);i+=T?1:+n){const t=T?T[i]:i/30;fs.writeFileSync(`${out}/${String(i).padStart(4,'0')}.jpg`,Buffer.from(await p.evaluate(t=>{cuadro(X,t);return C.toDataURL('image/jpeg',.93).split(',')[1]},t),'base64'))}
await b.close()})();
