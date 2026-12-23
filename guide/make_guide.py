# Guide d'utilisation O'Guide : HTML -> PDF (Chrome)
import base64, pathlib, re
G = pathlib.Path(__file__).resolve().parent
NM = pathlib.Path(str(G.parent) + "/node_modules/@fontsource/atkinson-hyperlegible/files")
f400 = base64.b64encode((NM / "atkinson-hyperlegible-latin-400-normal.woff2").read_bytes()).decode()
f700 = base64.b64encode((NM / "atkinson-hyperlegible-latin-700-normal.woff2").read_bytes()).decode()

def img(name):
    p = G / "img" / name
    mime = "image/svg+xml" if name.endswith(".svg") else "image/png" if name.endswith(".png") else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()

def phone(name, cap, w=4.6):
    return f'<figure class="ph" style="width:{w}cm"><img src="{img(name + ".jpg")}" alt=""><figcaption>{cap}</figcaption></figure>'

def land(name, cap, w=11):
    return f'<figure class="ph land" style="width:{w}cm"><img src="{img(name + ".jpg")}" alt=""><figcaption>{cap}</figcaption></figure>'

def row(*figs):
    return '<div class="shots">' + "".join(figs) + "</div>"

def side(html, name, cap, w=4.6):
    return f'<div class="side"><div class="txt">{html}</div>{phone(name, cap, w)}</div>'

def sec(n, title):
    return f'<h1 id="s{n}"><span class="num">{n}</span>{title}</h1>'

U = lambda s: f'<span class="ui">{s}</span>'

TOC = [
    (1, "O'Guide en bref"), (2, "Installer l'application"), (3, "L'écran d'accueil"),
    (4, "Créer un parcours sur le terrain"), (5, "Mes parcours et fiche d'un parcours"),
    (6, "Préparer l'épreuve : profil et réglages"), (7, "L'épreuve en profil non-voyant"),
    (8, "L'épreuve en profil malvoyant"), (9, "Pendant l'épreuve : boutons, poche, lecteur d'écran"),
    (10, "Résultats"), (11, "Organiser une course"), (12, "Participer à une course organisée"),
    (13, "Messages, alerte 🆘 et retour"), (14, "Suivi en pratique libre"), (15, "Confidentialité et relais"), (16, "Conseils terrain et dépannage"),
]

css = f"""
@font-face{{font-family:'Atkinson';src:url(data:font/woff2;base64,{f400}) format('woff2');font-weight:400}}
@font-face{{font-family:'Atkinson';src:url(data:font/woff2;base64,{f700}) format('woff2');font-weight:700}}
@page{{size:A4;margin:16mm 17mm 18mm 17mm}}
html{{font-family:'Atkinson',sans-serif;font-size:11pt;line-height:1.42;color:#1c1c1e}}
body{{margin:0}}
h1{{font-size:19pt;margin:0 0 .5em;padding-bottom:.25em;border-bottom:3px solid #F2C200;break-after:avoid;display:flex;align-items:center;gap:.45em}}
h1 .num{{display:inline-flex;align-items:center;justify-content:center;min-width:1.45em;height:1.45em;border-radius:.35em;background:#FFD400;color:#000;font-size:.8em;border:2px solid #000}}
h2{{font-size:13pt;margin:1.1em 0 .35em;color:#7A5C00;break-after:avoid}}
h3{{font-size:11.5pt;margin:.9em 0 .25em;break-after:avoid}}
p{{margin:.35em 0 .55em}}
ul,ol{{margin:.3em 0 .6em;padding-left:1.25em}}
li{{margin:.18em 0}}
.chapter{{break-before:page}}
.ui{{font-weight:700;background:#FFF6C7;border:1px solid #E3C640;border-radius:4px;padding:0 .25em;white-space:nowrap}}
.say{{font-style:italic;color:#3a3a3a}}
.shots{{display:flex;justify-content:center;gap:.55cm;margin:.5em 0 .8em;break-inside:avoid}}
.side{{display:flex;gap:.6cm;align-items:flex-start;margin:.3em 0 .6em;break-inside:avoid}}
.side .txt{{flex:1;min-width:0}}
.side .txt>:first-child{{margin-top:0}}
figure.ph{{margin:0;flex:none;break-inside:avoid}}
figure.ph img{{box-sizing:border-box;width:100%;display:block;border:2.5px solid #222;border-radius:12px;background:#000}}
figure.land img{{border-width:1px;border-radius:4px;background:#fff}}
figcaption{{font-size:8.5pt;color:#555;text-align:center;margin-top:.3em;line-height:1.25}}
.box{{border-radius:8px;padding:.55em .8em;margin:.6em 0;break-inside:avoid}}
.box.tip{{background:#EEF6EE;border-left:5px solid #2E8B3D}}
.box.warn{{background:#FFF4E0;border-left:5px solid #E08A00}}
.box.info{{background:#EEF3FA;border-left:5px solid #3A6EB5}}
.box p:first-child{{margin-top:0}} .box p:last-child,.box ul:last-child{{margin-bottom:0}}
table{{border-collapse:collapse;width:100%;margin:.5em 0 .8em;font-size:10pt}}
th,td{{border:1px solid #CFCFCF;padding:.35em .5em;text-align:left;vertical-align:top}}
th{{background:#2A2A2A;color:#fff;font-weight:700}}
tr{{break-inside:avoid}}
table.keep{{break-inside:avoid}}
thead{{display:table-header-group}}
tr:nth-child(even) td{{background:#FBF8EC}}
.cover{{height:255mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.cover img.icon{{width:5.6cm;border-radius:1.2cm;box-shadow:0 6px 18px rgba(0,0,0,.25)}}
.cover .t{{font-size:38pt;font-weight:700;margin:.5em 0 0}}
.cover .st{{font-size:15pt;color:#7A5C00;margin:.15em 0 1.4em}}
.cover .uses{{display:flex;gap:.45cm;margin:1em 0 2em;flex-wrap:wrap;justify-content:center;max-width:17cm}}
.cover .use{{width:3.7cm;border:2px solid #E3B800;border-radius:10px;padding:.6em .5em;font-size:9.5pt}}
.cover .use b{{display:block;font-size:11pt;margin-bottom:.2em}}
.cover .ver{{color:#666;font-size:10pt}}
.cover .sig{{color:#888;font-size:8.5pt;margin-top:3.5em}}
.toc{{list-style:none;padding:0;margin:1em 0}}
.toc li{{display:flex;align-items:center;gap:.6em;padding:.32em 0;border-bottom:1px dotted #bbb;font-size:11.5pt}}
.toc .num{{display:inline-flex;align-items:center;justify-content:center;width:1.7em;height:1.7em;border-radius:.35em;background:#FFD400;color:#000;font-weight:700;font-size:10pt;border:1.5px solid #000}}
.qrs{{display:flex;gap:1cm;justify-content:center;margin:.6em 0 1em;break-inside:avoid}}
.qr{{text-align:center;font-size:9pt;width:5.2cm}}
.qr img{{width:3.4cm;height:3.4cm;display:block;margin:0 auto .3em}}
.qr code{{font-size:7.5pt;word-break:break-all;color:#444}}
.three{{display:flex;gap:.45cm;margin:.6em 0 .8em;break-inside:avoid}}
.three>div{{flex:1;border:1.5px solid #ddd;border-top:5px solid #FFD400;border-radius:8px;padding:.5em .65em;font-size:10pt}}
.three h3{{margin:0 0 .25em;font-size:11.5pt}}
.end{{margin-top:2.5em;text-align:center;color:#888;font-size:8.5pt}}
"""

