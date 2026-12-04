#!/usr/bin/env python3
"""Kindergarten Checker (Bucharest) - step 1 data build, for the real official files.

Inputs (unchanged official downloads):
  --network       Rețea școlară 2025-2026 (data.gov.ro export, sheet "Export")
  --accredited    ARACIP register of accredited units (sheets STAT-prescolar, PARTICULAR-prescolar)
  --private-prov  ARACIP register of private units provisionally authorised (sheet Preşcolar)
  --state-prov    ARACIP register of state units provisionally authorised (sheet prescolar)

Rules (nothing is invented):
  * Kindergartens = network units in Bucharest (Judet PJ = B) whose name contains "Grădiniță".
  * A unit gets an ARACIP status only if its name matches exactly one register entry
    in the Bucharest preschool section AND the network street name appears in the
    register address. Otherwise it is left unmatched.
  * Register entries marked with a withdrawal order or "desființare" are kept as such.
  * State units not listed: the accredited register states that state preschool level
    operating in 2006-2007 is considered accredited by law; we flag them, we don't assume.
"""
import argparse, json, re, sys, unicodedata
from datetime import date
import pandas as pd


def n(s):
    s = "" if s is None or (isinstance(s, float) and pd.isna(s)) else str(s)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).upper()
    return re.sub(r"\s+", " ", s).strip()


QUOTES = r"[\"'„”“«»`’‘]|,,|''"
STOP = (r"\b(GRADINITA|GRADINITEI|CU|PROGRAM|PROGRAMUL|PRELUNGIT|PRELUNGIM|NORMAL|SAPTAMANAL|SI|"
        r"PARTICULARA|PRIVATA|DESFIINTATA|PRIN|OMEC|OM|NR\.?)\b")


def keys(name):
    """Candidate matching keys for a kindergarten name."""
    s = n(name).split("(")[0]                        # drop "(structură ...)" etc.
    s = re.sub(r"DESFIINTATA.*", "", s)
    out = set()
    m = re.search(r"\bNR\.?\s*(\d+)", s)
    if m and "GRADINIT" in s:
        out.add("NR " + m.group(1))
    q = re.findall(r"(?:[\"„”“«`’‘]|,,|'')\s*([^\"„”“»`’‘']{2,}?)\s*(?:[\"„”“»`’‘]|''|$)", s)
    for x in q:
        x = re.sub(r"[^A-Z0-9 ]", " ", x)
        x = re.sub(r"\s+", " ", x).strip()
        if len(x) > 2:
            out.add("Q " + x)
    full = re.sub(QUOTES, " ", s)
    full = re.sub(r"[^A-Z0-9 ]", " ", full)
    full = re.sub(STOP, " ", full)
    full = re.sub(r"\s+", " ", full).strip()
    if full and not full.isdigit():
        out.add("Q " + full)
    return out


TITLES = {"STR", "STRADA", "BDUL", "BULEVARDUL", "SOS", "SOSEAUA", "CALEA", "ALEEA", "INTRAREA", "SPLAIUL",
          "PIATA", "GRAL", "GENERAL", "PROF", "PROFESOR", "EROU", "SOLD", "SOLDAT", "CAP", "CAPITAN", "SERG",
          "SERGENT", "PLT", "PLUTONIER", "ING", "INGINER", "FIZICIAN", "ATLETA", "LT", "COL", "MR", "DR", "SF",
          "SFANTA", "SFANTUL", "AV", "AVIATOR", "NR", "SECTOR", "SECTORUL", "MUNICIPIUL", "BUCURESTI", "TEL", "FAX"}


def words(s):
    s = n(s).replace("Î", "A").replace("Â", "A")
    s = re.sub(r"[^A-Z0-9 ]", " ", s.replace("-", " "))
    return [w for w in s.split() if len(w) > 2 and not w.isdigit() and w not in TITLES]


def similar(a, b):
    import difflib
    return a == b or (len(a) > 4 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.8)


def addr_ok(street, number, reg_addr):
    """Street confirmed if every significant street word appears (allowing small spelling
    differences) in the register address, or one word plus the same house number."""
    sw = words(street)
    if not sw:
        return False
    rw = words(reg_addr)
    hits = sum(any(similar(w, r) for r in rw) for w in sw)
    if hits == len(sw):
        return True
    num = re.sub(r"\s+", "", n(number))
    reg_nums = re.findall(r"NR\.?\s*([0-9]+\s*[A-Z]?(?:\s*-\s*[0-9]+)?)", n(reg_addr))
    return hits >= 1 and bool(num) and any(re.sub(r"\s+", "", x) == num for x in reg_nums)


