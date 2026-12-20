const fs=require("fs"), {execFileSync}=require("child_process")
let A, B=false, O, p, qs=[]
const N=n=>String(+n.toFixed(3))
const ink='#202832', text='#edf5ff', cyan='#6ddcff', sub='#92a6bd', white='#ffffff', blue='#008bd7'
const fill=c=>c.startsWith('#')||c=='none'?c:'url(#'+c+')'
const props=(f,s,w,o)=>' fill="'+fill(f)+'"'+(s?' stroke="'+fill(s)+'" stroke-width="'+w+'" stroke-linejoin="round" stroke-linecap="round"':'')+(o==1?'':' opacity="'+o+'"')
const path=(d,f,s,w=.5,o=1)=>p.push('<path d="'+d+'"'+props(f,s,w,o)+' fill-rule="evenodd"/>')
const line=(x,y,a,b,c,w=.5,o=1)=>path('M'+x+' '+y+'L'+a+' '+b,'none',c,w,o)
const box=(x,y,a,b,r,f,s,w=.5,o=1)=>p.push('<rect x="'+x+'" y="'+y+'" width="'+a+'" height="'+b+'" rx="'+r+'"'+props(f,s,w,o)+'/>')
const oval=(x,y,rx,ry,c,s,w=.5,o=1)=>p.push('<ellipse cx="'+x+'" cy="'+y+'" rx="'+rx+'" ry="'+ry+'"'+props(c,s,w,o)+'/>')
const dot=(x,y,r,c,s,w=.5,o=1)=>oval(x,y,r,r,c,s,w,o)
const label=(x,y,txt,size,color=ink,font='Text-Semibold',tracking=0,anchor='m',max=200)=>{
 let id='T'+qs.length;qs.push({x,y,txt,size,font,tracking,anchor,max,id});p.push('<path d="__'+id+'__" fill="'+fill(color)+'" fill-rule="evenodd"/>')
}
const group=(name,fn,t='')=>{p.push('<g id="'+name+'"'+(t?' transform="'+t+'"':'')+'>');fn();p.push('</g>')}
const at=(x,y,fn)=>group('detail'+p.length,fn,'translate('+x+' '+y+')')
let defs=''
function gradient(id,stops,ori='v'){
 const radial=ori==='r', tag=radial?'radialGradient':'linearGradient'
 let attrs=radial?'cx="50%" cy="50%" r="50%"':ori==='v'?'x1="0%" x2="0%" y1="0%" y2="100%"':ori==='h'?'x1="0%" x2="100%" y1="0%" y2="0%"':'x1="0%" x2="100%" y1="0%" y2="100%"'
 defs+='<'+tag+' id="'+id+'" '+attrs+'>'+stops.split(' ').map(st=>{let [n,c,o]=st.split(':');return '<stop offset="'+n+'%" stop-color="#'+c+'" stop-opacity="'+(o||1)+'"/>'}).join('')+'</'+tag+'>'
}
gradient('al','0:fbfdff 4:e8eef5 23:dde4ec 66:c2ccd7 92:b0bbc8 100:9aa7b5')
gradient('plane','0:ffffff 18:e8edf4 41:d2dbe4 69:b5c0ce 86:cbd4de 100:97a3b1','d')
gradient('rim','0:ffffff 40:f0f6ff 71:a1adba 100:687789')
gradient('edge','0:fdfefe 12:bccee0 16:788898 23:f5faff 48:a9b8c7 64:f7fbff 83:a5b7c7 95:8292a3 100:e8f3ff','h')
gradient('knob','0:9eadc0 11:ffffff 20:edf2f9 42:c2ccda 62:f4f9fc 88:a2aebe 100:647587','h')
gradient('lip','0:51606e 22:7d8a97 53:b9c8d5 90:f3f8ff 100:ffffff')
gradient('inner','0:09111c 17:192738 62:50667b 100:e7f3ff')
gradient('lcd','0:101c2b 7:0c1724 49:060e18 86:091421 100:112438')
gradient('screen','0:172333 13:0d1827 55:09121f 94:0c1725 100:111f2e')
gradient('shimmer','0:ffffff:.18 48:bbd8fb:.045 75:a2cdff:.015 100:7ca6d8:0','d')
gradient('fade','0:b5eaff:0 42:d6f6ff:.54 52:ffffff:.85 63:c6e5ff:.47 100:bce7ff:0','h')
gradient('frost','0:f6fbff 12:f2f7fc 60:d5dee8 83:b5bfcc 97:d5dee9 100:e4edf6')
gradient('key','0:ffffff 15:f7fafc 51:e6edf4 84:ccd7e3 100:a5b2c0')
gradient('dark','0:354354 17:283647 53:192735 86:111e30 100:0c141f')
gradient('puck','0:36495b 12:25384c 52:102336 90:0b1724 100:1a3248')
gradient('electric','0:dafaff 19:8ae5ff 55:43c5fe 86:1aa8f6 100:087cc9')
gradient('lamp','0:edffff 27:87ecff 64:4bceff 100:007cce','r')
gradient('aura','0:5edfff:.62 40:27c5ff:.38 70:0c9bff:.17 100:2a9bff:0','r')
gradient('shadow','0:020c19:.8 55:041125:.5 85:142434:.19 100:243243:0','r')
gradient('eqfill','0:40d9ff:.6 40:24aeff:.3 100:009dff:0')
gradient('spectrum','0:c0f9ff 24:7de5ff 75:25baff 100:178cd7')
gradient('row','0:153955 45:104166 90:0f385c 100:10324b','h')
gradient('metalbar','0:fffffe 12:edf6fa 32:c9d4e0 51:aab6c5 78:dbe5ef 100:f5feff')
gradient('slot','0:080f1a 38:0d1c2c 80:4a627c 100:4a5d72','h')
gradient('cyanRim','0:f0ffff 30:a0f2ff 79:2fc7ff 100:097fcf')
gradient('steel','0:8393a7 15:ecf6ff 28:ffffff 60:9fabbb 83:cad4de 100:71849b','d')
function rectPath(x,y,w,h,r,c=false){
  let a=x+w,b=y+h,R=Math.min(r,w/2,h/2)
  if(!R)return 'M'+x+' '+y+'h'+w+'v'+h+'h-'+w+'Z'
  const t=(u,m,l,n)=>c?'L'+l+' '+n:'Q'+u+' '+m+' '+l+' '+n
  return 'M'+(x+R)+' '+y+'H'+(a-R)+t(a,y,a,y+R)+'V'+(b-R)+t(a,b,a-R,b)+'H'+(x+R)+t(x,b,x,b-R)+'V'+(y+R)+t(x,y,x+R,y)+'Z'
}
function shape(x,y,w,h,r,f,s,sw=.5,cut=B){if(cut)path(rectPath(x,y,w,h,r,true),f,s,sw);else box(x,y,w,h,r,f,s,sw)}
function shell(x,y,w,h,r,face='al',cut=B){
 shape(x,y+.9,w,h,r,'#394656','#475363',.38,cut)
 shape(x,y+.35,w,h,r,'steel',null,0,cut)
 shape(x,y,w,h,r,face,'rim',.75,cut)
 shape(x+.58,y+.54,w-1.16,h-1.16,Math.max(0,r-.5),'none','#f6fbff',.32,cut)
}
function custom(d,face='al'){
 at(0,.95,()=>path(d,'#475464','#313f4d',.4))
 at(0,.47,()=>path(d,'steel','steel',.47))
 path(d,face,'rim',.75)
}
function glass(x,y,w,h,r,face='lcd',cut=B){
 shape(x-.9,y-.88,w+1.8,h+2,r+.85,'lip',null,0,cut)
 shape(x-.36,y-.16,w+.72,h+.72,r+.3,'#050d17','#394756',.32,cut)
 shape(x+.25,y+.3,w-.5,h-.55,r,face,'#354961',.4,cut)
 const e=x+w-1
 path('M'+(x+1.1)+' '+(y+r+1)+'Q'+(x+1.1)+' '+(y+.8)+' '+(x+r+1)+' '+(y+.8)+'H'+(e-r)+'Q'+e+' '+(y+.8)+' '+e+' '+(y+r)+'Q'+(x+w*.25)+' '+(y+h*.25)+' '+(x+r*.57)+' '+(y+h*.64)+'Z','shimmer',null,0,.57)
 line(x+r,y+.94,x+w-r,y+.94,'fade',.46,.82)
}
function badge(x,y,w,h,title,on=true){
 const r=B?2.3:h/2
 shape(x,y,w,h,r,'lip')
 shape(x+.45,y+.5,w-.9,h-1,r-.4,on?'#11689c':'#7d8999')
 shape(x+.95,y+1,w-1.9,h-2.05,r-.65,on?'electric':'key',on?'#e4ffff':'#fff',.34)
 label(x+w/2,y+h/2+.1,title,5.85,on?'#072c4a':'#243244','Text-Bold',.02,'m',w-3)
}
function logo(x,y,s,c){
 at(x,y,()=>{for(let [xx,h] of [[-3,3],[-1,6],[1,8],[3,4]])line(xx*s,-s*h/2,xx*s,h*s/2,c,1.12*s)})
}
function title(txt,main=false,pl=false,ink="#202832"){
 const yy=pl?8.9:7.55
 const y=O?8.25:yy, x=137.5
 if(B){
  for(const dir of [-1,1])for(let i=0;i<7;i++){
   const X=x+(42+3.2*i)*dir
   line(X-1.25,y+1.7,X+1.25,y-1.7,'#fff',1.47)
   line(X-1.25,y+1.28,X+1.25,y-2.12,'#526271',1.23)
  }
 }
 if(main){
  let xx=O?10.25:10.8
  for (let i=-1;i<=1;i++)line(xx-2.3,y+1.85*i,xx+2.3,y+1.85*i,ink,.94)
  logo(116.5,y,.77,'#036fa2')
 }
 label(x+(main?3.9:0),y+.1,txt,main?7.15:6.65,ink,'Text-Bold',B?1.08:.83)
 const xs=main?[245.875,255.875,265.875]:[pl?256.875:255.875,265.875]
 xs.forEach((xx,i)=>{
  const cy=8.5
  if(!O){dot(xx,cy,3.46,'lip'); dot(xx,cy,2.91,'key','#778895',.34)}
  if(i==xs.length-1)for(let d of [-1,1])line(xx-1.26,cy+d*1.26,xx+1.26,cy-d*1.26,ink,.8)
  else if(i==0&&main)line(xx-1.42,cy+.65,xx+1.42,cy+.65,ink,.89)
  else box(xx-1.47,cy-.98,2.94,1.96,.41,'none',ink,.67)
 })
}