body = []
A = body.append

# ---------- Couverture ----------
A(f"""<section class="cover">
<img class="icon" src="{img('icon.png')}" alt="">
<p class="t">O'Guide</p>
<p class="st">Course d'orientation accessible · guide d'utilisation</p>
<div class="uses">
 <div class="use"><b>👂 Non-voyant</b>Guidage vocal, direction en heures, bips d'approche.</div>
 <div class="use"><b>👁 Malvoyant</b>Carte très contrastée des chemins, flèche et chiffres géants.</div>
 <div class="use"><b>📡 Course organisée</b>Suivi en direct, classement, replay. Compatible Shadow CO.</div>
 <div class="use"><b>📍 Pratique libre</b>L'encadrant suit les pratiquants en direct.</div>
</div>
<p class="ver">Version 1.9.0 · décembre 2026 · Android, iPhone et navigateur</p>
<p class="sig">Greg Meyer, STAPS Avignon</p>
</section>""")

# ---------- Sommaire ----------
A('<section class="chapter"><h1>Sommaire</h1><ul class="toc">' + "".join(
    f'<li><span class="num">{n}</span>{t}</li>' for n, t in TOC) + "</ul>")
A("""<div class="box info"><p><b>Les captures d'écran</b> de ce guide ont été faites sur un parcours de démonstration. Sur les cartes, le fond (plan IGN, OpenStreetMap…) apparaît uni ; dans l'application, il s'affiche normalement.</p></div>
<div class="box tip"><p><b>Vocabulaire.</b> Une <b>balise</b> est un point à trouver. Le <b>rayon de validation</b> est la distance (10 m par défaut) à laquelle il faut passer d'une balise pour qu'elle soit validée. La <b>zone d'approche</b> commence à 50 m de la balise. Le <b>relais</b> est le service internet qui transmet les positions entre téléphones pendant une course organisée ou un suivi.</p></div>
</section>""")

# ---------- 1 ----------
A('<section class="chapter">' + sec(1, "O'Guide en bref"))
A("""<p>O'Guide est une application de course d'orientation pensée pour les personnes <b>non-voyantes et malvoyantes</b>. Le téléphone connaît la position des balises : il annonce à voix haute la distance et la direction de la prochaine balise, accélère des bips à l'approche et valide la balise tout seul quand le coureur passe dessus.</p>
<div class="three">
 <div><h3>👂 Profil non-voyant</h3><p>Tout passe par l'audio : annonces régulières « Balise 2 : 85 mètres, à 1 heure », bips d'approche, carillon de validation. L'écran affiche une flèche et des chiffres géants pour l'accompagnateur.</p></div>
 <div><h3>👁 Profil malvoyant</h3><p>Le même guidage audio, plus une carte très contrastée : chemins en rouge (ou en blanc sur fond noir), prochaine balise dans un grand cercle jaune, itinéraire conseillé en option.</p></div>
</div>
<h2>Trois façons de l'utiliser</h2>
<ul>
<li><b>Épreuve seule</b> : un coureur fait un parcours, souvent avec un accompagnateur.</li>
<li><b>Course organisée</b> : un organisateur crée une course ; les coureurs la rejoignent avec un code ou un QR code ; il les suit sur la carte en direct, obtient le classement et le replay. Des coureurs voyants peuvent participer à la même course avec l'application <b>Shadow CO</b>.</li>
<li><b>Suivi en pratique libre</b> : pas de parcours. Les pratiquants rejoignent une séance et rangent leur téléphone ; l'encadrant suit leurs déplacements en direct, puis en replay.</li>
</ul>
<h2>Ce qu'il faut</h2>
<ul>
<li>Un smartphone avec GPS. L'application Android est conseillée : le guidage continue téléphone verrouillé.</li>
<li>Un casque, de préférence à <b>conduction osseuse</b> : il laisse entendre l'environnement.</li>
<li>Le guidage audio fonctionne sans réseau. Internet sert à afficher les fonds de carte, à télécharger les chemins (une fois par parcours) et aux courses organisées et au suivi.</li>
</ul>
</section>""")

# ---------- 2 ----------
A('<section class="chapter">' + sec(2, "Installer l'application"))
A(f"""<div class="qrs">
 <div class="qr"><img src="{img('qr_apk.svg')}" alt=""><b>Android : application</b><br><code>github.com/gregmey0/oguide/releases/latest/download/OGuide.apk</code></div>
 <div class="qr"><img src="{img('qr_web.svg')}" alt=""><b>iPhone et navigateur</b><br><code>gregmey0.github.io/oguide</code></div>
</div>
<h2>Android (conseillé)</h2>
<ol>
<li>Sur le téléphone, ouvre le lien (ou scanne le QR code de gauche) : le fichier <b>OGuide.apk</b> se télécharge.</li>
<li>Ouvre le fichier. Android demande d'autoriser l'installation depuis cette source : accepte, puis <b>Installer</b>.</li>
<li>Au premier lancement, autorise la <b>localisation précise</b> et les <b>notifications</b>. La notification « O'Guide – GPS actif » permet au guidage de continuer téléphone verrouillé.</li>
<li>Si tu organises des courses : au premier tableau de bord, touche <b>Autoriser</b> quand l'application demande à rester active en arrière-plan (chapitre 11).</li>
</ol>
<p><b>Mise à jour :</b> télécharge à nouveau le fichier avec le même lien et installe-le par-dessus. Les parcours, chemins et résultats sont conservés. Avant une course, mets à jour tous les téléphones.</p>
<h2>iPhone, ou tout téléphone sans l'application</h2>
<ol>
<li>Ouvre <b>gregmey0.github.io/oguide</b> dans Safari (ou Chrome).</li>
<li>Sur iPhone : touche <b>Partager</b> puis <b>Sur l'écran d'accueil</b>. Sur Android : <b>Installer l'appli</b>. O'Guide s'ouvre ensuite comme une application et fonctionne hors connexion.</li>
<li>Autorise la position, et sur iPhone la <b>boussole</b> quand elle est demandée.</li>
</ol>
<div class="box warn"><p><b>Version navigateur (iPhone notamment) :</b> l'écran doit rester allumé pendant l'épreuve, sinon le GPS s'arrête. Le <b>mode poche</b> (chapitre 9) évite les appuis involontaires sans éteindre l'écran.</p></div>
<div class="box tip"><p><b>Lecteur d'écran.</b> O'Guide fonctionne avec TalkBack (Android) et VoiceOver (iPhone) : les boutons sont nommés, et les annonces peuvent passer par le lecteur d'écran (réglage « Voix »). Voir le chapitre 9.</p></div>
</section>""")

