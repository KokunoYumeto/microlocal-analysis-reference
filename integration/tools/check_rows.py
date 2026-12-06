"""Check the integration written so far (Python 3, no packages).
usage: python tools/check_rows.py            (from the unpacked folder)
Reads units/UNITS.jsonl, units/CHAPTERS.json, rows/<CH>.jsonl, STRUCTURE.json and LITERATURE.tsv (plan/FORMAT.md); names
every error; writes LEDGER.md (what is done, what is left, the counts) and CHECK_EVENTS.tsv (one event per decided unit)."""
import json
import os
import sys
import re

try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACTIONS = {"keep", "merge", "drop"}
RELATIONS = {"same", "special_case", "generalization", "refines", "refined_by", "uses", "related"}
ORIGINS = {"known", "refines", "ours"}
STACKS_REL = {"same", "special_case", "generalization", "new"}
TYPES = {"targeted proof check", "independent re-proof", "computation or formal certificate", "used and rechecked in this run",
         "carried as background without fault found", "refuted"}


def fname(ch_id):
    return ch_id.replace(":", "__").replace("/", "_") + ".jsonl"


def tex_errors(s):
    errs, depth, i = [], 0, 0
    while i < len(s):
        if s[i] == "\\":
            i += 2
            continue
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
            if depth < 0:
                errs.append("a closing brace without its opening")
                depth = 0
        i += 1
    if depth:
        errs.append("%d unclosed brace(s)" % depth)
    t = re.sub(r"\\\$", "", s)
    if (t.count("$") - 2 * t.count("$$")) % 2:
        errs.append("an odd number of $")
    if sorted(re.findall(r"\\begin\{([^}]*)\}", s)) != sorted(re.findall(r"\\end\{([^}]*)\}", s)):
        errs.append("\\begin and \\end do not match")
    return errs