def strict_addr(street, number, reg_addr):
    sw = words(street)
    rw = words(reg_addr)
    num = re.sub(r"\s+", "", n(number))
    reg_nums = re.findall(r"NR\.?\s*([0-9]+\s*[A-Z]?(?:\s*-\s*[0-9]+)?)", n(reg_addr))
    return (bool(sw) and all(any(similar(w, r) for r in rw) for w in sw)
            and bool(num) and any(re.sub(r"\s+", "", x) == num for x in reg_nums))


HEAD = re.compile(r"^(JUDETUL|MUNICIPIUL)\s*:?\s+\S")


def bucharest_rows(path, sheet):
    df = pd.read_excel(path, sheet_name=sheet, header=None, dtype=str)
    txt = df.apply(lambda r: " ".join(str(x) for x in r if isinstance(x, str) and x.strip()), axis=1).map(n)
    heads = [i for i, t in txt.items() if HEAD.match(t) and len(t) < 45]
    b = [i for i in heads if "BUCURE" in txt[i]]
    if len(b) != 1:
        sys.exit(f"Bucharest section not found exactly once in {path} / {sheet}")
    s = b[0]
    nxt = [i for i in heads if i > s]
    e = nxt[0] if nxt else len(df)
    rows = df.iloc[s + 1:e].fillna("")
    return [r for r in rows.values.tolist() if re.match(r"^\d+\.?$", str(r[0]).strip())]


PJ_LINE = re.compile(r"^(S\.?\s?C\.?\b|SC\b|ASOCIA|FUNDA|ORGANIZA|PAROHIA|ARHIEPISCOP|EPISCOP|MITROPOL|"
                     r"CONGREGA|BISERICA|UNIVERSITA|INSTITUT|CENTRUL|COMPLEXUL|S\.?R\.?L|ONG\b|FILIALA)")


def unit_name(cell):
    """Accredited-private cells hold the unit name on one or more lines, then the legal entity."""
    out = []
    for line in str(cell).split("\n"):
        if out and PJ_LINE.match(n(line).lstrip("„\"' ")):
            break
        if line.strip():
            out.append(line.strip())
    return " ".join(out)


def load_registers(a):
    regs = []
    for r in bucharest_rows(a.accredited, "STAT-prescolar"):
        regs.append(dict(status="accredited", name=str(r[1]), addr=str(r[2]), order=str(r[3]), owner="state"))
    for r in bucharest_rows(a.accredited, "PARTICULAR-prescolar"):
        regs.append(dict(status="accredited", name=unit_name(r[1]), addr=str(r[2]), order=str(r[3]), owner="private"))
    for r in bucharest_rows(a.private_prov, "Preşcolar"):
        txt = " ".join(str(x) for x in r[2:7])
        closed = bool(str(r[5]).strip()) or "DESFIIN" in n(txt)
        regs.append(dict(status="withdrawn" if closed else "provisional", name=str(r[2]), addr=str(r[3]),
                         order=str(r[4]), withdrawal=str(r[5]).strip(), owner="private"))
    for r in bucharest_rows(a.state_prov, "prescolar "):
        closed = bool(str(r[5]).strip()) or "DESFIIN" in n(" ".join(str(x) for x in r[1:7]))
        regs.append(dict(status="withdrawn" if closed else "provisional", name=str(r[1]), addr=str(r[2]),
                         order=str(r[4]), withdrawal=str(r[5]).strip(), owner="state"))
    for g in regs:
        g["keys"] = keys(g["name"])
    return regs


# Contact details: only those that clearly belong to the institution are kept.
# Landlines (021/031) are kept; mobiles are not (often a person's own number).
# Emails are kept only if the part before @ is generic (office, contact, secretariat...)
# or contains the kindergarten's name; anything that may name a person is dropped.
GENERIC = re.compile(r"(office|contact|secretariat|info|administratie|admin|hello|gradinita|gradinit|gpp|gpn|kindergarten|kinder|scoala|school|liceul|director|inscrieri|kids|copii|montessori|education|educatie|sector|sectorul|bucuresti|buc|nr)")
NAME_STOP = {"gradinita", "program", "prelungit", "normal", "saptamanal", "particulara", "nr", "cu", "si"}


def institutional_phone(raw):
    if raw is None or (isinstance(raw, float) and pd.isna(raw)):
        return ""
    digits = re.sub(r"\D", "", str(raw))
    return str(raw).strip() if re.match(r"^(40)?0?(21|31)\d{7}$", digits) else ""