# ---------- 3 ----------
A('<section class="chapter">' + sec(3, "L'écran d'accueil"))
A(side(f"""<h2 style="margin-top:0">Choisir l'interface</h2>
<p>À l'ouverture, O'Guide demande qui utilise les menus :</p>
<ul>
<li>{U('👂 Déficience visuelle')} : la personne se débrouille seule. Un grand bouton par ligne, tout est lu à voix haute.</li>
<li>{U('🤝 Avec un accompagnant')} : l'accompagnant utilise les menus, plus compacts.</li>
</ul>
<p><b>Dans les deux cas, le guidage de l'épreuve reste vocal.</b> Seuls les menus changent.</p>
<p>Coche <b>Retenir ce choix</b> pour ne plus avoir la question. Le bouton {U('↔')} en bas de l'accueil et le réglage « Interface des menus » permettent d'en changer.</p>""", "00_choix_interface", "À l'ouverture"))
A(row(phone("01_accueil", "Grands boutons", 4.0), phone("01b_accueil_compact", "Interface compacte", 4.0), phone("40_accueil_en_cours", "Une course en cours", 4.0)))
A(side(f"""<h2 style="margin-top:0">Les boutons de l'accueil</h2>
<ul>
<li>{U('➕ Créer un parcours')} : enregistrer un parcours sur le terrain.</li>
<li>{U('📚 Mes parcours')} : la liste de tes parcours.</li>
<li>{U('🏃 Rejoindre une course')} : participer à une course organisée ou à un suivi en pratique libre, avec le code ou le QR code.</li>
<li>{U('📡 Organiser une course')} : choisir un parcours puis lancer une course pour un groupe.</li>
<li>{U('📍 Suivi en pratique libre')} : créer une séance sans parcours pour suivre des pratiquants.</li>
<li>{U('📂 Importer un GPX')} : ajouter un parcours reçu (O'Guide, Shadow CO ou autre application).</li>
<li>{U('⚙ Réglages')}, {U('🗂 Historique')} et {U('❔ Aide')}.</li>
</ul>
<p>Ce qui est <b>en cours</b> (épreuve à reprendre, suivi, course que tu organises) apparaît dans un cadre en haut. Le reste est rangé dans {U('🗂 Historique')} : tes épreuves, et les courses et séances que tu as organisées.</p>""", "27_accueil_archives", "L'historique", 4.3))
A("</section>")

# ---------- 4 ----------
A('<section class="chapter">' + sec(4, "Créer un parcours sur le terrain"))
A(side(f"""<p>Le parcours se crée en marchant, généralement par l'enseignant ou l'accompagnateur : on se place sur chaque point et on enregistre sa position GPS.</p>
<ol>
<li>{U('➕ Créer un parcours')}. Attends que le badge GPS passe au vert (par exemple <b>GPS ±4 m</b>).</li>
<li>Sur le départ : {U('📍 Enregistrer le DÉPART')}. Reste immobile : la position est moyennée sur 5 secondes (réglable).</li>
<li>À chaque balise : {U('📍 Enregistrer la BALISE n')}. Ajoute si tu veux un <b>indice</b> (« au pied du grand chêne ») : il sera <b>lu à voix haute</b> dans la zone d'approche.</li>
<li>Pour l'arrivée : {U('🏁 Arrivée ici')} ou {U('🏁 Arrivée = départ')}.</li>
<li>{U('✔ Terminer')}, puis donne un nom au parcours.</li>
</ol>
<ul>
<li>{U('↶ Annuler le dernier point')} retire le dernier point ; la croix ✕ d'un point le supprime.</li>
<li>Sans arrivée en terminant, l'application propose : <b>Au départ (boucle)</b>, <b>Ici</b> ou <b>Sans arrivée</b>.</li>
<li>Le parcours est sauvegardé en <b>brouillon</b> à chaque point : si le téléphone se met en veille, tu reprends où tu en étais.</li>
</ul>""", "02_creation", "Enregistrement des balises"))
A("""<div class="box tip"><p><b>Choisir les balises.</b> Pour des coureurs non-voyants, privilégie des balises accessibles et repérables au toucher ou à l'oreille (un arbre, un banc, une fontaine), reliées par des chemins sans obstacle dangereux. Précision GPS typique : 3 à 8 m à découvert, davantage sous les arbres : enregistre à découvert et attends quelques secondes sur chaque point.</p></div>
</section>""")

# ---------- 5 ----------
A('<section class="chapter">' + sec(5, "Mes parcours et fiche d'un parcours"))
A(side(f"""<p>{U('📚 Mes parcours')} liste tes parcours ; le bouton ▶ d'une ligne prépare directement l'épreuve. Touche le nom d'un parcours pour ouvrir sa <b>fiche</b> :</p>
<ul>
<li>la carte du parcours, avec les chemins s'ils sont téléchargés ;</li>
<li>{U('▶ Faire ce parcours')} et {U('📡 Organiser une course avec ce parcours')} ;</li>
<li>{U('📤 Partager le GPX')} et {U('⬇ Télécharger le GPX')} (sur Android : {U('💾 Enregistrer le GPX')}, dans Documents › OGuide) ;</li>
<li>{U('✋ Corriger les positions')} : fais glisser une balise sur la carte, puis touche à nouveau le bouton ;</li>
<li>{U('✏ Renommer')} ;</li>
<li><b>Chemins</b> : {U('🗺 Télécharger les chemins')} récupère les chemins et routes d'OpenStreetMap autour du parcours. Ils servent à la carte du profil malvoyant et à l'itinéraire conseillé, et restent disponibles hors connexion. Ils se téléchargent aussi automatiquement quand il y a du réseau ;</li>
<li>la liste des balises avec la distance et l'azimut depuis la précédente, et le champ <b>indice</b> de chacune ;</li>
<li>les <b>épreuves réalisées</b> sur ce parcours, et {U('🗑 Supprimer ce parcours')}.</li>
</ul>
<h3>Échanger des parcours</h3>
<p>Un parcours se transmet en fichier <b>GPX</b> et s'ajoute avec {U('📂 Importer un GPX')}. Les GPX d'autres applications (points « wpt » ou route « rte ») sont aussi acceptés, ainsi que ceux de <b>Shadow CO</b>.</p>""", "03_fiche", "La fiche d'un parcours"))
A('<div style="break-before:page"></div>')
A(side(f"""<h2 style="margin-top:0">Imprimer la carte</h2>
<p>{U('🖨 Imprimer / exporter la carte (PDF, image)')} prépare une carte au format A4 :</p>
<ul>
<li><b>fond de carte</b> : plan IGN, OpenStreetMap, relief, photo, ou <b>chemins seuls, noir sur blanc</b>, le plus lisible en basse vision et adapté au papier thermogonflé (il faut avoir téléchargé les chemins du parcours) ;</li>
<li><b>symboles</b> grands et épais pour des personnes malvoyantes, ou standard ;</li>
<li><b>échelle</b> et <b>orientation</b> automatiques, ou choisies ;</li>
<li><b>tableau des balises et indices</b>.</li>
</ul>
<p>L'aperçu se met à jour à chaque changement. {U('⬇ PDF (A4)')} et {U('⬇ Image PNG')} enregistrent la carte ; {U('📤 Partager ou imprimer le PDF')} l'envoie vers une messagerie ou une imprimante. Il faut du réseau pour le fond de carte.</p>
<div class="box tip"><p>Pour que l'échelle soit juste, imprime à <b>100 %</b> (« taille réelle »), sans ajustement à la page.</p></div>""", "36_imprimer", "Préparer l'impression"))
A(row(land("46_carte_imprimee", "La carte exportée (le fond apparaît uni dans ce guide)", 15)))
A("</section>")

