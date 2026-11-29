# SPDX-License-Identifier: GPL-2.0-or-later
"""Aba Inatividade: o idle.conf lido pelo big-wm-idle e pelo wlmaker."""

import os

import pytest

from bigwmdisplay import idle


def test_defaults_without_file(tmp_path):
    assert idle.load(str(tmp_path / "nada.conf")) == {"LockAfter": 600, "Gamepad": True, "Inhibit": True, "Fade": True}


def test_round_trip(tmp_path):
    path = str(tmp_path / "big-wm" / "idle.conf")
    idle.save({"LockAfter": 1800, "Gamepad": False, "Inhibit": True, "Fade": False}, path)
    # O formato que o big-wm-idle e o wlmaker (LockAfter=) leem.
    with open(path, encoding="utf-8") as f:
        assert f.read() == "[Idle]\nLockAfter=1800\nGamepad=false\nInhibit=true\nFade=false\n"
    assert idle.load(path) == {"LockAfter": 1800, "Gamepad": False, "Inhibit": True, "Fade": False}
    # Sem sobras do arquivo temporário (gravação renomeando por cima).
    assert os.listdir(os.path.dirname(path)) == ["idle.conf"]


def test_never(tmp_path):
    path = str(tmp_path / "idle.conf")
    idle.save({"LockAfter": 0, "Gamepad": True, "Inhibit": False, "Fade": True}, path)
    assert idle.load(path)["LockAfter"] == 0


@pytest.mark.parametrize("text, expected", [
    ("LockAfter=-5\nGamepad=talvez\n", {"LockAfter": 600, "Gamepad": True, "Inhibit": True, "Fade": True}),
    ("LockAfter=abc\nInhibit=0\n", {"LockAfter": 600, "Gamepad": True, "Inhibit": False, "Fade": True}),
    ("LockAfter=99999999\n", {"LockAfter": 600, "Gamepad": True, "Inhibit": True, "Fade": True}),
    ("# LockAfter=60\n[Idle]\n LockAfter = 60\n", {"LockAfter": 600, "Gamepad": True, "Inhibit": True, "Fade": True}),
    ("Fade=0\n", {"LockAfter": 600, "Gamepad": True, "Inhibit": True, "Fade": False}),
    ("LockAfter=120\r\nGamepad=FALSE\r\n", {"LockAfter": 120, "Gamepad": False, "Inhibit": True, "Fade": True}),
])
def test_bad_or_odd_values(tmp_path, text, expected):
    path = tmp_path / "idle.conf"
    path.write_bytes(text.encode())
    assert idle.load(str(path)) == expected


def test_save_refuses_out_of_range(tmp_path):
    with pytest.raises(ValueError):
        idle.save({"LockAfter": -1}, str(tmp_path / "idle.conf"))
    assert not (tmp_path / "idle.conf").exists()


def test_choices_keep_a_hand_written_value():
    assert idle.choices(600) == list(idle.CHOICES)
    c = idle.choices(1500)
    assert 1500 in c and c[-1] == 0 and c[:-1] == sorted(c[:-1])


def test_conf_path_follows_xdg(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    assert idle.conf_path() == str(tmp_path / "big-wm" / "idle.conf")


def test_inhibitors_without_service(monkeypatch):
    # Sem barramento: o serviço "não está rodando", sem exceção. (Trocar o
    # DBUS_SESSION_BUS_ADDRESS não basta: o Gio guarda a conexão da sessão
    # já aberta no processo, e um big-wm-idle de verdade responderia.)
    from gi.repository import Gio, GLib

    def no_bus(*_a):
        raise GLib.Error("sem barramento")
    monkeypatch.setattr(Gio, "bus_get_sync", no_bus)
    assert idle.inhibitors(timeout_ms=200) is None
