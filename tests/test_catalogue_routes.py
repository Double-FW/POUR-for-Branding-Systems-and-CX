"""Check the curated README catalogue routes without duplicating canonical outcomes."""
import re
import unittest
from pathlib import Path
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parents[1]
class CatalogueRoutes(unittest.TestCase):
    def test_existing_catalogues_resolve(self):
        text=(ROOT/'README.md').read_text()
        table=text.split('## Read in this order',1)[1].split('The [original essay]',1)[0]
        rows=re.findall(r'^\| \[\d\. ',table,re.M)
        self.assertEqual(5,len(rows))
        targets=re.findall(r'\]\(([^\s)]+)\)',table)
        self.assertEqual(23,len(targets))
        self.assertEqual(len(targets),len(set(targets)))
        for target in targets:
            with self.subTest(target=target):
                path,_,fragment=target.partition('#')
                source=ROOT/unquote(path)
                self.assertTrue(source.is_file())
                if fragment:
                    headings=re.findall(r'^#{1,6} (.+)$',source.read_text(),re.M)
                    anchors={re.sub(r'[^\w\- ]','',x.lower()).replace(' ','-') for x in headings}
                    self.assertIn(fragment,anchors)
    def test_outcome_and_process_identifiers_retained(self):
        text=(ROOT/'Satisfactory_Customer_Experience_Outcomes.md').read_text()
        self.assertEqual([f'SX{i:02}' for i in range(1,10)],re.findall(r'^\| (SX\d+) ',text,re.M))
        text=(ROOT/'Complaints_Recovery_and_Continuous_Improvement.md').read_text()
        self.assertEqual([str(i) for i in range(1,9)],re.findall(r'^\| (\d+)\. ',text,re.M))
if __name__=='__main__': unittest.main()
