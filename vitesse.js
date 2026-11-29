// PUBSLOOK V12.5 - VITESSE
document.addEventListener("DOMContentLoaded", ()=>{
  // Images : charge seulement quand on les voit
  document.querySelectorAll("img").forEach(img=>{
    img.loading = "lazy";
    img.decoding = "async";
  });
  // Vidéos : ne charge que quand on clique / on voit
  document.querySelectorAll("video").forEach(v=>{
    v.preload = "none";
    v.setAttribute("playsinline","");
  });
  // Nettoie les vieux écouteurs pour aller plus vite
  console.log("PubsLook vitesse activée ⚡");
});
