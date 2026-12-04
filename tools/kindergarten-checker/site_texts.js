const PAGE = {
 en:{
  title:"Bucharest Kindergarten Checker — Ion-Alexandru Giboi",
  eyebrow:"Library · Tool · Dec 2026",
  h1:"Bucharest Kindergarten Checker",
  lede:"Every kindergarten in Bucharest's official school network, with its legal status in the registers of ARACIP, Romania's quality agency for schools, and the seismic risk class of its buildings. Official data only: what isn't public isn't shown here, but the page tells you where and how to ask for it.",
  stamp:"Data: school network 2025-2026 (8 Oct 2025) · ARACIP registers (10 Sep, 6 Oct, 3 Nov 2026) · seismic risk file (10 Nov 2026)",
  whyEy:"Background", whyH:"Why I built this",
  why:"<p>The official information about a kindergarten in Bucharest is spread across several public files: the Education Ministry's school network, three ARACIP registers and the Ministry's file on the seismic risk of school buildings. None of them gives the whole picture for one kindergarten.</p><p>This page puts them side by side for every kindergarten in the official network. It adds nothing that isn't in those files, and where a link between two files can't be confirmed, it says so instead of guessing.</p>",
  useEy:"In practice", useH:"How it can be used",
  use:"<p><b>Before enrolling.</b> Search by name or address, or filter by sector, ARACIP status or seismic risk. Each kindergarten shows its legal status, the order number behind it, and the seismic class of each building.</p><p><b>To ask for what isn't public.</b> Fire-safety and sanitary authorisations aren't published per kindergarten. The last part of the page says who holds them and gives a ready-made request under Law 544/2001. The quickest route is still to ask the kindergarten to show you its authorisations.</p>",
  lbl_q:"Name or address", lbl_status:"ARACIP status", lbl_seis:"Seismic risk",
  shown:(a,b) => `${a} of ${b} kindergartens shown`,
  disc:"Unofficial tool for general information, built only from official public files. It does not rate the quality of any kindergarten and is no substitute for checking with the kindergarten, ARACIP or the authorities.",
  credit:"Researched and built with the help of Claude (Anthropic), using only the official files listed above, and checked by me. <a href=\"/#contact\">Corrections are welcome</a>."
 },
 it:{
  title:"Verifica l'asilo · Bucarest — Ion-Alexandru Giboi",
  eyebrow:"Library · Strumento · dic 2026",
  h1:"Verifica l'asilo · Bucarest",
  lede:"Tutti gli asili della rete scolastica ufficiale di Bucarest, con la loro situazione nei registri dell'ARACIP, l'agenzia romena per la qualità della scuola, e la classe di rischio sismico dei loro edifici. Solo dati ufficiali: ciò che non è pubblico non compare qui, ma la pagina indica dove e come richiederlo.",
  stamp:"Dati: rete scolastica 2025-2026 (8 ott 2025) · registri ARACIP (10 set, 6 ott, 3 nov 2026) · file sul rischio sismico (10 nov 2026)",
  whyEy:"Contesto", whyH:"Qual è lo scopo di questo articolo",
  why:"<p>Le informazioni ufficiali su un asilo di Bucarest sono sparse in diversi file pubblici: la rete scolastica del Ministero dell'Istruzione, tre registri dell'ARACIP e il file del Ministero sul rischio sismico degli edifici scolastici. Nessuno di essi offre il quadro completo per un singolo asilo.</p><p>Questa pagina li affianca per ogni asilo della rete ufficiale. Non aggiunge nulla che non sia in quei file e, quando un collegamento tra due file non può essere confermato, lo dice invece di tirare a indovinare.</p>",
  useEy:"In pratica", useH:"Come si può usare",
  use:"<p><b>Prima dell'iscrizione.</b> Cercate per nome o indirizzo, oppure filtrate per settore, situazione ARACIP o rischio sismico. Per ogni asilo sono indicati lo stato legale, il numero dell'ordinanza e la classe sismica di ciascun edificio.</p><p><b>Per chiedere ciò che non è pubblico.</b> Le autorizzazioni antincendio e sanitarie non sono pubblicate per singolo asilo. L'ultima parte della pagina indica chi le detiene e offre un modello di richiesta ai sensi della Legge 544/2001. La via più rapida resta chiedere all'asilo di mostrarvi le autorizzazioni.</p>",
  lbl_q:"Nome o indirizzo", lbl_status:"Situazione ARACIP", lbl_seis:"Rischio sismico",
  shown:(a,b) => `${a} asili su ${b}`,
  disc:"Strumento non ufficiale, a scopo informativo, realizzato solo con file pubblici ufficiali. Non valuta la qualità di alcun asilo e non sostituisce la verifica presso l'asilo, l'ARACIP o le autorità.",
  credit:"Ricerca e pagina realizzate con l'aiuto di Claude (Anthropic), usando solo i file ufficiali elencati sopra, e verificate da me. <a href=\"/#contact\">Le correzioni sono benvenute</a>."
 },
 ro:{
  title:"Verifică grădinița · București — Ion-Alexandru Giboi",
  eyebrow:"Library · Instrument · dec. 2026",
  h1:"Verifică grădinița · București",
  lede:"Toate grădinițele din rețeaua școlară oficială a Bucureștiului, cu situația lor în registrele ARACIP și clasa de risc seismic a clădirilor. Doar date oficiale: ce nu este public nu apare aici, dar pagina vă arată unde și cum puteți cere.",
  stamp:"Date: rețeaua școlară 2025-2026 (8 oct. 2025) · registrele ARACIP (10 sept., 6 oct., 3 nov. 2026) · fișierul privind riscul seismic (10 nov. 2026)",
  whyEy:"Context", whyH:"De ce am făcut această pagină",
  why:"<p>Informațiile oficiale despre grădinițele din București sunt împrăștiate în mai multe fișiere publice: rețeaua școlară a Ministerului Educației, trei registre ARACIP și fișierul ministerului privind riscul seismic al clădirilor școlare. Niciunul nu oferă imaginea completă pentru fiecare grădiniță.</p><p>Acest articol centralizează informațiile despre fiecare grădiniță din rețeaua oficială, din surse publice. Totul gândit ca o modalitate prin care părinții pot lua decizii bazate pe informații reale.</p>",
  useEy:"În practică", useH:"Cum o puteți folosi",
  use:"<p><b>Înainte de înscriere.</b> Căutați după nume sau adresă ori filtrați după sector, situația la ARACIP sau riscul seismic. Pentru fiecare grădiniță vedeți statutul legal, numărul ordinului și clasa seismică a fiecărei clădiri.</p><p><b>Cum cereți informații care nu sunt publicate.</b> Autorizațiile de securitate la incendiu și sanitare nu sunt publicate pentru fiecare grădiniță. Ultima parte a paginii arată cine le deține și oferă un model de cerere conform Legii nr. 544/2001. Calea cea mai rapidă rămâne să cereți grădiniței să vă arate autorizațiile.</p>",
  lbl_q:"Nume sau adresă", lbl_status:"Situația la ARACIP", lbl_seis:"Risc seismic",
  shown:(a,b) => `${a} din ${b} grădinițe afișate`,
  disc:"Instrument neoficial, pentru informare generală, realizat exclusiv din fișiere publice oficiale. Nu evaluează calitatea niciunei grădinițe și nu înlocuiește verificarea la grădiniță, la ARACIP sau la autorități.",
  credit:"Cercetare și pagină realizate cu ajutorul Claude (Anthropic), exclusiv pe baza fișierelor oficiale de mai sus, și verificate de mine. <a href=\"/#contact\">Corecturile sunt binevenite</a>."
 }
};
for (const l in PAGE) Object.assign(T[l], PAGE[l]);
