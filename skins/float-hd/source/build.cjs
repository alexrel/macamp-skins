const [kind,fc]=process.argv.slice(2)
if(!['Orbit','Air'].includes(kind))throw Error('Expected Orbit or Air')
A=kind==='Air'; O=!A
const name='MacAmp Float '+kind
const sheets=[
 ['MAIN',275,116,mainPanel,0,0],['TITLEBAR',344,87,titlebar,0,134],
 ['CBUTTONS',136,36,cbuttons,0,246],['SHUFREP',92,85,toggles,161,246],
 ['POSBAR',307,10,seek,0,354],['MONOSTER',58,24,mono,278,246],
 ['PLAYPAUS',42,9,playing,278,288],['NUMBERS',99,13,()=>numbers(false),0,299],
 ['NUMS_EX',108,13,()=>numbers(true),0,323],['TEXT',155,74,bitmap,0,388],
 ['VOLUME',68,433,()=>volume(false),375,0],['BALANCE',68,433,()=>volume(true),463,0],
 ['EQMAIN',275,315,equalizer,565,0],['EQ_EX',275,82,eqShade,565,337],
 ['PLEDIT',280,186,playlist,871,0],['GEN',194,109,()=>frame('GEN'),871,207],
 ['GENEX',130,75,genex,871,340],['MB',242,119,()=>frame('MB'),1174,0],
 ['VIDEO',234,119,()=>frame('VIDEO'),1174,145]
]
const bodies=sheets.map(([id,,,draw])=>{p=[];group(id,draw);return p.join('\n')})
const resolved=JSON.parse(execFileSync('../letters',[],{input:JSON.stringify(qs),maxBuffer:40e6}))
const commands=[{command:'page.rename',params:{name}},{command:'page.setBackground',params:{color:'#334967'}}]
for(let [i,[id,w,h,,x,y]] of sheets.entries()){
 const data='<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'"><defs>'+defs+'</defs>'+bodies[i].replace(/__(T\d+)__/g,(m,id)=>resolved[id])+'</svg>'
 if(/undefined|NaN|__T/.test(data))throw Error(id+' invalid SVG')
 commands.push({command:'file.import',params:{name:id+'.svg',data:Buffer.from(data).toString('base64'),center:false,x,y}})
}
fs.writeFileSync('import.json',JSON.stringify(commands))
const doc=name+'.figcraft'
execFileSync(fc,['run','import.json','--out',doc])
const info=execFileSync(fc,['info',doc],{encoding:'utf8'})
const ids=Object.fromEntries([...info.matchAll(/(\d+) FRAME "([^"]+)"/g)].map(m=>[m[2],m[1]]))
for(const [id,w,h] of sheets){
 const file='4x/'+id+'.png'
 if(!ids[id])throw Error('Missing '+id+'\n'+info)
 execFileSync(fc,['export',doc,'--node',ids[id],'--scale','4','--out',file])
 const png=fs.readFileSync(file)
 if(png.readUInt32BE(16)!==4*w||png.readUInt32BE(20)!==4*h)throw Error(id+' wrong size')
}
console.log(info.split('\n')[0],sheets.length+' sheets verified')
