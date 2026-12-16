import json, tempfile, unittest
from pathlib import Path
from tools.knowledge_atlas import stable_id, build

class KnowledgeAtlasTests(unittest.TestCase):
    def test_stable_id(self):
        row={"archive":"MD","path":"a.md","sha256":"a"*64}
        self.assertTrue(stable_id(row).startswith("src_"))
        self.assertEqual(stable_id(row), stable_id(row.copy()))
        self.assertNotEqual(stable_id(row), stable_id({**row, "path":"other.md"}))

    def test_build_indexes_sources_and_text(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); text_root=root/"texts"; (text_root/"MD").mkdir(parents=True)
            (text_root/"MD"/"a.md.txt").write_text("Local first knowledge forest",encoding="utf-8")
            manifest=root/"manifest.json"
            manifest.write_text(json.dumps({"files":[{"archive":"MD","path":"a.md","ext":".md","bytes":12,"sha256":"b"*64,"title":"Atlas","category":"Knowledge"}]}),encoding="utf-8")
            db=root/"atlas.sqlite"
            build(manifest,text_root,db)
            import sqlite3
            con=sqlite3.connect(db)
            row=con.execute("SELECT title,status,chars FROM sources").fetchone()
            self.assertEqual(row,("Atlas","EXTRACTED",28))
            con.close()

if __name__=="__main__": unittest.main()
