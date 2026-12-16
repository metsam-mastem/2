#!/usr/bin/env python3
"""Offline-first LDU Knowledge Atlas indexer. Standard library only."""
from __future__ import annotations
import argparse, hashlib, json, re, sqlite3, sys
from pathlib import Path
from collections import Counter

SCHEMA = """
CREATE TABLE IF NOT EXISTS sources (
 source_id TEXT PRIMARY KEY, archive TEXT NOT NULL, path TEXT NOT NULL,
 title TEXT, extension TEXT, bytes INTEGER, sha256 TEXT, category TEXT,
 status TEXT NOT NULL, extraction_path TEXT, chars INTEGER DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_sources_category ON sources(category);
CREATE INDEX IF NOT EXISTS idx_sources_archive ON sources(archive);
"""

def stable_id(row):
    digest = row.get("sha256") or hashlib.sha256((row.get("archive","") + ":" + row.get("path","")).encode("utf-8")).hexdigest()
    return "src_" + re.sub(r"[^a-f0-9]", "", digest.lower())[:24]

def resolve_text(root: Path, row: dict):
    archive = row.get("archive", "")
    rel = Path(row.get("path", ""))
    base = rel.name
    candidates = [
        root / archive / (str(rel) + ".txt"),
        root / archive / (base + ".txt"),
        root / archive.upper() / (base + ".txt"),
        root / (archive + "_" + base + ".txt"),
    ]
    for p in candidates:
        if p.is_file():
            return p
    # Fallback by basename; accept only an unambiguous match.
    matches = list((root / archive).rglob(base + ".txt")) if (root / archive).is_dir() else []
    return matches[0] if len(matches) == 1 else None

def connect(db_path: Path):
    db_path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(db_path)
    db.executescript(SCHEMA)
    db.execute("CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY,value TEXT)")
    try:
        db.execute("CREATE VIRTUAL TABLE IF NOT EXISTS source_fts USING fts5(source_id UNINDEXED, title, path, category, body, tokenize='unicode61')")
        db.execute("INSERT OR REPLACE INTO meta(key,value) VALUES('fts5','1')")
    except sqlite3.OperationalError:
        db.execute("CREATE TABLE IF NOT EXISTS source_fts (source_id TEXT, title TEXT, path TEXT, category TEXT, body TEXT)")
        db.execute("CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY,value TEXT)")
        db.execute("INSERT OR REPLACE INTO meta(key,value) VALUES('fts5','0')")
    return db

def build(manifest_path: Path, text_root: Path, db_path: Path):
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    rows = manifest.get("files", [])
    db = connect(db_path)
    db.execute("DELETE FROM sources")
    db.execute("DELETE FROM source_fts")
    extracted = 0
    for row in rows:
        p = resolve_text(text_root, row)
        body = p.read_text(encoding="utf-8", errors="replace") if p else ""
        if body: extracted += 1
        sid = stable_id(row)
        status = "EXTRACTED" if body else ("NEEDS_OCR" if row.get("archive") == "PDF" else "INDEXED")
        db.execute("INSERT INTO sources VALUES(?,?,?,?,?,?,?,?,?,?,?)", (
            sid, row.get("archive",""), row.get("path",""), row.get("title",""),
            row.get("ext",""), int(row.get("bytes",0)), row.get("sha256",""),
            row.get("category","10 General / needs review"), status,
            str(p) if p else None, len(body)))
        db.execute("INSERT INTO source_fts VALUES(?,?,?,?,?)", (
            sid, row.get("title",""), row.get("path",""),
            row.get("category",""), body))
    db.execute("CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY,value TEXT)")
    db.execute("INSERT OR REPLACE INTO meta VALUES('manifest_path',?)", (str(manifest_path),))
    db.execute("INSERT OR REPLACE INTO meta VALUES('source_count',?)", (str(len(rows)),))
    db.execute("INSERT OR REPLACE INTO meta VALUES('extracted_count',?)", (str(extracted),))
    db.commit()
    print(json.dumps({"sources":len(rows),"text_extracted":extracted,"database":str(db_path)},ensure_ascii=False,indent=2))

def search(db_path: Path, query: str, limit: int):
    if not query.strip():
        raise SystemExit("Search query must not be empty")
    db = sqlite3.connect(db_path)
    fts = dict(db.execute("SELECT key,value FROM meta")).get("fts5","0") == "1"
    if fts:
        terms = " AND ".join('"' + t.replace('"','""') + '"' for t in query.split() if t)
        rows = db.execute("""SELECT s.source_id,s.title,s.archive,s.path,s.category,s.status,s.chars
          FROM source_fts JOIN sources s ON s.source_id=source_fts.source_id
          WHERE source_fts MATCH ? ORDER BY rank LIMIT ?""",(terms,limit)).fetchall()
    else:
        needle = "%" + query + "%"
        rows = db.execute("""SELECT source_id,title,archive,path,category,status,chars FROM sources
          WHERE title LIKE ? OR path LIKE ? OR source_id IN
          (SELECT source_id FROM source_fts WHERE body LIKE ?) LIMIT ?""",
          (needle,needle,needle,limit)).fetchall()
    for r in rows:
        print("\t".join(str(x or "") for x in r))
    print(f"\n{len(rows)} result(s)", file=sys.stderr)

def stats(db_path: Path):
    db=sqlite3.connect(db_path)
    total=db.execute("SELECT COUNT(*) FROM sources").fetchone()[0]
    print(f"Total sources: {total}")
    for archive,n in db.execute("SELECT archive,COUNT(*) FROM sources GROUP BY archive ORDER BY archive"):
        print(f"{archive}: {n}")
    print("\nBy status:")
    for status,n in db.execute("SELECT status,COUNT(*) FROM sources GROUP BY status ORDER BY status"):
        print(f"{status}: {n}")
    print("\nBy category:")
    for cat,n in db.execute("SELECT category,COUNT(*) FROM sources GROUP BY category ORDER BY category"):
        print(f"{n:4}  {cat}")

def tree(db_path: Path):
    db=sqlite3.connect(db_path)
    for cat,n in db.execute("SELECT category,COUNT(*) FROM sources GROUP BY category ORDER BY category"):
        print(f"\n{cat} ({n})")
        for title,path,status in db.execute("SELECT title,path,status FROM sources WHERE category=? ORDER BY title,path LIMIT 12",(cat,)):
            print(f"  - {title or path} [{status}] — {path}")
        rest=db.execute("SELECT COUNT(*) FROM sources WHERE category=?",(cat,)).fetchone()[0]-12
        if rest>0: print(f"  … {rest} more source(s); use search to navigate")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    b=sub.add_parser("build"); b.add_argument("--manifest",type=Path,required=True); b.add_argument("--text-root",type=Path,required=True); b.add_argument("--db",type=Path,default=Path(".ldu/knowledge.sqlite"))
    s=sub.add_parser("search"); s.add_argument("query"); s.add_argument("--db",type=Path,default=Path(".ldu/knowledge.sqlite")); s.add_argument("--limit",type=int,default=20)
    t=sub.add_parser("tree"); t.add_argument("--db",type=Path,default=Path(".ldu/knowledge.sqlite"))
    st=sub.add_parser("stats"); st.add_argument("--db",type=Path,default=Path(".ldu/knowledge.sqlite"))
    a=p.parse_args()
    if a.cmd=="build": build(a.manifest,a.text_root,a.db)
    elif a.cmd=="search": search(a.db,a.query,max(1,min(a.limit,200)))
    elif a.cmd=="tree": tree(a.db)
    elif a.cmd=="stats": stats(a.db)
if __name__=="__main__": main()
