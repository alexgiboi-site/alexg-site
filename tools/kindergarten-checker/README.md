# Bucharest Kindergarten Checker – build scripts

Not published (only `public/` is served). They generate `public/library/bucharest-kindergarten-checker/index.html`.

- `build_data.py` – reads the official files and writes `kindergartens.json` (kept here so changes between updates can be compared).
- `build_site_page.py` – assembles the page from `site_head.html`, `site_dicts.js`, `site_texts.js`, `site_texts_legal.js` (the reviewed wording on status, data reuse and limits, EN/IT/RO) and `site_logic.js`, with the data embedded.

## Rule

Only what is in the official files goes on the page. Where something is not public (fire-safety and sanitary authorisations), the page says who holds it and how to request it under Law 544/2001. Where two files can't be linked with certainty, the page says so instead of guessing.

## Official inputs (download, don't edit)

| File | Where |
|---|---|
| School network (Rețea școlară), Excel export | data.gov.ro, dataset "Rețea scolară 2025-2026" (switch to the 2026-2027 dataset once published) |
| Registrul național al unităților de învățământ preuniversitar ACREDITATE | aracip.eu → Informații unități de învățământ → Registre |
| Registrul … PARTICULAR autorizate să funcționeze provizoriu | same page |
| Registrul … DE STAT autorizate să funcționeze provizoriu | same page |
| Situația încadrării clădirilor într-o clasă de risc seismic (xlsx) | edu.ro/node/7110, section II.1 |

## Update

```
python3 build_data.py --network RETEA.xlsx --accredited ACREDITATE.xlsx \
  --private-prov PARTICULAR_PROVIZORIU.xlsx --state-prov STAT_PROVIZORIU.xlsx \
  --seismic RISC_SEISMIC.xlsx --out kindergartens.json \
  --sources '{"network":"generat la …","accredited":"actualizat la …","private_prov":"actualizat la …","state_prov":"actualizat la …","seismic":"generat la …"}'
python3 build_site_page.py kindergartens.json ../../public/library/bucharest-kindergarten-checker/index.html
```

Then update the file dates in the `stamp` lines of `site_texts.js` (EN/IT/RO), rebuild, check the page in all three languages, and push to `main`.

## How the matching works

- Kindergartens: units in Bucharest (`Judet PJ` = B) whose name contains "Grădiniță".
- ARACIP status: the name must match exactly one entry in the Bucharest preschool section of a register, and the network street must appear in the register address. Near-identical spellings are accepted only when street and house number both match. Name found only at another address: shown as a "possible match", no status assigned.
- State units not in any register: shown as "not listed". The accredited register says state preschool education operating in 2006-2007 counts as accredited by law; the files can't confirm which units that covers.
- Seismic risk: buildings linked by sector plus exact unit name (the file has no unit codes). No approximate matching, because similar names in the same sector are often different kindergartens.

## Contact details

Only institutional contacts are published: landlines (021/031) and emails whose part before @ is generic (office, contact, secretariat…) or contains the kindergarten's name, as filtered in `build_data.py`. Mobile numbers and emails that may name a person are not stored or published. `build_site_page.py` also strips any email or phone number inside register addresses. Remove any contact on request.
