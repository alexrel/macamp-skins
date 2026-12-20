gradient('orbital','0:fdfefe 3:e8f0f9 15:b8c6d5 26:cad7e2 50:edf3f9 72:b4c1d0 77:f9fcff 94:bcc8d7 100:7f8da0')
gradient('deck','0:050e1c 11:141f2e 48:263749 79:1c2c3d 100:0a131e')
function orbitBody(kind) {
 const main=kind==='main', pl=kind==='pl'
 let profile='M1 17Q1 1 16 1H259Q274 1 274 17'
 if(main){
   profile+='V63C274 75 262 75 262 82C262 87 270 88 270 99C270 107 264 113 255 113H20C11 113 5 107 5 99C5 88 13 87 13 82C13 75 1 75 1 63Z'
 } else if(pl){
   profile+='V93C274 103 267 104 267 109C267 114 274 115 274 126Q274 141.5 258 141.5H17Q1 141.5 1 126C1 115 8 114 8 109C8 104 1 103 1 93Z'
 } else {
   profile+='V22C274 30 269 32 269 36C269 41 272.1 42 272.1 49V98.45C272.1 106 266.1 112 258.55 112H16.45C8.9 112 2.9 106 2.9 98.45V49C2.9 42 6 41 6 36C6 32 1 30 1 22Z'
 }
 for(let x of [39,175])profile+=rectPath(x,5.22,61,6.42,3.21)
 if(main||pl)profile+=rectPath(24,main?79.96:106.24,227,main?4.63:5,2.3)
 else {
    profile+=rectPath(11,35.25,68,4.25,2.125)
    profile+=rectPath(206,35.25,58,4.25,2.125)
    profile+=rectPath(66.23,47.2,2.98,55.5,1.49)
 }
 custom(profile,'orbital')
 for(let x of [39,175])box(x,5.22,61,6.42,3.21,'none','lip',.68)
 if(main) {
    glass(8,86.79,259,24.24,12.12,'deck')
    for(let x of [133,162,238])line(x,94,x,104,'#556576',.55)
 }else if(pl) {
    glass(4.25,113.05,266.5,25.57,12.78,'deck')
 }else{
    box(9,16.54,67.2,16.19,8.09,'lip')
    box(9.42,16.95,66.36,15.24,7.62,'deck')
    box(211.2,16.54,54.6,16.19,8.09,'lip')
    box(211.62,16.95,53.76,15.24,7.62,'deck')
 }
}
