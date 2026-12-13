"""Cyra -> Pepper rename (2026-12-13): existing volunteers keep their identity."""
import json

from helper import registration


def test_legacy_cyrahelper_folder_is_carried_over(tmp_path, monkeypatch):
    monkeypatch.setenv("APPDATA", str(tmp_path))
    legacy = tmp_path / "CyraHelper"
    legacy.mkdir()
    (legacy / "helper.json").write_text(json.dumps({"body_id": "keep-me"}))

    d = registration.app_dir()

    assert d == tmp_path / "PepperHelper"
    assert not legacy.exists()
    assert json.loads((d / "helper.json").read_text())["body_id"] == "keep-me"


def test_fresh_install_uses_pepperhelper(tmp_path, monkeypatch):
    monkeypatch.setenv("APPDATA", str(tmp_path))
    d = registration.app_dir()
    assert d == tmp_path / "PepperHelper" and d.is_dir()
    assert not (tmp_path / "CyraHelper").exists()


def test_new_folder_wins_when_both_exist(tmp_path, monkeypatch):
    monkeypatch.setenv("APPDATA", str(tmp_path))
    (tmp_path / "CyraHelper").mkdir()
    (tmp_path / "PepperHelper").mkdir()
    assert registration.app_dir() == tmp_path / "PepperHelper"
    assert (tmp_path / "CyraHelper").exists()  # left untouched
