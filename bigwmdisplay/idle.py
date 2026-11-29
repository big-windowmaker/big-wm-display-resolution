# SPDX-License-Identifier: GPL-2.0-or-later
"""Aba Inatividade: quando a tela bloqueia e o que a mantém ligada.

Um arquivo só para as duas sessões, ~/.config/big-wm/idle.conf:

    [Idle]
    LockAfter=600   segundos sem atividade até bloquear (0: nunca)
    Gamepad=true    o controle (joystick) conta como atividade
    Inhibit=true    vídeos e jogos que pedem mantêm a tela ligada
    Fade=true       a tela escurece aos poucos nos 30 s antes de bloquear

Quem lê: o big-wm-idle (pacote big-wm-lockscreen) aplica o tempo ao
protetor de tela e ao DPMS do X11, atende os pedidos dos programas
(org.freedesktop.ScreenSaver) e conta o controle nas duas sessões; o wlmaker
lê o LockAfter pelo ScreenLock.SettingsFile. Os dois releem o arquivo quando
ele muda: gravar já aplica, sem reiniciar nada.
"""

import os
import tempfile

# Tempos oferecidos (segundos); 0 é nunca. Outro valor gravado à mão aparece
# também na lista.
CHOICES = (60, 120, 300, 600, 900, 1200, 1800, 2700, 3600, 7200, 0)
DEFAULTS = {"LockAfter": 600, "Gamepad": True, "Inhibit": True, "Fade": True}
MAX_SECONDS = 2000000  # o big-wm-idle e o wlmaker recusam acima disto

BUS_NAME = "org.freedesktop.ScreenSaver"
BUS_PATH = "/org/freedesktop/ScreenSaver"


def conf_path():
    base = os.environ.get("XDG_CONFIG_HOME") or os.path.expanduser("~/.config")
    return os.path.join(base, "big-wm", "idle.conf")


def _bool(text, default):
    t = text.strip().lower()
    if t in ("true", "1"):
        return True
    if t in ("false", "0"):
        return False
    return default


def load(path=None):
    """Preferências do arquivo; o que falta ou não vale fica no padrão."""
    conf = dict(DEFAULTS)
    try:
        with open(path or conf_path(), encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError):
        return conf
    for line in text.splitlines():
        line = line.strip()
        if "=" not in line or line.startswith(("#", "[")):
            continue
        key, value = line.split("=", 1)
        if key == "LockAfter":
            try:
                n = int(value)
            except ValueError:
                continue
            if 0 <= n < MAX_SECONDS:
                conf["LockAfter"] = n
        elif key in ("Gamepad", "Inhibit", "Fade"):
            conf[key] = _bool(value, DEFAULTS[key])
    return conf


def save(conf, path=None):
    """Grava de uma vez (renomeando por cima): quem vigia o arquivo nunca lê
    um pedaço."""
    path = path or conf_path()
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    lock_after = int(conf.get("LockAfter", DEFAULTS["LockAfter"]))
    if not 0 <= lock_after < MAX_SECONDS:
        raise ValueError("LockAfter fora do intervalo: %d" % lock_after)
    text = "[Idle]\nLockAfter=%d\nGamepad=%s\nInhibit=%s\nFade=%s\n" % (
        lock_after,
        "true" if conf.get("Gamepad", True) else "false",
        "true" if conf.get("Inhibit", True) else "false",
        "true" if conf.get("Fade", True) else "false",
    )
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".idle.conf.")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def choices(current):
    """Os tempos da lista, com o atual incluído se for outro."""
    out = list(CHOICES)
    if current not in out:
        out.insert(len(out) - 1, current)
        out[:-1] = sorted(out[:-1])
    return out


def inhibitors(timeout_ms=700):
    """Pedidos ativos no big-wm-idle: [(programa, motivo)], ou None se ele
    não está rodando (ou o nome é de outro serviço, sem GetInhibitors)."""
    try:
        from gi.repository import Gio, GLib
    except ImportError:
        return None
    try:
        bus = Gio.bus_get_sync(Gio.BusType.SESSION, None)
        r = bus.call_sync(BUS_NAME, BUS_PATH, BUS_NAME, "GetInhibitors", None,
                          GLib.VariantType("(a(sss))"), Gio.DBusCallFlags.NO_AUTO_START,
                          timeout_ms, None)
    except GLib.Error:
        return None
    return [(app, reason) for app, reason, _sender in r.unpack()[0]]
