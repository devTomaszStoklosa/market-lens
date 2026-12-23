const icons={search:'M17 17l5 5M19 11a8 8 0 1 1-16 0 8 8 0 1 1 16 0',spark:'M10 3Q11 12 19 13Q11 14 10 23Q9 14 1 13Q9 12 10 3M19 1v7M15.5 4.5h7',file:'M5 2h9l5 5v15H5zM14 2v6h5M9 12h6M9 16h6',download:'M12 2v14m-5-5 5 5 5-5M4 16v5h16v-5'}
document.querySelectorAll('i').forEach(i=>i.innerHTML='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="'+icons[i.dataset.i]+'"/></svg>')
let seed=72
function random(){seed=seed*16807%2147483647;return seed/2147483647}
const list=['MSFT Microsoft 428,15 +1,24','AAPL Apple 229,00 +0,67','NVDA NVIDIA 119,37 -1,51','GOOGL Alphabet 163,38 +0,89','AMZN Amazon 178,50 -0,42','META Meta 521,31 +1,08','TSLA Tesla 214,11 -2,14']
function filter(){
stocks.innerHTML=''
list.forEach((v,j)=>{
let [ticker,name,price,delta]=v.split(' '),up=delta.startsWith('+'),color=up?'var(--green)':'var(--red)'
if(!v.toLowerCase().includes(document.querySelector('.search input').value.toLowerCase())||(!j&&star.ariaPressed==='false'))return
seed=j+137
stocks.innerHTML+='<div class="stock '+(j?'':'active')+'"><div><b>'+ticker+'</b><span>'+name+'</span></div><svg viewBox="0 0 68 32"><polyline fill="none" stroke="'+color+'" stroke-width="1.6" points="'+Array.from({length:28},(_,i)=>i*2.5+','+((up?17-i*.52:3+i*.52)+random()*12)).join(' ')+'"/></svg><div>'+price+'<span style="color:'+color+'">'+delta+'%</span></div></div>'
})
empty.hidden=!!stocks.children.length
}
filter()
document.querySelector('.search input').oninput=filter
onkeydown=e=>{if(e.key==='/'&&!e.target.matches('input,textarea')){e.preventDefault();document.querySelector('.search input').focus()}}
star.onclick=()=>{star.ariaPressed=String(star.ariaPressed!=='true');star.textContent=star.ariaPressed==='true'?'★':'☆';document.querySelector('h3 small').textContent=star.ariaPressed==='true'?7:6;filter()}
let months=12
const anchors=[324,317,378,370,400,414,421,394,415,448,427,428.15]
seed=312
const series=Array.from({length:253},(_,i)=>{
let n=Math.floor(i/21),t=i%21/21
return i===252?428.15:anchors[n]+((anchors[n+1]??428.15)-anchors[n])*t+Math.sin(i*.61)*5+Math.sin(i*.21)*7+random()*12-6
})
function draw(){
let w=plot.clientWidth,h=plot.clientHeight,r=w-41,b=h-34,start=252-months*21,x=i=>5+(r-5)*(i-start)/(252-start),y=v=>30+(470-v)*(b-30)/180
let line=series.slice(start).map((v,i)=>x(i+start)+','+y(v)).join(' L')
let s='<defs><linearGradient id="fill" x2="0" y2="1"><stop stop-color="#36e6ae" stop-opacity=".29"/><stop offset="1" stop-color="#36e6ae" stop-opacity="0"/></linearGradient></defs>',buttons=''
for(let i=0;i<5;i++){
let v=460-i*40
s+='<path stroke="#283342" stroke-dasharray="4 4" d="M5 '+y(v)+'H'+r+'"/><text x="'+(r+10)+'" y="'+(y(v)+4)+'">'+v+'</text>'
}
let labels=months===1?['1 sie','8 sie','16 sie','23 sie','30 sie']:['wrz','paź','lis','gru','sty','lut','mar','kwi','maj','cze','lip','sie'].slice(-months)
labels.forEach((v,i)=>{if(i%Math.ceil(labels.length*46/r)===0)s+='<text x="'+(5+(r-28)*i/(labels.length-1))+'" y="'+(h-7)+'">'+v+'</text>'})
s+='<path fill="url(#fill)" d="M'+line+'V'+b+'H5Z"/><path stroke="var(--green)" fill="none" stroke-linejoin="round" stroke-width="2.2" d="M'+line+'"/>'
if(events.checked)[38,104,166,229].forEach((i,j)=>{
if(i<start)return
s+='<path stroke="var(--purple)" opacity=".6" stroke-dasharray="3 4" d="M'+x(i)+' 24V'+b+'"/><circle fill="var(--purple)" cx="'+x(i)+'" cy="'+y(series[i])+'" r="4"/>'
buttons+='<button style="left:'+x(i)+'px" onclick="report('+(j===3?8:j)+')">'+(j===3?'10-K':'10-Q')+'</button>'
})
plot.innerHTML='<svg width="100%" height="100%" fill="#9baabc" font-size="12">'+s+'<circle cx="'+r+'" cy="'+y(428.15)+'" r="5" fill="var(--green)"/></svg>'+buttons
}
ranges.innerHTML=['1M','3M','6M','1R'].map((v,i)=>'<button class="'+(i===3?'chosen':'')+'">'+v+'</button>').join('')
Array.from(ranges.children).forEach((el,i)=>el.onclick=()=>{ranges.querySelector('.chosen').className='';el.className='chosen';months=[1,3,6,12][i];draw()})
events.onchange=draw
new ResizeObserver(draw).observe(plot)
const url='https://www.sec.gov/Archives/edgar/data/789019/000095017024087843/msft-20240630.htm'
function modal(html){content.innerHTML=html;document.querySelector('dialog').showModal()}
function report(i){
if(i<3)return modal('<h2>MSFT · 10-Q · Q'+(i+1)+' FY 2024</h2>Publikacja · '+['24.10.2023','30.01.2024','25.04.2024'][i]+'<p>Podgląd treści w makiecie obejmuje raport roczny.</p>')
modal('<h2>MSFT · 10-K · FY 2024</h2><p>Koniec okresu 30.06.2024 · Publikacja 30.07.2024</p><h3>Item '+i+(i===8?' · Income Statements':' · Management’s Discussion and Analysis')+'</h3>Podgląd demonstracyjny · skrót sekcji<blockquote>'+(i===8?'USD millions　 FY 2024 / FY 2023<br>Total revenue　245,122 / 211,915<br>Operating income　109,433 / 88,523':'Operating expenses increased in part due to the acquisition of Activision Blizzard.')+'</blockquote><a href="'+url+'" target="_blank">Otwórz raport w SEC</a>')
}
document.querySelector('article details').onchange=()=>{
let n=document.querySelectorAll('article input:checked').length
count.textContent=n
scope.textContent=['Wybierz dokument','1 dokument','2 dokumenty'][n]
document.querySelector('form button').disabled=!n
}
pdf.onclick=()=>modal('<h2>Dodaj PDF</h2><blockquote>Wybierz plik z komputera</blockquote>W makiecie import jest wyłączony.')
document.querySelector('form').onsubmit=e=>{e.preventDefault();modal('Makieta pokazuje przykładową odpowiedź. Model lokalny nie jest podłączony.')}
document.querySelector('#export').onclick=()=>{
let a=document.createElement('a')
a.download='MSFT.md'
a.href=URL.createObjectURL(new Blob([thread.querySelector('.question').innerText+'\n\n'+answer.innerText+'\n\n[1] '+url+' (Item 8)\n\n[2] '+url+' (Item 7)']))
a.click()
}
