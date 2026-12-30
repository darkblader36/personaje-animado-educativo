const{chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const[,,mode,...a]=process.argv;const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
const f=fs.readFileSync('node_modules/@fontsource/lilita-one/files/lilita-one-latin-400-normal.woff2').toString('base64');
await p.setContent(`<style>@font-face{font-family:"Lilita One";src:url(data:font/woff2;base64,${f})}</style><p style="font-family:Lilita One">a</p>`);
await p.addScriptTag({path:'scene.js'});await p.evaluate(e=>init(e),JSON.parse(fs.readFileSync('env.json')));
if(mode=='still'){fs.mkdirSync('st',{recursive:true});const sc=+a[0];let i=0;for(const t of a.slice(1)){fs.writeFileSync(`st/${String(i++).padStart(2,'0')}.jpg`,Buffer.from(await p.evaluate(([t,s])=>frame(t,s),[+t,sc]),'base64'))}}
else{const[k,n,tot]=a.map(Number);fs.mkdirSync('fr',{recursive:true});for(let i=k;i<tot;i+=n)fs.writeFileSync(`fr/${String(i).padStart(4,'0')}.jpg`,Buffer.from(await p.evaluate(t=>frame(t),i/30),'base64'))}
await b.close()})();
