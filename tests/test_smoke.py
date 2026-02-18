import sys
from importlib.resources import files
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import napari_ortho  # noqa: E402


def test_package_import_smoke():
    assert napari_ortho.__version__


def test_manifest_packaged_smoke():
    assert files("napari_ortho").joinpath("napari.yaml").is_file()
