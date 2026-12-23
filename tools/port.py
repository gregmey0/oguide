#!/usr/bin/env python3
"""Produit src/live.js d'O'Guide à partir du code commun de Shadow CO (relais, messagerie, suivi, organisateur, impression).
Usage : python3 tools/port.py [dossier du dépôt shadowco]   (par défaut ../shadowco)
Chaque remplacement vérifie qu'il trouve exactement le nombre d'occurrences attendu : si le texte change dans Shadow CO,
le script s'arrête et indique lequel adapter."""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
S = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT.parent / "shadowco") / "src/js"
g = lambda f: (S / f).read_text()

def rep(s, a, b, n=1):
    c = s.count(a)
    if c != n: sys.exit(f"port.py : {c} occurrence(s) au lieu de {n} pour : {a[:110]!r}")
    return s.replace(a, b)
def sub_between(s, a, b, new):
    """remplace du début de a (compris) au début de b (exclu)"""
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

relay, msg, suite, follow, org, prt = [g(f) for f in ("70_relay.js", "72_live.js", "73_suite.js", "75_follow.js", "80_org.js", "55_print.js")]
org = org[org.index("/* relais : serveur de test éventuel"):]

# ---- relais et « Rejoindre » ----
relay = rep(relay, "gregmey0.github.io/shadowco/", "gregmey0.github.io/oguide/")
relay = rep(relay, "const APP={name:'Shadow CO',scheme:'shadowco',pkg:'org.shadowco.app',apk:'https://github.com/gregmey0/shadowco/releases/latest/download/ShadowCO.apk'};",
            "const APP={name:'O\\'Guide',scheme:'oguide',pkg:'org.oguide.app',apk:'https://github.com/gregmey0/oguide/releases/latest/download/OGuide.apk'};")
relay = rep(relay, "if(current==='run')Run.render();", "if(current==='run')Run.renderNet();")
relay = rep(relay, "{link.close();$('#jInfo').innerHTML=`<p class=\"warnbox\">${r.kind==='train'?'Cette séance est terminée.':'Cette course est close.'}</p>`;return}\n    this.link=link;\n",
            "{link.close();const t=r.kind==='train'?'Cette séance est terminée.':'Cette course est close.';$('#jInfo').innerHTML=`<p class=\"warnbox\">${t}</p>`;Voice.say(t);return}\n")
relay = rep(relay, "    if(r.kind==='train'){\n", "    if(r.kind==='train'){\n      this.link=link;\n")
relay = rep(relay, "<p>Suivi d'entraînement : rien à faire,", "<p>Suivi en pratique libre : rien à faire,")
relay = rep(relay, "$('#jGo').textContent='✔ Rejoindre le suivi';$('#jConfirm').hidden=false;setTimeout(()=>$('#jName').focus(),50);return}\n    $('#jGo').textContent='✔ Rejoindre la course';\n",
            "$('#jGo').textContent='✔ Rejoindre le suivi';$('#jConfirm').hidden=false;\n      Voice.say(`Séance trouvée : ${r.name}. Suivi en pratique libre. Indiquez votre nom puis touchez Rejoindre le suivi.`);setTimeout(()=>$('#jName').focus(),50);return}\n")
