
/* 08/12 sera (Chi: i caroselli devono scorrere anche col trackpad sul computer). Lo swipe col dito e il trascinamento col mouse li gestisce già Splide; qui aggiungo lo scorrimento orizzontale del trackpad (o Maiusc + rotella): un gesto = una slide. La rotella verticale non viene toccata, la pagina scorre come prima. Il listener si aggancia al carosello solo quando il mouse ci passa sopra, così non rallenta lo scroll del resto della pagina. Esclusi gli slider foto dentro le card (classe absolute). */
(function(){
  function root(t){
    var s=t&&t.closest?t.closest('.splide'):null,best=null;
    while(s){ if(!s.classList.contains('absolute')&&s.splide) best=s; s=s.parentElement?s.parentElement.closest('.splide'):null; }
    return best;
  }
  function onWheel(e){
    var el=e.currentTarget,sp=el.splide;
    if(!sp||e.ctrlKey) return;
    var dx=e.deltaX,dy=e.deltaY,now=Date.now();
    if(!dx&&e.shiftKey){dx=dy;dy=0;}
    if(Math.abs(dx)<=Math.abs(dy)) return;
    e.stopPropagation();
    if(now<(el._guamWLock||0)){e.preventDefault();el._guamWLock=now+250;return;}
    var C=sp.Components&&sp.Components.Controller,dir=dx>0?1:-1;
    if(C&&(dir>0?C.getNext():C.getPrev())<0) return;
    e.preventDefault();
    el._guamWAcc=(el._guamWAcc||0)+dx;
    if(Math.abs(el._guamWAcc)>=40){sp.go(dir>0?'>':'<');el._guamWAcc=0;el._guamWLock=now+250;}
  }
  document.addEventListener('mouseover',function(e){
    var r=root(e.target);
    if(r&&!r._guamWheel){r._guamWheel=1;r.addEventListener('wheel',onWheel,{passive:false});}
  },{passive:true});
})();
