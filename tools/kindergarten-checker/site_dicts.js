const T = {
 ro:{
  title:"Verifică grădinița · București",
  lede:"Toate grădinițele din rețeaua școlară oficială a Bucureștiului și situația lor în registrele ARACIP. Folosim doar date oficiale. Informațiile care nu sunt publice nu apar aici, dar vă arătăm unde le puteți cere.",
  s_total:"grădinițe în rețeaua școlară oficială 2025-2026", s_acc:"acreditate", s_prov:"autorizate să funcționeze provizoriu", s_nf:"negăsite în registrele ARACIP",
  notfound_note:"„Negăsită în registre” nu înseamnă „ilegală”. Grădinița poate fi înregistrată sub alt nume sau sub altă persoană juridică. Întrebați direct grădinița și consultați registrele ARACIP.",
  list_h:"Căutați o grădiniță", q:"Nume sau adresă…", all_sectors:"Toate sectoarele", sector:"Sectorul", all_status:"Orice situație",
  th_name:"Grădinița", th_sector:"Sectorul", th_addr:"Adresa", th_status:"Situația la ARACIP",
  st_accredited:"Acreditată", st_provisional:"Autorizată să funcționeze provizoriu", st_not_found:"Negăsită în registrele ARACIP",
  by_name:"identificată după denumire", empty:"Nu am găsit nicio grădiniță.", nodata:"Datele oficiale sunt în curs de încărcare.",
  meaning_h:"Ce înseamnă situația la ARACIP",
  meaning:"<p>Pentru a funcționa legal, o grădiniță parcurge două etape. Prima este <b>autorizarea de funcționare provizorie</b>, care îi dă dreptul să funcționeze. A doua este <b>acreditarea</b>, după o perioadă de funcționare. Ambele se acordă prin ordin al ministrului educației, la propunerea Consiliului ARACIP.</p><p><b>Atenție:</b> din 2019, autorizația de securitate la incendiu (ISU) nu mai este o condiție pentru autorizarea provizorie sau pentru acreditarea grădinițelor. Prin urmare, situația la ARACIP nu confirmă siguranța la incendiu a clădirii.</p>",
  missing_h:"Ce nu arătăm (încă) și unde puteți cere",
  missing_intro:"Aceste informații nu sunt publicate oficial pentru fiecare grădiniță, așa că nu le afișăm. Le puteți cere dumneavoastră:",
  m_fire:"Autorizația de securitate la incendiu", m_fire_w:"Inspectoratul pentru Situații de Urgență „Dealul Spirii” București-Ilfov. La grădinițele de stat, obligația de a obține autorizația revine autorității locale care deține clădirea, de regulă primăria de sector, pe care o puteți întreba și pe ea.",
  m_san:"Autorizația sanitară de funcționare", m_san_w:"Direcția de Sănătate Publică a Municipiului București (DSP București). La grădinițele de stat, și această autorizație este obligația autorității locale care deține clădirea.",
  m_seis:"Clasa de risc seismic a clădirii", m_seis_w:"Ministerul Educației publică acest fișier pe edu.ro, în secțiunea dedicată situațiilor de urgență. Îl vom adăuga în etapa următoare.",
  m_qual:"Rapoartele de evaluare a calității", m_qual_w:"Raportul anual de evaluare internă a calității (RAEI) se publică pe site-ul ARACIP. Îl puteți cere și direct grădiniței.",
  m_places:"Locurile libere și înscrierile", m_places_w:"Inspectoratul Școlar al Municipiului București (ISMB).",
  m_direct:"Cel mai rapid: întrebați grădinița", m_direct_w:"Înainte de înscriere, puteți cere conducerii grădiniței să vă arate autorizația sanitară și autorizația de securitate la incendiu.",
  law_h:"Cum cereți informații de interes public (Legea nr. 544/2001)",
  law:"<ul><li>Oricine poate face o cerere, fără să explice motivul. Informațiile sunt gratuite.</li><li>Cererea scrisă, inclusiv pe e-mail, cuprinde: instituția căreia îi este adresată, informația solicitată, numele, prenumele și semnătura dumneavoastră, precum și adresa la care doriți răspunsul.</li><li>Instituția trebuie să răspundă în <b>10 zile</b> sau, dacă informația este greu de identificat, în cel mult <b>30 de zile</b>, cu condiția să vă anunțe în primele 10 zile. Un refuz trebuie motivat și comunicat în <b>5 zile</b>.</li><li>Dacă nu primiți răspuns sau vi se refuză cererea, puteți face o reclamație administrativă la conducătorul instituției, în termen de 30 de zile, și vă puteți adresa instanței de contencios administrativ.</li><li>Adresa de e-mail și persoana responsabilă se găsesc pe site-ul instituției, de regulă la secțiunea „Informații de interes public”.</li></ul><p>Model de cerere:</p>",
  tpl:"Către: [denumirea instituției]\n\nStimate domnule / Stimată doamnă,\n\nPrin prezenta formulez o cerere conform Legii nr. 544/2001 privind liberul acces la informațiile de interes public. Vă rog să îmi comunicați următoarele informații:\n\n[de exemplu: dacă clădirea în care funcționează Grădinița [denumirea], din [adresa], deține autorizație de securitate la incendiu și, dacă da, numărul și data emiterii acesteia]\n\nDoresc să primesc informațiile solicitate în format electronic, la adresa de e-mail: [e-mail].\n\nNumele și prenumele: [ ]\nAdresa: [ ]\nData: [ ]\nSemnătura: [ ]",
  sources_h:"Surse", src_net:"Rețeaua școlară 2025-2026, Ministerul Educației (data.gov.ro)", src_acc:"Registrul național al unităților de învățământ preuniversitar acreditate, ARACIP", src_pp:"Registrul național al unităților de învățământ preuniversitar particular autorizate să funcționeze provizoriu, ARACIP", src_sp:"Registrul național al unităților de învățământ preuniversitar de stat autorizate să funcționeze provizoriu, ARACIP", built:"Date actualizate la",
  method:"Metodă: preluăm din rețeaua școlară oficială unitățile din municipiul București al căror tip sau a căror denumire indică o grădiniță. Situația la ARACIP este stabilită după codul SIIIR al unității sau, unde codul lipsește, după denumire, numai dacă există o singură potrivire. Școlile care au și grupe de preșcolari nu sunt incluse în această etapă.",
  ai:"Această pagină a fost realizată cu ajutorul inteligenței artificiale (Claude), exclusiv pe baza fișierelor oficiale de mai sus. Dacă observați o eroare, vă rugăm să ne scrieți prin formularul de contact."
 },
 en:{
  title:"Kindergarten Checker · Bucharest",
  lede:"Every kindergarten in Bucharest's official school network and its status in the registers of ARACIP, Romania's quality agency for schools. Official data only. Information that isn't public doesn't appear here, but we show you where to ask for it.",
  s_total:"kindergartens in the official 2025-2026 school network", s_acc:"accredited", s_prov:"provisionally authorised to operate", s_nf:"not found in ARACIP's registers",
  notfound_note:"“Not found in the registers” does not mean “illegal”. The kindergarten may be registered under another name or another legal entity. Ask the kindergarten directly and check ARACIP's registers.",
  list_h:"Find a kindergarten", q:"Name or address…", all_sectors:"All sectors", sector:"Sector", all_status:"Any status",
  th_name:"Kindergarten", th_sector:"Sector", th_addr:"Address", th_status:"ARACIP status",
  st_accredited:"Accredited", st_provisional:"Provisionally authorised", st_not_found:"Not found in ARACIP's registers",
  by_name:"identified by name", empty:"No kindergarten found.", nodata:"Official data is being loaded.",
  meaning_h:"What the ARACIP status means",
  meaning:"<p>To operate legally, a kindergarten goes through two stages. The first is <b>provisional authorisation</b>, which gives it the right to operate. The second is <b>accreditation</b>, after a period of operation. Both are granted by order of the Education Minister, on the proposal of ARACIP's Council.</p><p><b>Note:</b> since 2019, fire-safety authorisation (from ISU, the emergency inspectorate) is no longer a condition for provisional authorisation or accreditation of kindergartens. So the ARACIP status does not confirm that the building is fire-safe.</p>",
  missing_h:"What we don't show (yet) and where to ask",
  missing_intro:"This information isn't officially published for each kindergarten, so we don't display it. You can request it yourself:",
  m_fire:"Fire-safety authorisation", m_fire_w:"The Emergency Situations Inspectorate “Dealul Spirii” Bucharest-Ilfov (ISU). For state kindergartens, obtaining it is the duty of the local authority that owns the building, usually the sector city hall, so you can ask them too.",
  m_san:"Sanitary operating authorisation", m_san_w:"Bucharest Public Health Directorate (DSP București). For state kindergartens, this authorisation is also the duty of the local authority that owns the building.",
  m_seis:"Building seismic risk class", m_seis_w:"The Education Ministry publishes this file on edu.ro, in its emergency-situations section. We'll add it in the next step.",
  m_qual:"Quality evaluation reports", m_qual_w:"The annual internal quality evaluation report (RAEI) is published on ARACIP's website. You can also ask the kindergarten for it.",
  m_places:"Free places and enrolment", m_places_w:"Bucharest School Inspectorate (ISMB).",
  m_direct:"Fastest: ask the kindergarten", m_direct_w:"Before enrolling, you can ask the kindergarten's management to show you the sanitary and fire-safety authorisations.",
  law_h:"How to request public information (Law no. 544/2001)",
  law:"<ul><li>Anyone can make a request, without giving a reason. The information is free.</li><li>A written request, including by email, states the institution it's addressed to, the information wanted, your name and signature, and the address for the reply.</li><li>The institution must answer within <b>10 days</b> or, if the information is hard to find, within at most <b>30 days</b>, provided it tells you so within the first 10. A refusal must be justified and sent within <b>5 days</b>.</li><li>If you get no answer or a refusal, you can file an administrative complaint with the head of the institution within 30 days, and you can go to the administrative court.</li><li>The email address and the person in charge are on the institution's website, usually under “Informații de interes public”.</li></ul><p>Request template (in Romanian, as it must be sent):</p>",
  sources_h:"Sources", src_net:"School network 2025-2026, Ministry of Education (data.gov.ro)", src_acc:"National register of accredited pre-university education units, ARACIP", src_pp:"National register of private pre-university units provisionally authorised to operate, ARACIP", src_sp:"National register of state pre-university units provisionally authorised to operate, ARACIP", built:"Data updated on",
  method:"Method: from the official school network we take the units in the Municipality of Bucharest whose type or name indicates a kindergarten. The ARACIP status is matched by the unit's SIIIR code or, where there is no code, by name, only when there is exactly one match. Schools that also run preschool groups are not included in this step.",
  ai:"This page was built with the help of AI (Claude), using only the official files listed above. If you spot an error, please let us know via the contact form."
 },
 it:{
  title:"Verifica l'asilo · Bucarest",
  lede:"Tutti gli asili (scuole dell'infanzia) della rete scolastica ufficiale di Bucarest e la loro situazione nei registri dell'ARACIP, l'agenzia romena per la qualità della scuola. Solo dati ufficiali. Le informazioni non pubbliche non compaiono qui, ma vi indichiamo dove richiederle.",
  s_total:"asili nella rete scolastica ufficiale 2025-2026", s_acc:"accreditati", s_prov:"autorizzati a funzionare in via provvisoria", s_nf:"non trovati nei registri ARACIP",
  notfound_note:"“Non trovato nei registri” non significa “illegale”. L'asilo può essere registrato con un altro nome o un'altra persona giuridica. Chiedete direttamente all'asilo e consultate i registri ARACIP.",
  list_h:"Cerca un asilo", q:"Nome o indirizzo…", all_sectors:"Tutti i settori", sector:"Settore", all_status:"Qualsiasi situazione",
  th_name:"Asilo", th_sector:"Settore", th_addr:"Indirizzo", th_status:"Situazione ARACIP",
  st_accredited:"Accreditato", st_provisional:"Autorizzato in via provvisoria", st_not_found:"Non trovato nei registri ARACIP",
  by_name:"identificato tramite il nome", empty:"Nessun asilo trovato.", nodata:"I dati ufficiali sono in fase di caricamento.",
  meaning_h:"Cosa significa la situazione ARACIP",
  meaning:"<p>Per funzionare legalmente, un asilo attraversa due fasi. La prima è l'<b>autorizzazione provvisoria al funzionamento</b>, che gli dà il diritto di operare. La seconda è l'<b>accreditamento</b>, dopo un periodo di attività. Entrambe sono concesse con ordinanza del ministro dell'Istruzione, su proposta del Consiglio dell'ARACIP.</p><p><b>Attenzione:</b> dal 2019 l'autorizzazione antincendio (rilasciata dall'ISU, l'ispettorato per le emergenze) non è più una condizione per l'autorizzazione provvisoria o l'accreditamento degli asili. La situazione ARACIP quindi non conferma la sicurezza antincendio dell'edificio.</p>",
  missing_h:"Cosa non mostriamo (ancora) e dove chiedere",
  missing_intro:"Queste informazioni non sono pubblicate ufficialmente per ogni asilo, quindi non le mostriamo. Potete richiederle voi stessi:",
  m_fire:"Autorizzazione antincendio", m_fire_w:"Ispettorato per le situazioni di emergenza “Dealul Spirii” Bucarest-Ilfov (ISU). Per gli asili statali, ottenerla spetta all'autorità locale proprietaria dell'edificio, di norma il municipio di settore, a cui potete rivolgervi anche voi.",
  m_san:"Autorizzazione sanitaria di funzionamento", m_san_w:"Direzione di sanità pubblica del Municipio di Bucarest (DSP București). Per gli asili statali, anche questa autorizzazione spetta all'autorità locale proprietaria dell'edificio.",
  m_seis:"Classe di rischio sismico dell'edificio", m_seis_w:"Il Ministero dell'Istruzione pubblica questo file su edu.ro, nella sezione dedicata alle situazioni di emergenza. Lo aggiungeremo nella prossima fase.",
  m_qual:"Rapporti di valutazione della qualità", m_qual_w:"Il rapporto annuale di valutazione interna della qualità (RAEI) è pubblicato sul sito dell'ARACIP. Potete chiederlo anche direttamente all'asilo.",
  m_places:"Posti liberi e iscrizioni", m_places_w:"Ispettorato scolastico del Municipio di Bucarest (ISMB).",
  m_direct:"La via più rapida: chiedete all'asilo", m_direct_w:"Prima dell'iscrizione potete chiedere alla direzione dell'asilo di mostrarvi l'autorizzazione sanitaria e quella antincendio.",
  law_h:"Come richiedere informazioni pubbliche (Legge n. 544/2001)",
  law:"<ul><li>Chiunque può fare richiesta, senza spiegarne il motivo. Le informazioni sono gratuite.</li><li>La richiesta scritta, anche via e-mail, indica l'istituzione destinataria, l'informazione richiesta, il vostro nome, cognome e firma e l'indirizzo per la risposta.</li><li>L'istituzione deve rispondere entro <b>10 giorni</b> o, se l'informazione è difficile da reperire, entro al massimo <b>30 giorni</b>, a condizione di avvisarvi entro i primi 10. Un rifiuto va motivato e comunicato entro <b>5 giorni</b>.</li><li>Se non ricevete risposta o la richiesta viene respinta, potete presentare un reclamo amministrativo al responsabile dell'istituzione entro 30 giorni e rivolgervi al tribunale amministrativo.</li><li>L'indirizzo e-mail e il responsabile si trovano sul sito dell'istituzione, di norma nella sezione “Informații de interes public”.</li></ul><p>Modello di richiesta (in romeno, come va inviato):</p>",
  sources_h:"Fonti", src_net:"Rete scolastica 2025-2026, Ministero dell'Istruzione (data.gov.ro)", src_acc:"Registro nazionale delle unità d'istruzione preuniversitaria accreditate, ARACIP", src_pp:"Registro nazionale delle unità preuniversitarie private autorizzate a funzionare in via provvisoria, ARACIP", src_sp:"Registro nazionale delle unità preuniversitarie statali autorizzate a funzionare in via provvisoria, ARACIP", built:"Dati aggiornati al",
  method:"Metodo: dalla rete scolastica ufficiale prendiamo le unità del Municipio di Bucarest il cui tipo o nome indica un asilo. La situazione ARACIP è abbinata tramite il codice SIIIR dell'unità o, in mancanza del codice, tramite il nome, solo se l'abbinamento è unico. Le scuole che hanno anche gruppi prescolari non sono incluse in questa fase.",
  ai:"Questa pagina è stata realizzata con l'aiuto dell'intelligenza artificiale (Claude), usando esclusivamente i file ufficiali elencati sopra. Se notate un errore, scriveteci tramite il modulo di contatto."
 }
};
T.en.tpl = T.ro.tpl; T.it.tpl = T.ro.tpl;

