const fs=require('fs');const x=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(process.argv[2])),{env:{now:()=>performance.now()}}).exports;
require('readline').createInterface({input:process.stdin}).on('line',l=>{const[cmd,ms,f]=l.split('|');if(cmd=='new')return x.clear();
const t=Buffer.from(f);new Uint8Array(x.memory.buffer,x.buffer(),t.length).set(t);const m=x.search(t.length,+ms),sq=n=>'abcdefgh'[n%8]+(1+(n>>3));
console.log(sq(m&63)+sq(m>>6&63)+['','n','b','r','q'][m>>12],x.info(0),x.info(1))});
