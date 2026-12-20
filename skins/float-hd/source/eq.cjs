function curveGrid(){
 for(let i=0;i<=10;i++)line(6+10.13*i,3.22,6+10.13*i,15.8,'#304357',.33)
 for(let y of [5.25,13.75])line(4.88,y,108.12,y,'#243b51',.4)
 line(1.55,9.5,111.45,9.5,'#557592',.66)
}
function eqPanel(){
 if(O) {
   orbitBody('eq')
   glass(6.2,42,56.86,66.3,10.35,'screen')
   glass(72.3,42,196.6,66.3,10.35,'screen')
   glass(84.4,16.38,116.3,20.55,10.2)
 }else{
   shell(.9,1,273.2,35.8,10.1)
   shell(4.9,41.1,265.2,69.5,10.8,'frost')
   for(let [x,a,b] of [[67.8,46.5,105],[11.4,54,97],[263.4,54,97]]){
     line(x,a,x,b,'#8f9eaf',.52);line(x+.54,a,x+.54,b,white,.55)
   }
   for(let s of [-1,1]){
     let x=137.5+s*33
     line(x,8.28,x+s*53,8.28,white,.78)
     line(x,7.57,x+s*53,7.57,'#8695a6',.72)
     for(let n=0;n<3;n++){
       let u=x+s*(57+3.04*n)
       dot(u,8.17,.83,white);dot(u,7.56,.83,'#798b9c')
     }
   }
   glass(6.18,13.65,262.64,20.33,7.55)
   for(let x of [79.53,205.5]){
     line(x,17.84,x,29.78,'#000813',.71);line(x+.67,17.84,x+.67,29.78,'#395366',.51)
   }
 }
 const sx=O?48.2:50.7
 for(let [n,y] of [['+12',48],['0 dB',68.5],['−12',89]]){
   for(let x of [sx-9.9,sx+9.9])line(x-1.2,y,x+1.2,y,A?'#556477':sub,.6)
   label(sx,y,n,5.82,A?'#344354':text,'Text-Semibold',.05,'m',14.83)
 }
 for(let i=-3;i<=3;i++)if(i)dot(sx,68.5+i*5.48,.58,A?'#748296':'#60778d')
 for(let [i,name] of ['PRE','60','170','310','600','1K','3K','6K','12K','14K','16K'].entries()){
   let x=i?84.5+18*(i-1):27.5
   label(x,O?102.84:103.4,name,i?5.59:5.67,O?text:ink,'Text-Semibold',0,'m',14.2)
   if(i===0||O)for(let j=-4;j<=4;j++){
     let y=68.5+j*5.55
     line(x-6.52,y,x-(j?5.52:4.13),y,O?(j?'#617e96':text):(j?'#748293':ink),j?.55:.78)
   }
   else for(let d of [-1,1])line(x+d*4.8,68.5,x+d*6.38,68.5,ink,.73)
 }
}
function eqTrack(frame){
 const x=6.5
 if(A){
   box(x-3.36,6.6,6.72,52.64,3.35,'lip')
   box(x-2.88,7,5.76,51.3,2.88,'knob')
   box(x-1.66,7.4,3.32,50.5,1.65,'#111d2c','#798594',.4)
 }else{
   box(x-2.25,6.85,4.5,51.1,2.25,'#0c141e','#475b70',.4)
   line(x-1.42,8.8,x-1.42,56.1,'#05090d',.83)
 }
 const y=Math.max(8.9,Math.min(56,56.5-frame*51/27))
 line(x,y,x,56.3,'#0693e8',2.1);line(x,y,x,56.3,cyan,1.05)
}
function eqGrip(down){
 const x=5.5,y=5.5,r=O?1.12:2.45
 shape(.24,.86,10.52,9.72,r,'#131e2a','#526578',.43,O)
 shape(.58,1.16,9.84,8.46,r,down?'electric':'metalbar',down?'cyanRim':'rim',.54,O)
 for(let z of [-2.34,2.05]){
   line(2.2,y+z+.32,8.8,y+z+.32,white,.45)
   line(2.2,y+z,8.8,y+z,'#718399',.46)
 }
 line(.88,y,10.12,y,'#243443',1.36)
 if(O||down)line(1.8,y,9.2,y,cyan,.71)
}
function toggleBadge(n,w,on,down){
 const c=on?'#052745':ink
 box(.1,.34,w-.2,11.45,5.72,'lip')
 box(.61,.8+down*.44,w-1.22,10.22,5.11,down?'steel':on?'electric':'key',on?'cyanRim':'rim',.51)
 if(A&&n==='ON'){
   dot(6.07,6,1.93,'#074069','#acfdff',.32)
   dot(6.07,6,1.22,on?'lamp':'#556979')
 }
 if(A&&n==='PRESETS')for(let [i,dy] of [0,-1.45,1].entries()){
    const x=4.65+2.19*i
    line(x,3.9,x,8.1,c,.68);line(x-.66,6+dy,x+.66,6+dy,c,.92)
 }
 label(w/2+(A&&n==='ON'?2.52:A&&n==='PRESETS'?4.25:0),6+down*.54,n,A?5.94:5.85,c,'Text-Bold',.03)
}
function equalizer(){
 group('Panel',eqPanel)
 for(let i of [0,1]){
   at(0,134+15*i,()=>title('EQUALIZER',false,false,i?sleepy:ink))
   titleMark(1.875,121.5+9*i,'close',i?press:ink)
   at(0,164+12*i,()=>eqGrip(i))
   at(224,164+12*i,()=>toggleBadge('PRESETS',44,false,i))
   for(let on of [0,1]){
      let x=10+on*59+i*118
      at(x,119,()=>toggleBadge('ON',26,on,i))
      at(x+26,119,()=>toggleBadge('AUTO',32,on,i))
   }
 }
 for(let i=0;i<28;i++)at(13+i%14*15,164+65*Math.floor(i/14),()=>eqTrack(i))
 at(0,294,curveGrid)
 row(115,294,1,19,'spectrum')
 row(0,314,113,1,'#6a94bd')
}
