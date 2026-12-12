(() => {
 const player = document.querySelector('.night-screen video');
 const src = player?.querySelector('source')?.getAttribute('src');
 if (!player || !src || src.startsWith('__')) return;
 document.querySelectorAll('[data-night-start]').forEach((a) => a.addEventListener('click', (event) => {
   if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
   const time = Number(a.dataset.nightStart);
   if (!Number.isFinite(time)) return;
   event.preventDefault();
   const seek = () => { player.currentTime = time; };
   if (player.readyState > 0) seek();
   else {
     player.addEventListener('loadedmetadata', seek, {once:true});
     player.load();
   }
   player.focus({preventScroll:true});
 }));
})();
