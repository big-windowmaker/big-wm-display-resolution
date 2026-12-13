#!/usr/bin/python3
# SPDX-License-Identifier: GPL-2.0-or-later
# Gera po/pt_BR.po a partir do .pot e das traduções abaixo (make po).
import ast
import sys

T = {
 "About": "Sobre",
 "Display Resolution": "Monitores",
 "Monitors of the Big WindowMaker sessions: resolution, layout, profiles and a safe way back, on X11 and Wayland.": "Monitores das sessões do Big WindowMaker: resolução, disposição, perfis e volta segura, no X11 e no Wayland.",
 "Repository on GitHub": "Repositório no GitHub",
 "Applied. Keep the new configuration, or it goes back to the previous one.": "Aplicado. Mantenha a nova configuração, ou ela volta à anterior.",
 "Maintainers of Big WindowMaker": "Mantenedores do Big WindowMaker",
 "Special thanks": "Agradecimentos especiais",
 "The monitors were reconfigured by another program; your changes were kept and not applied yet.": "Os monitores foram reconfigurados por outro programa; as suas alterações continuam aqui, ainda não aplicadas.",
 "The connected monitors changed (%d now); the window was updated and the changes not applied were discarded.": "Os monitores conectados mudaram (agora %d); a janela foi atualizada e as alterações não aplicadas foram descartadas.",
 "The connected monitors changed (%d now); the window was updated.": "Os monitores conectados mudaram (agora %d); a janela foi atualizada.",
 "Landscape": "Paisagem",
 "Portrait (rotated left)": "Retrato (girado à esquerda)",
 "Landscape (upside down)": "Paisagem (de cabeça para baixo)",
 "Portrait (rotated right)": "Retrato (girado à direita)",
 "At least one monitor must stay on.": "Pelo menos um monitor precisa ficar ligado.",
 "%(name)s has no resolution.": "%(name)s está sem resolução.",
 "%(name)s does not announce the mode %(mode)s.": "%(name)s não anuncia o modo %(mode)s.",
 "%(name)s does not support this orientation.": "%(name)s não aceita esta orientação.",
 "%(name)s: per-monitor scale does not exist on X11.": "%(name)s: o X11 não tem escala por monitor.",
 "%(name)s: the scale must be between 1 and 3.": "%(name)s: a escala precisa ficar entre 1 e 3.",
 "%(name)s mirrors a monitor that is off or is itself a mirror.": "%(name)s espelha um monitor desligado ou que já é um espelho.",
 "%(name)s and %(source)s need the same resolution to mirror.": "%(name)s e %(source)s precisam da mesma resolução para espelhar.",
 "%(a)s and %(b)s overlap.": "%(a)s e %(b)s estão sobrepostos.",
 "The monitors must touch each other: there is a gap between them.": "Os monitores precisam se encostar: há um vão entre eles.",
 "Negative positions are not allowed.": "Posições negativas não são permitidas.",
 "The arrangement (%(w)dx%(h)d) exceeds the maximum screen size (%(mw)dx%(mh)d).": "A disposição (%(w)dx%(h)d) ultrapassa o tamanho máximo da tela (%(mw)dx%(mh)d).",
 "Only one monitor can be the primary one.": "Só um monitor pode ser o principal.",
 "%.2f Hz": "%.2f Hz",
 "unknown": "desconhecido",
 "recommended": "recomendada",
 "Could not read the monitors: %s": "Não foi possível ler os monitores: %s",
 "Profile:": "Perfil:",
 "Save as…": "Salvar como…",
 "Rename…": "Renomear…",
 "Delete": "Excluir",
 "Identify": "Identificar",
 "Shows the name of each monitor on its screen": "Mostra o nome de cada monitor na própria tela",
 "Side by side": "Lado a lado",
 "Arranges the monitors in a row, left to right, aligned at the top": "Põe os monitores em fila, da esquerda para a direita, alinhados no topo",
 "Defaults": "Padrão",
 "All monitors on, at their native resolution, side by side": "Todos os monitores ligados, na resolução nativa, lado a lado",
 "Monitor": "Monitor",
 "Monitor:": "Monitor:",
 "On": "Ligado",
 "Primary monitor": "Monitor principal",
 "Use:": "Uso:",
 "Resolution:": "Resolução:",
 "Refresh rate:": "Frequência:",
 "Scale:": "Escala:",
 "Mirror image (reflect)": "Imagem espelhada (reflexo)",
 "Orientation:": "Orientação:",
 "Position:": "Posição:",
 "Variable refresh rate (VRR / Adaptive Sync)": "Taxa de atualização variável (VRR / Adaptive Sync)",
 "VRR:": "VRR:",
 "HDR:": "HDR:",
 "Information": "Informações",
 "EDID": "EDID",
 "Reset": "Redefinir",
 "Discards the changes not yet applied": "Descarta as mudanças ainda não aplicadas",
 "Close": "Fechar",
 "Apply": "Aplicar",
 "Current configuration": "Configuração atual",
 "Defaults (all on, side by side)": "Padrão (todos ligados, lado a lado)",
 "Saved automatically": "Salvo automaticamente",
 "On Wayland, wlmaker has no configurable primary monitor: the first one in the arrangement holds the Dock.": "No Wayland, o wlmaker não tem monitor principal configurável: o primeiro da disposição fica com o Dock.",
 "Panels, the Dock and new windows prefer this monitor": "Painéis, o Dock e as janelas novas preferem este monitor",
 "Extend the desktop": "Estender a área de trabalho",
 "Mirror %s": "Espelhar %s",
 "Fractional scales reach applications that support fractional-scale; the others are drawn at 1× and enlarged.": "As escalas fracionárias chegam aos aplicativos com suporte a fractional-scale; os outros são desenhados em 1× e ampliados.",
 "X11 has no per-monitor scale (xrandr --scale only stretches the picture). Use the GTK/Qt scale for larger text.": "O X11 não tem escala por monitor (o xrandr --scale só estica a imagem). Para texto maior, use a escala do GTK/Qt.",
 "This monitor's driver does not offer reflection": "O driver deste monitor não oferece reflexo",
 "The EDID declares %d–%d Hz.": "O EDID declara %d–%d Hz.",
 "FreeSync block present.": "Bloco FreeSync presente.",
 "The driver does not report whether this output supports VRR (no vrr_capable property).": "O driver não informa se esta saída aceita VRR (sem a propriedade vrr_capable).",
 "The driver reports this output as VRR capable.": "O driver informa que esta saída aceita VRR.",
 "The driver reports this output as not VRR capable.": "O driver informa que esta saída não aceita VRR.",
 "On X11 VRR is a driver option (Option \"VariableRefresh\" in xorg.conf), not a per-monitor setting.": "No X11, o VRR é opção do driver (Option \"VariableRefresh\" no xorg.conf), não uma configuração por monitor.",
 "The compositor does not report adaptive sync (output management older than version 4).": "O compositor não informa a taxa variável (gerenciamento de saídas anterior à versão 4).",
 "off": "desligado",
 "The monitor declares HDR (%s).": "O monitor declara HDR (%s).",
 "The monitor does not declare HDR in its EDID.": "O monitor não declara HDR no EDID.",
 "No EDID: HDR capability unknown.": "Sem EDID: suporte a HDR desconhecido.",
 "X11 has no HDR output.": "O X11 não tem saída HDR.",
 "wlmaker does not drive HDR outputs, and output management has no HDR setting: there is nothing to turn on here.": "O wlmaker não controla saídas HDR e o gerenciamento de saídas não tem configuração de HDR: não há nada para ligar aqui.",
 "Manufacturer": "Fabricante",
 "Model": "Modelo",
 "Serial": "Número de série",
 "not informed": "não informado",
 "Connector": "Conector",
 "Native": "Nativa",
 "Current": "Atual",
 "Size": "Tamanho",
 "%d × %d mm (%.1f″)": "%d × %d mm (%.1f″)",
 "Year": "Ano",
 "EDID (%d bytes)": "EDID (%d bytes)",
 "EDID: not available": "EDID: indisponível",
 "This profile no longer fits these monitors (a mode it uses is not announced any more).": "Este perfil não serve mais para estes monitores (um modo que ele usa não é mais anunciado).",
 "Cancel": "Cancelar",
 "OK": "OK",
 "Profile name:": "Nome do perfil:",
 "Save profile": "Salvar perfil",
 "Rename profile": "Renomear perfil",
 "Delete the profile \"%s\"?": "Excluir o perfil \"%s\"?",
 "saved automatically": "salvo automaticamente",
 "The configuration was refused in the test: %s": "A configuração foi recusada no teste: %s",
 "Could not start the revert guard, nothing was changed: %s": "Não foi possível iniciar o vigia da reversão; nada foi mudado: %s",
 "Applying failed (%s); the previous configuration is back.": "Não foi possível aplicar (%s); a configuração anterior voltou.",
 "Revert": "Reverter",
 "Keep": "Manter",
 "The confirmation came too late; the previous configuration was restored.": "A confirmação chegou tarde demais; a configuração anterior foi restaurada.",
 "Configuration kept and saved for this set of monitors.": "Configuração mantida e salva para este conjunto de monitores.",
 "Could not restore the previous configuration automatically.": "Não foi possível restaurar a configuração anterior automaticamente.",
 "The previous configuration was restored.": "A configuração anterior foi restaurada.",
 "Off:": "Desligados:",
 "primary": "principal",
 "mirrors %s": "espelha %s",
 "Drag to place; arrows move 1 pixel (Shift: 10)": "Arraste para posicionar; as setas movem 1 pixel (Shift: 10)",
 "%s at %d, %d": "%s em %d, %d",
 # Resumo do layout (--show e registros).
 "%s: off": "%s: desligado",
 "mirroring %s": "espelhando %s",
 "%(name)s: %(w)dx%(h)d@%(hz).2f at %(x)d,%(y)d%(extra)s": "%(name)s: %(w)dx%(h)d@%(hz).2f em %(x)d,%(y)d%(extra)s",
 # Plurais: (forma 0, forma 1) pela regra (n > 1).
 "Changes not applied yet. Apply asks for confirmation and goes back to the previous configuration after %d second without an answer.": ("Mudanças ainda não aplicadas. Aplicar pede confirmação e volta à configuração anterior depois de %d segundo sem resposta.",
  "Mudanças ainda não aplicadas. Aplicar pede confirmação e volta à configuração anterior depois de %d segundos sem resposta."),
 "%d monitor connected. No saved configuration for this monitor yet: the one you keep is restored at login and when it is plugged in.": ("%d monitor conectado. Ainda não há configuração salva para este monitor: a que você mantiver volta no login e quando ele for conectado.",
  "%d monitores conectados. Ainda não há configuração salva para este conjunto de monitores: a que você mantiver volta no login e quando eles forem conectados."),
 "%d monitor connected. This configuration is restored at login and whenever this same monitor is connected.": ("%d monitor conectado. Esta configuração volta no login e sempre que este mesmo monitor for conectado.",
  "%d monitores conectados. Esta configuração volta no login e sempre que este mesmo conjunto de monitores for conectado."),
 "Adaptive sync is on and cannot be changed: the compositor refused the change in a test of this output.": "A taxa variável está ligada e não pode ser alterada: o compositor recusou a alteração num teste desta saída.",
 "Adaptive sync is off and cannot be changed: the compositor refused the change in a test of this output.": "A taxa variável está desligada e não pode ser alterada: o compositor recusou a alteração num teste desta saída.",
 "Keep these display settings?": "Manter estas configurações de monitores?",
 "Reverting to the previous configuration in %d second.": ("Voltando à configuração anterior em %d segundo.",
  "Voltando à configuração anterior em %d segundos."),
 "Usage: big-wm-display-resolution [OPTION]\n\nMonitors of the X11 (Window Maker) and Wayland (wlmaker) sessions.\n\n  (none)                 open the window (or raise the open one)\n  --restore              at login: apply the profile of the connected set\n                         of monitors (no window)\n  --hotplug              the same, run by the watcher when a monitor\n                         is plugged in or out\n  --watch                hotplug watcher (replaces this process with\n                         big-wm-display-helper)\n  --show                 what is connected and the profile that applies\n  --profiles             list the profiles\n  --apply-profile NAME   apply a profile (no confirmation)\n  --version              show the version\n": "Uso: big-wm-display-resolution [OPÇÃO]\n\nMonitores das sessões X11 (Window Maker) e Wayland (wlmaker).\n\n  (nenhuma)              abre a janela (ou traz a que já está aberta)\n  --restore              no login: aplica o perfil do conjunto de\n                         monitores conectado (sem janela)\n  --hotplug              o mesmo, chamado pelo vigia quando um monitor\n                         é conectado ou desconectado\n  --watch                vigia de conexão de monitores (troca este\n                         processo pelo big-wm-display-helper)\n  --show                 o que está conectado e o perfil que vale\n  --profiles             lista os perfis\n  --apply-profile NOME   aplica um perfil (sem confirmação)\n  --version              mostra a versão\n",
 "session: %s": "sessão: %s",
 "profile: none for this set of monitors": "perfil: nenhum para este conjunto de monitores",
 "automatic": "automático",
 "profile: %s": "perfil: %s",
 "%d monitor": ("%d monitor",
  "%d monitores"),
 "the profile is not for this set of monitors": "o perfil não é deste conjunto de monitores",
 "invalid profile: %s": "perfil inválido: %s",
 "profile not found: %s": "perfil não encontrado: %s",
 "Never": "Nunca",
 "%d hour": ("%d hora",
  "%d horas"),
 "%d minute": ("%d minuto",
  "%d minutos"),
 "default": "padrão",
 "%d second": ("%d segundo",
  "%d segundos"),
 "Monitors": "Monitores",
 "Inactivity": "Inatividade",
 "When the computer is not in use": "Quando o computador não está em uso",
 "Turn the monitor off after:": "Desligar o monitor após:",
 "The monitor turns off; moving the mouse or typing turns it back on.": "O monitor desliga; mexer o mouse ou digitar o liga de novo.",
 "Lock the screen after:": "Bloquear a tela após:",
 "The session locks and asks for the password, before or after the monitor turns off.": "A sessão bloqueia e pede a senha, antes ou depois de o monitor desligar.",
 "Suspend the computer after:": "Suspender o computador após:",
 "The computer sleeps (the same as Suspend in the menu); a key or the power button wakes it up.": "O computador dorme (o mesmo que Suspender no menu); uma tecla ou o botão de energia o acorda.",
 "This computer cannot suspend (or the system does not allow it).": "Este computador não pode suspender (ou o sistema não permite).",
 "Dim the screen gradually before, for": "Escurecer a tela aos poucos antes, por",
 "A warning before the first of the three: the screen dims little by little and moving the mouse, typing or using the gamepad brings the brightness back at once.": "Um aviso antes do primeiro dos três: a tela escurece aos poucos e mexer o mouse, digitar ou usar o controle traz o brilho de volta na hora.",
 "Lock the screen when the computer suspends": "Bloquear a tela quando o computador suspender",
 "By the menu, by closing the lid, by the power button or after the time above: on waking up, the password is asked for.": "Pelo menu, ao fechar a tampa, pelo botão de energia ou depois do tempo acima: ao acordar, a senha é pedida.",
 "Time without using the keyboard, the mouse or the gamepad. Applies at once, in both sessions.": "Tempo sem usar o teclado, o mouse ou o controle. Vale na hora, nas duas sessões.",
 "The monitor turns off and the screen locks after 10 minutes, dimming first; no automatic suspend; videos, games and the gamepad keep the screen on": "O monitor desliga e a tela bloqueia após 10 minutos, escurecendo antes; sem suspender sozinho; vídeos, jogos e o controle mantêm a tela ligada",
 "Applies to the X11 session. On Wayland the monitor stays on: the compositor treats a monitor turned off as unplugged.": "Vale na sessão X11. No Wayland o monitor fica ligado: o compositor trata um monitor desligado como desconectado.",
 "Keep the screen on": "Manter a tela ligada",
 "While a video or a game asks for it": "Enquanto um vídeo ou um jogo pedir",
 "Programs such as Steam, games, Firefox, Chromium, VLC and mpv ask the session to keep the screen on while they play (org.freedesktop.ScreenSaver). The request ends when the program stops or closes.": "Programas como a Steam, jogos, Firefox, Chromium, VLC e mpv pedem à sessão para manter a tela ligada enquanto reproduzem (org.freedesktop.ScreenSaver). O pedido acaba quando o programa para ou fecha.",
 "Using a gamepad (joystick) counts as activity": "Usar o controle (joystick) conta como atividade",
 "A button, the D-pad, a stick or a trigger keeps the screen on for 30 seconds, for games played in a window and emulators. The gamepad is only read, never grabbed: the game keeps working as usual.": "Um botão, o direcional, um analógico ou um gatilho mantém a tela ligada por 30 segundos, para jogos em janela e emuladores. O controle só é lido, nunca capturado: o jogo continua funcionando normalmente.",
 "When the video stops or the gamepad rests, the time above starts counting from zero: the screen does not lock right away.": "Quando o vídeo para ou o controle fica parado, o tempo acima começa a contar do zero: a tela não bloqueia na hora.",
 "Now": "Agora",
 "Refresh": "Atualizar",
 "Could not save %(file)s: %(error)s": "Não foi possível gravar %(file)s: %(error)s",
 "The inactivity service (big-wm-idle) is not running in this session: the lock time applies on Wayland, but videos, games and the gamepad only keep the screen on after the next login.": "O serviço de inatividade (big-wm-idle) não está rodando nesta sessão: o tempo do bloqueio vale no Wayland, mas vídeos, jogos e o controle só mantêm a tela ligada depois do próximo login.",
 "Requests from programs are ignored (option above turned off).": "Os pedidos dos programas são ignorados (opção acima desligada).",
 "No program is asking to keep the screen on.": "Nenhum programa está pedindo para manter a tela ligada.",
 "Keeping the screen on for: %s": "Mantendo a tela ligada para: %s",
}