const X = {
 ro:{
  s_acc:"acreditate", s_prov:"autorizate să funcționeze provizoriu", s_wd:"cu autorizația retrasă sau desființate, conform registrului", s_su:"de stat, care nu apar în registre", s_nf:"particulare negăsite în registre",
  st_withdrawn:"Autorizație retrasă / desființată (registrul ARACIP)", st_state_unlisted:"De stat – nu apare în registre", st_not_found:"Particulară – negăsită în registre",
  own_state:"de stat", own_private:"particulară", order:"Ordin", wd_order:"Retragere / desființare", email:"E-mail",
  fuzzy:"identificată după adresă și o denumire foarte apropiată", structure:"Structură a unității", possible:"Posibilă potrivire în registru, la altă adresă:",
  notfound_note:"„Negăsită în registre” nu înseamnă „ilegală”. Grădinița poate fi înregistrată sub alt nume, sub altă persoană juridică sau la altă adresă. Întrebați direct grădinița și consultați registrele ARACIP.",
  state_note:"<b>Grădinițele de stat care nu apar în registre:</b> registrul ARACIP al unităților acreditate precizează că nivelul preșcolar care funcționa în anul școlar 2006-2007 în unități de stat se consideră acreditat conform legii. De aceea, multe grădinițe de stat nu apar în registre. Din aceste fișiere nu putem verifica dacă o anumită grădiniță funcționa în 2006-2007, așa că nu îi atribuim un statut.",
  wd_note:"<b>Autorizație retrasă sau unitate desființată:</b> grădinița apare în rețeaua școlară 2025-2026, dar registrul ARACIP, actualizat ulterior, menționează un ordin de retragere a autorizației sau de desființare. Afișăm numărul ordinului ca să îl puteți verifica.",
  report:"Ați găsit o neconcordanță în registre? ARACIP primește sesizări la <a href=\"mailto:aracip@edu.gov.ro\">aracip@edu.gov.ro</a>, adresă indicată chiar în registre.",
  method:"Metodă: preluăm din rețeaua școlară oficială unitățile din municipiul București a căror denumire conține „Grădiniță”. Situația la ARACIP este atribuită numai dacă denumirea corespunde unei singure înregistrări din secțiunea București a registrului (nivel preșcolar) și strada din rețeaua școlară apare în adresa din registru. Câteva denumiri cu mici diferențe de scriere au fost acceptate numai când strada și numărul coincid. Dacă denumirea se găsește doar la altă adresă, nu atribuim statutul, ci afișăm înregistrarea găsită ca „posibilă potrivire”. Școlile care au și grupe de preșcolari nu sunt incluse în această etapă."
 },
 en:{
  s_acc:"accredited", s_prov:"provisionally authorised", s_wd:"authorisation withdrawn or closed, per the register", s_su:"state units not listed in the registers", s_nf:"private units not found in the registers",
  st_withdrawn:"Authorisation withdrawn / closed (ARACIP register)", st_state_unlisted:"State – not listed in the registers", st_not_found:"Private – not found in the registers",
  own_state:"state", own_private:"private", order:"Order", wd_order:"Withdrawal / closure", email:"Email",
  fuzzy:"identified by address and a near-identical name", structure:"Branch of", possible:"Possible match in the register, at another address:",
  notfound_note:"“Not found in the registers” does not mean “illegal”. The kindergarten may be registered under another name, another legal entity or another address. Ask the kindergarten directly and check ARACIP's registers.",
  state_note:"<b>State kindergartens not listed in the registers:</b> ARACIP's register of accredited units states that state preschool education operating in the 2006-2007 school year is considered accredited by law. That's why many state kindergartens don't appear in the registers. These files don't let us check whether a given kindergarten was operating in 2006-2007, so we don't assign it a status.",
  wd_note:"<b>Authorisation withdrawn or unit closed:</b> the kindergarten appears in the 2025-2026 school network, but ARACIP's register, updated later, records an order withdrawing its authorisation or closing it. We show the order number so you can check it.",
  report:"Found a discrepancy in the registers? ARACIP takes reports at <a href=\"mailto:aracip@edu.gov.ro\">aracip@edu.gov.ro</a>, the address given in the registers themselves.",
  method:"Method: from the official school network we take the units in the Municipality of Bucharest whose name contains “Grădiniță” (kindergarten). An ARACIP status is assigned only if the name matches exactly one entry in the Bucharest preschool section of a register and the street from the school network appears in the register address. A few names with small spelling differences were accepted only when both street and house number match. When the name is found only at another address, we don't assign a status; we show that entry as a “possible match”. Schools that also run preschool groups are not included in this step."
 },
 it:{
  s_acc:"accreditati", s_prov:"autorizzati in via provvisoria", s_wd:"con autorizzazione revocata o chiusi, secondo il registro", s_su:"statali non presenti nei registri", s_nf:"privati non trovati nei registri",
  st_withdrawn:"Autorizzazione revocata / chiuso (registro ARACIP)", st_state_unlisted:"Statale – non presente nei registri", st_not_found:"Privato – non trovato nei registri",
  own_state:"statale", own_private:"privato", order:"Ordinanza", wd_order:"Revoca / chiusura", email:"E-mail",
  fuzzy:"identificato tramite indirizzo e nome quasi identico", structure:"Sede secondaria di", possible:"Possibile corrispondenza nel registro, a un altro indirizzo:",
  notfound_note:"“Non trovato nei registri” non significa “illegale”. L'asilo può essere registrato con un altro nome, un'altra persona giuridica o un altro indirizzo. Chiedete direttamente all'asilo e consultate i registri ARACIP.",
  state_note:"<b>Asili statali non presenti nei registri:</b> il registro ARACIP delle unità accreditate precisa che il livello prescolare statale attivo nell'anno scolastico 2006-2007 è considerato accreditato per legge. Per questo molti asili statali non compaiono nei registri. Da questi file non possiamo verificare se un determinato asilo era attivo nel 2006-2007, quindi non gli attribuiamo uno stato.",
  wd_note:"<b>Autorizzazione revocata o unità chiusa:</b> l'asilo compare nella rete scolastica 2025-2026, ma il registro ARACIP, aggiornato successivamente, riporta un'ordinanza di revoca dell'autorizzazione o di chiusura. Mostriamo il numero dell'ordinanza per consentirvi di verificarla.",
  report:"Avete trovato una discrepanza nei registri? L'ARACIP riceve segnalazioni a <a href=\"mailto:aracip@edu.gov.ro\">aracip@edu.gov.ro</a>, indirizzo indicato negli stessi registri.",
  method:"Metodo: dalla rete scolastica ufficiale prendiamo le unità del Municipio di Bucarest il cui nome contiene “Grădiniță” (asilo). Lo stato ARACIP viene attribuito solo se il nome corrisponde a un'unica voce della sezione Bucarest di un registro (livello prescolare) e la via indicata nella rete scolastica compare nell'indirizzo del registro. Alcuni nomi con piccole differenze di grafia sono stati accettati solo quando coincidono via e numero civico. Se il nome si trova solo a un altro indirizzo, non attribuiamo uno stato e mostriamo la voce come “possibile corrispondenza”. Le scuole che hanno anche gruppi prescolari non sono incluse in questa fase."
 }
};
for (const l in X) Object.assign(T[l], X[l]);

