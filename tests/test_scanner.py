
from repomind.repository.scanner import scan_repository


def test_scanner_finds_supported_files(tmp_path):
    (tmp_path / "app.py").write_text("print('hello')")

    (tmp_path / "frontend").mkdir()
    (tmp_path / "frontend" / "App.jsx").write_text(
        "export default function App() {}"
    )

    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "library.js").write_text(
        "// ignored"
    )

    (tmp_path / ".env").write_text(
        "SECRET_KEY=private"
    )

    files = scan_repository(str(tmp_path))

    assert [str(path) for path in files] == [
    "app.py",
    "frontend\\App.jsx",
    ]
