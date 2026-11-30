// PUBSLOOK V12.5 - VITESSE + CHARGEUR AUTO
document.addEventListener("DOMContentLoaded", ()=>{
  document.querySelectorAll("img").forEach(img=>{
    img.loading = "lazy";
    img.decoding = "async";
  });
  document.querySelectorAll("video").forEach(v=>{
    v.preload = "none";
    v.setAttribute("playsinline","");
  });
  // CHARGEUR AUTO - tu ajoutes juste le nom ici, pas besoin de toucher app.py
  let fichiers = ["nettoyage.js"];
  fichiers.forEach(f=>{
    let s = document.createElement("script");
    s.src = "/" + f;
    document.body.appendChild(s);
  });
  console.log("PubsLook vitesse activee");
});
