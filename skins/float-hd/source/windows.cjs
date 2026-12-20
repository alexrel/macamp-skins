gradient('plate','0:edf4ff 7:ffffff 12:e7eff5 58:d1dbe6 86:b9c8d7 100:b9c8d7')
gradient('foot','0:b9c8d7 10:b9c8d7 24:e2eaf2 61:cdd8e4 88:adbdcc 94:dbe8f6 100:657389')
gradient('media','0:b9c8d7 7:b9c8d7 14:eaf2fa 56:c5d0dc 80:b9c8d7 93:e1eaf5 100:768595')
gradient('slotTop','0:65768b 36:889bae 100:ffffff')
const silver='#b9c8d7'
const row=(x,y,w,h,f)=>box(x,y,w,h,0,f)
const mirror=(w,flip,fn)=>flip?group('right'+p.length,fn,'translate('+w+' 0) scale(-1 1)'):fn()
function rail(right,h,y=0){
 const w=right?8:11
 at(0,y,()=>mirror(w,right,()=>{
   row(1,0,w-1,h,silver);row(1,0,1,h,'#8092a4');row(2,0,.65,h,'#f3f8ff')
   row(w-2,0,2,h,'#0a121d');row(w-2.5,0,.5,h,'#647589')
 }))
}
function cross(x,y,down=false,col=ink) {
 if(A&&!down){dot(x,y,3.46,'lip');dot(x,y,2.91,'key','#778895',.34)}
 for (let dir of [-1,1])line(x-1.26,y+dir*1.26,x+1.26,y-dir*1.26,down?'#0089de':col,down?.96:.8)
}
function topTile(i,dim,title,playlist=false){
 const corner=i==0||i==5, right=i==5, w=title?100:25
 const c=dim?'#637689':ink
 let d='',slits=[],edges=[]
 function gap(x1,x2,kind) {
    const a=kind=='start'?3:0, b=kind=='end'?3:0
    const h='M'+(x1+a)+' 5.55H'+(x2-b)+(b?'c4 0 4 5.9 0 5.9':'v5.9')+'H'+(x1+a)+(a?'c-4 0 -4 -5.9 0 -5.9':'v-5.9')+'Z'
    if(O) {
      slits.push(h)
      edges.push('M'+(x1+a)+' 5.55H'+(x2-b)+(b?'c4 0 4 5.9 0 5.9':'m0 5.9')+'H'+(x1+a)+(a?'c-4 0 -4 -5.9 0 -5.9':''))
    }else{
      const l=x1+(a?3:0),r=x2-(b?3:0)
      row(l,8.5,r-l,.75,'#f6f9ff');row(l,7.8,r-l,.7,'#899bae')
      if((a||b)&&!corner)for(let j=0;j<3;j++){
        let xx=a?l-3-j*2.9:r+3+j*2.9
        dot(xx,8.69,.78,white);dot(xx,8.02,.78,'#768a9c')
      }
    }
 }
 const gaps= title?[[0,16,'end'],[84,100,'start']]:[[[O?17:11,25,'start']],[[0,16,'end']],[],[[9,25,'start']],[[0,25,'full']],[[0,playlist?(A?4.6:3):6,'end']]][i]
 if(O) for(const args of gaps)gap(...args)
 const outer=!corner?'M0 1H'+w+'V20H0Z':right?'M0 1H11Q24 1 24 14V20H0Z':'M1 20V14Q1 1 14 1H25V20Z'
 path(outer+slits.join(''),'plate')
 for(const z of edges)path(z,'none','slotTop',.64)
 if(A) for(const args of gaps)gap(...args)
 if(corner)mirror(w,right,()=>{
    const end=right?8:11
    path('M1.5 20V14Q1.5 1.5 14 1.5H25','none','#8092a4',1)
    path('M2.32 20V14Q2.32 2.32 14 2.32H25','none','#f3f8ff',.65)
    path('M'+(end-2.5)+' 20V19.45Q'+(end-2.5)+' 16.5 '+(end+2.5)+' 16.5H25V20Z','#647589')
    path('M'+(end-2)+' 20V19.45Q'+(end-2)+' 17 '+(end+2.5)+' 17H25V20Z','#0a121d')
 })
 else {
    row(0,1,w,1,'#8092a4');row(0,1.995,w,.65,'#f3f8ff')
    row(0,16.5,w,.5,'#647589');row(0,17,w,3,'#0a121d')
 }
 if(title)label(50.5,8.43,title,6.79,c,'Text-Bold',.86)
 if(right)cross(15.875,8.5,false,c)
 if(right&&playlist){
    if(A){dot(6.875,8.5,3.46,'lip');dot(6.875,8.5,2.91,'key','#778895',.34)}
    titleMark(6.875,8.5,'shade',c)
 }
}
function footPart(which,h){
 const right=which=='right',fillPart=which=='tile',w=fillPart?25:125, media=h===38
 let d=fillPart?'M0 0H25V'+(h-1)+'H0Z':right?'M0 0H124V'+(h-12)+'Q124 '+(h-1)+' 113 '+(h-1)+'H0Z':'M1 0V'+(h-12)+'Q1 '+(h-1)+' 12 '+(h-1)+'H125V0Z'
 let start=fillPart?0:(right?0:19),end=fillPart?25:(right?102:125)
 let cy=media?5.82:7.4
 if(O){
   const r=media?1.56:1.91
   const a=fillPart||right?0:r,b=fillPart||!right?0:r
   let upper='M'+(start+a)+' '+(cy-r)+'H'+(end-b)
   let corner=b?'c'+(b*1.33)+' 0 '+(b*1.33)+' '+2*r+' 0 '+2*r:'v'+2*r
   let lower='H'+(start+a)+(a?'c'+(-1.33*a)+' 0 '+(-1.33*a)+' '+(-2*r)+' 0 '+(-2*r):'')
   path(d+upper+corner+lower+'Z',media?'media':'foot')
   path(upper+(b?corner:'m0 '+2*r)+lower,'none','slotTop',.57)
 }else path(d,media?'media':'foot')
 if(fillPart){
   row(0,0,w,2,'#0a121d');row(0,2,w,.57,'#f4f9fd')
   row(0,h-2,w,1,'#8092a4')
 } else mirror(w,right,()=>{
   const end=right?8:11
   path('M1.5 0V'+(h-12)+'Q1.5 '+(h-1.5)+' 12 '+(h-1.5)+'H125','none','#8092a4',1)
   path('M2.32 0V'+(h-12)+'Q2.32 '+(h-2.32)+' 12 '+(h-2.32)+'H125','none','#f3f8ff',.65)
   path('M'+(end-2.5)+' 0V.57Q'+(end-2.5)+' 2.57 '+(end+2.5)+' 2.57H125V0Z','#f4f9fd')
   row(end-2.5,0,.5,.57,'#647589')
   path('M'+(end-2)+' 0V.57Q'+(end-2)+' 2 '+(end+2.5)+' 2H125V0Z','#0a121d')
 })
 if(fillPart)row(0,h-2.645,25,.65,'#f3f8ff')
 if(A&&!media){
   row(start,7.4,end-start,.75,white);row(start,6.7,end-start,.7,'#899bae')
 }
 if(right)for(let k=0;k<3;k++){
   let x=104.6+k*3.38, y=h-4.04
   line(x,y+.38,x+5,y-4.62,white,1.24);line(x-.2,y,x+4.8,y-5,'#4d647c',.77)
 }
}
gradient('info','0:08111e 4:111d2c 5:405572 7:152433 10:0a1826 48:080f19 96:0e1927 100:172d40')
function mediaControls(which,isVideo) {
 const left=which=='left',right=which=='right',y=18
 if(left) {
    box(7.65,8.57,77.7,18.86,9.43,'lip')
    box(8.14,9.11,76.72,17.63,8.8,O?'puck':'knob')
    for(let i=0;i<5;i++)at(9+15*i,9,()=>mediaButton(i,isVideo,false))
 }
 const l=left?88:0,r=right?102:left?125:25
 const face=(dy,c)=>{
   let rr=8.7-dy
   path('M'+(l+(left?8.7:0))+' '+(y-rr)+'H'+(r-(right?8.7:0))+(right?'c'+(rr*1.333)+' 0 '+(rr*1.333)+' '+2*rr+' 0 '+2*rr:'v'+2*rr)+'H'+(l+(left?8.7:0))+(left?'c'+(-rr*1.333)+' 0 '+(-rr*1.333)+' '+(-2*rr)+' 0 '+(-2*rr):'')+'Z',c)
 }
 face(-.89,'lip');face(0,'info')
}
function mediaButton(i,video,down){
 const c=down?'#001f38':ink
 dot(7.5,9,7.03,'#293c51')
 dot(7.5,9,6.66,down?'electric':'key',down?'#63dafa':white,.41)
 at(7.5,down?9.51:9,()=>{
   if(video){
     if(i===0)path('M-3.4 -1V-3.1H-1 M1 -3.1H3.4V-1 M3.4 1V3.1H1 M-1 3.1H-3.4V1','none',c,1.15)
     if(i===1||i===2)label(0,.25,i+'x',6.51,c,'Text-Bold',-.14)
     if(i===3){box(-3.4,-2.3,6.8,4.6,.77,'none',c,.91);path('M-1 -1.38V1.38L1.5 0Z',c);line(-1.7,3.56,1.7,3.56,c,.84)}
   }else{
     if(i==0||i==1)group('arrow'+p.length,()=>path('M-2.6 0L2.6 -3.29V3.29Z',c),'scale('+(i?-1:1)+' 1)')
     if(i==2)box(-2.41,-2.41,4.82,4.82,.4,c)
     if(i==3){path('M2.8 .32A2.81 2.81 0 1 1 .5 -2.83','none',c,1.08);path('M.1 -4.42L2.87 -2.62L0 -1Z',c)}
   }
   if(i==4)path('M-3.12 .82L0 -2.83L3.12 .82Z M-3 1.86H3V2.98H-3Z',c)
 })
}
function frame(kind) {
 const gen=kind==='GEN',video=kind==='VIDEO'
 for(let dy of [0,21]){
   if(gen){
     for(let i=0;i<6;i++)at(i*26,dy,()=>topTile(i,!!dy))
   }else{
     for(const [x,i] of [[0,0],[26,2],[127,4],[153,5]])at(x,dy,()=>topTile(i,!!dy,i===2?(video?'VIDEO':'BROWSER'):null))
   }
 }
 for(let [right,x] of [[false,127],[true,139]]){
   at(x,42,()=>rail(right,29))
   if(gen)at(x+31,42,()=>rail(right,24))
 }
 at(148,42,()=>cross(1.875,5.5,true))
 for(let [which,x,y] of [['left',0,42],['right',0,gen?57:81],['tile',127,gen?72:81]]){
   at(x,y,()=>{footPart(which,gen?14:38);if(!gen)mediaControls(which,video)})
 }
 if(!gen)for(let i=0;i<5;i++)at(158+15*i,42,()=>mediaButton(i,video,true))
 if(gen)for(let y of [88,96]){
   let x=0
   for(let ch of 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'){
     const step=ch=='I'?3:'MW'.includes(ch)?7:'EFLSTJ'.includes(ch)?5:6
     row(x,y,1,7,'#536a83')
     label(x+1+step/2,y+3.43,ch,6.82,y==88?ink:'#637689','Text-Bold',0,'m',step-.92)
     x+=step+1
   }
   if(x>=194)throw Error(x)
   row(x,y,194-x,7,'#536a83')
 }
}
function genex(){
 const swatches=['0b1523','e3efff','111d2a','172536','e9f4ff','516476','155781','24384d','daeaff','496176','324259','0b1424','1b2a3e','23364b','17273c','6ad9ff','163758','132336','f6fcff','0f5a88','c6edff','163c5b']
 swatches.forEach((c,i)=>row(48+i*2,0,1,1,'#'+c))
 row(111,0,1,1,'#00c6ff')
 function control(x,y,w,h,down){
   box(x+.1,y+.1,w-.2,h-.2,3.48,'#071421')
   box(x+.73,y+.73,w-1.46,h-1.46,3,down?'electric':'key','#c5ebff',.42)
 }
 for(let n of [0,1]){
   control(0,15*n,47,15,n)
   control(56+14*n,31,14,28,n)
   control(84,31+14*n,28,14,n)
   for(let i=-1;i<=1;i++){
     line(60+14*n,45+i*2,66+14*n,45+i*2,ink,.72)
     line(98+i*2,35+14*n,98+i*2,41+14*n,ink,.72)
   }
   for(let dir=0;dir<4;dir++){
     let x=28*n+14*(dir%2),y=dir<2?31:45
     control(x,y,14,14,n)
     group('dir'+p.length,()=>path('M-3 1.8L0 -1.9L3 1.8Z',ink),'translate('+(x+7)+' '+(y+7)+') rotate('+[0,180,-90,90][dir]+')')
   }
 }
}
