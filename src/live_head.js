/* ================= O'Guide : courses organisées et suivi en pratique libre =================
   Même relais et même protocole que Shadow CO : une course ou une séance créée avec l'une des deux
   applications peut être rejointe avec l'autre (O'Guide : courses en ordre imposé). */
const Sheet={open:false,onClose:null,
  show(title,node,onClose){if(this.open)this.hide();$('#sheetTitle').textContent=title;const b=$('#sheetBody');b.innerHTML='';b.appendChild(node);this.onClose=onClose||null;$('#sheet').hidden=false;this.open=true;Focus.open($('#sheet'));setTimeout(()=>$('#sheetTitle').focus(),50)},
  hide(){if(!this.open)return;$('#sheet').hidden=true;this.open=false;Focus.close($('#sheet'));const f=this.onClose;this.onClose=null;if(f)f()}
};
$$('.sheetClose').forEach(b=>b.onclick=()=>Sheet.hide());
const Battery={level:null,
  async init(){try{if(navigator.getBattery){const b=await navigator.getBattery();const u=()=>{this.level=Math.round(b.level*100)};u();b.addEventListener('levelchange',u)}}catch(e){}}
};
Battery.init();
const ptsOf=p=>p&&p.pts!=null?p.pts:10;
/* parcours sur la carte de l'organisateur */
function drawCourse(layer,c){
  layer.clearLayers();const pts=c.points;if(!pts.length)return null;
  if(pts.length>1)L.polyline(pts.map(p=>[p.lat,p.lon]),{color:'#FF2BD6',weight:3,opacity:.85,interactive:false}).addTo(layer);
  pts.forEach((p,i)=>L.marker([p.lat,p.lon],{icon:ctrlIcon(pts,i,{size:34}),interactive:false}).addTo(layer));
  return L.latLngBounds(pts.map(p=>[p.lat,p.lon]));
}

/* ---------------- Organiser : préparation (ordre imposé) ---------------- */
const OrgSetup={course:null,
  open(c){
    if(!c)return;this.course=c;show('orgsetup');
    $('#osCourse').innerHTML=`<p><b>${esc(c.name)}</b></p><p class="hint">${nControls(c.points)} balises · ${fmtDist(courseLength(c.points))} · ordre imposé</p>`;
    $('#osName').value=c.name+' – '+new Date().toLocaleDateString('fr-FR');
    $('#osRadius').value=String(settings.radius||10);this.sync();
  },
  sync(){const hasStart=this.course&&this.course.points.some(p=>p.type==='start');
    $('#osStartHelp').textContent=$('#osStart').value==='mass'?'Tu appuieras sur « Lancer le départ » : tous les chronos démarrent ensemble, avec une annonce vocale sur chaque téléphone.':hasStart?'Chaque coureur lance son chrono en validant le départ.':'Pas de départ dans ce parcours : le chrono démarre dès que le coureur rejoint la course.'},
  async create(){
    const c=this.course,broker=await pickBroker($('#osCreate'));if(!broker)return;
    const o={code:newCode(broker),name:$('#osName').value.trim()||c.name,created:new Date().toISOString(),status:'open',startAt:null,
      course:{id:c.id,name:c.name,mode:'ordered',timeLimit:45,penalty:10,points:c.points.map(p=>({id:p.id||uid(),lat:p.lat,lon:p.lon,type:p.type,name:p.name,desc:p.desc||''}))},
      opts:{startType:$('#osStart').value,showMe:$('#osShowMe').checked,showTrack:true,beep:true,radius:parseInt($('#osRadius').value,10)||10}};
    const all=store.get(K.orgs,[]);all.push(o);store.set(K.orgs,all.slice(-30));
    await Org.open(o);Org.showQR();
  }
};
$('#osStart').addEventListener('change',()=>OrgSetup.sync());
$('#osCreate').onclick=()=>OrgSetup.create();

