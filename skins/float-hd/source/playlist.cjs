function plBase(part,w){
 const l=part==='left',r=part==='right'
 // The slot and the two edge highlights continue through each repeat.
 const panel=l?'M125 8H16C-3 8 -3 37 16 37H125Z':r?'M0 8H134C153 8 153 37 134 37H0Z':'M0 8H'+w+'V37H0Z'
 if(O){
   let cut=l?'M125 4H26C23.6 4 23.6 7 26 7H125':r?'M0 4H119C121.4 4 121.4 7 119 7H0':'M0 4H'+w+'V7H0'
   let join=l?'M1 0Q1 3 5 6Q7.8 8 5 12C-3 23 2 37 16 37H125V0Z':r?'M149 0Q149 3 145 6Q142.2 8 145 12C153 23 148 37 134 37H0V0Z':'M0 0H'+w+'V37H0Z'
   path(join+cut+'Z','media')
   path(l||r?cut:'M0 4H'+w+'M0 7H'+w,'none','slotTop',.55)
   path(l?'M125 9.1H16C-1 9.1 -1 35.2 16 35.2H125Z':r?'M0 9.1H134C151 9.1 151 35.2 134 35.2H0Z':'M0 9.1H'+w+'V35.2H0Z','deck')
 }else{
   path(l?'M1 0Q3.2 5.4 14 5.4H125V0Z':r?'M149 0Q146.8 5.4 136 5.4H0V0Z':'M0 0H'+w+'V5.4H0Z','foot')
   path(panel,'al')
 }
 if(l||r)mirror(w,r,()=>{
   path('M1 0H2L2.52 2L1.57 2Z','#8092a4')
   path('M2 0H2.65L3.2 2H2.52Z','#f3f8ff')
   let x=r?6:9
   path('M'+(x-.5)+' 0Q'+(x-.5)+' 2.57 14 2.57H'+w+'V0Z','#f3f9ff')
   path('M'+x+' 0Q'+x+' 2 14 2H'+w+'V0Z','#0a121d')
 })
 else{row(0,0,w,2,'#0a121d');row(0,2,w,.57,'#f3f9ff')}
 if(l){
   if(A)box(14,9.35,109,15.3,7.65,'key','#7e91a5',.64)
   ;['plus','minus','select','dots'].forEach((n,i)=>{
     let x=25+i*29
     if(O)key(x,17,16.46,16.46,n)
     else {icon(n,x,17,.91);if(i)line(x-14.5,12.8,x-14.5,21.2,'#91a1b5',.51)}
   })
 }
 if(r){
   glass(1.18,9.1,100.92,23.98,8.35)
   actions.forEach((n,i)=>icon(n,[8.5,17.5,27.5,37.5,46.5,55.5][i],26.5,.48,text))
   miniColon(84.5,26)
   key(117,17,A?20.4:16.46,A?15.3:16.46,'folder')
   box(134.5,1.44,9,12.75,4.5,'#152335','#768a9f',.48)
   for(let i=0;i<2;i++){
     let y=5.1+i*5.47
     path('M136.6 '+(y+(i?-1.1:1.1))+'h4.8l-2.4 '+(i?2.4:-2.4)+'Z',text)
   }
   for(let i=0;i<3;i++)line(129+i*3.15,30.8,134+i*3.15,25.8,O?sub:sleepy,1.07)
 }
}
function playlist(){
 for(let dim of [0,1]){
   for(let [x,i] of [[0,0],[26,2],[127,4],[153,5]])at(x,dim*21,()=>topTile(i,dim,i===2?'PLAYLIST':null,true))
   at(99,42+dim*15,()=>{
      path('M0 1H42Q49 1 49 7T42 13H0Z','al')
      path('M0 2.5H23C29 2.5 29 11.5 23 11.5H0Z','#0b1523')
      titleMark(31.875,7,'shade',dim?sleepy:ink)
      titleMark(40.875,7,'close',dim?sleepy:ink)
   })
   at(52+dim*9,53,()=>{
     box(1,0,6,18,3,dim?'electric':'steel','#182f49',.65)
     for(let y of [7.5,9,10.5])line(2.4,y,5.6,y,'#4b6278',.73)
   })
 }
 at(72,42,()=>{
   path('M25 1H8C-1 1 -1 13 8 13H25Z','al')
   path('M25 2.5H8C1 2.5 1 11.5 8 11.5H25Z','#0b1523')
   row(0,16,25,12,'al');row(0,17.5,25,9,'#0b1523')
 })
 at(0,42,()=>rail(false,29));row(11,42,1,29,'#0a121d')
 at(43,42,()=>rail(true,29));row(31,42,12,29,'#0a121d')
 row(39,42,2,29,'#35475c');row(39.5,42,1,29,'#090f18')
 titleMark(53.875,47.5,'close',press)
 for(let x of [63.875,151.875])titleMark(x,47.5,'shade',press)
 at(0,72,()=>plBase('left',125));at(126,72,()=>plBase('right',150))
 at(179,0,()=>plBase('tile',25))
 at(205,0,()=>{plBase('tile',75);glass(0,10,75,20,8)})
 const menus=[['URL','DIR','FILE'],['ALL','CROP','SEL','MISC'],['INV','NONE','ALL'],['SORT','INFO','OPT'],['NEW','SAVE','LOAD']]
 menus.forEach((items,k)=>items.forEach((n,i)=>{
   for(let on of [0,1])at([0,54,104,154,204][k]+on*23,111+i*19,()=>{
      let top=i===(k===1?3:0),bottom=i===2
      for(let j of [0,1]){
         let a=j*.85,b=22-a,t=top?a:0,u=bottom?18-a:18
         let d='M'+a+' 9V'+(top?6:0)+(top?'Q'+a+' '+t+' 6 '+t:'')+'H'+(top?16:b)+(top?'Q'+b+' '+t+' '+b+' 6':'')+'V'+(bottom?12:18)+(bottom?'Q'+b+' '+u+' 16 '+u+'H6Q'+a+' '+u+' '+a+' 12':'H'+a)+'Z'
         path(d,j?on?'electric':'#101e2f':'#9eb3c8')
      }
      if(!top)row(1,0,20,.44,'#51617a')
      label(11,9,n,6.99,on?ink:text,'Text-Bold',.08,'m',18.45)
   })
 }))
}