# ---------- 6 ----------
A('<section class="chapter">' + sec(6, "Préparer l'épreuve : profil et réglages"))
A(side(f"""<p>{U('▶ Faire ce parcours')} ouvre l'écran <b>Préparer l'épreuve</b> : nom du participant (facultatif, il apparaît dans les résultats), <b>profil</b>, puis tous les réglages. Ils sont gardés sur le téléphone et se changent aussi pendant l'épreuve (⚙ Options). Touche {U("▶ Démarrer l'épreuve")} en bas de l'écran.</p>
<h2>Profil</h2>
<ul>
<li><b>👂 Non-voyant</b> : audio seul, écran géant (flèche, distance, direction) pour l'accompagnateur.</li>
<li><b>👁 Malvoyant</b> : carte contrastée en plus de l'audio.</li>
</ul>
<h2>Guidage vocal</h2>
<ul>
<li><b>Voix</b> : voix de l'application, lecteur d'écran (TalkBack, VoiceOver) ou aucune.</li>
<li><b>Annonce automatique</b> toutes les 30 s (15 à 60 s).</li>
<li><b>Direction annoncée</b> : en <b>heures</b> (12 h = devant, 3 h = à droite, 6 h = derrière, 9 h = à gauche) ou en azimut (degrés + point cardinal).</li>
<li><b>Débit de la voix</b>, et {U('🔊 Tester la voix')}.</li>
</ul>""", "04_preparer", "Préparer l'épreuve", 4.2))
A(row(phone("04b_reglages_approche", "Approche, validation, boussole", 4.0), phone("04c_reglages_carte", "Carte malvoyant, création, test", 4.0)))
A("""<table>
<thead><tr><th style="width:38%">Réglage</th><th style="width:19%">Par défaut</th><th>Effet</th></tr></thead><tbody>
<tr><td>Signal sonore d'approche</td><td>Oui</td><td>Bips de plus en plus rapides et aigus en approchant ; plus graves quand la balise est derrière.</td></tr>
<tr><td>Le signal démarre à</td><td>50 m</td><td>20, 30, 50 ou 80 m : c'est le début de la <b>zone d'approche</b>.</td></tr>
<tr><td>Annonce vocale dans la zone d'approche</td><td>Toutes les 15 s</td><td>10 à 30 s : des annonces plus fréquentes près de la balise.</td></tr>
<tr><td>Bip à gauche / à droite</td><td>Non</td><td>Avec un casque stéréo et la boussole, le bip vient du côté de la balise.</td></tr>
<tr><td>Validation automatique dans un rayon de</td><td>10 m</td><td>5 à 20 m. En course organisée, c'est l'organisateur qui le fixe.</td></tr>
<tr><td>Vibrations</td><td>Oui</td><td>À l'entrée en zone d'approche, à la validation, en cas d'alerte.</td></tr>
<tr><td>Référence de la direction</td><td>Mixte</td><td>Mixte (recommandé) : en marchant, la direction suit le sens de déplacement ; à l'arrêt, écran allumé et téléphone à plat, elle suit la boussole. Autres choix : boussole seule, sens de déplacement seul.</td></tr>
<tr><td>Carte : présentation</td><td>Chemins rouges sur fond clair</td><td>Ou chemins blancs sur fond noir (sans carte), ou carte complète.</td></tr>
<tr><td>Tracer l'itinéraire conseillé</td><td>Non</td><td>Trace en bleu le chemin le plus simple vers la balise, en suivant les chemins.</td></tr>
<tr><td>Fond de carte / contraste</td><td>Plan IGN / fort</td><td>OpenStreetMap, IGN, relief ou photo ; contraste normal, fort (noir et blanc) ou inversé.</td></tr>
<tr><td>Afficher ma position sur la carte</td><td>Oui</td><td>Décocher pour une vraie course d'orientation : carte fixe, seules la balise précédente et la balise à trouver apparaissent.</td></tr>
<tr><td>Afficher les balises déjà validées</td><td>Non</td><td>Garde les balises trouvées sur la carte.</td></tr>
<tr><td>Moyenne GPS (création) / trace du créateur</td><td>5 s / Oui</td><td>Précision des balises enregistrées ; chemin suivi pendant la création.</td></tr>
<tr><td>Mode simulation (test au bureau)</td><td>Non</td><td>La position se déplace avec des flèches ou en touchant la carte. À désactiver avant une vraie épreuve.</td></tr>
</tbody></table>
</section>""")

# ---------- 7 ----------
A('<section class="chapter">' + sec(7, "L'épreuve en profil non-voyant"))
A(side(f"""<p>Au démarrage, O'Guide annonce le parcours, puis guide vers le départ : <span class="say">« Parcours Parc de la Barthelasse. 3 balises. Rendez-vous d'abord au départ. Départ : 40 mètres, à 5 heures. »</span> Le chrono démarre à la validation du départ (ou tout de suite s'il n'y a pas de départ).</p>
<h2>Les annonces</h2>
<ul>
<li>Toutes les 30 s : la balise, la distance et la direction, par exemple <span class="say">« Balise 1 : 85 mètres, à 1 heure. »</span> Puis <span class="say">« Vous vous rapprochez »</span> ou <span class="say">« Attention, vous vous éloignez »</span>.</li>
<li><b>Toucher l'écran</b> n'importe où répète l'annonce immédiatement. Si un message de l'organisateur est arrivé depuis moins de 2 minutes, il est relu ensuite.</li>
<li>Si le GPS est imprécis, l'annonce le précise ; s'il est perdu : <span class="say">« Signal GPS perdu. Avancez à découvert ou attendez. »</span></li>
</ul>
<h2>L'écran (pour l'accompagnateur)</h2>
<p>En haut : la balise visée, le chrono, une grande <b>flèche</b> qui pointe vers la balise, la <b>distance</b> et la <b>direction</b> (« à 12 h · N »), la précision GPS et le nombre de points validés.</p>""", "05_epreuve_nonvoyant", "Épreuve en profil non-voyant"))
A(side(f"""<h2 style="margin-top:0">Approche et validation</h2>
<ul>
<li>À 50 m : un son, une vibration et <span class="say">« Zone d'approche. Balise 1 à 45 mètres, à 12 heures. Indice : au pied du grand chêne. »</span> Les annonces deviennent plus fréquentes (toutes les 15 s).</li>
<li>Les <b>bips</b> accélèrent et deviennent plus aigus en approchant. Un bip plus <b>grave</b> signale que la balise est derrière.</li>
<li>À moins de 10 m pendant environ 1,5 s, la balise est <b>validée</b> : carillon, vibration, puis <span class="say">« Balise 1 validée ! Temps : 2 minutes 15. Balise 2 : 70 mètres, à 2 heures. »</span></li>
<li>Après la dernière balise : <span class="say">« Direction l'arrivée »</span>, puis à l'arrivée <span class="say">« Arrivée ! Parcours terminé en 12 minutes 40. Bravo ! »</span></li>
</ul>
<div class="box tip"><p><b>La direction en heures</b> se lit comme le cadran d'une montre posée devant soi : 12 h droit devant, 3 h à droite, 6 h derrière, 9 h à gauche. Pour la boussole, faire quelques « 8 » avec le téléphone si la direction semble fausse, loin des objets métalliques.</p></div>""", "06_zone_approche", "Dans la zone d'approche"))
A("</section>")