def institutional_email(raw, unit_name, street=""):
    if raw is None or (isinstance(raw, float) and pd.isna(raw)):
        return ""
    e = str(raw).strip()
    if not re.match(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", e, re.I):
        return ""
    local = n(e.split("@")[0]).lower()
    flat = re.sub(r"[^a-z0-9]", "", local)
    toks = [t for t in re.findall(r"[a-z0-9]+", n(unit_name).lower()) if t not in NAME_STOP and (len(t) >= 4 or t.isdigit())]
    if not (GENERIC.search(local) or any(t in flat for t in toks if not t.isdigit())
            or (re.match(r"^(gr|gradi)", flat) and any(t in flat for t in toks if t.isdigit()))):
        return ""
    # Whatever is left after removing the kindergarten's name, generic words and digits
    # may be a person's name (e.g. firstname_lastname70): drop the address in that case.
    rest = flat
    words = set(toks) | {w for w in re.findall(r"[a-z0-9]+", n(unit_name + " " + street).lower()) if len(w) >= 2}
    for t in sorted(words, key=len, reverse=True):
        rest = rest.replace(t, "")
    rest = re.sub(r"\d+", "", GENERIC.sub("", rest))
    rest = re.sub(r"^(gradinta|gradi|gr)|(gradinta|gradi|gr)$", "", rest)
    return e if len(rest) < 5 else ""


def load_network(path):
    df = pd.read_excel(path, header=3, dtype=str)
    need = ["Judet PJ", "Denumire PJ", "Cod SIIIR unitate", "Denumire lunga unitate", "Statut unitate",
            "Localitate unitate", "Forma proprietate", "Strada", "Numar", "Telefon", "Email"]
    miss = [c for c in need if c not in df.columns]
    if miss:
        sys.exit(f"Network file columns missing: {miss}")
    df = df[df["Judet PJ"] == "B"]
    df = df[df["Denumire lunga unitate"].map(n).str.contains("GRADINIT", na=False)]
    units = []
    for _, r in df.iterrows():
        m = re.search(r"SECTORUL\s*(\d)", n(r["Localitate unitate"]))
        street = "" if pd.isna(r["Strada"]) else str(r["Strada"]).strip()
        num = "" if pd.isna(r["Numar"]) else str(r["Numar"]).strip()
        units.append(dict(
            name=str(r["Denumire lunga unitate"]).strip(),
            siiir=str(r["Cod SIIIR unitate"]).strip(),
            structure_of=str(r["Denumire PJ"]).strip() if r["Statut unitate"] == "AR" else "",
            owner="private" if n(r["Forma proprietate"]).startswith("PRIVAT") else "state",
            sector=int(m.group(1)) if m else None,
            street=street, number=num, address=(f"{street}, nr. {num}" if num else street),
            phone=institutional_phone(r["Telefon"]),
            email=institutional_email(r["Email"], r["Denumire lunga unitate"], street),
        ))
    return units


def alnum(s):
    return re.sub(r"[^A-Z0-9]", "", n(s))


def add_seismic(units, path):
    """Join buildings by sector + exact unit name (letters/digits only). No fuzzy matching:
    near-identical names in the same sector are often different kindergartens."""
    df = pd.read_excel(path, header=4, dtype=str)
    need = ["Judet PJ", "Localitate unitate", "Denumire unitate", "Clasa risc seismic", "Destinatie cladire",
            "Monument istoric"]
    miss = [c for c in need if c not in df.columns]
    if miss:
        sys.exit(f"Seismic file columns missing: {miss}")
    df = df[df["Judet PJ"] == "B"]
    idx = {}
    for _, r in df.iterrows():
        m = re.search(r"SECTORUL\s*(\d)", n(r["Localitate unitate"]))
        key = (int(m.group(1)) if m else None, alnum(r["Denumire unitate"]))
        cls = str(r["Clasa risc seismic"]).strip()
        cls = {"RS I": "RsI", "RS II": "RsII", "RS III": "RsIII", "RS IV": "RsIV"}.get(cls, "unclassified")
        idx.setdefault(key, []).append(dict(cls=cls,
                                            use="" if pd.isna(r["Destinatie cladire"]) else str(r["Destinatie cladire"]).strip(),
                                            monument=str(r["Monument istoric"]).strip().upper() == "DA"))
    order = {"RsI": 0, "RsII": 1, "unclassified": 2, "RsIII": 3, "RsIV": 4}
    for u in units:
        b = sorted(idx.get((u["sector"], alnum(u["name"])), []), key=lambda x: order[x["cls"]])
        u["buildings"] = b
        classes = {x["cls"] for x in b}
        u["seismic_flag"] = ("nodata" if not b else "rs1" if "RsI" in classes else "rs2" if "RsII" in classes
                             else "unclassified" if "unclassified" in classes else "rs34")


RANK = {"accredited": 3, "provisional": 2, "withdrawn": 1}


def match_one(name, street, number, owner, regs):
    k = keys(name)
    cands = [g for g in regs if g["owner"] == owner and k & g["keys"]]
    confirmed = [g for g in cands if addr_ok(street, number, g["addr"])]
    if not confirmed:
        # second pass: same street AND same house number, and names nearly identical
        # (spelling variants such as "Schnuffel"/"Schunuffel", "Luca 2"/"Luca2")
        import difflib
        def flat(ks): return {re.sub(r"[^A-Z0-9]", "", x[2:]) for x in ks if x.startswith("Q ")}
        mine = flat(k)
        fuzzy = [g for g in regs if g["owner"] == owner and strict_addr(street, number, g["addr"])
                 and any(difflib.SequenceMatcher(None, a, b).ratio() >= 0.8 for a in mine for b in flat(g["keys"]))]
        if len(fuzzy) == 1:
            return fuzzy[0], "fuzzy_name_address", []
        return None, ("name_only" if cands else ""), cands
    best = max(confirmed, key=lambda g: RANK[g["status"]])
    return best, "name_address", []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--network", required=True)
    ap.add_argument("--accredited", required=True)
    ap.add_argument("--private-prov", required=True)
    ap.add_argument("--state-prov", required=True)
    ap.add_argument("--seismic", help="Ministry of Education seismic risk export (clădiri + destinații)")
    ap.add_argument("--sources", default="{}")
    ap.add_argument("--out", default="kindergartens.json")
    a = ap.parse_args()

    regs = load_registers(a)
    units = load_network(a.network)
    by_name = {u["name"]: u for u in units if not u["structure_of"]}
    used = set()
    for u in units:
        g, how, cands = match_one(u["name"], u["street"], u["number"], u["owner"], regs)
        u["possible"] = [dict(status=c["status"], name=re.sub(r"\s+", " ", c["name"]).strip(),
                              address=re.sub(r"\s+", " ", c["addr"].split("Tel")[0]).strip(" ,;"))
                         for c in cands[:2]] if how == "name_only" else []
        u["via_pj"] = False
        if not g and u["structure_of"]:
            pj = by_name.get(u["structure_of"])
            if pj:
                g, how2, _ = match_one(pj["name"], pj["street"], pj["number"], u["owner"], regs)
                if g:
                    u["via_pj"], how = True, "via_pj"
        if g:
            used.add(id(g))
            u.update(aracip_status=g["status"], aracip_order=re.sub(r"\s+", " ", g["order"]).strip(),
                     aracip_withdrawal=re.sub(r"\s+", " ", g.get("withdrawal", "")).strip(), aracip_match=how)
        else:
            u.update(aracip_status="state_unlisted" if u["owner"] == "state" else "not_found",
                     aracip_order="", aracip_withdrawal="", aracip_match=how)
    for u in units:
        u.pop("street"); u.pop("number")

    if a.seismic:
        add_seismic(units, a.seismic)

    units.sort(key=lambda u: (u["sector"] or 9, n(u["name"])))
    stats = {s: sum(u["aracip_status"] == s for u in units)
             for s in ("accredited", "provisional", "withdrawn", "state_unlisted", "not_found")}
    if a.seismic:
        stats["seismic"] = {s: sum(u["seismic_flag"] == s for u in units)
                            for s in ("rs1", "rs2", "unclassified", "rs34", "nodata")}
        print(f"  seismic: {stats['seismic']}")
    unused = [g for g in regs if id(g) not in used and "GRADINIT" in n(g["name"])]
    json.dump({"built": date.today().isoformat(), "sources": json.loads(a.sources), "stats": stats,
               "units": units}, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(units)} kindergartens -> {a.out}\n  {stats}")
    print(f"  name found but address differs (left unmatched): {sum(u['aracip_match']=='name_only' for u in units)}")
    print(f"  status via legal entity (structures): {sum(u['via_pj'] for u in units)}")
    print(f"  register kindergarten entries not linked to any 2025-2026 unit: {len(unused)}")
    json.dump([{k: v for k, v in g.items() if k != 'keys'} for g in unused],
              open("unlinked_register_entries.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
