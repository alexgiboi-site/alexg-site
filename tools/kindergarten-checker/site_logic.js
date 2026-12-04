const LINKS = {
  fire:"https://www.igsu.ro", san:"https://dspb.ro", seis:"https://www.edu.ro/node/7110",
  qual:"https://aracip.eu", places:"https://ismb.edu.ro", direct:null,
  net:"https://data.gov.ro/dataset/retea-scolara-2025-2026", aracip:"https://aracip.eu/categorii-documente/info-unitati-invatamant-registre"
};

let L = "en";
(function () { const h = (location.hash || "").slice(1); if (T[h]) { L = h; return; }
  let s = null; try { s = localStorage.getItem("bkc-lang"); } catch (e) {}
  if (T[s]) { L = s; return; }
  const n = (navigator.language || "").slice(0, 2).toLowerCase(); if (n === "it" || n === "ro") L = n; })();
const $ = s => document.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const fold = s => String(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");

function render(){
  const t = T[L]; document.documentElement.lang = L; document.title = t.title;
  document.querySelectorAll("[data-t]").forEach(el => {
    const v = t[el.dataset.t]; if (typeof v !== "string") return;
    if (el.hasAttribute("data-html")) el.innerHTML = v; else el.textContent = v;
  });
  document.querySelectorAll(".lang button").forEach(b => b.setAttribute("aria-pressed", b.dataset.lang === L ? "true" : "false"));
  const u = DATA.units, s = DATA.stats, ss = s.seismic;
  const tile = ([n, l]) => `<div class="stat"><b>${(n ?? 0).toLocaleString(L)}</b>${l}</div>`;
  $("#stats").innerHTML = [[u.length, t.s_total],[s.accredited, t.s_acc],[s.provisional, t.s_prov],[s.state_unlisted, t.s_su],[s.not_found, t.s_nf],[s.withdrawn, t.s_wd]].map(tile).join("");
  $("#sstats").innerHTML = [[ss.rs1,t.ss_rs1],[ss.rs2,t.ss_rs2],[ss.unclassified,t.ss_unc],[ss.rs34,t.ss_rs34],[ss.nodata,t.ss_nodata]].map(tile).join("");
  const keep = id => $(id).value;
  const sec = keep("#sector"), st = keep("#status"), sv = keep("#seis");
  $("#sector").innerHTML = `<option value="">${t.all_sectors}</option>` + [1,2,3,4,5,6].map(n => `<option value="${n}">${t.sector} ${n}</option>`).join("");
  $("#status").innerHTML = `<option value="">${t.all_status}</option>` + ["accredited","provisional","state_unlisted","not_found","withdrawn"].map(k => `<option value="${k}">${t["st_"+k]}</option>`).join("");
  $("#seis").innerHTML = `<option value="">${t.all_seis}</option>` + ["rs1","rs2","unclassified","rs34","nodata"].map(k => `<option value="${k}">${t["f_"+k]}</option>`).join("");
  $("#sector").value = sec; $("#status").value = st; $("#seis").value = sv;
  $("#q").placeholder = t.q;
  $("#missing").innerHTML = ["fire","san","seis","qual","places","direct"].map(k =>
    `<div class="card"><h3>${t["m_"+k]}</h3><div class="small">${t["m_"+k+"_w"]}${LINKS[k] ? ` · <a href="${LINKS[k]}" target="_blank" rel="noopener">${LINKS[k].replace("https://","").replace("www.","")}</a>` : ""}</div></div>`).join("");
  $("#template").textContent = t.tpl;
  const src = DATA.sources;
  const li = (href, label, when) => `<li><a href="${href}" target="_blank" rel="noopener">${label}</a>${when ? " · " + esc(when) : ""}</li>`;
  $("#sources").innerHTML = `<ul>${li(LINKS.net, t.src_net, src.network)}${li(LINKS.aracip, t.src_acc, src.accredited)}${li(LINKS.aracip, t.src_pp, src.private_prov)}${li(LINKS.aracip, t.src_sp, src.state_prov)}${li(LINKS.seis, t.src_seis, src.seismic)}</ul>`;
  rows();
}

function group(bs){
  const m = new Map();
  for (const b of bs){ const k = b.cls + "|" + b.use + "|" + b.monument; m.set(k, [b, (m.get(k)?.[1] || 0) + 1]); }
  return [...m.values()];
}

function rows(){
  const t = T[L], u = DATA.units;
  const q = fold($("#q").value.trim());
  const sec = $("#sector").value, st = $("#status").value, sz = $("#seis").value;
  const f = u.filter(x => (!sec || String(x.sector) === sec) && (!st || x.aracip_status === st) && (!sz || x.seismic_flag === sz) &&
    (!q || fold(x.name + " " + x.address).includes(q)));
  $("#count").textContent = t.shown(f.length, u.length);
  $("#rows").innerHTML = f.length ? f.map(x => `<tr>
    <td><b>${esc(x.name)}</b>
      <div class="small">${x.owner === "state" ? t.own_state : t.own_private}${x.structure_of ? ` · ${t.structure} ${esc(x.structure_of)}` : ""}</div>
      ${x.phone || x.email ? `<div class="small">${[x.phone ? `${t.phone}: <a href="tel:${esc(x.phone.replace(/[^0-9+]/g,""))}">${esc(x.phone)}</a>` : "", x.email ? `${t.email}: <a href="mailto:${esc(x.email)}">${esc(x.email)}</a>` : ""].filter(Boolean).join(" · ")}</div>` : ""}
      <div class="small show-m">${esc(x.address)}${x.sector ? ` · ${t.sector} ${x.sector}` : ""}</div></td>
    <td class="sec">${x.sector ?? "–"}</td>
    <td class="hide-m small">${esc(x.address)}</td>
    <td><span class="badge ${x.aracip_status}">${t["st_"+x.aracip_status]}</span>
      ${x.aracip_order ? `<div class="small">${t.order}: ${esc(x.aracip_order)}</div>` : ""}
      ${x.aracip_withdrawal ? `<div class="small">${t.wd_order}: ${esc(x.aracip_withdrawal)}</div>` : ""}
      ${x.aracip_match === "fuzzy_name_address" ? `<div class="small">${t.fuzzy}</div>` : ""}
      <div class="small" style="margin-top:6px">${x.buildings.length ? `${t.buildings}: ` + group(x.buildings).map(([b,c]) => `<span class="cls c${b.cls}">${t["c_"+b.cls]}</span> ${c > 1 ? c + " × " : ""}${t[USE[b.use]] || (b.use ? esc(b.use) : t.u_none)}${b.monument ? " (" + t.monument + ")" : ""}`).join("; ") : t.nodata_b}</div>
      ${x.possible.length ? `<div class="small">${t.possible} ${x.possible.map(p => `${esc(p.name)} – ${esc(p.address)} (${t["st_"+p.status]})`).join("; ")}</div>` : ""}
    </td>
  </tr>`).join("") : `<tr><td colspan="4" class="empty">${t.empty}</td></tr>`;
}

document.querySelectorAll(".lang button").forEach(btn => btn.addEventListener("click", () => {
  L = btn.dataset.lang;
  try { localStorage.setItem("bkc-lang", L); } catch (e) {}
  try { history.replaceState(null, "", "#" + L); } catch (e) {}
  render();
}));
["#q","#sector","#status","#seis"].forEach(s => $(s).addEventListener("input", rows));
render();
</script>
<script src="/assets/share.js" defer></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "7d9db5e07c304e999664d641552d4d91"}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
