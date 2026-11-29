import json, os, time, hashlib, secrets
from http.server import BaseHTTPRequestHandler, HTTPServer
FILE="posts.json"; MSG="messages.json"; STORY="stories.json"; USERS="users.json"; NOTIF="notifications.json"; REPORT="reports.json"; BLOCK="blocks.json"
for f in [FILE,MSG,STORY,USERS,NOTIF,REPORT,BLOCK]:
    if not os.path.exists(f): json.dump([], open(f,"w"))
def load(f): return json.load(open(f))
def save(f,d): json.dump(d, open(f,"w"))
def hash_pw(pw, salt): return hashlib.sha256((salt+pw).encode()).hexdigest()
def add_notif(owner_id, frm, typ, text, post_id=None):
    notifs=load(NOTIF); notifs.append({"id":len(notifs)+1,"owner_id":owner_id,"from":frm,"type":typ,"text":text,"post_id":post_id,"time":time.strftime("%H:%M"),"read":False,"created":time.time()}); save(NOTIF,notifs)
# Page publique pour partage lien /pub/ID
def pub_page(p):
    if not p: return "<h2>Pub introuvable</h2><a href='/'>Ouvrir PubsLook</a>"
    media=f"<img src='{p.get('photo','')}' style='width:100%;max-height:400px;object-fit:cover'>" if p.get('media_type')!='video' else f"<video src='{p.get('photo','')}' controls style='width:100%'></video>"
    return f"""<!DOCTYPE html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{p.get('texte','')[:40]} - PubsLook</title><meta property='og:title' content='{p.get('texte','')[:60]}'><meta property='og:description' content='{p.get('prix','')} {p.get('monnaie','')} - {p.get('ville','')}'><meta property='og:image' content='{p.get('photo','')}'><style>body{{font-family:sans-serif;margin:0;background:#f8f8f8}} .box{{background:#fff;margin:14px;padding:16px;border-radius:16px}} .btn{{display:block;background:#000;color:#FFD700;text-align:center;padding:14px;border-radius:11px;text-decoration:none;font-weight:800;margin-top:12px}} .wa{{background:#25D366;color:#fff}}</style></head><body><div class='box'><b>{p.get('nom','')} ✅</b><br><span style='color:#888'>{p.get('ville','')} • {p.get('pays','')}</span></div>{media}<div class='box'><p>{p.get('texte','')}</p><h2>{p.get('prix','')} {p.get('monnaie','')}</h2><p>👁️ {p.get('views',0)} vues • ❤️ {p.get('likes',0)} j'aime</p><a class='btn' href='/'>Voir dans PubsLook</a><a class='btn wa' href='https://wa.me/{str(p.get('tel','')).replace('+','').replace(' ','')}?text=Bonjour, je veux : {p.get('texte','')[:80]}'>💬 WhatsApp {p.get('nom','')}</a></div></body></html>"""
