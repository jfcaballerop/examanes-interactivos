"""Genera un ZIP reproducible por cada skill del proyecto para ChatGPT."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents" / "skills"
OUTPUT = ROOT / "chatgpt-skills"


def main():
    OUTPUT.mkdir(exist_ok=True)
    for manifest in sorted(SKILLS.glob("*/SKILL.md")):
        folder = manifest.parent
        target = OUTPUT / f"{folder.name}.zip"
        temporary = target.with_suffix(".zip.tmp")
        with ZipFile(temporary, "w") as archive:
            for path in sorted(folder.rglob("*")):
                if path.is_file() and not path.is_symlink():
                    info = ZipInfo(path.relative_to(SKILLS).as_posix())
                    info.external_attr = (path.stat().st_mode & 0xFFFF) << 16
                    archive.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED)
        temporary.replace(target)
        print(target.relative_to(ROOT))


if __name__ == "__main__":
    main()