# ---------- 8 ----------
A('<section class="chapter">' + sec(8, "L'épreuve en profil malvoyant"))
A(side(f"""<p>Le profil malvoyant garde tout le guidage audio et ajoute une carte très lisible :</p>
<ul>
<li>les <b>chemins et routes en rouge</b> sur fond clair (ou en blanc sur fond noir) ; il faut avoir téléchargé les chemins du parcours (chapitre 5) ;</li>
<li>la <b>prochaine balise</b> dans un grand cercle jaune numéroté, avec son rayon de validation ;</li>
<li>ta position (point bleu avec sa direction) et un pointillé vers la balise ;</li>
<li>en option, l'<b>itinéraire conseillé</b> en bleu, qui suit les chemins jusqu'à la balise ;</li>
<li>{U('⌖ Recentrer')} remet la carte sur toi et la balise après l'avoir déplacée avec le doigt ;</li>
<li>{U("🔊 Répéter l'annonce")} sous la carte.</li>
</ul>
<p><b>Vraie course d'orientation :</b> en décochant « Afficher ma position sur la carte », la carte reste fixe et ne montre que la balise précédente, la balise à trouver et le trait qui les relie, sans position ni itinéraire.</p>""", "10_epreuve_malvoyant", "Chemins en rouge sur fond clair"))
A(row(phone("11_malvoyant_fond_noir", "Chemins en blanc sur fond noir", 4.3)))
A("</section>")

# ---------- 9 ----------
A('<section class="chapter">' + sec(9, "Pendant l'épreuve : boutons, poche, lecteur d'écran"))
A(f"""<table class="keep">
<thead><tr><th style="width:24%">Bouton</th><th>Usage</th></tr></thead><tbody>
<tr><td>{U('⏸ Pause')}</td><td>Arrête le chrono et le guidage (épreuve seule uniquement). {U('▶ Reprendre')} relance.</td></tr>
<tr><td>{U('✔ Valider')}</td><td>Appui long (1,2 s) : valide la balise visée à la main, si le GPS dérive. Possible à <b>60 m au plus</b> de la balise ; plus loin, la voix donne la distance restante. Marquée « manuelle » dans les résultats.</td></tr>
<tr><td>{U('⏭ Passer')}</td><td>Appui long : passe la balise sans la valider (marquée « passée », comptée comme non trouvée) et guide vers la suivante.</td></tr>
<tr><td>{U('🔒 Poche')}</td><td>Mode poche : l'écran devient noir et ignore les appuis, le guidage continue. Maintenir le doigt 3 secondes pour déverrouiller.</td></tr>
<tr><td>{U('✖ Arrêter')}</td><td>Appui long : arrête l'épreuve ; les temps déjà réalisés sont conservés. En course organisée, l'organisateur continue de suivre le retour (chapitre 13).</td></tr>
<tr><td>{U('⚙ Options')}</td><td>Tous les réglages (profil, voix, bips, direction, carte…) se changent sans arrêter le chrono.</td></tr>
</tbody></table>""")
A(row(phone("07_options", "⚙ Options pendant l'épreuve", 3.3), phone("08_poche", "Mode poche", 3.3)))
A("""<ul>
<li><b>Téléphone verrouillé (application Android) :</b> le guidage continue écran éteint ; la notification « O'Guide – GPS actif » le signale.</li>
<li><b>Reprise après coupure :</b> si l'application se ferme ou si le téléphone redémarre, O'Guide annonce <span class="say">« Une épreuve n'est pas terminée »</span> et propose de la reprendre là où elle en était, chrono et balises compris.</li>
</ul>
<h2>Avec un lecteur d'écran (TalkBack, VoiceOver)</h2>
<ul>
<li>Les boutons « appui long » s'activent comme les autres, avec un <b>double appui</b>. Une confirmation est alors demandée, pour éviter les erreurs.</li>
<li>Le <b>mode poche</b> se déverrouille de la même façon : double appui, puis Déverrouiller.</li>
<li>Quand une fenêtre s'ouvre, le lecteur d'écran reste dans cette fenêtre. Il revient ensuite au bouton de départ.</li>
<li>Sans lecteur d'écran, un appui trop court est signalé par la voix : <span class="say">« Maintenez le bouton appuyé. »</span></li>
</ul>
</section>""")

# ---------- 10 ----------
A('<section class="chapter">' + sec(10, "Résultats"))
A(side(f"""<p>À l'arrivée (ou après {U('✖ Arrêter')}) : le temps total, puis pour chaque point le <b>temps intermédiaire</b>, le <b>temps cumulé</b>, la <b>distance</b> parcourue et le type de validation (<b>auto</b>, <b>manuelle</b> ou <b>passée</b>).</p>
<ul>
<li>{U('📤 Partager (GPX)')} : les temps de passage et la trace complète, à envoyer par messagerie ou mail ;</li>
<li>{U('⬇ Télécharger (GPX)')} (sur Android : {U('💾 Enregistrer (GPX)')}) ;</li>
<li>{U('📋 Copier le résumé')} (sur Android : {U('📤 Envoyer le résumé')}) : un texte avec tous les temps, à coller dans un message.</li>
</ul>
<p>Les résultats sont aussi rangés dans la fiche du parcours, rubrique <b>Épreuves réalisées</b>, et dans {U('🗂 Historique')}.</p>
<div class="box tip"><p>La trace GPX permet de revoir après coup le trajet du coureur sur une carte (Google Earth, QGIS…), pour en parler avec lui.</p></div>""", "09_resultats", "Résultats"))
A("</section>")