relay = sub_between(relay, "    $('#jInfo').innerHTML=`<section class=\"card\"><h2>${esc(r.name)}</h2><p>${MODES", "  },\n  async join(){", r"""    if(!c||(c.mode&&c.mode!=='ordered')){link.close();const t='Cette course est en ordre libre ou au score : O\'Guide guide balise par balise, dans l\'ordre. Utilise Shadow CO pour cette course.';$('#jInfo').innerHTML=`<p class="warnbox">${t}</p>`;Voice.say(t);return}
    this.link=link;const nc=nControls(c.points);
    $('#jInfo').innerHTML=`<section class="card"><h2>${esc(r.name)}</h2><p>Ordre imposé · ${nc} balise${nc>1?'s':''} · ${fmtDist(courseLength(c.points))}</p>
      <p class="hint">${r.opts.startType==='mass'?'Départ groupé donné par l\'organisateur':'Départ individuel : le chrono démarre au départ'} · validation à ${r.opts.radius||10} m${r.status==='started'?' · <b>course déjà lancée</b>':''}</p></section>
      <p class="hint">Le guidage O'Guide reste le même (voix, bips, carte malvoyant). En rejoignant, ta position et tes temps sont transmis à l'organisateur (chiffrés).</p>`;
    $('#jGo').textContent='✔ Rejoindre la course';$('#jConfirm').hidden=false;
    Voice.say(`Course trouvée : ${r.name}. ${nc} balises, dans l'ordre. ${r.opts.startType==='mass'?'Départ groupé.':'Départ individuel.'} Indiquez votre nom puis touchez Rejoindre la course.`);
    setTimeout(()=>$('#jName').focus(),50);
""")
relay = rep(relay, "toast('Indique ton nom ou ton prénom',true);$('#jName')", "toast('Indique ton nom ou ton prénom',true);Voice.say('Indiquez votre nom.');$('#jName')")
relay = rep(relay, "    store.set(K.me,name);\n", "    store.set(K.me,name);Snd.unlock();Voice.unlock();\n")
relay = sub_between(relay, "    const link=this.link,r=link.race,c=r.course;this.link=null;\n", "  },\n  async scan(){", r"""    const link=this.link,r=link.race,c=r.course;this.link=null;Compass.enable();
    const course={id:'race-'+link.code,name:r.name,created:r.created,points:c.points.map(p=>({id:p.id,lat:p.lat,lon:p.lon,type:p.type,name:p.name,desc:p.desc||''}))};
    Run.open(course,name,{race:link});
""")
relay = rep(relay, "this.stopScan();Snd.ok();$('#jCode').value", "this.stopScan();Snd.ok();vib(150);$('#jCode').value")

# ---- messagerie ----
msg = rep(msg, "smallIcon:APP.icon||'ic_stat_shadowco'", "smallIcon:'ic_stat_oguide'")

# ---- suivi côté pratiquant ----
follow = rep(follow, "Suivi d'entraînement : côté pratiquant", "Suivi en pratique libre : côté pratiquant")
follow = rep(follow, "tu peux ranger le téléphone.')}", "tu peux ranger le téléphone.');Voice.say(`Suivi lancé pour la séance ${this.sname}. Vous pouvez ranger le téléphone.`)}else Voice.say('Suivi repris.');")
follow = rep(follow, "'Tu as arrêté le suivi.';", "'Tu as arrêté le suivi.';Voice.say(status==='closed'?'Suivi terminé : l\\'encadrant a terminé la séance.':'Suivi arrêté.');")

# ---- organisateur ----
for t in [("Suivi d'entraînement : création", "Suivi en pratique libre : création"),
          ("title:'📍 Suivi d\\'entraînement'", "title:'📍 Suivi en pratique libre'"),
          ("value:'Entraînement – '", "value:'Pratique libre – '"), ("r.text||'Entraînement'", "r.text||'Pratique libre'"),
          ("['#osMode','#osStart','#osShowMe'].forEach(s=>$(s).addEventListener('change',()=>OrgSetup.sync()));\n$('#osCreate').onclick=()=>OrgSetup.create();\n", ""),
          ("'shco.orgdata.'", "'oguide.orgdata.'"), ("drawCourse(this.lay,o.course,{mode:o.course.mode})", "drawCourse(this.lay,o.course)"),
          ("'départ':'poste '+", "'départ':'balise '+"), ("${i.n} postes · dernier :", "${i.n} balises · dernière :"),
          ("'🏁 Arrivée':'Poste '+", "'🏁 Arrivée':'Balise '+"), ("${i.done}/${i.n} postes${sc", "${i.done}/${i.n} balises${sc"),
          ("<thead><tr><th>Poste</th>", "<thead><tr><th>Balise</th>"), ("Aucun poste validé", "Aucune balise validée", 2),
          ('creator="Shadow CO"', 'creator="O\'Guide"'), ("» sur Shadow CO : ${url}", "» sur O'Guide : ${url}"), ("title:'Shadow CO'", "title:'O\\'Guide'", 2),
          ("${sc?'Points':'Postes'}", "${sc?'Points':'Balises'}"), ("'Vitesse moyenne (km/h)','Postes'", "'Vitesse moyenne (km/h)','Balises'"),
          ("'finish'?'Arrivée':'Poste '+", "'finish'?'Arrivée':'Balise '+", 2)]:
    org = rep(org, *t)

out = (ROOT / "src/live_head.js").read_text() + "\n".join([prt, relay, msg, suite, follow, org])
(ROOT / "src/live.js").write_text(out)
print("live.js :", len(out.splitlines()), "lignes")
