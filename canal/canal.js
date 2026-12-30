// Imagenes del canal. Uso (desde ep5/): node ../canal/canal.js
const{chromium}=require('playwright'),fs=require('fs'),R=__dirname+'/..';
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
const f=fs.readFileSync(R+'/node_modules/@fontsource/lilita-one/files/lilita-one-latin-400-normal.woff2').toString('base64');
await p.setContent(`<style>@font-face{font-family:"Lilita One";src:url(data:font/woff2;base64,${f})}</style><p style="font-family:Lilita One">aÑ</p>`);
let en=fs.readFileSync(R+'/engine.js','utf8');const A="const cv=mk(w,h),x=cv.getContext('2d');x.translate(ox,oy);x.lineJoin='round';";
if(!en.includes(A))throw 'motor cambiado';
en=en.replace(A,"const cv=mk(w*2,h*2),x=cv.getContext('2d');cv._q=2;x.scale(2,2);x.translate(ox,oy);x.lineJoin='round';").replace("x.shadowBlur=o.gb||70","x.shadowBlur=2*(o.gb||70)").replace("blur(26px)","blur(52px)").replace("blur(9px)","blur(18px)");
await p.addScriptTag({content:"{const d=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(i,...a){return i._q&&a.length==2?d.call(this,i,a[0],a[1],i.width/i._q,i.height/i._q):d.call(this,i,...a)}}"});
await p.addScriptTag({content:en});for(const s of['hosts.js','film.js','ep5/ep.js','canal/dibujo.js'])await p.addScriptTag({path:R+'/'+s});
const J=n=>JSON.parse(fs.readFileSync(R+'/ep5/'+n));const e=J('env.json');e.__D=J('dur.json');
await p.evaluate(async([e,T,D])=>{TM=T;WD=D;await init(e);buildHosts();buildFilm();buildEp()},[e,J('times.json'),J('words.json')]);
for(const n of['perfil','perfil_b','portada'])fs.writeFileSync(`${__dirname}/${n}.png`,Buffer.from(await p.evaluate(n=>window['d_'+n]().toDataURL('image/png').split(',')[1],n),'base64'));
await b.close()})();
