"""Install the Shiina Mahiru V2 pet into the current user's Codex directory."""

from __future__ import annotations

import json
import shutil
from pathlib import Path


PET_ID = "shiina-mahiru"
EXPECTED_SIZE = 1536, 2288


def read_webp_canvas_size(path: Path) -> tuple[int, int]:
    """Read VP8X or lossless VP8L dimensions using only the standard library."""
    data = path.read_bytes()[:30]
    if len(data) < 25 or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise ValueError("spritesheet.webp 不是有效的 WebP 文件")
    chunk = data[12:16]
    if chunk == b"VP8X":
        return 1 + int.from_bytes(data[24:27], "little"), 1 + int.from_bytes(data[27:30], "little")
    if chunk == b"VP8L" and data[20] == 0x2F:
        bits = int.from_bytes(data[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    raise ValueError("图集必须使用 VP8X 或 VP8L WebP 格式")


def validate_package(source_dir: Path) -> None:
    manifest_path = source_dir / "pet.json"
    spritesheet_path = source_dir / "spritesheet.webp"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("id") != PET_ID:
        raise ValueError("pet.json 中的宠物 ID 不正确")
    if manifest.get("spriteVersionNumber") != 2:
        raise ValueError("该宠物必须使用 Codex Sprite V2")
    if read_webp_canvas_size(spritesheet_path) != EXPECTED_SIZE:
        raise ValueError("动画图集尺寸必须为 1536×2288")


def install() -> Path:
    source_dir = Path(__file__).resolve().parent
    validate_package(source_dir)
    destination = Path.home() / ".codex" / "pets" / PET_ID
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source_dir / "pet.json", destination / "pet.json")
    shutil.copy2(source_dir / "spritesheet.webp", destination / "spritesheet.webp")
    return destination


if __name__ == "__main__":
    installed_path = install()
    print(f"椎名真昼已安装到：{installed_path}")
    print("请在 Codex 的宠物设置中刷新列表并选择‘椎名真昼’。")