def entries(pot):
    """(msgid, msgid_plural ou None, comentários) de cada entrada do .pot."""
    cur, key, out, comments = {}, None, [], []
    for line in open(pot, encoding="utf-8"):
        line = line.rstrip("\n")
        if line.startswith("msgid "):
            cur, key = {"id": [ast.literal_eval(line[6:])]}, "id"
        elif line.startswith("msgid_plural "):
            cur["plural"], key = [ast.literal_eval(line[13:])], "plural"
        elif line.startswith("msgstr"):
            if key in ("id", "plural"):
                out.append(("".join(cur["id"]), "".join(cur["plural"]) if "plural" in cur else None, comments))
                comments = []
            key = "str"
        elif line.startswith('"') and key in ("id", "plural"):
            cur[key].append(ast.literal_eval(line))
        elif line.startswith("#"):
            comments.append(line)
    return out


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


pot, dest = sys.argv[1], sys.argv[2]
missing = []
with open(dest, "w", encoding="utf-8") as f:
    f.write('# Big WM Display Resolution: português do Brasil.\n# SPDX-License-Identifier: GPL-2.0-or-later\n'
            'msgid ""\nmsgstr ""\n"Project-Id-Version: big-wm-display-resolution\\n"\n'
            '"PO-Revision-Date: 2026-11-09 12:00-0300\\n"\n"Last-Translator: Big WindowMaker\\n"\n'
            '"Language-Team: Portuguese (Brazil)\\n"\n"Language: pt_BR\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n'
            '"Content-Transfer-Encoding: 8bit\\n"\n"Plural-Forms: nplurals=2; plural=(n > 1);\\n"\n')
    for msgid, plural, comments in entries(pot):
        if not msgid:
            continue
        tr = T.get(msgid)
        # Plural: (singular, plural) pela regra (n > 1) do cabeçalho; 0 e 1
        # usam a primeira forma.
        if tr is None or (plural is not None) != isinstance(tr, tuple):
            missing.append(msgid)
            tr = None
        flags = [c for c in comments if c.startswith("#,")]
        f.write("\n" + "".join(c + "\n" for c in flags))
        if plural is None:
            f.write("msgid %s\nmsgstr %s\n" % (q(msgid), q(tr or "")))
        else:
            tr = tr or ("", "")
            f.write("msgid %s\nmsgid_plural %s\nmsgstr[0] %s\nmsgstr[1] %s\n"
                    % (q(msgid), q(plural), q(tr[0]), q(tr[1])))
if missing:
    sys.exit("sem tradução: %r" % missing)