# ---------- 11 ----------
A('<section class="chapter">' + sec(11, "Organiser une course"))
A(side(f"""<p>L'organisateur (enseignant, éducateur, club) lance la course depuis son téléphone, une tablette ou un ordinateur, et suit tous les coureurs.</p>
<h2>Préparer la course</h2>
<p>Dans la fiche d'un parcours : {U('📡 Organiser une course avec ce parcours')}. Ou, depuis l'accueil, {U('📡 Organiser une course')} puis le bouton 📡 du parcours choisi.</p>
<ul>
<li><b>Nom affiché aux coureurs.</b></li>
<li><b>Départ groupé :</b> tu donnes le départ à tous ; chaque téléphone annonce « Départ ! ». <b>Départ individuel :</b> chaque chrono démarre à la validation du départ.</li>
<li><b>Rayon de validation</b> des balises : 5 à 20 m (10 m par défaut), le même pour tous.</li>
<li><b>Les coureurs peuvent voir leur position sur la carte</b> (profil malvoyant, et coureurs Shadow CO). Décocher pour une vraie course d'orientation.</li>
</ul>
<p>Le guidage vocal, les bips et la carte restent ceux réglés sur chaque téléphone ; les balises se prennent dans l'ordre. Touche {U('📡 Créer la course')}.</p>""", "13_organiser", "Préparer la course"))
A(side(f"""<h2 style="margin-top:0">Faire rejoindre les coureurs</h2>
<p>L'application affiche un <b>QR code</b> et un <b>code</b> de 10 caractères (par exemple T2Z-JES-9SFG).</p>
<ul>
<li>Le coureur ou son accompagnateur scanne le QR code, ou tape le code dans {U('🏃 Rejoindre une course')}.</li>
<li>{U('📤 Partager le lien')} l'envoie par messagerie ; {U('📋 Copier')} le copie.</li>
<li>Le QR code reste accessible pendant la course avec {U('🔗 Code / QR')}.</li>
</ul>
<div class="box warn"><p>Le code sert aussi de clé de chiffrement : seules les personnes qui l'ont peuvent voir la course. Ne le publie pas sur un site public.</p></div>
<div class="box info"><p><b>Course mixte avec Shadow CO.</b> Des coureurs voyants peuvent rejoindre la même course avec l'application Shadow CO, avec le même code. Ils apparaissent dans le même tableau de bord et le même classement.</p></div>""", "14_qr", "Code et QR code"))
A(side(f"""<h2 style="margin-top:0">Le tableau de bord</h2>
<p>La carte montre chaque coureur avec ses initiales, sa couleur et sa trace. Pour chacun, la liste donne :</p>
<ul>
<li>son état (⏳ en attente, 🏃 en course, 🏁 arrivé, ✖ abandon), les balises trouvées et la dernière avec son temps ;</li>
<li>📏 la <b>distance</b> parcourue, ⚡ la <b>vitesse actuelle</b> et la <b>vitesse moyenne</b> ;</li>
<li>son temps, sa batterie 🔋, son profil (👂 non-voyant, 👁 malvoyant) et 🤖 s'il utilise l'application Android ;</li>
<li>des <b>alertes</b> : 📡 sans nouvelles depuis plus de 90 s, ⚠ immobile depuis 4 min, validation manuelle, arrêt décidé par le coureur, 🆘 demande d'aide.</li>
</ul>
<p>Touche un coureur pour centrer la carte sur lui et voir le temps, la distance et la vitesse de chaque tronçon. De sa fiche, tu peux lui écrire (💬) ou récupérer sa trace GPX.</p>""", "17_tableau_de_bord", "Tableau de bord en direct"))
A(f"""<table class="keep">
<thead><tr><th style="width:26%">Bouton</th><th>Rôle</th></tr></thead><tbody>
<tr><td>{U('▶ Lancer le départ')}</td><td>Départ groupé : démarre le chrono de tous les coureurs en attente.</td></tr>
<tr><td>{U('📊 Classement')}</td><td>Classement en direct (balises manquantes, puis temps) et {U('⬇ Résultats CSV (tableur)')}.</td></tr>
<tr><td>{U('⏯ Replay')}</td><td>Rejoue la course : lecture, curseur, vitesse ×10 à ×120, balises trouvées par chacun au fil du temps.</td></tr>
<tr><td>{U('🏁 Clore')}</td><td>Termine la course : les coureurs encore en course sont arrêtés (« Course close par l'organisateur ») et leurs temps enregistrés.</td></tr>
<tr><td>{U('💬')}</td><td>Messages des coureurs et des organisateurs (chapitre 13).</td></tr>
<tr><td>{U('🗂')} et {U('🗺')}</td><td>Changer le fond de la carte de suivi ; recadrer sur tout le monde.</td></tr>
<tr><td>{U('⋯')}</td><td>{U('👥 Organisateurs')}, résultats CSV, temps, distances et vitesses par tronçon (CSV), traces GPX de tous les coureurs, {U('🧹 Effacer la course du relais')} à la fin.</td></tr>
</tbody></table>""")
A(row(phone("18_fiche_coureur", "Fiche d'un coureur", 4.0), phone("19_classement", "Classement", 4.0), phone("20_replay", "Replay", 4.0)))
A(f"""<p>Tu peux quitter le tableau de bord et y revenir depuis l'accueil. Mais <b>hors du tableau de bord, tu ne reçois plus les messages ni les alertes 🆘</b> ; l'application te le rappelle. Après {U('🧹 Effacer la course du relais')}, les résultats et le replay restent sur ton appareil, dans {U('🗂 Historique')}, jusqu'à ce que tu les supprimes (menu ⋯).</p>
<div class="box info"><p><b>Départ groupé et horloges.</b> Les téléphones des coureurs se calent tout seuls sur l'heure du téléphone qui donne le départ. Les chronos sont donc justes même si un téléphone avance ou retarde.</p></div>""")
A(side(f"""<h2 style="margin-top:0">Recevoir les alertes écran éteint</h2>
<p><b>Application Android :</b> tant que le tableau de bord est ouvert, O'Guide reste active, même écran éteint ou avec une autre application au premier plan. Une notification permanente le signale. Chaque message fait sonner le téléphone ; une alerte 🆘 sonne à nouveau toutes les 30 secondes, pendant 15 minutes au plus, tant que personne n'a répondu.</p>
<ul>
<li>À la première course, touche {U('Autoriser')} dans l'encadré 🔋 : Android laisse alors l'application active.</li>
<li>Ne balaie pas l'application de la liste des applications récentes : le suivi s'arrêterait.</li>
<li>Certaines marques (Xiaomi, Huawei, Samsung…) ont leur propre économie d'énergie. Fais un <b>essai écran éteint</b> avant une vraie course, et mets O'Guide en « sans restriction » dans les réglages de batterie si les alertes tardent.</li>
</ul>
<p><b>iPhone et navigateur :</b> ce n'est pas possible. L'application garde l'écran allumé ; laisse le tableau de bord affiché et ne verrouille pas le téléphone.</p>""", "41_orga_android", "L'autorisation demandée sur Android"))
A(side(f"""<h2 style="margin-top:0">Plusieurs organisateurs</h2>
<p>Menu {U('⋯')} › {U('👥 Organisateurs')} : un <b>QR code</b> et un <b>lien organisateur</b> ouvrent le même tableau de bord sur un autre téléphone. Chacun voit les coureurs, reçoit les messages et les alertes, peut donner le départ ou clore la course. Les organisateurs peuvent aussi s'écrire entre eux.</p>
<p>{U('✏ Changer de nom')} fixe le nom affiché et lu aux coureurs dans les messages.</p>
<div class="box warn"><p>Ce lien n'est pas celui des coureurs : ne le donne qu'aux organisateurs.</p></div>""", "38_organisateurs", "Inviter un organisateur"))
A("</section>")

