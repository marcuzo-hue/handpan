/* Kollar om en annan handpans toner passar ihop med D Aegean 20 */
(function(){var ok={D:1,E:1,'F#':1,Gb:1,'G#':1,Ab:1,A:1,B:1,'C#':1,Db:1},i=document.getElementById('duett-in'),o=document.getElementById('duett-out');
if(!i)return;
i.addEventListener('input',function(){var t=i.value.replace(/♯/g,'#').replace(/♭/g,'b').match(/[A-Ga-g][#b]?/g)||[];
if(!t.length){o.textContent='';return}var bad=[];t.forEach(function(n){n=n[0].toUpperCase()+n.slice(1);if(!ok[n]&&bad.indexOf(n)<0)bad.push(n)});
o.innerHTML=bad.length?'<strong>Krockar:</strong> '+bad.join(', ')+' finns inte på D Aegean 20. Det kan fortfarande låta fint, men ni måste undvika de tonerna samtidigt.':'<strong>Passar perfekt.</strong> Alla toner finns i D Aegean 20, ni kan spela fritt tillsammans.'});})();
