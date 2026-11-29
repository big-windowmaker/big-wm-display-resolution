# SPDX-License-Identifier: GPL-2.0-or-later
"""Aba Inatividade: desligar o monitor, bloquear a tela, suspender o
computador, escurecer a tela antes e o que mantém a tela ligada.

Um arquivo só para as duas sessões, ~/.config/big-wm/idle.conf (segundos sem
atividade; 0 é nunca):

    [Idle]
    LockAfter=600       bloquear a tela
    ScreenOff=600       desligar o monitor, só no X11 (sem a chave: o mesmo do
                        bloqueio; no Wayland um monitor desligado some, como
                        desconectado, e ele fica ligado)
    SuspendAfter=0      suspender o computador
    Fade=true           escurecer a tela aos poucos antes do primeiro evento
    FadeSeconds=30      por quanto tempo
    LockOnSuspend=true  bloquear a tela ao suspender (tampa, menu, botão)
    Gamepad=true        o controle (joystick) conta como atividade
    Inhibit=true        vídeos e jogos que pedem mantêm a tela ligada

Quem lê: o big-wm-idle (pacote big-wm-lockscreen) cuida do escurecimento,
da suspensão e, no X11, do monitor e do bloqueio; atende os pedidos dos
programas (org.freedesktop.ScreenSaver) e conta o controle nas duas sessões.
O wlmaker lê o LockAfter pelo ScreenLock.SettingsFile; o big-wm-lock, o
LockOnSuspend. Todos releem o arquivo quando ele muda: gravar já aplica, sem
reiniciar nada.
"""

import os
import tempfile

# Tempos oferecidos (segundos); 0 é nunca. Outro valor gravado à mão aparece
# também na lista.
CHOICES = (60, 120, 300, 600, 900, 1200, 1800, 2700, 3600, 7200, 0)
SUSPEND_CHOICES = (300, 600, 900, 1200, 1800, 2700, 3600, 7200, 0)
FADE_CHOICES = (10, 15, 30, 60)
FADE_MIN, FADE_MAX = 5, 120  # o big-wm-idle recusa fora disto
DEFAULTS = {"LockAfter": 600, "ScreenOff": 600, "SuspendAfter": 0, "Fade": True, "FadeSeconds": 30,
            "LockOnSuspend": True, "Gamepad": True, "Inhibit": True}
SECONDS_KEYS = ("LockAfter", "ScreenOff", "SuspendAfter")
BOOL_KEYS = ("Fade", "LockOnSuspend", "Gamepad", "Inhibit")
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
    """Preferências do arquivo; o que falta ou não vale fica no padrão (o
    monitor, sem a chave, desliga junto com o bloqueio, como antes)."""
    conf = dict(DEFAULTS)
    screen_off = None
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
        if key in SECONDS_KEYS or key == "FadeSeconds":
            try:
                n = int(value)
            except ValueError:
                continue
            if key == "FadeSeconds":
                if FADE_MIN <= n <= FADE_MAX:
                    conf[key] = n
            elif 0 <= n < MAX_SECONDS:
                if key == "ScreenOff":
                    screen_off = n
                else:
                    conf[key] = n
        elif key in BOOL_KEYS:
            conf[key] = _bool(value, DEFAULTS[key])
    conf["ScreenOff"] = conf["LockAfter"] if screen_off is None else screen_off
    return conf


def save(conf, path=None):
    """Grava de uma vez (renomeando por cima): quem vigia o arquivo nunca lê
    um pedaço."""
    path = path or conf_path()
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    full = dict(DEFAULTS)
    full.update(conf)
    for key in SECONDS_KEYS:
        n = int(full[key])
        if not 0 <= n < MAX_SECONDS:
            raise ValueError("%s fora do intervalo: %d" % (key, n))
        full[key] = n
    fade = int(full["FadeSeconds"])
    if not FADE_MIN <= fade <= FADE_MAX:
        raise ValueError("FadeSeconds fora do intervalo: %d" % fade)
    lines = ["[Idle]"]
    lines += ["%s=%d" % (key, full[key]) for key in SECONDS_KEYS]
    lines.append("FadeSeconds=%d" % fade)
    lines += ["%s=%s" % (key, "true" if full[key] else "false") for key in BOOL_KEYS]
    text = "\n".join(lines) + "\n"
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


def choices(current, base=CHOICES):
    """Os tempos da lista, com o atual incluído se for outro ("Nunca", o 0,
    fica no fim)."""
    out = sorted(set(base) | {current}, key=lambda n: (n == 0, n))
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


def can_suspend(timeout_ms=700):
    """O logind deixa este usuário suspender ("yes" ou "challenge")? None se
    não deu para perguntar."""
    try:
        from gi.repository import Gio, GLib
    except ImportError:
        return None
    try:
        bus = Gio.bus_get_sync(Gio.BusType.SYSTEM, None)
        r = bus.call_sync("org.freedesktop.login1", "/org/freedesktop/login1", "org.freedesktop.login1.Manager",
                          "CanSuspend", None, GLib.VariantType("(s)"), Gio.DBusCallFlags.NONE, timeout_ms, None)
    except GLib.Error:
        return None
    return r.unpack()[0] in ("yes", "challenge")