# ---------- 12 ----------
A('<section class="chapter">' + sec(12, "Participer à une course organisée"))
A(side(f"""<ol>
<li>Ouvre O'Guide et touche {U('🏃 Rejoindre une course')}. Tape le code, puis {U('🔎 Chercher')}.</li>
<li>O'Guide annonce la course : <span class="say">« Course trouvée : CO du 23 décembre. 4 balises, dans l'ordre. Départ groupé. Indiquez votre nom puis touchez Rejoindre la course. »</span></li>
<li>Indique ton nom (visible par l'organisateur), puis {U('✔ Rejoindre la course')}.</li>
</ol>
<div class="box info"><p><b>Scanner le QR code avec l'appareil photo</b> ouvre une page web, qui propose {U("📱 Ouvrir dans l'application")}. Touche ce bouton si O'Guide est installée : le guidage continue alors téléphone verrouillé. Un accompagnateur peut le faire pour le coureur.</p></div>
<p><b>Sans réseau à l'arrivée :</b> le résultat est gardé et part dès que possible, la voix le dit. Si l'application a été fermée, la rouvrir une fois le réseau revenu.</p>""", "15_rejoindre", "Rejoindre avec le code"))
A(side(f"""<h2 style="margin-top:0">Départ et course</h2>
<ul>
<li><b>Départ groupé :</b> l'écran affiche « ⏳ Attente du départ ». O'Guide guide vers le départ et répète <span class="say">« En attente du départ donné par l'organisateur »</span>. Au signal de l'organisateur : fanfare, vibration, <span class="say">« Départ validé, chrono lancé »</span>, puis la direction de la balise 1.</li>
<li><b>Départ individuel :</b> comme en épreuve seule, le chrono démarre à la validation du départ.</li>
<li>Le guidage est ensuite le même qu'en épreuve seule. Le bouton Pause n'existe pas en course ; Valider, Passer, Poche et Arrêter (abandon) restent disponibles.</li>
<li>Le rayon de validation et l'affichage de la position (profil malvoyant) suivent les règles de l'organisateur.</li>
<li>Si l'organisateur clôt la course : <span class="say">« Course close par l'organisateur. Vos temps sont enregistrés. »</span></li>
<li>Si l'application se ferme, la course reprend à la réouverture, avec les mêmes temps.</li>
</ul>
<p>O'Guide peut aussi rejoindre une course créée avec <b>Shadow CO</b> si elle est en <b>ordre imposé</b>. Les courses en ordre libre ou au score sont refusées, avec une explication vocale.</p>""", "16_attente_depart", "En attente du départ groupé"))
A("</section>")

# ---------- 13 messages ----------
A('<section class="chapter">' + sec(13, "Messages, alerte 🆘 et retour"))
A(side(f"""<h2 style="margin-top:0">Écrire à l'organisateur</h2>
<p>Pendant une course organisée ou un suivi, le bouton {U('💬')} ouvre les messages. Ils ne sont lus que par les organisateurs.</p>
<ul>
<li><b>Messages rapides :</b> tout va bien, je suis perdu(e), je vais être en retard, j'arrête et je rentre, ma position. Ou un <b>message libre</b>.</li>
<li><b>✓</b> : le relais l'a reçu, la voix dit <span class="say">« Message envoyé »</span>. <b>⏳</b> : pas de réseau, il partira tout seul au retour de la connexion ; la voix le dit aussi.</li>
</ul>
<h3>Entendre les réponses</h3>
<ul>
<li>Un message reçu est lu <b>en entier</b> : les annonces régulières attendent la fin. Si une annonce importante l'interrompt (balise validée, zone d'approche), il est relu juste après.</li>
<li>Pour le réécouter : <b>toucher l'écran</b> dans les 2 minutes, ou {U('🔊 Réécouter le dernier message')} dans les messages.</li>
</ul>
<p><b>L'organisateur</b> répond à tous, à un coureur ou aux autres organisateurs, avec ses propres messages rapides.</p>""", "30_messages", "Les messages du coureur"))
A(row(phone("31_messages_orga", "Les messages de l'organisateur", 4.0), phone("32_sos_confirmer", "Demander de l'aide", 4.0), phone("33_sos_orga", "L'alerte chez l'organisateur", 4.0)))
A(side(f"""<h2 style="margin-top:0">L'alerte 🆘</h2>
<ol>
<li>{U('💬')} puis {U("🆘 Besoin d'aide")}, et confirmer. L'alerte part avec la position.</li>
<li>La voix confirme : <span class="say">« Alerte envoyée aux organisateurs. »</span> Le bandeau rouge passe à <b>reçue par l'organisation</b> quand un organisateur a touché {U("✔ J'arrive")} ; sa réponse est lue à voix haute.</li>
<li>{U('✔ Tout va bien')} lève l'alerte. {U('📞 112')} appelle les secours.</li>
</ol>
<p><b>Sans réseau</b>, la voix et le bandeau disent clairement que l'alerte n'est <b>pas encore partie</b>. Elle part dès que le réseau revient.</p>
<div class="box warn"><p><b>O'Guide ne remplace pas les secours.</b> Sans réseau, aucune alerte n'arrive. En cas d'urgence, appelle le <b>112</b>, qui peut passer par le réseau d'un autre opérateur. L'organisateur garde un moyen de vérifier que tout le monde est rentré.</p></div>""", "34_sos_attente", "Alerte bloquée faute de réseau", 4.3))
A(f"""<h2>Après un arrêt en cours de route : le suivi du retour</h2>
<p>Quand un coureur arrête avant la fin, l'organisateur doit encore savoir où il est. O'Guide garde donc la position, les messages et l'alerte 🆘 actifs. La voix l'explique : <span class="say">« L'organisateur suit votre retour, et vous pouvez toujours lui écrire. Une fois arrivé, touchez « Je suis rentré », en bas de l'écran. »</span></p>
<ul>
<li>{U('✔ Je suis rentré(e)')} prévient l'organisateur, qui ne voit plus la position.</li>
<li>Chez l'organisateur, la liste indique <b>🚶 sur le retour</b>, puis <b>✔ rentré(e)</b> avec l'heure. S'il clôt la course avant, un avertissement donne le nombre de personnes encore sur le retour.</li>
<li>Le suivi du retour s'arrête aussi à la clôture de la course, ou au bout de 4 heures. Sur iPhone ou navigateur, l'écran doit rester allumé.</li>
</ul>""")
A(row(phone("37_retour", "Le bandeau après un arrêt", 3.1), phone("44_retour_orga", "« Sur le retour » chez l'organisateur", 3.1)))
A("</section>")

# ---------- 14 ----------
A('<section class="chapter">' + sec(14, "Suivi en pratique libre"))
A("""<p>Le suivi en pratique libre sert à l'encadrant qui veut savoir où sont ses pratiquants pendant une séance libre (marche, footing, découverte d'un site, orientation sans parcours imposé), et revoir leurs déplacements ensuite. Il n'y a <b>ni parcours ni balise</b> : le téléphone du pratiquant, rangé dans la poche ou le sac, envoie sa position.</p>""")
A(side(f"""<h2 style="margin-top:0">Pour l'encadrant</h2>
<ol>
<li>Sur l'accueil : {U('📍 Suivi en pratique libre')}.</li>
<li>Donne un nom à la séance, puis {U('📡 Créer la séance')}.</li>
<li>Montre le QR code ou donne le code aux pratiquants.</li>
</ol>
<p>Le tableau de bord montre chaque pratiquant sur la carte avec sa trace, sa <b>distance</b>, sa <b>vitesse moyenne</b> et son <b>allure</b>, la durée de suivi, la batterie et les alertes (sans nouvelles, immobile depuis 4 min, arrêt par le pratiquant, 🆘). Messages, co-organisateurs et alertes écran éteint fonctionnent comme pour une course (chapitres 11 et 13).</p>
<ul>
<li>{U('📊 Bilan')} : tableau durée / distance / vitesse, {U('⬇ Bilan CSV (tableur)')} et {U('🗺 Traces GPX')} de tous les pratiquants.</li>
<li>{U('⏯ Replay')} : rejoue la séance, avec la distance de chacun au fil du temps.</li>
<li>{U('⏹ Terminer')} : arrête le suivi sur tous les téléphones ; le bilan et le replay restent disponibles.</li>
</ul>""", "21_suivi_creation", "Créer une séance"))
A(row(phone("24_suivi_encadrant", "Tableau de bord de la séance", 4.0), phone("25_suivi_bilan", "Bilan de la séance", 4.0), phone("29_suivi_replay", "Replay de la séance", 4.0)))
A("<h2>Pour le pratiquant</h2>")
A(row(phone("22_suivi_rejoindre", "Rejoindre une séance", 3.3), phone("23_suivi_pratiquant", "Suivi en cours", 3.3), phone("26_suivi_termine", "Fin de séance", 3.3)))
A(f"""<ol>
<li>Ouvre O'Guide, {U('🏃 Rejoindre une course')}, tape le code puis {U('🔎 Chercher')}. Une voix annonce la séance.</li>
<li>Indique ton nom, puis {U('✔ Rejoindre le suivi')}. La voix confirme : <span class="say">« Suivi lancé pour la séance… Vous pouvez ranger le téléphone. »</span></li>
<li>Rien d'autre à faire. Avec l'application Android, le téléphone peut être verrouillé ; sur iPhone ou navigateur, l'écran doit rester allumé.</li>
<li>Pour arrêter : appui long (1,5 s) sur {U('⏹ Arrêter le suivi')}, puis confirmer. Quand l'encadrant termine la séance, la voix annonce <span class="say">« Suivi terminé »</span>.</li>
</ol>
<div class="box info"><p><b>Distances.</b> Un point est enregistré environ tous les 5 m quand la précision GPS est meilleure que 30 m ; les sauts GPS aberrants (plus de 72 km/h) sont ignorés. La vitesse moyenne inclut les arrêts.</p></div>
</section>""")

