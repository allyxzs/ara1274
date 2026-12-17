"""Trilingual page for ARA 1274 (EN default, PT, ES) — mustard slider lab."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1274 — Recruitment Simulator</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -12%,#713f12,transparent),radial-gradient(820px 520px at 112% 112%,#422006,transparent),#140f02;color:#fefce8}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(250,204,21,.28);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#fef08a;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#eab308,#f59e0b);color:#2a1a00}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#e7d9a8;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.15fr 1fr;gap:18px;margin-top:22px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(250,204,21,.22);border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
.slider{margin:18px 0}.slider label{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;font-weight:700}
.slider output{color:#facc15;font-size:22px;font-weight:900}
input[type=range]{width:100%;accent-color:#eab308;height:34px;cursor:pointer}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px}
.kpi{background:rgba(0,0,0,.28);border:1px solid rgba(250,204,21,.2);border-radius:20px;padding:16px}
.kpi b{font-size:30px;display:block;color:#fde047;overflow-wrap:anywhere}.kpi span{color:#e7d9a8;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.bar{height:16px;border-radius:999px;background:rgba(255,255,255,.12);overflow:hidden;margin:10px 0 4px}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#ca8a04,#facc15);border-radius:999px;transition:width .2s}
.scen{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;padding:13px 15px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:10px;cursor:pointer;border:1px solid transparent}
.scen:hover,.scen.sel{border-color:#eab308}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#eab308,#f59e0b);color:#2a1a00;cursor:pointer;margin:14px 8px 0 0}
.btn.ghost{background:rgba(255,255,255,.08);color:#fef08a;border:1px solid rgba(250,204,21,.35)}
.note{color:#d6c48a;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1274</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="sliders"></h2><p class="note" data-i18n="sliderhint"></p>
<div id="sliders"></div>
<button class="btn" id="add" data-i18n="add"></button>
<button class="btn ghost" id="check" data-i18n="check"></button>
<p class="note" id="msg"></p></section>
<section class="card"><h2 data-i18n="live"></h2><div class="kpis">
<div class="kpi"><span data-i18n="hires"></span><b id="k-hires">–</b></div>
<div class="kpi"><span data-i18n="fill"></span><b id="k-fill">–</b></div>
<div class="kpi"><span data-i18n="total"></span><b id="k-total">–</b></div>
<div class="kpi"><span data-i18n="perhire"></span><b id="k-per">–</b></div>
<div class="kpi"><span data-i18n="timeline"></span><b id="k-days">–</b></div>
<div class="kpi"><span data-i18n="applicants"></span><b id="k-app">–</b></div></div>
<h3 data-i18n="fillbar"></h3><div class="bar"><i id="fillbar"></i></div>
<h2 data-i18n="compare"></h2><div id="cards"></div>
<p class="note" id="verdict"></p></section>
</div>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Recruitment Simulator",subtitle:"Drag the mustard sliders and watch hiring scenarios recalculate live — openings, applicants, conversion and cost, private and offline.",sliders:"Scenario sliders",sliderhint:"Every slider recalculates instantly with the same formula as the Python core.",openings:"Openings",apo:"Applicants per opening",conversion:"Conversion % (applicant to hire)",cost:"Cost per hire",hours:"Recruiter hours",days:"Planned window (days)",live:"Live result",hires:"Expected hires",fill:"Fill rate",total:"Total cost",perhire:"Cost per expected hire",timeline:"Estimated days to fill",applicants:"Applicants",fillbar:"Fill progress",compare:"Scenario comparison",add:"Add current scenario",check:"Verify via local API",custom:"My scenario",cheapest:"Cheapest per hire",fastest:"Fastest to fill",bestfill:"Best fill rate",ok:"Local API agrees with the sliders.",err:"Local API unavailable.",limits:"Honest limits: an illustrative simulation with your own assumptions. It is not a forecast, not financial advice, and does not replace HR or finance professionals."},
pt:{title:"Simulador de Recrutamento",subtitle:"Arraste os sliders mostarda e veja os cenários de contratação recalcularem ao vivo — vagas, candidatos, conversão e custo, privado e offline.",sliders:"Sliders do cenário",sliderhint:"Cada slider recalcula na hora com a mesma fórmula do núcleo Python.",openings:"Vagas",apo:"Candidatos por vaga",conversion:"Conversão % (candidato a contratado)",cost:"Custo por contratação",hours:"Horas de recrutador",days:"Janela planejada (dias)",live:"Resultado ao vivo",hires:"Contratações esperadas",fill:"Taxa de preenchimento",total:"Custo total",perhire:"Custo por contratação esperada",timeline:"Dias estimados para preencher",applicants:"Candidatos",fillbar:"Progresso de preenchimento",compare:"Comparação de cenários",add:"Adicionar cenário atual",check:"Conferir pela API local",custom:"Meu cenário",cheapest:"Mais barato por contratação",fastest:"Mais rápido para preencher",bestfill:"Melhor preenchimento",ok:"A API local concorda com os sliders.",err:"API local indisponível.",limits:"Limites honestos: simulação ilustrativa com as suas premissas. Não é previsão nem aconselhamento financeiro e não substitui profissionais de RH ou finanças."},
es:{title:"Simulador de Reclutamiento",subtitle:"Arrastra los controles mostaza y mira cómo los escenarios de contratación se recalculan en vivo: vacantes, candidatos, conversión y costo, privado y sin conexión.",sliders:"Controles del escenario",sliderhint:"Cada control recalcula al instante con la misma fórmula que el núcleo Python.",openings:"Vacantes",apo:"Candidatos por vacante",conversion:"Conversión % (candidato a contratado)",cost:"Costo por contratación",hours:"Horas de reclutador",days:"Ventana planificada (días)",live:"Resultado en vivo",hires:"Contrataciones esperadas",fill:"Tasa de cobertura",total:"Costo total",perhire:"Costo por contratación esperada",timeline:"Días estimados para cubrir",applicants:"Candidatos",fillbar:"Progreso de cobertura",compare:"Comparación de escenarios",add:"Añadir escenario actual",check:"Verificar con la API local",custom:"Mi escenario",cheapest:"Más barato por contratación",fastest:"Más rápido para cubrir",bestfill:"Mejor cobertura",ok:"La API local coincide con los controles.",err:"API local no disponible.",limits:"Límites honestos: simulación ilustrativa con tus propias premisas. No es una previsión ni asesoramiento financiero y no sustituye a profesionales de RR. HH. o finanzas."}};
const FIELDS=[["openings",1,60,1,12],["applicants_per_opening",1,80,1,18],["conversion_pct",0.5,20,0.5,4],["cost_per_hire",0,15000,250,3200],["recruiter_hours",0,800,10,240],["days",7,180,1,60]];
const KEY={openings:"openings",applicants_per_opening:"apo",conversion_pct:"conversion",cost_per_hire:"cost",recruiter_hours:"hours",days:"days"};
let lang=localStorage.getItem("ara1274-lang")||"en"; if(!I18N[lang])lang="en";
let scenarios=[],sel=-1,customN=0;
const state={}; FIELDS.forEach(f=>state[f[0]]=f[4]);
function calc(s){const app=s.openings*s.applicants_per_opening;
 const hires=Math.min(s.openings,app*s.conversion_pct/100);
 const fill=hires/s.openings,total=hires*s.cost_per_hire+s.recruiter_hours*75;
 return{applicants:app,expected_hires:hires,fill_rate_pct:fill*100,total_cost:total,
  cost_per_expected_hire:hires?total/hires:null,estimated_days_to_fill:fill?s.days/fill:null};}
function fmt(n,d){return n==null?"–":Number(n).toLocaleString(lang,{maximumFractionDigits:d==null?0:d,minimumFractionDigits:d||0});}
function buildSliders(){document.getElementById("sliders").innerHTML=FIELDS.map(f=>
 '<div class="slider"><label><span>'+I18N[lang][KEY[f[0]]]+'</span><output id="o-'+f[0]+'">'+state[f[0]]+'</output></label>'+
 '<input type="range" id="s-'+f[0]+'" min="'+f[1]+'" max="'+f[2]+'" step="'+f[3]+'" value="'+state[f[0]]+'"></div>').join("");
 FIELDS.forEach(f=>{document.getElementById("s-"+f[0]).oninput=e=>{state[f[0]]=+e.target.value;
  document.getElementById("o-"+f[0]).textContent=state[f[0]];sel=-1;render();};});}
function render(){const t=I18N[lang],r=calc(state);
 document.getElementById("k-hires").textContent=fmt(r.expected_hires,1);
 document.getElementById("k-fill").textContent=fmt(r.fill_rate_pct)+"%";
 document.getElementById("k-total").textContent=fmt(r.total_cost);
 document.getElementById("k-per").textContent=fmt(r.cost_per_expected_hire);
 document.getElementById("k-days").textContent=fmt(r.estimated_days_to_fill);
 document.getElementById("k-app").textContent=fmt(r.applicants);
 document.getElementById("fillbar").style.width=Math.min(100,r.fill_rate_pct)+"%";
 const max=Math.max(...scenarios.map(s=>calc(s).total_cost),1);
 document.getElementById("cards").innerHTML=scenarios.map((s,i)=>{const c=calc(s);
  return '<div class="scen'+(i===sel?" sel":"")+'" data-i="'+i+'"><strong>'+s.name+'</strong><span>'+
  fmt(c.expected_hires,1)+" · "+fmt(c.fill_rate_pct)+"% · "+fmt(c.total_cost)+" · "+fmt(c.estimated_days_to_fill)+"d</span>"+
  '<div class="bar" style="flex-basis:100%"><i style="width:'+(c.total_cost/max*100)+'%"></i></div></div>';}).join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;
  FIELDS.forEach(f=>{if(scenarios[sel][f[0]]!=null)state[f[0]]=scenarios[sel][f[0]];});
  buildSliders();render();});
 if(scenarios.length){const cs=scenarios.map(s=>({n:s.name,c:calc(s)}));
  const cheap=cs.filter(x=>x.c.cost_per_expected_hire!=null).sort((a,b)=>a.c.cost_per_expected_hire-b.c.cost_per_expected_hire)[0];
  const fast=cs.filter(x=>x.c.estimated_days_to_fill!=null).sort((a,b)=>a.c.estimated_days_to_fill-b.c.estimated_days_to_fill)[0];
  const best=cs.slice().sort((a,b)=>b.c.fill_rate_pct-a.c.fill_rate_pct)[0];
  document.getElementById("verdict").textContent=t.cheapest+": "+(cheap?cheap.n:"–")+" · "+t.fastest+": "+(fast?fast.n:"–")+" · "+t.bestfill+": "+best.n;}}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 buildSliders();render();}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1274-lang",lang);apply();});
document.getElementById("add").onclick=()=>{customN++;scenarios.push(Object.assign({name:I18N[lang].custom+" "+customN},state));render();};
document.getElementById("check").onclick=async()=>{try{
 const r=await fetch("/api/simulate",{method:"POST",headers:{"Content-Type":"application/json"},
  body:JSON.stringify({scenarios:[Object.assign({name:"current"},state)]})});
 if(!r.ok)throw 0; const d=await r.json();
 document.getElementById("msg").textContent=I18N[lang].ok+" ("+fmt(d.scenarios[0].total_cost)+")";}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{scenarios=d.scenarios;apply();}).catch(()=>apply());
apply();
</script></body></html>
"""
