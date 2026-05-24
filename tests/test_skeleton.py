from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_skeleton_entrypoints_exist() -> None:
    assert (ROOT / "app.py").is_file()
    assert (ROOT / "requirements.txt").is_file()
    assert (ROOT / "config.example.json").is_file()


def test_locked_package_directories_exist() -> None:
    for directory in ("gui", "gui/widgets", "core", "scripts", "tests"):
        assert (ROOT / directory).is_dir()


def test_locked_core_modules_exist() -> None:
    for module in (
        "wsl_runner.py",
        "path_utils.py",
        "project_state.py",
        "tool_config.py",
        "rkfw.py",
        "rkaf.py",
        "super_image.py",
        "ext4_image.py",
        "diff_scanner.py",
        "avb.py",
        "verifier.py",
        "logger.py",
    ):
        assert (ROOT / "core" / module).is_file()
