import tempfile
import unittest
import zipfile
from pathlib import Path
from india_aqi.preprocess import build_csv

class ArchiveTests(unittest.TestCase):
    def test_repeat_run_is_identical(self):
        fixture = Path(__file__).parent/'test'/'input.csv'
        with tempfile.TemporaryDirectory() as d:
            archive = Path(d)/'source.zip'
            output = Path(d)/'result.csv'
            with zipfile.ZipFile(archive,'w') as z:
                z.write(fixture,'nested/Table1.csv')
            build_csv(archive,output)
            initial = output.read_bytes()
            build_csv(archive,output)
            self.assertEqual(initial,output.read_bytes())
    def test_empty_archive_preserves_output(self):
        with tempfile.TemporaryDirectory() as d:
            archive = Path(d)/'empty.zip'
            output = Path(d)/'result.csv'
            output.write_text('existing')
            with zipfile.ZipFile(archive,'w'):
                pass
            with self.assertRaises(ValueError):
                build_csv(archive,output)
            self.assertEqual(output.read_text(),'existing')