HTML="""<!DOCTYPE html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>
<title>PubsLook V12.4 PRO</title><meta name='theme-color' content='#000000'><link rel='manifest' href='data:application/json,{"name":"PubsLook","short_name":"PubsLook","display":"standalone","background_color":"#000","theme_color":"#000","start_url":"/"}'>
<meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-status-bar-style' content='black'><link rel='apple-touch-icon' href='data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="20" fill="black"/><text x="50" y="65" font-size="45" text-anchor="middle" fill="%23FFD700" font-weight="bold">P</text></svg>'>
<link rel='stylesheet' href='/amelio.css'>
<style>
*{box-sizing:border-box}body{font-family:-apple-system,BlinkMacSystemFont,sans-serif;background:#f8f8f8;margin:0;padding-bottom:78px;overflow-x:hidden}
.header{position:sticky;top:0;z-index:20;background:#fff;padding:11px 14px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #eee}
.logo{font-size:23px;font-weight:900}.logo span{color:#FFD700;background:#000;padding:2px 7px;border-radius:7px}
.icons{display:flex;gap:13px;font-size:21px;align-items:center}
.bell{position:relative}.badge{position:absolute;top:-7px;right:-7px;background:#ff2d55;color:#fff;font-size:10px;padding:2px 6px;border-radius:10px;font-weight:700}
.searchBar{margin:12px 14px 6px;background:#fff;border:1px solid #eee;border-radius:24px;padding:11px 14px;display:flex;gap:8px}
.searchBar input{border:none;background:transparent;outline:none;width:100%;font-size:15px}
.advSearch{background:#fff;margin:0 14px 10px;padding:10px;border-radius:14px;border:1px solid #eee;display:none}
.advSearch select,.advSearch input{padding:9px;font-size:13px}
.filters{display:flex;gap:8px;overflow-x:auto;padding:2px 14px 10px;scrollbar-width:none}
.filters button{white-space:nowrap;border:1px solid #e5e5e5;background:#fff;padding:9px 15px;border-radius:20px;font-weight:600;font-size:13px;flex-shrink:0}
.filters button.active{background:#000;color:#FFD700;border-color:#000}
.topRow{display:flex;gap:8px;padding:0 14px}.topRow>*{flex:1}
.topRow select,.topRow input{padding:11px;border-radius:20px;border:1px solid #e5e5e5;width:100%;background:#fff;font-size:13px}
.stories{display:flex;gap:13px;overflow-x:auto;padding:14px 14px 12px;border-bottom:1px solid #eee;background:#fff;scrollbar-width:none}
.story{width:68px;text-align:center;flex-shrink:0;cursor:pointer;position:relative}
.story .ring{width:62px;height:62px;border-radius:50%;padding:3px;background:linear-gradient(45deg,#FFD700,#ff2d55,#1DA1F2);margin:0 auto}
.story .in{width:100%;height:100%;border-radius:50%;background:#111;color:#FFD700;display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:800;overflow:hidden;border:3px solid #fff}
.story .in img{width:100%;height:100%;object-fit:cover}
.story b{font-size:11px;display:block;margin-top:5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.story .time{font-size:9px;color:#888;display:block;white-space:nowrap}
.story .count{position:absolute;top:-2px;right:2px;background:#ff2d55;color:#fff;font-size:10px;padding:2px 6px;border-radius:10px;font-weight:700}
.create{margin:12px 14px;background:#fff;border:1px solid #eee;border-radius:16px;padding:12px;display:flex;gap:10px;align-items:center}
.create .avatar{width:42px;height:42px;border-radius:50%;background:#000;color:#FFD700;display:flex;align-items:center;justify-content:center;font-weight:800;flex-shrink:0;overflow:hidden}
.create .avatar img{width:100%;height:100%;object-fit:cover}
.create input{flex:1;background:#f0f2f5;border:none;padding:11px 14px;border-radius:20px;outline:none;font-size:14px}
.post{background:#fff;border-bottom:8px solid #f0f2f5;padding-bottom:8px}
.post-head{padding:12px 14px;display:flex;align-items:center;gap:10px}
.avatar{width:44px;height:44px;border-radius:50%;background:#000;color:#FFD700;display:flex;align-items:center;justify-content:center;font-size:19px;font-weight:800;overflow:hidden;flex-shrink:0}
.avatar img{width:100%;height:100%;object-fit:cover}
.post-img{width:100%;max-height:480px;object-fit:cover;display:block;background:#f0f0f0}
.videoWrap{position:relative;background:#000;width:100%;max-height:480px;overflow:hidden}
.post-video{width:100%;max-height:480px;display:block;object-fit:contain;background:#000}
.playOverlay{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;pointer-events:none}
.playOverlay span{background:#000a;color:#fff;width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:28px}
.post-text{padding:10px 14px;font-size:15px;line-height:1.45;word-break:break-word}
.price{padding:0 14px;font-size:19px;font-weight:800}
.stats{padding:8px 14px;color:#666;font-size:13px;display:flex;gap:12px;flex-wrap:wrap;border-bottom:1px solid #f0f0f0}
.actions{display:flex;justify-content:space-around;padding:4px 0}
.actions button{border:none;background:none;font-size:13px;font-weight:600;padding:9px}
.actions button.liked{color:#ff2d55}
.contact{display:flex;gap:8px;padding:6px 14px}
.contact a,.contact button{flex:1;text-align:center;text-decoration:none;padding:11px 6px;border-radius:10px;font-weight:700;font-size:13px;border:none;white-space:nowrap}
.call{background:#000;color:#fff}.wa{background:#25D366;color:#fff}.msgBtn{background:#FFD700;color:#000}
.bottom{position:fixed;bottom:0;left:0;right:0;background:#fff;border-top:1px solid #eee;display:flex;justify-content:space-around;padding:8px 0 6px;z-index:30}
.bottom button{border:none;background:none;font-size:22px;position:relative}
.bottom span{display:block;font-size:10px}
.box{background:#fff;margin:12px;padding:16px;border-radius:16px;border:1px solid #eee}
input,textarea,select{width:100%;padding:12px;margin:6px 0;border:1px solid #ddd;border-radius:11px;font-size:15px}
.btn{background:#000;color:#FFD700;border:none;padding:14px;border-radius:11px;width:100%;font-weight:800;font-size:16px}
.btnWhite{background:#fff;color:#000;border:1px solid #ddd}
.btnRed{background:#ff2d55;color:#fff}
.btnGold{background:#FFD700;color:#000}
.preview{width:100%;max-height:220px;object-fit:cover;border-radius:11px;display:none;margin-top:6px}
.checkRow{display:flex;align-items:center;gap:9px;background:#f8f8f8;padding:11px 12px;border-radius:11px;margin:6px 0;font-size:14px;font-weight:600}
.checkRow input{width:20px;height:20px;margin:0;flex-shrink:0}
#toast{position:fixed;top:70px;left:50%;transform:translateX(-50%);background:#000;color:#FFD700;padding:12px 18px;border-radius:20px;font-weight:700;font-size:14px;z-index:500;display:none;max-width:90%;text-align:center}
.modal{position:fixed;inset:0;background:#000a;display:none;align-items:flex-end;justify-content:center;z-index:99}
.modal>div{background:#fff;width:100%;max-width:500px;height:88vh;border-radius:20px 20px 0 0;display:flex;flex-direction:column;overflow:hidden}
.chatBox{flex:1;overflow-y:auto;padding:12px;background:#f0f2f5}
.msg{padding:9px 12px;border-radius:16px;margin:6px 0;max-width:80%;font-size:14px;word-break:break-word}
.msg.mine{background:#000;color:#FFD700;margin-left:auto}
.msg.other{background:#fff}
.page{display:none}.page.active{display:block}
.authWrap{min-height:100vh;background:#000;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:20px}
.authCard{background:#fff;width:100%;max-width:400px;border-radius:20px;padding:24px;text-align:center}
.pwWrap{position:relative}.pwWrap button{position:absolute;right:8px;top:50%;transform:translateY(-50%);border:none;background:#eee;padding:6px 10px;border-radius:10px}
.strength{height:6px;background:#eee;border-radius:10px;overflow:hidden;margin-top:-2px}.strength div{height:100%;width:0%;transition:.3s}
.notif{padding:12px;border-bottom:1px solid #eee;display:flex;gap:10px;align-items:center}.notif.unread{background:#fff8e1}
.mediaTabs{display:flex;gap:8px}.mediaTabs button{flex:1;padding:12px;border-radius:11px;border:1px solid #ddd;background:#fff;font-weight:700}.mediaTabs button.active{background:#000;color:#FFD700}
.storyViewer{position:fixed;inset:0;background:#000;display:none;flex-direction:column;z-index:300;color:#fff}
.storyTap{position:absolute;top:0;bottom:0;width:30%;z-index:5}
#loadingBar{position:fixed;top:0;left:0;height:3px;background:#FFD700;width:0%;z-index:600;transition:.3s}
.installBanner{background:#000;color:#fff;margin:12px 14px;padding:12px;border-radius:14px;display:none;align-items:center;justify-content:space-between}
.installBanner button{background:#FFD700;border:none;padding:8px 14px;border-radius:10px;font-weight:800}
</style></head><body>
<div id='loadingBar'></div>
<div id='toast'></div>
<input type='file' id='quickStoryInput' accept='image/*,video/*' style='display:none' onchange='quickStorySelected()'>
<div id='page-auth' class='page active'><div class='authWrap'>
<div style='color:#FFD700;font-size:38px;font-weight:900;margin-bottom:10px'>PUBS<span style='background:#FFD700;color:#000;padding:2px 8px;border-radius:6px'>LOOK</span></div>
<p style='color:#fff;text-align:center'>Vends. Informe. Sensibilise. 🌍</p>
<div class='authCard'>
<div style='display:flex;gap:8px'><button id='tabLogin' class='btn' onclick='showAuth("login")'>Se Connecter</button><button id='tabRegister' class='btn btnWhite' onclick='showAuth("register")'>S'inscrire</button></div>
<div id='formLogin'><h3>👋 Bon retour !</h3>
<input id='loginEmail' placeholder='📧 Email ou 📱 Téléphone'>
<div class='pwWrap'><input id='loginPw' type='password' placeholder='🔒 Mot de passe'><button onclick='togglePw("loginPw",this)'>👁️</button></div>
<button class='btn' onclick='doLogin()'>SE CONNECTER 🔐</button></div>
<div id='formRegister' style='display:none'><h3>✨ Créer MON compte</h3>
<label><b>👤 Ta photo :</b></label><input type='file' id='regProfil' accept='image/*' onchange='previewRegProfil()'><img id='regProfilPreview' class='preview'>
<input id='regNom' placeholder='👤 Ton vrai nom'><input id='regEmail' placeholder='📧 Email'><input id='regTel' placeholder='📞 Téléphone : +229...'>
<select id='regPays'><option>Bénin</option><option>Togo</option><option>Côte d'Ivoire</option><option>Sénégal</option><option>Nigeria</option><option>Ghana</option><option>Cameroun</option><option>France</option><option>Belgique</option><option>Suisse</option><option>Espagne</option><option>Angleterre</option><option>USA</option><option>Canada</option><option>Brésil</option><option>Mexique</option><option>Haïti</option></select>
<input id='regVille' placeholder='Ville'>
<div class='pwWrap'><input id='regPw' type='password' placeholder='🔒 Mot de passe' oninput='checkStrength()'><button onclick='togglePw("regPw",this)'>👁️</button></div>
<div class='strength'><div id='strengthBar'></div></div><p id='strengthText' style='font-size:12px;margin:4px'></p>
<div class='pwWrap'><input id='regPw2' type='password' placeholder='🔒 Confirme'><button onclick='togglePw("regPw2",this)'>👁️</button></div>
<button class='btn' onclick='doRegister()'>CRÉER MON COMPTE ✅</button></div>
</div></div></div>
<div id='app' style='display:none'>
<div class='header'><div class='logo'>PUBS<span>LOOK</span></div><div class='icons'><span class='bell' onclick='showPage("notif")'>🔔<span id='bellBadge' class='badge' style='display:none'>0</span></span><span onclick='openInbox()'>💬</span><span onclick='showPage("fav")'>❤️</span><span onclick='logout()'>🚪</span><span onclick='showPage("profil")'>👤</span></div></div>
<div id='installBanner' class='installBanner'><span>📱 <b>Installer PubsLook</b> comme une vraie app</span><button onclick='installApp()'>Installer</button></div>
<div id='page-home' class='page active'>
<div class='searchBar'>🔍 <input id='search' placeholder='Rechercher : chaussure, Kounou, Cotonou...' oninput='loadPosts()'><span onclick='toggleAdvSearch()' style='cursor:pointer'>⚙️</span></div>
<div id='advSearch' class='advSearch'><b>🔍 Recherche avancée</b><div style='display:flex;gap:6px'><input id='searchMin' type='number' placeholder='Prix min'><input id='searchMax' type='number' placeholder='Prix max'></div><select id='searchCat' onchange='loadPosts()'><option value=''>Toutes catégories</option><option>Vente</option><option>Info</option><option>Emploi</option><option>Sensibilisation</option></select><select id='searchVille' onchange='loadPosts()'><option value=''>Toutes villes</option></select><p style='font-size:12px;color:#888' id='searchHistory'></p></div>
<div class='filters' id='catFilters'><button class='active' onclick='setCat("",this)'>Pour toi</button><button onclick='setCat("Vente",this)'>🛍️ Vente</button><button onclick='setCat("Info",this)'>📰 Info</button><button onclick='setCat("Emploi",this)'>💼 Emploi</button><button onclick='setCat("Sensibilisation",this)'>💛 Sensibilisation</button></div>
<div class='topRow'><select id='paysFiltre' onchange='loadPosts()'><option value=''>🌍 Tous pays</option><option>Bénin</option><option>Togo</option><option>Côte d'Ivoire</option><option>Sénégal</option><option>Nigeria</option><option>Ghana</option><option>Cameroun</option><option>France</option><option>Belgique</option><option>Suisse</option><option>Espagne</option><option>Angleterre</option><option>USA</option><option>Canada</option><option>Brésil</option><option>Mexique</option><option>Haïti</option></select><input id='monNom' placeholder='Ton nom' readonly></div>
<div class='stories' id='stories'></div>
<div class='create' onclick='showPage("create")'><div class='avatar' id='myAvatar'>+</div><input placeholder="Qu'est-ce que tu vends aujourd'hui ?" readonly><span style='font-size:20px'>📸🎥</span></div>
<div id='feed'></div></div>
<div id='page-create' class='page'>
<div class='box'><h2>📸🎥 Créer MA pub</h2><p>Tu publies en tant que <b id='createAs'></b> ✅</p>
<div class='mediaTabs'><button id='tabPhoto' class='active' onclick='setMediaType("photo")'>📸 Photo</button><button id='tabVideo' onclick='setMediaType("video")'>🎥 Vidéo</button></div>
<p id='mediaHint' style='font-size:13px;color:#666'>Photo compressée auto. Vidéo max 15 Mo.</p>
<input type='file' id='photoInput' accept='image/*' onchange='previewMedia()'><img id='preview' class='preview'><video id='previewVideo' controls playsinline preload='metadata' style='display:none;width:100%;border-radius:11px;max-height:300px;background:#000'></video>
<label class='checkRow'><input type='checkbox' id='isVerified'> ✅ Vendeur vérifié</label>
<select id='cat'><option>Vente</option><option>Info</option><option>Sensibilisation</option><option>Emploi</option></select>
<textarea id='texte' placeholder='Décris ta pub...'></textarea>
<div style='display:flex;gap:6px'><input id='prix' placeholder='Prix (vide si Info)' style='flex:2'><select id='monnaie' style='flex:1'><option>FCFA</option><option>€</option><option>$</option><option>£</option><option>CHF</option><option>R$</option><option>₦</option><option>₵</option><option>G</option></select></div>
<div class='box' style='margin:12px 0;background:#fff8e1;border:1px solid #FFD700'><h3>⭐ Booster MA pub (payant)</h3><p style='font-size:13px'>Ta pub reste en HAUT du fil, tout le monde la voit en premier.</p><label class='checkRow'><input type='checkbox' id='isBoost' onchange='toggleBoostForm()'> ⭐ Oui, booster</label><div id='boostForm' style='display:none'><select id='boostPlan'><option value='24:500'>24h - 500 FCFA</option><option value='72:1000'>3 jours - 1000 FCFA</option><option value='168:2000'>7 jours - 2000 FCFA</option></select><select id='boostPay'><option>MTN MoMo</option><option>Moov Money</option><option>Orange Money</option><option>Wave</option></select><input id='boostPhone' placeholder='Numéro Mobile Money : +229...'><p style='font-size:12px;color:#888'>Tu seras contacté pour valider le paiement. En démo, on active tout de suite.</p></div></div>
<button class='btn' onclick='publier()'>PUBLIER 🌍</button></div>
<div class='box'><h2>🎬 MA Story (24h)</h2><div class='mediaTabs'><button id='tabStoryPhoto' class='active' onclick='setStoryMediaType("photo")'>📸 Photo</button><button id='tabStoryVideo' onclick='setStoryMediaType("video")'>🎥 Vidéo</button></div><input type='file' id='storyInput' accept='image/*,video/*' onchange='previewStory()'><img id='storyPreview' class='preview'><video id='storyVideoPreview' controls playsinline preload='metadata' style='display:none;width:100%;border-radius:11px;background:#000'></video><input id='storyText' placeholder='Texte Story'><button class='btn' style='background:#ff2d55;color:#fff' onclick='publierStory()'>PUBLIER MA STORY 🎬 (24H)</button></div></div>
<div id='page-fav' class='page'><div class='box'><h2>❤️ MES Favoris</h2></div><div id='favFeed'></div></div>
<div id='page-notif' class='page'><div class='box'><h2>🔔 MES Notifications</h2><button class='btn btnWhite' onclick='markAllRead()'>Tout marquer comme lu</button></div><div id='notifFeed'></div></div>
<div id='page-profil' class='page'><div class='box' style='text-align:center'><div class='avatar' style='width:88px;height:88px;font-size:34px;margin:auto' id='profilAvatar'>+</div><h2 id='profilNom'></h2><p id='profilEmail'></p><p id='profilStats' style='font-weight:700'></p><label><b>📸 Changer MA photo :</b></label><input type='file' id='updateProfilInput' accept='image/*' onchange='updateProfilPhoto()'><button class='btn' style='width:auto;padding:11px 22px' onclick='showPage("create")'>+ Nouvelle Pub</button><br><br><button class='btn btnWhite' style='width:auto;padding:11px 22px' onclick='logout()'>🚪 Se déconnecter</button><br><br><button class='btn btnRed' style='width:auto;padding:11px 22px' onclick='deleteMyAccount()'>🗑️ Supprimer MON compte</button></div><div class='box'><h3>📊 MES Statistiques</h3><div id='myStats'></div></div><div class='box'><h3>🚫 Personnes bloquées</h3><div id='blockedList'></div></div><div class='box'><h3>MES pubs</h3><div id='myPosts'></div></div></div>
<div class='bottom'><button class='active' onclick='showPage("home",this)'><div>🏠</div><span>Accueil</span></button><button onclick='showPage("fav",this)'><div>❤️</div><span>Favoris</span></button><button onclick='showPage("create",this)' style='font-size:30px'><div>＋</div><span>Publier</span></button><button onclick='showPage("notif",this)'><div>🔔<span id='bottomNotifBadge' class='badge' style='display:none;position:absolute;top:0;right:10px'>0</span></div><span>Notif</span></button><button onclick='showPage("profil",this)'><div>👤</div><span>Profil</span></button></div>
</div>
<div class='storyViewer' id='storyViewer'><div id='storyProgressWrap' style='display:flex;gap:4px;padding:8px'></div><div style='padding:8px 12px;display:flex;justify-content:space-between;align-items:center'><b id='storyViewerName'>Story</b><span id='storyViewerCount'></span><button onclick='closeStory()' style='background:#FFD700;border:none;padding:6px 14px;border-radius:20px;font-weight:700'>X</button></div><div id='storyViewerContent' style='flex:1;display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative'><div class='storyTap' style='left:0' onclick='prevStory(event)'></div><div class='storyTap' style='right:0' onclick='nextStory(event)'></div><div id='storyMediaWrap' style='width:100%;display:flex;justify-content:center'></div></div><div style='padding:12px;text-align:center' id='storyViewerText'></div><div style='padding:0 14px 14px;display:flex;justify-content:space-between'><button onclick='prevStory(event)' style='background:#fff;border:none;padding:10px 16px;border-radius:20px;font-weight:700'>⬅️ Précédent</button><button onclick='nextStory(event)' style='background:#FFD700;border:none;padding:10px 16px;border-radius:20px;font-weight:700'>Suivant ➡️</button></div></div>
<div class='modal' id='chatModal'><div><div style='padding:12px;background:#000;color:#fff;display:flex;justify-content:space-between'><b id='chatTitle'>Discussion</b><button onclick='closeChat()' style='background:#FFD700;border:none;padding:6px 12px;border-radius:20px'>X</button></div><div class='chatBox' id='chatBox'></div><div style='padding:10px;display:flex;gap:6px'><input id='chatInput' placeholder='Message...' style='margin:0'><button onclick='sendChat()' style='background:#000;color:#FFD700;border:none;padding:11px 16px;border-radius:10px'>➤</button></div></div></div>
<div class='modal' id='inboxModal'><div><div style='padding:12px;background:#000;color:#fff;display:flex;justify-content:space-between'><b>💬 Mes Discussions</b><button onclick='document.getElementById("inboxModal").style.display="none"' style='background:#FFD700;border:none;padding:6px 12px;border-radius:20px'>X</button></div><div id='inboxList' style='padding:12px;overflow:auto;flex:1'></div></div></div>
<div class='modal' id='reportModal'><div style='height:auto;max-height:80vh'><div style='padding:14px;background:#ff2d55;color:#fff'><b>🚨 Signaler / Bloquer</b></div><div style='padding:16px'><p id='reportText'></p><select id='reportReason'><option>Arnaque / Fausse pub</option><option>Prix faux</option><option>Contenu choquant</option><option>Spam</option><option>Autre</option></select><button class='btn btnRed' onclick='doReport()'>🚨 Signaler cette pub</button><br><br><button class='btn' onclick='doBlock()'>🚫 Bloquer cet utilisateur</button><br><br><button class='btn btnWhite' onclick='document.getElementById("reportModal").style.display="none"'>Annuler</button></div></div></div>
<script>
let photoData='', mediaType='photo', storyData='', storyMediaType='photo', storyIsVideo=false, currentPostId=null, currentChatNom='', currentCat='', currentUser=null, regProfilData='', reportPostId=null, reportOwnerId=null, deferredPrompt=null;
let groupedStories=[], currentGroupIndex=0, currentStoryIndex=0, storyTimer=null, blockedIds=[];
window.addEventListener('beforeinstallprompt',e=>{ e.preventDefault(); deferredPrompt=e; document.getElementById('installBanner').style.display='flex'; });
async function installApp(){ if(deferredPrompt){ deferredPrompt.prompt(); let r=await deferredPrompt.userChoice; if(r.outcome=='accepted') toast('App installée ! 📱'); deferredPrompt=null; } else { toast('Sur iPhone : Partager → Ajouter à l\\'écran d\\'accueil 📱'); } document.getElementById('installBanner').style.display='none'; }
function showLoading(p){ document.getElementById('loadingBar').style.width=p+'%'; }
function toast(t){ let el=document.getElementById('toast'); el.innerText=t; el.style.display='block'; setTimeout(()=>el.style.display='none',3500); }
function showAuth(mode){ document.getElementById('formLogin').style.display=mode=='login'?'block':'none'; document.getElementById('formRegister').style.display=mode=='register'?'block':'none'; document.getElementById('tabLogin').className=mode=='login'?'btn':'btn btnWhite'; document.getElementById('tabRegister').className=mode=='register'?'btn':'btn btnWhite'; }
function togglePw(id,btn){ let i=document.getElementById(id); i.type=i.type=='password'?'text':'password'; btn.innerText=i.type=='password'?'👁️':'🙈'; }
function checkStrength(){ let pw=document.getElementById('regPw').value; let s=0; if(pw.length>=6) s+=25; if(pw.length>=10) s+=25; if(/[A-Z]/.test(pw)) s+=25; if(/[0-9]/.test(pw)) s+=25; let bar=document.getElementById('strengthBar'); bar.style.width=s+'%'; bar.style.background=s<50?'#ff2d55':s<75?'orange':'#25D366'; document.getElementById('strengthText').innerText=s<50?'Faible ❌':s<75?'Moyen ⚠️':'Fort ✅'; }
async function compressImage(file, maxW=1080, quality=0.72){ return new Promise((resolve)=>{ let img=new Image(); let url=URL.createObjectURL(file); img.onload=()=>{ let w=img.width,h=img.height; if(w>maxW){ h=h*maxW/w; w=maxW; } let c=document.createElement('canvas'); c.width=w; c.height=h; c.getContext('2d').drawImage(img,0,0,w,h); URL.revokeObjectURL(url); resolve(c.toDataURL('image/jpeg',quality)); }; img.onerror=()=>{ let r=new FileReader(); r.onload=e=>resolve(e.target.result); r.readAsDataURL(file); }; img.src=url; }); }
async function fileToData(file){ if(file.type.startsWith('image/')) return await compressImage(file); return new Promise(res=>{let r=new FileReader(); r.onload=e=>res(e.target.result); r.readAsDataURL(file)}); }
function previewRegProfil(){ let f=document.getElementById('regProfil').files[0]; if(!f) return; compressImage(f,600,0.8).then(d=>{regProfilData=d; let p=document.getElementById('regProfilPreview'); p.src=d; p.style.display='block';}); }
function setMediaType(t){ mediaType=t; document.getElementById('tabPhoto').className=t=='photo'?'active':''; document.getElementById('tabVideo').className=t=='video'?'active':''; document.getElementById('photoInput').accept=t=='photo'?'image/*':'video/*'; photoData=''; document.getElementById('preview').style.display='none'; document.getElementById('previewVideo').style.display='none'; document.getElementById('photoInput').value=''; }
function setStoryMediaType(t){ storyMediaType=t; document.getElementById('tabStoryPhoto').className=t=='photo'?'active':''; document.getElementById('tabStoryVideo').className=t=='video'?'active':''; document.getElementById('storyInput').accept=t=='photo'?'image/*':'video/*'; storyData=''; document.getElementById('storyPreview').style.display='none'; document.getElementById('storyVideoPreview').style.display='none'; document.getElementById('storyInput').value=''; }
function toggleBoostForm(){ document.getElementById('boostForm').style.display=document.getElementById('isBoost').checked?'block':'none'; }
function toggleAdvSearch(){ let el=document.getElementById('advSearch'); el.style.display=el.style.display=='block'?'none':'block'; }
function checkVideoSize(f){ if(f.type.startsWith('video') && f.size>15*1024*1024){ toast('⚠️ Vidéo trop lourde ('+Math.round(f.size/1024/1024)+' Mo). < 15 Mo.'); return false; } return true; }
async function previewMedia(){ let f=document.getElementById('photoInput').files[0]; if(!f) return; if(!checkVideoSize(f)){ document.getElementById('photoInput').value=''; return; } toast('Compression... ⏳'); let d=await fileToData(f); photoData=d; if(mediaType=='video'){ let v=document.getElementById('previewVideo'); v.src=d; v.load(); v.style.display='block'; document.getElementById('preview').style.display='none'; } else { let p=document.getElementById('preview'); p.src=d; p.style.display='block'; document.getElementById('previewVideo').style.display='none'; } toast('Prêt ✅'); }
async function doRegister(){ let nom=document.getElementById('regNom').value.trim(), email=document.getElementById('regEmail').value.trim().toLowerCase(), tel=document.getElementById('regTel').value.trim(), pays=document.getElementById('regPays').value, ville=document.getElementById('regVille').value.trim(), pw=document.getElementById('regPw').value, pw2=document.getElementById('regPw2').value; if(!nom||!email||!tel||!pw) return toast('Remplis tout'); if(!regProfilData) return toast('Mets ta photo'); if(pw.length<6) return toast('Mot de passe trop court'); if(pw!==pw2) return toast('Mots de passe différents'); let r=await fetch('/api/register',{method:'POST',body:JSON.stringify({nom,email,tel,pays,ville,password:pw,profil:regProfilData})}); let res=await r.json(); if(!res.ok) return toast(res.error||'Erreur'); toast('Bienvenue '+nom+' 🎉'); loginSuccess(res.user,res.token); }
async function doLogin(){ let ident=document.getElementById('loginEmail').value.trim().toLowerCase(), pw=document.getElementById('loginPw').value; if(!ident||!pw) return toast('Mets email + mot de passe'); let r=await fetch('/api/login',{method:'POST',body:JSON.stringify({ident,password:pw})}); let res=await r.json(); if(!res.ok) return toast(res.error); toast('Bon retour '+res.user.nom+' 👋'); loginSuccess(res.user,res.token); }
function loginSuccess(user,token){ currentUser=user; localStorage.setItem('pubslook_token',token); localStorage.setItem('pubslook_user',JSON.stringify(user)); document.getElementById('page-auth').style.display='none'; document.getElementById('app').style.display='block'; document.getElementById('monNom').value=user.nom; document.getElementById('createAs').innerText=user.nom; document.getElementById('profilNom').innerText=user.nom; document.getElementById('profilEmail').innerText=user.email+' • '+user.tel+' • '+user.ville+', '+user.pays; if(user.profil){ document.getElementById('myAvatar').innerHTML=`<img src="${user.profil}">`; document.getElementById('profilAvatar').innerHTML=`<img src="${user.profil}">`; } loadBlocked(); loadPosts(); loadNotifs(); }
function logout(){ localStorage.removeItem('pubslook_token'); localStorage.removeItem('pubslook_user'); currentUser=null; document.getElementById('app').style.display='none'; document.getElementById('page-auth').style.display='block'; toast('Déconnecté 👋'); }
async function checkSession(){ let token=localStorage.getItem('pubslook_token'); if(!token) return; let r=await fetch('/api/me',{method:'POST',body:JSON.stringify({token})}); let res=await r.json(); if(res.ok) loginSuccess(res.user,token); else localStorage.removeItem('pubslook_token'); }
async function deleteMyAccount(){ if(!confirm('Supprimer TON compte ?')) return; let r=await fetch('/api/delete_account',{method:'POST',body:JSON.stringify({token:localStorage.getItem('pubslook_token')})}); let res=await r.json(); if(res.ok){ toast('Compte supprimé'); logout(); } }
async function updateProfilPhoto(){ let f=document.getElementById('updateProfilInput').files[0]; if(!f||!currentUser) return; let data=await compressImage(f,600,0.8); let r=await fetch('/api/update_profil',{method:'POST',body:JSON.stringify({token:localStorage.getItem('pubslook_token'),profil:data})}); let res=await r.json(); if(res.ok){ currentUser.profil=data; localStorage.setItem('pubslook_user',JSON.stringify(currentUser)); document.getElementById('profilAvatar').innerHTML=`<img src="${data}">`; document.getElementById('myAvatar').innerHTML=`<img src="${data}">`; toast('Photo changée ✅'); loadPosts(); } }
function setCat(c,btn){ currentCat=c; document.querySelectorAll('#catFilters button').forEach(b=>b.classList.remove('active')); btn.classList.add('active'); loadPosts(); }
function showPage(name,btn){ document.querySelectorAll('#app .page').forEach(p=>p.classList.remove('active')); let el=document.getElementById('page-'+name); if(el) el.classList.add('active'); document.querySelectorAll('.bottom button').forEach(b=>b.classList.remove('active')); if(btn) btn.classList.add('active'); if(name=='fav') loadFavs(); if(name=='profil') loadProfil(); if(name=='notif') loadNotifs(); window.scrollTo(0,0); }
async function previewStory(){ let f=document.getElementById('storyInput').files[0]; if(!f) return; if(!checkVideoSize(f)){ document.getElementById('storyInput').value=''; return; } storyIsVideo=storyMediaType=='video' || f.type.startsWith('video'); let d=await fileToData(f); storyData=d; if(storyIsVideo){ let v=document.getElementById('storyVideoPreview'); v.src=d; v.load(); v.style.display='block'; document.getElementById('storyPreview').style.display='none'; } else { let p=document.getElementById('storyPreview'); p.src=d; p.style.display='block'; document.getElementById('storyVideoPreview').style.display='none'; } }
function openQuickStory(){ document.getElementById('quickStoryInput').click(); }
async function quickStorySelected(){ let f=document.getElementById('quickStoryInput').files[0]; if(!f||!currentUser) return; if(!checkVideoSize(f)){ document.getElementById('quickStoryInput').value=''; return; } toast('Envoi... ⏳'); let isVideo=f.type.startsWith('video'); let data=await fileToData(f); await fetch('/api/stories',{method:'POST',body:JSON.stringify({nom:currentUser.nom,profil:currentUser.profil,media:data,isVideo:isVideo,text:'',owner_id:currentUser.id,token:localStorage.getItem('pubslook_token')})}); document.getElementById('quickStoryInput').value=''; toast('Story publiée ! 24h ⏳'); loadPosts(); }
function myName(){ return currentUser?currentUser.nom:''; }
function getLiked(){ try{return JSON.parse(localStorage.getItem('liked_'+currentUser.id)||'[]')}catch(e){return []} }
function getFavs(){ try{return JSON.parse(localStorage.getItem('favs_'+currentUser.id)||'[]')}catch(e){return []} }
function getViewed(){ try{return JSON.parse(localStorage.getItem('viewed_'+currentUser.id)||'[]')}catch(e){return []} }
function timeLeft(ts){ let left=24*3600*1000-(Date.now()-ts); if(left<=0) return 'expirée'; let h=Math.floor(left/3600000); let m=Math.floor((left%3600000)/60000); return h+'h '+m+'m'; }
function boostLeft(p){ if(!p.boost_until) return ''; let left=p.boost_until-Date.now()/1000; if(left<=0) return ''; let h=Math.floor(left/3600); return h>24? Math.floor(h/24)+'j restants' : h+'h restantes'; }
async function deletePost(id){ if(!confirm('Supprimer TA pub ?')) return; await fetch('/api/delete_post',{method:'POST',body:JSON.stringify({token:localStorage.getItem('pubslook_token'),id})}); toast('Pub supprimée 🗑️'); loadPosts(); loadProfil(); }
async function loadBlocked(){ if(!currentUser) return; let r=await fetch('/api/blocks?token='+localStorage.getItem('pubslook_token')); blockedIds=await r.json(); }
async function loadNotifs(){ if(!currentUser) return; let r=await fetch('/api/notifications?token='+localStorage.getItem('pubslook_token')); let notifs=await r.json(); let unread=notifs.filter(n=>!n.read).length; let badge=document.getElementById('bellBadge'); let b2=document.getElementById('bottomNotifBadge'); if(unread>0){ badge.style.display='block'; badge.innerText=unread; b2.style.display='block'; b2.innerText=unread; } else { badge.style.display='none'; b2.style.display='none'; } document.getElementById('notifFeed').innerHTML=notifs.length?notifs.map(n=>`<div class='notif ${n.read?'':'unread'}' onclick='markRead(${n.id})'><span style='font-size:24px'>${n.type=='like'?'❤️':n.type=='comment'?'💬':n.type=='message'?'💬':n.type=='view'?'👁️':'🔔'}</span><div style='flex:1'><b>${n.from}</b><br>${n.text}<br><span style='font-size:11px;color:#888'>${n.time}</span></div>${n.read?'':'<span style="background:#ff2d55;color:#fff;padding:2px 8px;border-radius:10px;font-size:11px">NOUVEAU</span>'}</div>`).join(''):'<div class="box" style="text-align:center">Aucune notification.</div>'; }
async function markRead(id){ await fetch('/api/notifications_read',{method:'POST',body:JSON.stringify({token:localStorage.getItem('pubslook_token'),id})}); loadNotifs(); }
async function markAllRead(){ await fetch('/api/notifications_read_all',{method:'POST',body:JSON.stringify({token:localStorage.getItem('pubslook_token')})}); loadNotifs(); toast('Tout lu ✅'); }
// 4. SIGNALEMENT + BLOCAGE
function openReport(postId, ownerId, nom){ reportPostId=postId; reportOwnerId=ownerId; document.getElementById('reportText').innerText='Signaler la pub de '+nom+' ?'; document.getElementById('reportModal').style.display='flex'; }
async function doReport(){ let reason=document.getElementById('reportReason').value; await fetch('/api/report',{method:'POST',body:JSON.stringify({token:localStorage.getItem('pubslook_token'),post_id:reportPostId,reason})}); document.getElementById('reportModal').style.display='none'; toast('Merci ! Pub signalée, on va vérifier. 🚨'); loadPosts(); }
async function doBlock(){ if(!confirm('Bloquer cet utilisateur ? Tu ne verras plus ses pubs.')) return; await fetch('/api/block',{method:'POST',body:JSON.stringify({token:localStorage.getItem('pubslook_token'),blocked_id:reportOwnerId})}); document.getElementById('reportModal').style.display='none'; toast('Utilisateur bloqué 🚫'); await loadBlocked(); loadPosts(); }
async function unblock(id){ await fetch('/api/unblock',{method:'POST',body:JSON.stringify({token:localStorage.getItem('pubslook_token'),blocked_id:id})}); toast('Débloqué'); await loadBlocked(); loadProfil(); loadPosts(); }
// 3. PARTAGE AVEC LIEN
async function realShare(id, txt){ let url=location.origin+'/pub/'+id; let full=txt+'\\nVoir la pub : '+url; if(navigator.share){ try{ await navigator.share({title:'PubsLook',text:full,url:url}); return; }catch(e){} } navigator.clipboard.writeText(full).then(()=>toast('Lien copié ! 📋 '+url)); }
function toggleVideoPlay(el){ let overlay=el.parentElement.querySelector('.playOverlay'); if(el.paused){ el.play(); el.muted=false; if(overlay) overlay.style.display='none'; } else { el.pause(); if(overlay) overlay.style.display='flex'; } }
function renderPost(p, liked, favs){
 let isLiked=liked.includes(p.id), isFav=favs.includes(p.id);
 let avatar=p.profil?`<div class='avatar'><img src='${p.profil}'></div>`:`<div class='avatar'>${(p.nom||'?')[0]}</div>`;
 let safe=(p.texte||'').replace(/'/g,"").replace(/"/g,'');
 let isMine=currentUser && p.owner_id==currentUser.id;
 let priceHtml=(p.prix && String(p.prix).trim()!=='')?`<div class='price'>${p.prix} ${p.monnaie||''} <span style='font-size:12px;background:#000;color:#FFD700;padding:3px 8px;border-radius:10px'>${p.cat}</span></div>`:`<div class='price'><span style='font-size:12px;background:#000;color:#FFD700;padding:3px 8px;border-radius:10px'>${p.cat}</span></div>`;
 let mediaHtml='';
 if(p.media_type=='video' && p.photo){ mediaHtml=`<div class='videoWrap'><video class='post-video' src='${p.photo}' controls playsinline preload='metadata' onclick='toggleVideoPlay(this)'></video><div class='playOverlay' onclick='this.previousElementSibling.play();this.style.display="none"'><span>▶️</span></div></div>`; }
 else if(p.photo){ mediaHtml=`<img class='post-img' src='${p.photo}' loading='lazy'>`; }
 return `<div class='post'><div class='post-head'>${avatar}<div style='flex:1'><b>${p.nom} ${p.isVerified?' <span style="color:#1DA1F2">✓</span>':''}</b><br><span style='font-size:12px;color:#888'>${p.ville} • ${p.pays||''} ${p.isBoost && p.boost_until>Date.now()/1000?' • ⭐ BOOSTÉ '+boostLeft(p):''} ${isMine?' • ✅ C\\'est toi':''} ${p.media_type=='video'?' • 🎥 Vidéo':''}</span></div>${isMine?`<button onclick='deletePost(${p.id})' style='background:#ff2d55;color:#fff;border:none;padding:6px 10px;border-radius:10px'>🗑️</button>`:`<button onclick='openReport(${p.id},${p.owner_id},"${p.nom}")' style='background:#eee;border:none;padding:6px 10px;border-radius:10px'>🚨</button>`}</div>
 ${mediaHtml}
 <div class='post-text'>${p.texte}</div>${priceHtml}
 <div class='stats'><span>👁️ ${p.views||0} vues</span><span>❤️ ${p.likes||0} j'aime</span><span>💬 ${(p.comments||[]).length} commentaires</span><span>💬 ${p.msgCount||0} messages</span></div>
 <div class='actions'><button class='${isLiked?'liked':''}' onclick='toggleLike(${p.id},this)'>${isLiked?'❤️':'🤍'} J'aime</button><button onclick='commenter(${p.id})'>💬 Commenter</button><button onclick='toggleFav(${p.id},this)'>${isFav?'❤️':'🤍'} Sauvegarder</button><button onclick='realShare(${p.id},"${safe}")'>🔗 Partager</button></div>
 <div class='contact'><a class='call' href='tel:${(p.tel||p.wa||'').replace(/[^+0-9]/g,'')}'>📞 Appeler</a><a class='wa' href='https://wa.me/${(p.wa||p.tel||'').replace(/[^0-9]/g,'')}?text=${encodeURIComponent('Bonjour, je veux : '+p.texte)}' target='_blank'>💬 WhatsApp</a><button class='msgBtn' onclick='openChat(${p.id},"${p.nom}")'>💬 Discuter</button></div>
 <div style='padding:0 14px 10px'>${(p.comments||[]).map(c=>'<div style="background:#f0f2f5;padding:7px;border-radius:8px;margin-top:5px;font-size:14px">💬 '+c+'</div>').join('')}</div></div>`;
}
async function loadPosts(){ if(!currentUser) return; showLoading(40); let r=await fetch('/api/posts'); let posts=await r.json(); let rs=await fetch('/api/stories'); let stories=await rs.json(); showLoading(80);
 // 1. RECHERCHE AVANCÉE : nom, ville, texte, prix min/max, catégorie, ville
 let q=document.getElementById('search').value.toLowerCase().trim(); let pf=document.getElementById('paysFiltre').value; let minP=parseFloat(document.getElementById('searchMin').value||''); let maxP=parseFloat(document.getElementById('searchMax').value||''); let catSearch=document.getElementById('searchCat').value; let villeSearch=document.getElementById('searchVille').value;
 // Historique recherche
 if(q){ let hist=JSON.parse(localStorage.getItem('search_hist_'+currentUser.id)||'[]'); if(!hist.includes(q)){ hist.unshift(q); hist=hist.slice(0,5); localStorage.setItem('search_hist_'+currentUser.id,JSON.stringify(hist)); } document.getElementById('searchHistory').innerText='🕘 Récents : '+hist.join(' • '); }
 // Villes pour filtre
 let villes=[...new Set(posts.map(p=>p.ville).filter(Boolean))]; document.getElementById('searchVille').innerHTML='<option value="">Toutes villes</option>'+villes.map(v=>`<option ${v==villeSearch?'selected':''}>${v}</option>`).join('');
 let liked=getLiked(), favs=getFavs(), viewed=getViewed(), newViewed=[...viewed];
 groupedStories=[]; let map={}; stories.forEach(s=>{ if(blockedIds.includes(s.owner_id)) return; let k=s.owner_id||s.nom; if(!map[k]){ map[k]={owner_id:s.owner_id,nom:s.nom,profil:s.profil,items:[]}; groupedStories.push(map[k]); } map[k].items.push(s); });
 document.getElementById('stories').innerHTML=`<div class='story' onclick='openQuickStory()'><div class='ring'><div class='in'>+</div></div><b>Ta Story</b><span class='time'>+ Ajouter</span></div>`+groupedStories.map((g,i)=>`<div class='story' onclick='openStoryGroup(${i})'><div class='ring'><div class='in'>${g.profil?`<img src="${g.profil}" loading="lazy">`:g.nom[0]}</div></div>${g.items.length>1?`<span class='count'>${g.items.length}</span>`:''}<b>${g.nom}</b><span class='time'>⏳ ${timeLeft(g.items[0].created)} • ${g.items.length}</span></div>`).join('');
 let filtered=posts.filter(p=>{
   if(blockedIds.includes(p.owner_id)) return false;
   if(currentCat && p.cat!=currentCat) return false;
   if(catSearch && p.cat!=catSearch) return false;
   if(pf && p.pays!=pf) return false;
   if(villeSearch && p.ville!=villeSearch) return false;
   if(!isNaN(minP) && parseFloat(p.prix||0)<minP) return false;
   if(!isNaN(maxP) && parseFloat(p.prix||99999999)>maxP) return false;
   if(q && !((p.texte||'').toLowerCase().includes(q)||(p.nom||'').toLowerCase().includes(q)||(p.ville||'').toLowerCase().includes(q)||(p.pays||'').toLowerCase().includes(q))) return false;
   return true;
 });
 // Boostés d'abord, puis récents
 filtered.sort((a,b)=>{ let ab=(a.isBoost && a.boost_until>Date.now()/1000)?1:0, bb=(b.isBoost && b.boost_until>Date.now()/1000)?1:0; if(bb!=ab) return bb-ab; return (b.created||0)-(a.created||0); });
 let html=''; filtered.forEach(p=>{ if(!viewed.includes(p.id)){ newViewed.push(p.id); fetch('/api/view',{method:'POST',body:JSON.stringify({id:p.id,viewer:currentUser.nom,viewer_id:currentUser.id})}); } html+=renderPost(p,liked,favs); }); localStorage.setItem('viewed_'+currentUser.id,JSON.stringify(newViewed)); document.getElementById('feed').innerHTML=html||'<div class="box" style="text-align:center;padding:30px"><h2>🔍 Aucun résultat</h2><p>Essaie un autre mot, une autre ville ou un autre prix.</p><button class="btn" onclick="document.getElementById(\\'search\\').value=\\'\\';document.getElementById(\\'searchMin\\').value=\\'\\';document.getElementById(\\'searchMax\\').value=\\'\\';loadPosts()">Voir tout</button></div>'; showLoading(100); setTimeout(()=>showLoading(0),400); }
function openStoryGroup(gi){ currentGroupIndex=gi; currentStoryIndex=0; showCurrentStory(); }
function showCurrentStory(){ let g=groupedStories[currentGroupIndex]; if(!g){ closeStory(); return; } let s=g.items[currentStoryIndex]; if(!s){ currentGroupIndex++; currentStoryIndex=0; if(currentGroupIndex>=groupedStories.length){ closeStory(); return; } showCurrentStory(); return; } document.getElementById('storyViewer').style.display='flex'; document.getElementById('storyViewerName').innerText=g.nom+' • ⏳ '+timeLeft(s.created); document.getElementById('storyViewerCount').innerText=(currentStoryIndex+1)+' / '+g.items.length; document.getElementById('storyViewerText').innerText=s.text||''; let wrap=document.getElementById('storyMediaWrap'); if(storyTimer) clearTimeout(storyTimer); document.getElementById('storyProgressWrap').innerHTML=g.items.map((it,idx)=>`<div style='flex:1;height:4px;background:#444;border-radius:4px;overflow:hidden'><div style='height:100%;background:#FFD700;width:${idx<currentStoryIndex?100:0}%'></div></div>`).join(''); if(s.isVideo){ wrap.innerHTML=`<video src="${s.media}" controls autoplay playsinline preload='auto' style="width:100%;max-height:65vh;object-fit:contain;background:#000" onended="nextStory()"></video>`; storyTimer=setTimeout(()=>{ nextStory(); },15000); } else { wrap.innerHTML=`<img src="${s.media}" style="width:100%;max-height:65vh;object-fit:contain">`; storyTimer=setTimeout(()=>{ nextStory(); },5000); } }
function nextStory(e){ if(e) e.stopPropagation(); let g=groupedStories[currentGroupIndex]; if(!g) return; currentStoryIndex++; if(currentStoryIndex>=g.items.length){ currentGroupIndex++; currentStoryIndex=0; if(currentGroupIndex>=groupedStories.length){ closeStory(); return; } } showCurrentStory(); }
function prevStory(e){ if(e) e.stopPropagation(); if(currentStoryIndex>0){ currentStoryIndex--; } else if(currentGroupIndex>0){ currentGroupIndex--; currentStoryIndex=groupedStories[currentGroupIndex].items.length-1; } showCurrentStory(); }
function closeStory(){ if(storyTimer) clearTimeout(storyTimer); document.getElementById('storyViewer').style.display='none'; }
async function loadFavs(){ let r=await fetch('/api/posts'); let posts=await r.json(); let favs=getFavs(), liked=getLiked(); document.getElementById('favFeed').innerHTML=posts.filter(p=>favs.includes(p.id) && !blockedIds.includes(p.owner_id)).map(p=>renderPost(p,liked,favs)).join('')||'<div class="box">Pas encore de favoris.</div>'; }
async function loadProfil(){ if(!currentUser) return; let r=await fetch('/api/posts'); let posts=await r.json(); let mine=posts.filter(p=>p.owner_id==currentUser.id); let totalLikes=mine.reduce((s,p)=>s+(p.likes||0),0), totalViews=mine.reduce((s,p)=>s+(p.views||0),0), totalComments=mine.reduce((s,p)=>s+(p.comments||[]).length,0), totalMsg=mine.reduce((s,p)=>s+(p.msgCount||0),0); document.getElementById('profilStats').innerText=mine.length+' pubs • ❤️ '+totalLikes+" j'aime • 👁️ "+totalViews+' vues'; document.getElementById('myStats').innerHTML=`<p>📦 <b>${mine.length}</b> pubs</p><p>❤️ <b>${totalLikes}</b> j'aime</p><p>👁️ <b>${totalViews}</b> vues</p><p>💬 <b>${totalComments}</b> commentaires</p><p>💬 <b>${totalMsg}</b> messages</p>`; document.getElementById('blockedList').innerHTML=blockedIds.length?blockedIds.map(id=>`<div style='padding:8px;border-bottom:1px solid #eee'>Utilisateur #${id} <button onclick='unblock(${id})' style='background:#000;color:#FFD700;border:none;padding:4px 10px;border-radius:8px'>Débloquer</button></div>`).join(''):'Aucun bloqué.'; document.getElementById('myPosts').innerHTML=mine.map(p=>`<div style='padding:10px;border-bottom:1px solid #eee'><b>${p.media_type=='video'?'🎥 ':''}${p.texte}</b><br>${p.prix? p.prix+' '+p.monnaie : 'Info'} • 👁️ ${p.views||0} • ❤️ ${p.likes||0} ${p.isBoost && p.boost_until>Date.now()/1000?' • ⭐ BOOSTÉ '+boostLeft(p):''} <button onclick='deletePost(${p.id})' style='background:#ff2d55;color:#fff;border:none;padding:4px 8px;border-radius:8px'>🗑️</button></div>`).join('')||'Pas encore de pub.'; }
async function toggleLike(id,btn){ let liked=getLiked(); let has=liked.includes(id); if(has) liked=liked.filter(x=>x!==id); else liked.push(id); localStorage.setItem('liked_'+currentUser.id,JSON.stringify(liked)); await fetch('/api/like',{method:'POST',body:JSON.stringify({id,like:!has,from:currentUser.nom,from_id:currentUser.id,token:localStorage.getItem('pubslook_token')})}); loadPosts(); loadNotifs(); }
function toggleFav(id,btn){ let f=getFavs(); if(f.includes(id)) f=f.filter(x=>x!==id); else f.push(id); localStorage.setItem('favs_'+currentUser.id,JSON.stringify(f)); toast(f.includes(id)?'Sauvegardé ❤️':'Retiré'); loadPosts(); }
async function publier(){ if(!currentUser) return; if(!photoData) return toast(mediaType=='video'?'Choisis une vidéo 🎥':'Choisis une photo 📸'); let isBoost=document.getElementById('isBoost').checked; let boostPlan=document.getElementById('boostPlan').value; let boostPhone=document.getElementById('boostPhone').value.trim(); if(isBoost && !boostPhone) return toast('Mets ton numéro Mobile Money pour booster'); let d={nom:currentUser.nom,tel:currentUser.tel,wa:currentUser.tel,pays:currentUser.pays,ville:currentUser.ville,texte:texte.value,prix:prix.value,monnaie:monnaie.value,cat:cat.value,photo:photoData,media_type:mediaType,profil:currentUser.profil,isVerified:document.getElementById('isVerified').checked,isBoost:isBoost,boost_plan:boostPlan,boost_pay:document.getElementById('boostPay').value,boost_phone:boostPhone,owner_id:currentUser.id,token:localStorage.getItem('pubslook_token')}; if(!d.texte) return toast('Mets ton texte'); showLoading(70); await fetch('/api/posts',{method:'POST',body:JSON.stringify(d)}); toast(isBoost?'⭐ Pub BOOSTÉE ! Elle reste en haut !':'Publiée ✅'); showPage('home'); location.reload(); }
async function publierStory(){ if(!currentUser) return; if(!storyData) return toast('Choisis photo / vidéo'); await fetch('/api/stories',{method:'POST',body:JSON.stringify({nom:currentUser.nom,profil:currentUser.profil,media:storyData,isVideo:storyIsVideo,text:document.getElementById('storyText').value,owner_id:currentUser.id,token:localStorage.getItem('pubslook_token')})}); toast('Story publiée 24h ⏳'); showPage('home'); location.reload(); }
async function commenter(id){ let c=prompt('Ton commentaire :'); if(!c) return; await fetch('/api/comment',{method:'POST',body:JSON.stringify({id,comment:c,from:currentUser.nom,from_id:currentUser.id})}); loadPosts(); loadNotifs(); }
async function openChat(postId,vendeur){ if(!currentUser) return; currentPostId=postId; currentChatNom=vendeur; document.getElementById('chatTitle').innerText='💬 '+vendeur; document.getElementById('chatModal').style.display='flex'; await loadChat(); }
function closeChat(){ document.getElementById('chatModal').style.display='none'; }
async function loadChat(){ if(!currentPostId) return; let r=await fetch('/api/messages?post_id='+currentPostId); let msgs=await r.json(); let me=myName(); document.getElementById('chatBox').innerHTML=msgs.length?msgs.map(m=>`<div class='msg ${m.from==me?'mine':'other'}'><b>${m.from}</b><br>${m.text}<br><span style='font-size:11px;opacity:.7'>${m.time}</span></div>`).join(''):'<p style="text-align:center;color:#888">Dis bonjour 👋</p>'; document.getElementById('chatBox').scrollTop=99999; }
async function sendChat(){ let me=myName(); let txt=document.getElementById('chatInput').value.trim(); if(!txt) return; await fetch('/api/messages',{method:'POST',body:JSON.stringify({post_id:currentPostId,from:me,from_id:currentUser.id,to:currentChatNom,text:txt})}); document.getElementById('chatInput').value=''; await loadChat(); loadNotifs(); }
async function openInbox(){ if(!currentUser) return; let r=await fetch('/api/messages?user='+encodeURIComponent(currentUser.nom)); let msgs=await r.json(); let groups={}; msgs.forEach(m=>{ let k=m.post_id; if(!groups[k]) groups[k]={post_id:k,last:m,count:0,other:m.from==currentUser.nom?m.to:m.from}; groups[k].count++; groups[k].last=m; }); let html=Object.values(groups).map(g=>`<div onclick='openChat(${g.post_id},"${g.other}");document.getElementById("inboxModal").style.display="none"' style='background:#f0f2f5;padding:12px;border-radius:12px;margin:8px 0'><b>💬 ${g.other}</b> <span style='float:right;background:#000;color:#FFD700;padding:2px 8px;border-radius:10px'>${g.count}</span><br>${g.last.text}</div>`).join(''); document.getElementById('inboxList').innerHTML=html||'<p>Aucune discussion.</p>'; document.getElementById('inboxModal').style.display='flex'; }
checkSession(); setInterval(()=>{ if(currentUser) loadNotifs(); },5000);
</script></body></html>"""
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/pub/"):
            try: pid=int(self.path.split("/pub/")[1].split("?")[0]); posts=[p for p in load(FILE) if p.get('id')==pid]; self.send_html(pub_page(posts[0] if posts else None)); return
            except: self.send_html("<h2>Erreur</h2>"); return
        if self.path.startswith("/api/posts"):
            posts=[p for p in load(FILE) if p.get('owner_id')]; self.send_json(posts)
        elif self.path.startswith("/api/stories"):
            now=time.time()*1000; stories=load(STORY); fresh=[s for s in stories if s.get('owner_id') and now - s.get('created',0) < 24*3600*1000]
            if len(fresh)!=len(stories): save(STORY,fresh)
            self.send_json(fresh)
        elif self.path.startswith("/api/notifications"):
            from urllib.parse import urlparse, parse_qs
            q=parse_qs(urlparse(self.path).query); users=load(USERS); user=None
            for u in users:
                if u.get('token')==q.get('token',[''])[0]: user=u; break
            if not user: self.send_json([]); return
            notifs=[n for n in load(NOTIF) if n.get('owner_id')==user['id']]; notifs.sort(key=lambda x: x.get('created',0), reverse=True); self.send_json(notifs)
        elif self.path.startswith("/api/blocks"):
            from urllib.parse import urlparse, parse_qs
            q=parse_qs(urlparse(self.path).query); users=load(USERS); user=None
            for u in users:
                if u.get('token')==q.get('token',[''])[0]: user=u; break
            if not user: self.send_json([]); return
            blocks=[b['blocked_id'] for b in load(BLOCK) if b['user_id']==user['id']]; self.send_json(blocks)
        elif self.path.startswith("/api/messages"):
            from urllib.parse import urlparse, parse_qs
            q=parse_qs(urlparse(self.path).query); msgs=load(MSG)
            if 'post_id' in q: msgs=[m for m in msgs if str(m['post_id'])==q['post_id'][0]]
            if 'user' in q: msgs=[m for m in msgs if m['from']==q['user'][0] or m['to']==q['user'][0]]
            self.send_json(msgs)
        else: self.send_html(HTML)
    def do_POST(self):
        l=int(self.headers.get('Content-Length',0)); data=json.loads(self.rfile.read(l) or b'{}'); posts=load(FILE); msgs=load(MSG); stories=load(STORY); users=load(USERS); notifs=load(NOTIF); reports=load(REPORT); blocks=load(BLOCK)
        def get_user_by_token(tok):
            for u in users:
                if u.get('token')==tok: return u
            return None
        if self.path=="/api/register":
            if any(u['email']==data['email'] for u in users): self.send_json({"ok":False,"error":"Email déjà utilisé"}); return
            if any(u['tel']==data['tel'] for u in users): self.send_json({"ok":False,"error":"Téléphone déjà utilisé"}); return
            salt=secrets.token_hex(16); token=secrets.token_hex(32)
            user={"id":max([u['id'] for u in users],default=0)+1,"nom":data['nom'],"email":data['email'],"tel":data['tel'],"pays":data['pays'],"ville":data['ville'],"profil":data.get('profil',''),"salt":salt,"pw_hash":hash_pw(data['password'],salt),"token":token,"created":time.time()}
            users.append(user); save(USERS,users); public={k:v for k,v in user.items() if k not in ('salt','pw_hash')}; self.send_json({"ok":True,"user":public,"token":token}); return
        elif self.path=="/api/login":
            ident=data.get('ident','').lower(); pw=data.get('password',''); user=None
            for u in users:
                if u['email'].lower()==ident or u['tel']==ident: user=u; break
            if not user: self.send_json({"ok":False,"error":"Compte introuvable"}); return
            if user['pw_hash']!=hash_pw(pw,user['salt']): self.send_json({"ok":False,"error":"Mot de passe incorrect 🔒"}); return
            user['token']=secrets.token_hex(32); save(USERS,users); public={k:v for k,v in user.items() if k not in ('salt','pw_hash')}; self.send_json({"ok":True,"user":public,"token":user['token']}); return
        elif self.path=="/api/me":
            for u in users:
                if u.get('token')==data.get('token'): public={k:v for k,v in u.items() if k not in ('salt','pw_hash')}; self.send_json({"ok":True,"user":public}); return
            self.send_json({"ok":False}); return
        elif self.path=="/api/update_profil":
            for u in users:
                if u.get('token')==data.get('token'): u['profil']=data['profil']; save(USERS,users); self.send_json({"ok":True}); return
            self.send_json({"ok":False}); return
        elif self.path=="/api/delete_account":
            user=get_user_by_token(data.get('token'))
            if not user: self.send_json({"ok":False}); return
            users=[u for u in users if u['id']!=user['id']]; posts=[p for p in posts if p.get('owner_id')!=user['id']]; stories=[s for s in stories if s.get('owner_id')!=user['id']]; notifs=[n for n in notifs if n.get('owner_id')!=user['id']]
            save(USERS,users); save(FILE,posts); save(STORY,stories); save(NOTIF,notifs); self.send_json({"ok":True}); return
        elif self.path=="/api/delete_post":
            user=get_user_by_token(data.get('token'))
            if user: posts=[p for p in posts if not (p['id']==data['id'] and p.get('owner_id')==user['id'])]; save(FILE,posts)
            self.send_json({"ok":True}); return
        elif self.path=="/api/report":
            user=get_user_by_token(data.get('token'))
            if user: reports.append({"id":len(reports)+1,"reporter_id":user['id'],"post_id":data.get('post_id'),"reason":data.get('reason'),"time":time.time()}); save(REPORT,reports)
            self.send_json({"ok":True}); return
        elif self.path=="/api/block":
            user=get_user_by_token(data.get('token'))
            if user and not any(b['user_id']==user['id'] and b['blocked_id']==data.get('blocked_id') for b in blocks): blocks.append({"user_id":user['id'],"blocked_id":data.get('blocked_id')}); save(BLOCK,blocks)
            self.send_json({"ok":True}); return
        elif self.path=="/api/unblock":
            user=get_user_by_token(data.get('token'))
            if user: blocks=[b for b in blocks if not (b['user_id']==user['id'] and b['blocked_id']==data.get('blocked_id'))]; save(BLOCK,blocks)
            self.send_json({"ok":True}); return
        elif self.path=="/api/notifications_read":
            user=get_user_by_token(data.get('token'))
            if user:
                for n in notifs:
                    if n['id']==data['id'] and n.get('owner_id')==user['id']: n['read']=True
                save(NOTIF,notifs)
            self.send_json({"ok":True}); return
        elif self.path=="/api/notifications_read_all":
            user=get_user_by_token(data.get('token'))
            if user:
                for n in notifs:
                    if n.get('owner_id')==user['id']: n['read']=True
                save(NOTIF,notifs)
            self.send_json({"ok":True}); return
        elif self.path=="/api/posts":
            user=get_user_by_token(data.get('token'))
            if not user: self.send_json({"ok":False}); return
            # Booster payant : on calcule boost_until
            boost_until=0
            if data.get('isBoost') and data.get('boost_plan'):
                try: hours=int(str(data.get('boost_plan')).split(':')[0]); boost_until=time.time()+hours*3600
                except: boost_until=time.time()+24*3600
            data['owner_id']=user['id']; data['boost_until']=boost_until; data.pop('token',None); data['id']=max([p['id'] for p in posts],default=0)+1; data['likes']=0; data['views']=0; data['comments']=[]; data['reports']=0; data['msgCount']=0; data['created']=time.time()*1000; posts.append(data); save(FILE,posts)
        elif self.path=="/api/stories":
            user=get_user_by_token(data.get('token'))
            if not user: self.send_json({"ok":False}); return
            data['owner_id']=user['id']; data.pop('token',None); data['id']=max([s['id'] for s in stories],default=0)+1; data['created']=time.time()*1000; stories.append(data); save(STORY,stories)
        elif self.path=="/api/like":
            for p in posts:
                if p['id']==data['id']:
                    p['likes']=max(0,p['likes']+(1 if data.get('like') else -1))
                    if data.get('like') and p.get('owner_id')!=data.get('from_id'): add_notif(p['owner_id'],data.get('from','Quelqu\'un'),'like',f"a aimé ta pub : {p.get('texte','')[:40]}",p['id'])
            save(FILE,posts)
        elif self.path=="/api/view":
            for p in posts:
                if p['id']==data['id']:
                    p['views']=p.get('views',0)+1
                    if p.get('owner_id')!=data.get('viewer_id') and p['views']%10==0: add_notif(p['owner_id'],data.get('viewer','Quelqu\'un'),'view',f"Ta pub a atteint {p['views']} vues ! 🎉",p['id'])
            save(FILE,posts)
        elif self.path=="/api/comment":
            for p in posts:
                if p['id']==data['id']:
                    p['comments'].append(data['comment'])
                    if p.get('owner_id')!=data.get('from_id'): add_notif(p['owner_id'],data.get('from','Quelqu\'un'),'comment',f"a commenté : {data['comment'][:50]}",p['id'])
            save(FILE,posts)
        elif self.path=="/api/messages":
            data['time']=time.strftime("%H:%M"); msgs.append(data)
            for p in posts:
                if p['id']==data['post_id']:
                    p['msgCount']=p.get('msgCount',0)+1
                    if p.get('owner_id')!=data.get('from_id'): add_notif(p['owner_id'],data.get('from','Quelqu\'un'),'message',f"t'a envoyé un message : {data['text'][:50]}",p['id'])
            save(MSG,msgs); save(FILE,posts)
        self.send_json({"ok":True})
    def send_json(self,o):
        b=json.dumps(o).encode(); self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def send_html(self,s):
        b=s.encode(); self.send_response(200); self.send_header("Content-Type","text/html"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def log_message(self,*a): pass
print("PubsLook V12.4 PRO sur http://localhost:8000")
import os
PORT=int(os.environ.get("PORT",8000))
print(f"PubsLook sur port {PORT}")
HTTPServer(("0.0.0.0",PORT),H).serve_forever()
