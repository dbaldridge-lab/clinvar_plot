
import os
import tempfile
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
import pathlib
spec = importlib.util.spec_from_file_location("import_os", str(pathlib.Path(__file__).parent / "import os.py"))
if spec is None or spec.loader is None:
    raise ImportError("Could not load module 'import os.py'")
import_os = importlib.util.module_from_spec(spec)
spec.loader.exec_module(import_os)
download_file = import_os.download_file

def test_download_file():

    url = "https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/README.txt"
    with tempfile.TemporaryDirectory() as tmpdir:
        out_path = os.path.join(tmpdir, "README.txt")
        download_file(url, out_path)
        assert os.path.exists(out_path), "File was not downloaded."
        with open(out_path, "r") as f:
            content = f.read()
            assert "ClinVar" in content, "Downloaded file content does not match expected."
    print("test_download_file passed.")

if __name__ == "__main__":
    test_download_file()