# ---------- 14 ----------
A('<section class="chapter">' + sec(15, "Confidentialité et relais"))
A("""<ul>
<li>En course organisée et en suivi, les positions passent par un <b>relais internet public et gratuit</b> (HiveMQ, ou EMQX si le premier ne répond pas). C'est le même relais que Shadow CO.</li>
<li>Tout est <b>chiffré</b> (AES-GCM) avec une clé tirée du code : le relais ne voit que des données illisibles. Seules les personnes qui ont le code peuvent lire la course.</li>
<li>Données transmises : le nom saisi, la position et la trace, les temps de passage, les messages, le profil (non-voyant ou malvoyant) et le niveau de batterie. Les participants en sont informés avant de rejoindre. Après un arrêt en cours de route, la position est transmise jusqu'à « Je suis rentré(e) ».</li>
<li>En fin de course ou de séance, l'organisateur peut <b>effacer les données du relais</b> (menu ⋯). Les résultats et le replay ne restent alors que sur son appareil.</li>
<li>En épreuve seule, rien ne quitte le téléphone.</li>
</ul>
<div class="box warn"><p><b>Avec un groupe :</b> prévenir les participants (et les familles pour des mineurs) que leur position est suivie pendant la séance, ne pas publier le code, et effacer la course du relais une fois les résultats exportés.</p></div>
<div class="box info"><p>Parcours, chemins, résultats et archives sont enregistrés dans l'application (ou le navigateur). Désinstaller l'application ou effacer les données du navigateur les supprime : exporte en GPX et CSV ce que tu veux garder.</p></div>
</section>""")

# ---------- 15 ----------
A('<section class="chapter">' + sec(16, "Conseils terrain et dépannage"))
A("""<table>
<thead><tr><th style="width:33%">Situation</th><th>Que faire</th></tr></thead><tbody>
<tr><td>GPS imprécis (±30 m ou plus)</td><td>Se mettre à découvert, loin des bâtiments, patienter. Autoriser la localisation « précise ». Un rayon de 10 m est un bon compromis.</td></tr>
<tr><td>La direction en heures semble fausse</td><td>Faire quelques « 8 » avec le téléphone pour recalibrer la boussole, le tenir loin des objets métalliques. En marchant, la direction suit le sens de déplacement : marcher quelques mètres en ligne droite.</td></tr>
<tr><td>Une balise ne se valide pas</td><td>S'arrêter une seconde au plus près. Sinon, l'accompagnateur fait un appui long sur ✔ Valider, à moins de 60 m de la balise (validation « manuelle »).</td></tr>
<tr><td>Balise inaccessible</td><td>Appui long sur ⏭ Passer : elle est marquée « passée » et le guidage reprend vers la suivante.</td></tr>
<tr><td>« Signal GPS perdu »</td><td>Avancer à découvert ou attendre ; O'Guide annonce « Signal GPS retrouvé ».</td></tr>
<tr><td>Pas de voix</td><td>Monter le volume « multimédia », vérifier le mode silencieux et le réglage « Voix » ; tester avec 🔊 Tester la voix. Sur navigateur, utiliser Chrome (Android) ou Safari (iPhone).</td></tr>
<tr><td>Carte malvoyant sans chemins</td><td>Dans la fiche du parcours, 🗺 Télécharger les chemins avec du réseau (une fois).</td></tr>
<tr><td>Le guidage s'arrête téléphone verrouillé</td><td>iPhone et navigateur : garder l'écran allumé (mode poche). Android : vérifier la notification « O'Guide – GPS actif » ; si besoin, désactiver l'optimisation de batterie pour O'Guide.</td></tr>
<tr><td>📡✖ ou « Hors ligne » en course</td><td>Pas de réseau : le guidage continue, les données partent au retour du réseau.</td></tr>
<tr><td>Le QR code ouvre le navigateur</td><td>Toucher « 📱 Ouvrir dans l'application ». Si l'application n'est pas installée, la course se fait dans le navigateur.</td></tr>
<tr><td>Un message reste ⏳, ou « votre alerte n'est pas encore partie »</td><td>Pas de réseau. Se déplacer vers un endroit dégagé ; l'envoi se fait tout seul. En cas d'urgence, appeler le 112.</td></tr>
<tr><td>Un coureur est arrivé mais l'organisateur le voit encore en course</td><td>Son téléphone n'avait pas de réseau. Lui faire rouvrir O'Guide avec du réseau : le résultat part en quelques secondes.</td></tr>
<tr><td>Organisateur : alertes en retard écran éteint</td><td>Vérifier la notification permanente « Suivi actif ». Dans les réglages Android d'O'Guide, choisir une batterie « sans restriction ». Sur iPhone et navigateur, garder l'écran allumé.</td></tr>
<tr><td>Essayer sans sortir</td><td>Mode simulation dans les réglages, à désactiver ensuite.</td></tr>
<tr><td>Nouvelle version</td><td>Android : réinstaller l'APK par-dessus (même lien). Navigateur : fermer et rouvrir l'application. Le numéro de version est en bas de l'accueil.</td></tr>
</tbody></table>
<p class="end">O'Guide · version 1.9.0 · Greg Meyer, STAPS Avignon</p>
</section>""")

body = [re.sub(r'(<table[^>]*>)\s*(<tr>(?:<th[^>]*>.*?</th>)+</tr>)', r'\1<thead>\2</thead><tbody>', b, flags=re.S).replace('</table>', '</tbody></table>') if '<thead>' not in b else b for b in body]
html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>O'Guide – Guide d'utilisation</title><style>{css}</style></head><body>{''.join(body)}</body></html>"""
(G / "guide.html").write_text(html)
print("html", round(len(html) / 1024), "Ko")
