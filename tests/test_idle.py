# SPDX-License-Identifier: GPL-2.0-or-later
"""Aba Inatividade: o idle.conf lido pelo big-wm-idle e pelo wlmaker."""

import os

import pytest

from bigwmdisplay import idle


D = dict(idle.DEFAULTS)


def conf(**kw):
    out = dict(D)
    out.update(kw)
    return out


def test_defaults_without_file(tmp_path):
    assert idle.load(str(tmp_path / "nada.conf")) == D
    # O monitor desliga junto com o bloqueio; nada de suspender sozinho.
    assert D["ScreenOff"] == D["LockAfter"] == 600 and D["SuspendAfter"] == 0


def test_round_trip(tmp_path):
    path = str(tmp_path / "big-wm" / "idle.conf")
    c = conf(LockAfter=1800, ScreenOff=300, SuspendAfter=3600, Fade=False, FadeSeconds=15, LockOnSuspend=False,
             Gamepad=False)
    idle.save(c, path)
    # O formato que o big-wm-idle, o wlmaker (LockAfter=) e o big-wm-lock
    # (LockOnSuspend=) leem.
    with open(path, encoding="utf-8") as f:
        assert f.read() == ("[Idle]\nLockAfter=1800\nScreenOff=300\nSuspendAfter=3600\nFadeSeconds=15\n"
                            "Fade=false\nLockOnSuspend=false\nGamepad=false\nInhibit=true\n")
    assert idle.load(path) == c
    # Sem sobras do arquivo temporário (gravação renomeando por cima).
    assert os.listdir(os.path.dirname(path)) == ["idle.conf"]


def test_never(tmp_path):
    path = str(tmp_path / "idle.conf")
    idle.save(conf(LockAfter=0, ScreenOff=0), path)
    c = idle.load(path)
    assert c["LockAfter"] == 0 and c["ScreenOff"] == 0


def test_file_from_before_screen_off(tmp_path):
    # O arquivo da versão anterior (sem ScreenOff): o monitor desliga junto
    # com o bloqueio, e "nunca bloquear" deixa o monitor ligado, como era.
    path = tmp_path / "idle.conf"
    path.write_text("[Idle]\nLockAfter=0\nGamepad=true\nInhibit=true\nFade=true\n")
    assert idle.load(str(path))["ScreenOff"] == 0
    path.write_text("[Idle]\nLockAfter=1200\n")
    assert idle.load(str(path))["ScreenOff"] == 1200


@pytest.mark.parametrize("text, expected", [
    ("LockAfter=-5\nGamepad=talvez\n", conf()),
    ("LockAfter=abc\nInhibit=0\n", conf(Inhibit=False)),
    ("LockAfter=99999999\n", conf()),
    ("# LockAfter=60\n[Idle]\n LockAfter = 60\n", conf()),
    ("Fade=0\nLockOnSuspend=FALSE\n", conf(Fade=False, LockOnSuspend=False)),
    ("FadeSeconds=3\nSuspendAfter=-1\n", conf()),
    ("FadeSeconds=60\nSuspendAfter=900\nScreenOff=0\n", conf(FadeSeconds=60, SuspendAfter=900, ScreenOff=0)),
    ("LockAfter=120\r\nGamepad=FALSE\r\n", conf(LockAfter=120, ScreenOff=120, Gamepad=False)),
])
def test_bad_or_odd_values(tmp_path, text, expected):
    path = tmp_path / "idle.conf"
    path.write_bytes(text.encode())
    assert idle.load(str(path)) == expected


@pytest.mark.parametrize("bad", [{"LockAfter": -1}, {"ScreenOff": -1}, {"SuspendAfter": 2000000},
                                 {"FadeSeconds": 2}, {"FadeSeconds": 600}])
def test_save_refuses_out_of_range(tmp_path, bad):
    with pytest.raises(ValueError):
        idle.save(bad, str(tmp_path / "idle.conf"))
    assert not (tmp_path / "idle.conf").exists()


def test_choices_keep_a_hand_written_value():
    assert idle.choices(600) == list(idle.CHOICES)
    c = idle.choices(1500)
    assert 1500 in c and c[-1] == 0 and c[:-1] == sorted(c[:-1])
    assert idle.choices(30, idle.FADE_CHOICES) == list(idle.FADE_CHOICES)
    assert idle.choices(90, idle.FADE_CHOICES) == [10, 15, 30, 60, 90]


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


def test_can_suspend_without_bus(monkeypatch):
    from gi.repository import Gio, GLib

    def no_bus(*_a):
        raise GLib.Error("sem barramento")
    monkeypatch.setattr(Gio, "bus_get_sync", no_bus)
    assert idle.can_suspend(timeout_ms=200) is None


def test_save_error_stays_until_a_save_works(monkeypatch, tmp_path):
    """Uma gravação que falhou continua avisada (Atualizar, voltar à aba) até
    uma dar certo: o que está na tela não está valendo."""
    from bigwmdisplay import ui

    class Combo:
        def __init__(self, v):
            self.v = v

        def get_active_id(self):
            return str(self.v)

        def set_sensitive(self, _s):
            pass

    class Check:
        def __init__(self, v):
            self.v = v

        def get_active(self):
            return self.v

        def set_sensitive(self, _s):
            pass

    class Label:
        text = ""

        def set_text(self, t):
            self.text = t

    w = ui.MainWindow.__new__(ui.MainWindow)
    w.idle_conf = dict(D)
    w._idle_loading = False
    w._idle_save_error = None
    w.combo_screen_off, w.idle_combo = Combo(60), Combo(60)
    w.combo_suspend, w.combo_fade = Combo(0), Combo(30)
    w.chk_fade, w.chk_lock_suspend = Check(True), Check(True)
    w.chk_inhibit, w.chk_gamepad = Check(True), Check(True)
    w.idle_status = Label()
    monkeypatch.setattr(idle, "inhibitors", lambda: [])
    monkeypatch.setattr(idle, "conf_path", lambda: str(tmp_path / "idle.conf"))

    def refuse(_conf):
        raise OSError("somente leitura")

    monkeypatch.setattr(idle, "save", refuse)
    ui.MainWindow._on_idle_changed(w)
    assert "somente leitura" in w.idle_status.text
    assert w.idle_conf == D
    ui.MainWindow._refresh_idle_status(w)
    assert "somente leitura" in w.idle_status.text

    saved = []
    monkeypatch.setattr(idle, "save", saved.append)
    ui.MainWindow._on_idle_changed(w)
    assert saved and saved[0]["LockAfter"] == 60
    assert "somente leitura" not in w.idle_status.text
    assert w.idle_conf["LockAfter"] == 60
