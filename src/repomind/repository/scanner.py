
from pathlib import Path


SUPPORTED_EXTENSIONS = {
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".py",
}

IGNORED_DIRECTORIES = {
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    "dist",
    "build",
}

IGNORED_FILES = {
    ".env",
    ".env.local",
    ".env.production",
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
}


def scan_repository(repository_path: str) -> list[Path]:
    root_path = Path(repository_path).resolve()

    if not root_path.exists():
        raise FileNotFoundError(
            f"Repository does not exist: {root_path}"
        )

    if not root_path.is_dir():
        raise NotADirectoryError(
            f"Expected a directory: {root_path}"
        )

    discovered_files = []

    for file_path in root_path.rglob("*"):

        if not file_path.is_file():
            continue

        relative_path = file_path.relative_to(root_path)

        if any(
            part in IGNORED_DIRECTORIES
            for part in relative_path.parts
        ):
            continue

        if file_path.name in IGNORED_FILES:
            continue

        if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        discovered_files.append(relative_path)

    return sorted(discovered_files)