const icons={
 back:'M-5 -4H-3.8V4H-5ZM4.6 -4.2V4.2L-2.9 0Z',next:'M5 -4H3.8V4H5ZM-4.6 -4.2V4.2L2.9 0Z',
 play:'M-3.3 -4.7Q-3.3 -5.6 -2.35 -5.04L5.05 -.65Q6.05 0 5.05 .65L-2.35 5.04Q-3.3 5.6 -3.3 4.7Z',
 pause:'M-3.5 -4H-1.08V4H-3.5ZM1.08 -4H3.5V4H1.08Z',stop:rectPath(-3.65,-3.65,7.3,7.3,.92),
 eject:'M-5 1L0 -4.35L5 1ZM-4.85 2.3H4.85V3.85H-4.85Z',
 repeat:'M1.75 -5.55L5 -3L1.75 -.45V-2.22H-2.25C-4.6 -2.22 -4.65 .52 -3.87 1.43L-4.99 2.42C-6.9 .2 -5.8 -3.79 -2.25 -3.79H1.75ZM-1.75 5.55L-5 3L-1.75 .45V2.22H2.25C4.6 2.22 4.65 -.52 3.87 -1.43L4.99 -2.42C6.9 -.2 5.8 3.79 2.25 3.79H-1.75Z',
 shuffle:'M-6 -3.7H-4Q-2.8 -3.7 -1.4 -2.3L-.9 -1.7L-2 -.53Q-3 -2.2 -4.2 -2.2H-6ZM-6 2.2H-4.3C-1.8 2.2 -.84 -3.7 2.6 -3.7H3.2V-5.4L6.3 -3L3.2 -.5V-2.2H2.7C.35 -2.2 -.64 3.7 -4.1 3.7H-6ZM.14 1.85L1.2 .7Q2.1 2.2 2.9 2.2H3.2V.5L6.3 3L3.2 5.4V3.7H2.8Q1.5 3.7 .14 1.85Z',
 bolt:'M.3 -6.1H4.7L1 .12H4.2L-3 6.9L-1 1H-4Z',
 plus:'M-5 -.8H-.8V-5H.8V-.8H5V.8H.8V5H-.8V.8H-5Z',
 minus:'M-5 -.82H5V.82H-5Z',
 select:'M-5 0L-3.7 -1.3L-1.25 1.15L3.8 -4L5.15 -2.6L-1.25 3.92Z',
 folder:'M-5 -3.6H-.8L.6 -2.3H5V3.75H-5ZM-3.9 -2.5V2.65H3.9V-1.2H.18L-1.3 -2.5Z',
 vol:'M-4 -1.6H-2.6L.15 -3.8V3.8L-2.6 1.6H-4ZM1.25 -1.9L2 -2.55Q4.05 0 2 2.55L1.25 1.87Q2.78 0 1.25 -1.9Z'
}
function icon(id,x,y,s=1,c=ink){
 if(id=='dots'){[-3.6,0,3.6].forEach(t=>dot(x+t*s,y,1.1*s,c));return}
 group('icon'+p.length,()=>path(icons[id],c,c,.13),'translate('+x+' '+y+') scale('+s+')')
}
function playKey(x,y){
 if(!O){dot(x,y+.3,11.42,'lip');dot(x,y,10.65,'#344458');dot(x,y,10.02,'edge')}
 else shell(x-13,y-13,26,26,13,'edge',false)
 dot(x,y+.17,O?11.5:9.77,'#0d1825')
 dot(x,y,O?10.7:9.16,'aura')
 dot(x,y,O?10.05:8.48,'puck','cyanRim',O?1.24:1.04)
 dot(x,y,O?8.87:7.55,'none','#4784a7',.38)
 dot(x,y,O?9:7.2,'aura',null,0,.55)

}
function key(x,y,w,h,name,on=false,mode='normal'){
 const r=B?2.75:Math.min(w,h)/2
 if(O) shell(x-w/2,y-h/2,w,h,r,'plane')
 else {
  shape(x-w/2-.55,y-h/2-.3,w+1.1,h+1.32,r+.58,'lip')
  shape(x-w/2,y-h/2,w,h,r,'#394450')
 }
 const dark=B||on
 shape(x-w/2+.7,y-h/2+.78,w-1.4,h-1.42,r-.68,dark?(on?'puck':'dark'):'key',on?cyan:(dark?'#94a8bd':'#fcffff'),.45)
 if(on){oval(x,y,w*.6,h*.7,'aura',null,.5,.48)}
 if(name=='shuffle'&&w>32){
   icon(name,x-6,y,.86,on?cyan:ink)
   dot(x+8,y,1.8,'#0a1e2a','#536674',.4);dot(x+8,y,1.32,'lamp')
 }else if(name) icon(name,x,y,mode=='small'?.76:.92,on?cyan:dark?text:ink)
}
