from pathlib import Path


def test_required_project_files_exist():
    root = Path(__file__).parents[1]
    assert (root / "README.md").exists()
    assert (root / "docs" / "data_dictionary.md").exists()
    assert (root / "data" / "sources.csv").exists()
