const lit='#65dfff', press='#007bb9', sleepy='#63778e'
function mainPanel(){
 if(O)orbitBody('main')
 else{
   shell(.9,1,273.2,80.65,12)
   shell(5.7,86,263.6,23.9,11.95)
 }
 if(O){
   glass(4.55,16.6,97.12,50.9,13)
   glass(108.26,16.6,162.34,37.5,12)
   line(21,25,21,59,'#32526a',.47)
 }else{
   glass(6,15.6,263,55.3,8.2)
   line(104.2,23,104.2,63,'#344454',.46)
 }
 for(const y of [29.95,35.05])dot(73.45,y,1.02,text)
 label(138,46,'KBPS',5.42,sub,'Text-Semibold',.19)
 label(176,46,'kHz',5.7,sub,'Text-Semibold',.07)
 icon('vol',104.84,63.5,.62,O?ink:sub)
 const y=O?98.48:97.48
 if(O){
   for(const x of [26,74.6,96.5,119])key(x,y,19.3,19.3)
   group('Play-ring',()=>playKey(0,0),'translate(50.5 '+y+') scale(.846)')
   dot(253.18,y+.58,10.8,'#47596e')
   dot(253.18,y,10.8,'steel','#f6fdff')
   dot(253.18,y,9.35,'puck','#192435',.45)
   icon('bolt',253.18,y,.99,cyan)
 }else{
   box(14.2,y-8.35,116.7,17.42,8.5,'lip')
   box(14.86,y-7.64,115.38,15.3,7.66,'#8896a8')
   box(15.22,y-7.34,114.6,14.56,7.28,'key')
   for(let x of [84.8,107.4]){
     line(x-.23,y-4.45,x-.23,y+4.45,'#9dabb8',.55)
     line(x+.29,y-4.45,x+.29,y+4.45,'#fafbfe',.61)
   }
   playKey(50.5,y)
   line(161.4,y-6,161.4,y+6,'#9daabb',.6)
   line(162,y-6,162,y+6,'#ecf6ff',.58)
   dot(251.8,y,7.75,'metalbar','#f6f8fb',.46)
   icon('bolt',251.8,y,.96,'#314558')
 }
 key(147,y,O?19.9:18.5,O?19.9:15.4)
 for(const [x,w] of [[187.5,O?39.2:36.45],[224,O?22.3:24.8]]){
   box(x-w/2-.5,96.9-7,w+1,15.1,7.55,'lip')
 }
}
function cbuttons(){
 for(const down of [0,1]){
  for(let [id,x,y] of [['back',O?10:11.5,9],['play',34.3,9],['pause',O?58.6:57.5,9],['stop',80.5,9],['next',103,9],['eject',125,8]]){
    let z=y+(O?1.4:.43)+down*(y*2+.28)
    if(down)dot(x,z,6.36,id==='play'?'electric':'puck',lit,.45)
    icon(id,x,z,(id==='eject'?.76:id==='play'?.97:.9)*(down?.84:1),down?(id==='play'?ink:lit):id==='play'?'#c6f8ff':ink)
  }
 }
}
function toggles(){
 for(let on of [0,1])for(let down of [0,1]){
   let y=30*on+15*down+7.5
   for(let [n,x,w] of [['repeat',14,O?22:24.6],['shuffle',51.5,O?39:36.3]]){
     box(x-w/2,y-6.78,w,13.56,6.78,on?'puck':'key',down?lit:on?'cyanRim':'rim',.8)
     if(on)oval(x,y,w/2,7.35,'aura')
     if(down)box(x-w/2+.53,y-6.3,w-1.06,12.6,6.3,'#061933',null,0,.4)
     const shuffle=n==='shuffle'
     icon(n,x-(shuffle?5:0),y+down*.54,shuffle?.86:.89,on||down?lit:ink)
     if(shuffle){dot(x+8,y,1.85,'#0a1e2a','#627587',.4);dot(x+8,y,1.4,on?'lamp':'#5b7185')}
   }
   for(let [i,id] of ['EQ','PL'].entries()){
      badge(46*down+23*i+.59,61+12*on+.22+down*.45,21.75,11.08,id,!!on)
      if(down)box(46*down+23*i+1.13,62+12*on,20.8,9.92,4.9,'#062747',null,0,.27)
   }
 }
}
function slideCap(x,y,down){
 box(x-5.7,y-3.12,11.4,6.76,3.38,'#253645')
 box(x-5.18,y-2.71,10.36,5.57,2.78,down?'electric':'metalbar','#e0f4ff',.33)
 for(let i=-1;i<=1;i++)line(x+i*1.62,y-1.3,x+i*1.62,y+1.3,down?ink:'#516273',.62)
}
function volume(balance){
 for(let i=0;i<28;i++){
    let y=i*15+6.5, x=balance?16:7,w=balance?24:51
    line(x,y+.52,x+w,y+.52,'#c4d5df',3.28)
    line(x,y,x+w,y,'#3c5062',2.8)
    line(x,y,x+w,y,'#0d1927',1.73)
    if(i>0)line(balance?x+12-i*12/27:x,y,balance?x+12+i*12/27:x+i*w/27,y,O?'#1ab3fe':lit,1.34)
    if(balance)for(let a of [11,45])line(a,y-1.56,a,y+1.56,O?ink:sub,.78)
 }
 for(const down of [0,1])slideCap(down?7:22,427.5,down)
}
function seek(){
 let y=O?2.88:4.23
 line(1.64,y+.72,246.29,y+.72,'#f2f7fa',3.12)
 line(1.64,y,246.29,y,'#374c60',3.12)
 line(1.64,y,246.29,y,'#101c28',1.71)
 line(1.64,y,246.29,y,'#2294cf',.74)
 for(let down of [0,1]){
   const x=262.5+30*down
   box(x-10.5,y-2.59,21,5.7,2.82,down?'electric':'metalbar','#364758',.51)
   box(x-9.92,y-2.01,19.84,4.49,2.25,'none','#fff',.45)
   for(let n=-2;n<=2;n++)line(x+n*1.57,y-1.02,x+n*1.57,y+1.5,'#394e63',.55)
 }
}
function titleMark(x,y,id,col){
 if(id==='close')for(let d of [-1,1])line(x-1.26,y+d*1.26,x+1.26,y-d*1.26,col,.96)
 if(id==='shade')box(x-1.47,y-.98,2.94,1.96,.41,'none',col,.81)
 if(id==='min')line(x-1.42,y+.65,x+1.42,y+.65,col,1.04)
 if(id==='menu')for(let i=-1;i<2;i++)line(x-2.3,y+1.85*i,x+2.3,y+1.85*i,col,1)
}
function mini(eq,dim){
 box(.45,.45,274.1,13.1,6.45,'al','rim',.75)
 const c=dim?sleepy:ink
 if(eq){
   label(32,7.22,'EQUALIZER',6.44,c,'Text-Bold',.4)
   for(let [x,w] of [[61,97],[164,42]]){
      box(x,4.51,w,5.9,2.95,'lcd','lip',.48)
      line(x+2,7.5,x+w-2,7.5,'#466c83',.65)
   }
   logo(225,7.65,.82,press)
 }else{
   logo(22,7,.69,press)
   label(50,7.16,'MACAMP',7.02,c,'Text-Bold',.82)
   titleMark(O?10.25:10.8,O?8.25:7.55,'menu',c)
   box(76,1.8,85,10.4,5.2,'lcd','lip',.53)
   miniColon(145.5,7)
   for(let [i,x] of [171.5,180.5,190.5,200.5,209.5,219.5].entries())icon(actions[i],x,7.25,.53,i===1?press:c)
   titleMark(245.875,8.5,'min',c)
 }
 titleMark(255.875,8.5,'shade',c)
 titleMark(265.875,8.5,'close',c)
}
const actions=['back','play','pause','stop','next','eject']
function miniColon(x,y){for(let i of [-1,1])dot(x,y+1.26*i,.44,lit)}
function titlebar(){
 for(let dim of [0,1]){
   at(27,dim*15,()=>title('MACAMP',true,false,dim?sleepy:ink))
   at(27,29+13*dim,()=>mini(false,dim))
   const c=dim?press:ink
   titleMark(18+1.875,5.5+dim*9,'close',c)
   titleMark(10.875,5.5+dim*9,'min',c)
   titleMark((O?4.25:4.8),(O?5.25:4.55)+dim*9,'menu',c)
   for(const y of [18,27])titleMark(dim*9+1.875,y+5.5,'shade',c)
 }
 box(.5,37,16,5,2.5,'lcd')
 for(let x of [17,20,23])box(x+.1,36.34,2.8,6.21,1.4,'electric',ink,.23)
 for(let [i,y] of [7,14.5,21.5,29,36.5].entries()){
   dot(308,y,1.22,'#6986a0','#243646',.4)
   let x=308+i*8
   dot(x,44+y,3.23,'aura');dot(x,44+y,1.75,'lamp')
 }
}
function eqShade(){
 for(let i of [0,1]){
   at(0,i*15,()=>mini(true,i))
   box(4+i*10,30,3,7,1.43,'electric',ink,.22)
   titleMark(1.875,43.5+i*9,'shade',i?press:ink)
   titleMark(12.875,43.5+i*9,'close',i?press:ink)
 }
}
function mono(){
 for(let i of [0,1]){
   label(13,5.22+12*i,'STEREO',5.27,i?'#6a829a':lit,'Text-Bold',.17)
   label(42,5.22+12*i,'MONO',5.27,i?'#6a829a':lit,'Text-Bold',.17)
 }
}
function playing(){
 for(let [i,name] of ['play','pause','stop'].entries())icon(name,4.46+i*9,4.5,.75,lit)
 dot(37.5,4.5,1.08,'lamp');dot(40.5,4.5,1.08,'#ff8b48')
}
function numbers(extra){
 for(let i=0;i<10;i++)label(4.5+9*i,6.48,String(i),16.05,'#f5fbff','Display-Medium',0,'m',8.04)
 if(extra)row(101,6,5,1,text)
}
function bitmap(){
 const rows=['ABCDEFGHIJKLMNOPQRSTUVWXYZ"@','0123456789….:()-\'!_+\\/[]^&%,=$#','ÄÖÅ?*']
 for(let b=0;b<4;b++)for(let [i,r] of rows.entries()){
   for(let [j,ch] of [...r].entries()){
     const accents=i===2&&j<3, tall='()[]/\\$'.includes(ch)
     const sz=accents?5.07:tall?5.66:6.43
     label(2.5+j*5,(accents?3.77:tall?2.75:3.03)+6*i+18*b,ch,sz,b%2?lit:'#e9f3ff','Text-Semibold',0,'m',4.37)
   }
 }
}