def main():
    units = {}
    for line in open(os.path.join(HERE, "units", "UNITS.jsonl"), encoding="utf-8"):
        u = json.loads(line)
        units[u["id"]] = u.get("stacks") is not None or bool(u.get("as_tag"))
    chapters = json.load(open(os.path.join(HERE, "units", "CHAPTERS.json"), encoding="utf-8"))
    ag = any(units.values())
    lit = {}
    lp = os.path.join(HERE, "LITERATURE.tsv")
    if os.path.isfile(lp):
        lines = open(lp, encoding="utf-8").read().splitlines()
        head = lines[0].split("\t") if lines else []
        for ln in lines[1:]:
            if ln.strip():
                c = ln.split("\t")
                lit[c[0]] = dict(zip(head, c))
    errors, events, done_ch, left = [], [], 0, []
    decided, kept, counts = {}, set(), {"keep": 0, "merge": 0, "drop": 0, "known": 0, "refines": 0, "ours": 0,
                                         "gap closed": 0, "gap open": 0, "hypotheses removed": 0}
    rows_dir = os.path.join(HERE, "rows")
    os.makedirs(rows_dir, exist_ok=True)
    for ch in chapters:
        p = os.path.join(rows_dir, fname(ch["id"]))
        want = [u for u in ch["units"] if u in units]
        if not os.path.isfile(p):
            left.append(ch["id"])
            continue
        # Check syntax before counting any rows in this chapter. The second
        # pass streams valid records without retaining their statements/proofs.
        with open(p, encoding="utf-8") as stream:
            head = None
            try:
                for line in stream:
                    if line.strip():
                        record = json.loads(line)
                        if head is None:
                            head = record
            except json.JSONDecodeError as ex:
                errors.append("%s: not JSON (%s)" % (ch["id"], ex))
                left.append(ch["id"])
                continue
        if not head or head.get("chapter") != ch["id"]:
            errors.append("%s: the first line must be the chapter line with this chapter's id" % ch["id"])
            continue
        for k in ("by", "date"):
            if not head.get(k):
                errors.append("%s: chapter line without %s" % (ch["id"], k))
        seen = {}
        with open(p, encoding="utf-8") as source:
            rows = (json.loads(line) for line in source if line.strip())
            next(rows)
            for r in rows:
                i = r.get("id")
                where = "%s %s" % (ch["id"], i)
                if i not in want:
                    errors.append("%s: a row for a unit that is not in this chapter" % where)
                    continue
                if i in seen:
                    errors.append("%s: two rows" % where)
                seen[i] = r.get("action")
                a = r.get("action")
                if a not in ACTIONS:
                    errors.append("%s: action must be keep, merge or drop" % where)
                    continue
                counts[a] += 1
                ck = r.get("check")
                if not (isinstance(ck, list) and len(ck) == 2 and ck[0] in TYPES and ck[1]):
                    errors.append("%s: check must be [type, outcome] with a type of plan/FORMAT.md" % where)
                else:
                    events.append((i, r.get("check_date", head.get("date", "")), r.get("check_by", head.get("by", "")), ck[0], ck[1]))
                for event in r.get("additional_checks", []):
                    extra = event.get("check", [])
                    if len(extra) != 2 or extra[0] not in TYPES or not extra[1] or not event.get("date") or not event.get("by"):
                        errors.append("%s: invalid additional check" % where)
                    else:
                        events.append((i, event["date"], event["by"], extra[0], extra[1]))
                if a in ("merge", "drop") and not r.get("why"):
                    errors.append("%s: %s without why" % (where, a))
                if a == "merge":
                    if r.get("into") not in units and not str(r.get("into", "")).endswith("-refined"):
                        errors.append("%s: merge into an unknown unit %r" % (where, r.get("into")))
                    continue
                if a == "drop":
                    continue
                kept.add(i)
                for f in ("statement", "proof"):
                    v = r.get(f)
                    if v is None and f == "proof":
                        continue
                    if not v:
                        errors.append("%s: %s missing (\"=\" keeps the text)" % (where, f))
                        continue
                    if v != "=":
                        for e in tex_errors(v):
                            errors.append("%s %s: %s" % (where, f, e))
                o = r.get("origin")
                if o not in ORIGINS:
                    errors.append("%s: origin must be known, refines or ours" % where)
                else:
                    counts[o] += 1
                L = r.get("literature")
                if not isinstance(L, list):
                    errors.append("%s: literature must be a list (empty only for origin ours)" % where)
                    L = []
                rels = set()
                for e in L:
                    if not isinstance(e, dict) or e.get("relation") not in RELATIONS or not e.get("ref") or not e.get("locator"):
                        errors.append("%s: a literature entry needs ref, locator and a relation of plan/FORMAT.md" % where)
                        continue
                    rels.add(e["relation"])
                    if e["ref"] not in lit:
                        errors.append("%s: literature key %r is not in LITERATURE.tsv" % (where, e["ref"]))
                # Telegram001: known includes stronger sources and standard derivations.
                basis = r.get("origin_basis")
                standard_known = (isinstance(basis, dict)
                                  and basis.get("kind") == "standard_derivation"
                                  and len(str(basis.get("reason", ""))) >= 30
                                  and isinstance(basis.get("sources"), list)
                                  and bool(basis["sources"])
                                  and set(basis["sources"]).issubset(
                                      {e.get("ref") for e in L if isinstance(e, dict)}))
                if o == "known" and not ({"same", "special_case"} & rels) and not standard_known:
                    errors.append("%s: origin known needs same/special_case or an explicit cited standard_derivation basis (telegram001)" % where)
                if o == "refines" and "refines" not in rels:
                    errors.append("%s: origin refines needs a literature entry with relation refines" % where)
                if o in ("ours", "refines") and len(str(r.get("searched", ""))) < 20:
                    errors.append("%s: origin %s needs searched: where you searched and for what" % (where, o))
                if not r.get("human_review"):
                    errors.append("%s: human_review missing (\"none recorded\" when none is)" % where)
                g = r.get("gap")
                if g:
                    if g.get("kind") == "closed":
                        counts["gap closed"] += 1
                        if r.get("proof") in (None, "="):
                            errors.append("%s: a closed gap needs the rewritten proof" % where)
                    elif g.get("kind") == "open":
                        counts["gap open"] += 1
                        if not g.get("what") or not g.get("where"):
                            errors.append("%s: an open gap needs what and where" % where)
                    else:
                        errors.append("%s: gap kind must be closed or open" % where)
                if r.get("hypotheses_removed"):
                    counts["hypotheses removed"] += 1
                if ag:
                    s = r.get("stacks")
                    if not isinstance(s, dict) or s.get("relation") not in STACKS_REL:
                        errors.append("%s: stacks must give a relation same, special_case, generalization or new" % where)
                    elif s["relation"] != "new" and not s.get("tags"):
                        errors.append("%s: stacks relation %s needs the tags" % (where, s["relation"]))
        decided.update(seen)
        missing = [i for i in want if i not in seen]
        if missing:
            errors.append("%s: %d unit(s) without a row, first %s" % (ch["id"], len(missing), missing[0]))
        else:
            done_ch += 1
    # the structure: every kept unit in exactly one section; chapters with exposition and what was learned
    placed, sp = {}, os.path.join(HERE, "STRUCTURE.json")
    n_new_ch = n_new_ch_ok = 0
    if os.path.isfile(sp):
        try:
            st = json.load(open(sp, encoding="utf-8"))
            for part in st.get("parts", []):
                for c in part.get("chapters", []):
                    n_new_ch += 1
                    if len(str(c.get("exposition", ""))) >= 300 and len(str(c.get("learned", ""))) >= 150:
                        n_new_ch_ok += 1
                    for s in c.get("sections", []):
                        for i in s.get("units", []):
                            if i in placed:
                                errors.append("STRUCTURE: %s is placed twice (%s and %s)" % (i, placed[i], s.get("id")))
                            placed[i] = s.get("id")
                            if i in decided and decided[i] != "keep":
                                errors.append("STRUCTURE: %s is placed but its row %ss it" % (i, decided[i]))
        except (json.JSONDecodeError, AttributeError) as ex:
            errors.append("STRUCTURE.json: not readable (%s)" % ex)
    unplaced = sorted(kept - set(placed))
    total_u = sum(len([u for u in ch["units"] if u in units]) for ch in chapters)
    # The nested schema check independently reads its own inventory and decisions.
    total_chapters = len(chapters)
    del units, chapters, placed
    if "structure" in locals():
        del structure
    # Authoritative corrected theorems have their own IDs and their own check events.
    # Their original parents are already counted above in the fixed source inventory.
    if os.path.isdir(os.path.join(HERE, "refinements")):
        from pathlib import Path
        sys.path.insert(0, os.path.join(HERE, "scripts"))
        from INTEGRATE_LINEAR_PDE_MICROLOCAL_validate_corrected_theorems import validate
        corrections = validate(Path(HERE))
        errors.extend("corrected theorem: %s" % e for e in corrections["errors"])
        for event in corrections["check_events"]:
            events.append(tuple(event[k] for k in ("statement_id", "date", "who", "type", "outcome")))
    with open(os.path.join(HERE, "CHECK_EVENTS.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("statement_id\tdate\twho\ttype\toutcome\n")
        for e in events:
            f.write("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in e) + "\n")
    led = ["# Ledger", "",
           "- present chapters complete: %d of %d" % (done_ch, total_chapters),
           "- units decided: %d of %d (keep %d, merge %d, drop %d)" % (len(decided), total_u, counts["keep"], counts["merge"], counts["drop"]),
           "- origin of kept units: known %d, refines %d, ours %d" % (counts["known"], counts["refines"], counts["ours"]),
           "- gaps closed %d, open %d; units with hypotheses removed %d" % (counts["gap closed"], counts["gap open"], counts["hypotheses removed"]),
           "- works in LITERATURE.tsv: %d" % len(lit),
           "- STRUCTURE.json: %d chapters, %d with exposition and what was learned; kept units placed %d of %d" % (
               n_new_ch, n_new_ch_ok, len(kept) - len(unplaced), len(kept)),
           "- errors: %d" % len(errors),
           "- present chapters not started: %s" % ((", ".join(left[:30]) + (" ..." if len(left) > 30 else "")) if left else "none")]
    if unplaced:
        led.append("- kept units not yet placed in STRUCTURE.json: %d, first %s" % (len(unplaced), ", ".join(unplaced[:5])))
    open(os.path.join(HERE, "LEDGER.md"), "w", encoding="utf-8", newline="\n").write("\n".join(led) + "\n")
    print("\n".join(led))
    for e in errors[:60]:
        print("ERROR", e)
    if len(errors) > 60:
        print("... and %d more errors" % (len(errors) - 60))


if __name__ == "__main__":
    main()