const SZ = {
 ro:{
  seis_h:"Riscul seismic al clădirilor",
  seis_intro:"<p>Ministerul Educației publică clasa de risc seismic a fiecărei clădiri școlare, așa cum a fost introdusă de unități în sistemul informatic al ministerului (SIIIR). Directorii răspund de corectitudinea datelor.</p><ul><li><b>RsI</b>: clădiri susceptibile de prăbușire totală sau parțială la cutremur.</li><li><b>RsII</b>: clădiri susceptibile de avariere majoră, dar la care prăbușirea este puțin probabilă.</li><li><b>RsIII</b>: clădiri susceptibile de avariere moderată.</li><li><b>RsIV</b>: răspuns seismic așteptat similar celui al clădirilor noi, conforme cu normele actuale.</li><li><b>Neîncadrată</b>: clădirea nu a fost expertizată. Asta nu înseamnă că este fără risc.</li></ul><p>Grădinițele pentru care fișierul nu conține clădiri sunt marcate „fără date”: nu presupunem nimic despre ele.</p>",
  ss_rs1:"cu cel puțin o clădire în clasa RsI", ss_rs2:"cu cel puțin o clădire în clasa RsII", ss_unc:"cu clădiri neîncadrate, dar fără clădiri RsI sau RsII", ss_rs34:"cu toate clădirile în clasele RsIII sau RsIV", ss_nodata:"fără date în fișierul Ministerului",
  all_seis:"Orice risc seismic", f_rs1:"Are clădiri RsI", f_rs2:"Are clădiri RsII", f_unclassified:"Clădiri neîncadrate (fără RsI/RsII)", f_rs34:"Doar RsIII / RsIV", f_nodata:"Fără date seismice",
  buildings:"Clădiri", nodata_b:"Risc seismic: fără date în fișierul Ministerului", monument:"monument istoric",
  c_RsI:"RsI", c_RsII:"RsII", c_RsIII:"RsIII", c_RsIV:"RsIV", c_unclassified:"Neîncadrată",
  u_classes:"Săli de curs și laboratoare", u_other:"Altă destinație", u_wc:"Grupuri sanitare", u_gym:"Sală de sport", u_canteen:"Cantină", u_dorm:"Cămin", u_none:"destinație nespecificată",
  th_status:"Situația la ARACIP · Risc seismic",
  m_seis:"Expertiza tehnică seismică", m_seis_w:"Clasa de risc seismic este afișată în tabel. Pentru raportul de expertiză sau pentru clădirile neîncadrate, întrebați grădinița sau autoritatea locală care deține clădirea (de regulă, primăria de sector).",
  src_seis:"Situația încadrării clădirilor din învățământ în clase de risc seismic, Ministerul Educației (edu.ro)"
 },
 en:{
  seis_h:"Seismic risk of the buildings",
  seis_intro:"<p>The Education Ministry publishes the seismic risk class of every school building, as entered by the units themselves in the ministry's information system (SIIIR). School heads are responsible for the accuracy of the data.</p><ul><li><b>RsI</b>: buildings that may collapse, fully or partly, in an earthquake.</li><li><b>RsII</b>: buildings that may suffer major damage, though collapse is unlikely.</li><li><b>RsIII</b>: buildings that may suffer moderate damage.</li><li><b>RsIV</b>: expected to behave like new buildings designed to current standards.</li><li><b>Not classified</b>: the building has not been assessed. This does not mean it carries no risk.</li></ul><p>Kindergartens with no buildings in the file are marked “no data”: we assume nothing about them.</p>",
  ss_rs1:"with at least one class RsI building", ss_rs2:"with at least one class RsII building", ss_unc:"with unclassified buildings, but none in RsI or RsII", ss_rs34:"with all buildings in classes RsIII or RsIV", ss_nodata:"no data in the Ministry's file",
  all_seis:"Any seismic risk", f_rs1:"Has RsI buildings", f_rs2:"Has RsII buildings", f_unclassified:"Unclassified buildings (no RsI/RsII)", f_rs34:"Only RsIII / RsIV", f_nodata:"No seismic data",
  buildings:"Buildings", nodata_b:"Seismic risk: no data in the Ministry's file", monument:"historic monument",
  c_RsI:"RsI", c_RsII:"RsII", c_RsIII:"RsIII", c_RsIV:"RsIV", c_unclassified:"Not classified",
  u_classes:"classrooms and labs", u_other:"other use", u_wc:"toilets", u_gym:"gym", u_canteen:"canteen", u_dorm:"dormitory", u_none:"use not specified",
  th_status:"ARACIP status · Seismic risk",
  m_seis:"Seismic technical assessment", m_seis_w:"The seismic risk class is shown in the table. For the assessment report, or about buildings not yet classified, ask the kindergarten or the local authority that owns the building (usually the sector city hall).",
  src_seis:"Seismic risk classification of education buildings, Ministry of Education (edu.ro)"
 },
 it:{
  seis_h:"Rischio sismico degli edifici",
  seis_intro:"<p>Il Ministero dell'Istruzione pubblica la classe di rischio sismico di ogni edificio scolastico, così come inserita dalle unità stesse nel sistema informatico del ministero (SIIIR). I dirigenti rispondono dell'esattezza dei dati.</p><ul><li><b>RsI</b>: edifici a rischio di crollo totale o parziale in caso di terremoto.</li><li><b>RsII</b>: edifici a rischio di danni gravi, ma con crollo poco probabile.</li><li><b>RsIII</b>: edifici a rischio di danni moderati.</li><li><b>RsIV</b>: comportamento sismico atteso simile a quello degli edifici nuovi, conformi alle norme attuali.</li><li><b>Non classificato</b>: l'edificio non è stato sottoposto a perizia. Ciò non significa che sia privo di rischio.</li></ul><p>Gli asili senza edifici nel file sono indicati come “nessun dato”: non presumiamo nulla.</p>",
  ss_rs1:"con almeno un edificio in classe RsI", ss_rs2:"con almeno un edificio in classe RsII", ss_unc:"con edifici non classificati, ma nessuno in RsI o RsII", ss_rs34:"con tutti gli edifici in classe RsIII o RsIV", ss_nodata:"nessun dato nel file del Ministero",
  all_seis:"Qualsiasi rischio sismico", f_rs1:"Ha edifici RsI", f_rs2:"Ha edifici RsII", f_unclassified:"Edifici non classificati (senza RsI/RsII)", f_rs34:"Solo RsIII / RsIV", f_nodata:"Nessun dato sismico",
  buildings:"Edifici", nodata_b:"Rischio sismico: nessun dato nel file del Ministero", monument:"monumento storico",
  c_RsI:"RsI", c_RsII:"RsII", c_RsIII:"RsIII", c_RsIV:"RsIV", c_unclassified:"Non classificato",
  u_classes:"aule e laboratori", u_other:"altro uso", u_wc:"servizi igienici", u_gym:"palestra", u_canteen:"mensa", u_dorm:"convitto", u_none:"uso non specificato",
  th_status:"Situazione ARACIP · Rischio sismico",
  m_seis:"Perizia tecnica sismica", m_seis_w:"La classe di rischio sismico è indicata nella tabella. Per la relazione di perizia, o per gli edifici non ancora classificati, chiedete all'asilo o all'autorità locale proprietaria dell'edificio (di norma il municipio di settore).",
  src_seis:"Classificazione degli edifici scolastici per classi di rischio sismico, Ministero dell'Istruzione (edu.ro)"
 }
};
for (const l in SZ) Object.assign(T[l], SZ[l]);
const USE = {"Săli de curs și laboratoare":"u_classes","Altă destinaţie":"u_other","Grupuri sanitare":"u_wc","Sală de sport":"u_gym","Cantină":"u_canteen","Cămin":"u_dorm"};

