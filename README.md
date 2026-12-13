<p align="center">
  <img src="data/big-wm-display-resolution.svg" width="96" alt="Ícone do Big WM Display Resolution">
</p>

<h1 align="center">Big WM Display Resolution</h1>

<p align="center">
  <b>Os monitores do Big WindowMaker: resolução, disposição, perfis, inatividade e uma volta segura.</b><br>
  X11 (Window Maker, XRandR) e Wayland (wlmaker, <code>wlr-output-management</code>).
  Parte do <a href="https://github.com/big-windowmaker">Big WindowMaker</a>.
</p>

<p align="center">
  <a href="https://github.com/big-windowmaker/big-wm-display-resolution/actions/workflows/ci.yml"><img src="https://github.com/big-windowmaker/big-wm-display-resolution/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/vers%C3%A3o-1.0.0-informational" alt="Versão 1.0.0">
  <img src="https://img.shields.io/badge/licen%C3%A7a-GPL--2.0--or--later-blue" alt="Licença GPL-2.0-or-later">
  <img src="https://img.shields.io/badge/X11-XRandR-2d85c6" alt="X11 (XRandR)">
  <img src="https://img.shields.io/badge/Wayland-wlr--output--management-2d85c6" alt="Wayland (wlr-output-management)">
</p>

<p align="center">
  <img src="docs/screenshots/monitores.png" width="100%" alt="Big WM Display Resolution no Window Maker: três monitores desenhados em escala e na posição real (DP-1 1920×1080 principal, DP-2 2560×1440 e HDMI-A-1 1280×1024), o DP-2 selecionado com uso, resolução, frequência, escala desabilitada no X11 e orientação, e à direita as informações inteiras do monitor: fabricante, modelo, número de série, conector, modos nativo e atual e tamanho">
</p>
<p align="center"><sub>A janela no X11, com três monitores. No menu do Big WindowMaker: <b>Configurações &gt; Monitores</b>.</sub></p>

## 📑 Sumário

- [O que é](#-o-que-é)
- [Capturas](#-capturas)
- [X11 e Wayland](#-x11-e-wayland)
- [Instalar](#-instalar)
- [Compilar](#-compilar)
- [Usar](#-usar)
- [Ajuda e problemas](#-ajuda-e-problemas)
- [Contribuir](#-contribuir) · [Créditos](#-créditos) · [Licença](#-licença) · [In English](#-in-english)

## ✨ O que é

O **Big WM Display Resolution** é o gerenciador de monitores do Big WindowMaker. A mesma janela serve
às duas sessões: no X11 ela aplica com o `xrandr`, no Wayland com o `big-wm-display-helper`
(protocolo `wlr-output-management-unstable-v1`). Ele também guarda um perfil para cada conjunto de
monitores e o aplica sozinho no login e quando um monitor é conectado.

| Recurso | O que faz |
|---|---|
| **Disposição em escala** | Monitores desenhados em escala e na posição real; arrastar com encaixe, setas movem 1 pixel (Shift: 10), coordenadas exatas, **Lado a lado**, **Padrão** e **Identificar** (o nome em cada tela). A janela avisa vãos e sobreposições antes de aplicar. |
| **Só os modos anunciados** | Resolução e frequência só dos modos que o monitor anuncia, com a nativa marcada como recomendada; orientação e reflexo; ligar e desligar; estender ou espelhar. |
| **Informações do monitor** | Fabricante (pelo `pnp.ids` do `hwdata`), modelo, número de série, conector, modo nativo e atual, tamanho físico e o EDID. A identidade do monitor é fabricante + modelo + serial, não o conector. |
| **VRR e HDR** | Aparecem como o monitor e o driver os oferecem, e a janela explica por que, quando não dá para mudar. |
| **Volta segura** | Aplicar sempre pergunta "Manter estas configurações de monitores?" e volta sozinho em 15 s, por um processo vigia separado, mesmo se a janela travar. |
| **Perfis** | Um perfil por conjunto de monitores, aplicado no login e quando o conjunto muda, por eventos (XRandR ou compositor), sem polling. Quando os monitores voltam um de cada vez, o conjunto parcial usa os lugares do perfil, e a janela aberta acompanha. |
| **Migração** | Lê, sem executar, os scripts do ARandR (`~/.screenlayout/*.sh`) e o `OutputState.plist` do wlmaker. |
| **Inatividade** | Aba própria: quando desligar o monitor (sessão X11), bloquear a tela e suspender o computador (de 1 minuto a 2 horas, ou nunca; a suspensão a partir de 5 minutos), o escurecimento aos poucos antes do primeiro deles (10 s a 1 min), bloquear ao suspender, vídeos e jogos que pedem a tela ligada e o controle (joystick) como atividade. Grava `~/.config/big-wm/idle.conf`, lido na hora pelo `big-wm-idle` (pacote `big-wm-lockscreen`), pelo wlmaker e pelo `big-wm-lock`, nas duas sessões; a aba mostra quem está segurando a tela agora. |
| **No estilo da sessão** | Acompanha o modo claro ou escuro do Big WindowMaker; barras de rolagem do WINGs; a roda do mouse não muda valores por acidente. |

## 📸 Capturas

As capturas vêm de um servidor X de teste (Xvfb) com o Window Maker do Big WindowMaker, em pt_BR.
Os três monitores vêm do backend de teste (`BIGWM_DISPLAY_FAKE`, um arquivo JSON).

| | |
|---|---|
| ![O DP-2 passado para 59,95 Hz e o diálogo Manter estas configurações de monitores?, voltando à configuração anterior em 13 segundos, com Reverter e Manter; na barra de baixo, Aplicado. Mantenha a nova configuração, ou ela volta à anterior](docs/screenshots/manter.png) | ![A mesma janela no modo escuro do Big WindowMaker](docs/screenshots/escuro.png) |
| Aplicar pede confirmação e volta sozinho em 15 s | Modo escuro (acompanha o tema da sessão) |
| ![Aba Inatividade: desligar o monitor, bloquear a tela e suspender o computador após um tempo, escurecer a tela aos poucos antes, bloquear ao suspender, vídeos e jogos e o controle como atividade, e o estado agora](docs/screenshots/inatividade.png) | ![Com o backend do Wayland: o DP-2 com escala de 150%, a nota sobre escalas fracionárias e Monitor principal desabilitado, porque o Wayland não tem esse conceito](docs/screenshots/wayland.png) |
| Inatividade: um arquivo só para as duas sessões | Backend do Wayland: escala por monitor, sem monitor principal |

<p align="center">
  <img src="docs/screenshots/sobre.png" width="420" alt="Janela Sobre do Monitores: ícone, versão 1.0.0, descrição, link Repositório no GitHub, aviso da licença GPL e os botões Créditos e Fechar">
  <br><sub>Sobre, com os mantenedores e os agradecimentos em Créditos.</sub>
</p>

## 💻 X11 e Wayland

A janela é a mesma; muda o backend, escolhido pela sessão.

| | X11 (Window Maker) | Wayland (wlmaker) |
|---|---|---|
| Como aplica | `xrandr` | `big-wm-display-helper` (`wlr-output-management-unstable-v1`); nunca `xrandr` no XWayland |
| Escala por monitor | não (o `xrandr --scale` só estica a imagem; use a escala do GTK/Qt) | 100% a 300%; as fracionárias chegam aos aplicativos com `fractional-scale` |
| Monitor principal | sim | não (o protocolo não tem) |
| VRR | só informa: é opção do driver (`Option "VariableRefresh"`) | liga e desliga, quando o compositor oferece (gerenciador versão 4) |
| Espelhar, orientação, reflexo, ligar e desligar | sim | sim |
| Eventos de conexão (vigia) | RandR (`RROutputChangeNotify`) | eventos do compositor |
| Identificar | o nome em cada monitor | o mesmo; com `gtk-layer-shell` (opcional), por cima de tudo |
| Desligar o monitor por inatividade | sim | não: no wlroots um monitor desligado é tratado como desconectado, então ele fica ligado |
| Migração | scripts do ARandR | `OutputState.plist` do wlmaker |

## 📥 Instalar

**No Big WindowMaker ele já vem instalado** pela ISO (é dependência do `big-wm-session`).

Em outro Manjaro ou BigLinux, ative o repositório assinado `[big-wm]` (o passo a passo completo está no
[README do repositório](https://github.com/big-windowmaker/repo#ativar)):

```sh
curl -fsSLO https://raw.githubusercontent.com/big-windowmaker/repo/main/keys/big-wm.asc
gpg --show-keys big-wm.asc      # 2F36 D64F 633B BA80 052F  4893 4AF5 FC29 61C2 E4AF
sudo pacman-key --add big-wm.asc
sudo pacman-key --lsign-key 2F36D64F633BBA80052F48934AF5FC2961C2E4AF
```

Em `/etc/pacman.conf`, **antes** do primeiro repositório (`[core]`, ou `[biglinux-priority]` no
BigLinux):

```ini
[big-wm]
SigLevel = Required
Server = https://github.com/big-windowmaker/repo/releases/download/$arch
```

Depois:

```sh
sudo pacman -Syu big-wm-keyring
sudo pacman -S big-wm-display-resolution
```

| Pacote | Para quê |
|---|---|
| `python`, `python-gobject`, `python-cairo`, `gtk3`, `glib2`, `pango` | a janela |
| `wayland`, `libx11`, `libxrandr`, `glibc` | o `big-wm-display-helper` (C) |
| `xorg-xrandr` | backend X11 |
| `hwdata` | nomes dos fabricantes (`pnp.ids`), os mesmos do wlroots |
| `util-linux` | `logger` (registro no diário) |
| `hicolor-icon-theme` | ícone |
| `gtk-layer-shell` (opcional) | Identificar no Wayland |
| `arandr`, `wdisplays` (opcionais) | alternativas no X11 e no Wayland |

Remover: `sudo pacman -R big-wm-display-resolution` (os perfis ficam em
`~/.config/big-wm/display-resolution/`).

## 🔧 Compilar

Para compilar: `gcc`, `pkgconf`, `wayland` (`wayland-scanner`), `libx11`, `libxrandr` e `gettext`;
para os testes, `python-pytest`. Só o helper é compilado; o resto é Python.

```sh
git clone https://github.com/big-windowmaker/big-wm-display-resolution.git
cd big-wm-display-resolution
make                              # build/big-wm-display-helper (wayland-client, Xlib/XRandR)
make check                        # pytest: modelo, perfis, reversão, migração, X11, rolagem, inatividade e tradução
make install DESTDIR=/tmp/destino # ou sudo make install, em /usr
make po                           # atualiza o .pot e o pt_BR.po (po/make-pt_BR.py)
```

O `make check` roda sem tela (`DISPLAY` e `WAYLAND_DISPLAY` desligados).

Pacote do Arch/Manjaro a partir deste clone (o makepkg clona o repositório local, então leva só o que já
foi **commitado**):

```sh
cd pkgbuild
BWMDR_SOURCE="git+file://$PWD/.." makepkg -sif
```

O `pkgver` é a data da compilação (`aa.mm.dd`) e o `pkgrel` a hora; a versão do programa (1.0.0) aparece
no Sobre e em `--version`. O CI publica o pacote como artefato para a ISO (`build-iso`).

Para rodar a cópia do repositório sem instalar e sem tocar em monitor nenhum:

| Variável | Para quê |
|---|---|
| `BIGWM_DISPLAY_FAKE=arquivo.json` | backend de teste: monitores descritos num JSON (formato do `wl-dump`); aplicar só grava o arquivo |
| `BIGWM_DISPLAY_FAKE_SESSION=x11\|wayland` | qual sessão o backend de teste imita |
| `BIGWM_DISPLAY_HELPER`, `BIGWM_DISPLAY_LOCALEDIR`, `BIGWM_DISPLAY_DATADIR` | onde ficam o helper, as traduções e o código |
| `BIGWM_DISPLAY_VERBOSE=1` | repete no terminal o que vai para o diário |

Laboratórios, num servidor X próprio:

- `tests/lab/xdummy.sh`: Xorg sem root com o driver `dummy` (16 saídas RandR reais, sem tocar no
  hardware);
- `tests/lab/i18n_lab.py` e `tests/lab/scroll_lab.py`: capturas da tradução e conferência da rolagem na
  janela do programa.

## 🚀 Usar

Abra pelo menu do Big WindowMaker, **Configurações &gt; Monitores**, ou rode `big-wm-display-resolution`.

**Aba Monitores**

1. Escolha o monitor clicando no desenho dele (ou na lista **Monitor**). Monitores desligados ficam numa
   faixa embaixo do desenho.
2. Arraste para posicionar; com o desenho em foco, as setas movem 1 pixel e Shift+setas, 10. **Lado a
   lado** põe todos numa fileira, alinhados em cima; **Padrão** liga todos na resolução nativa, lado a
   lado; **Identificar** mostra o nome de cada monitor na tela dele.
3. Ajuste **Ligado**, **Monitor principal** (X11), **Uso** (estender a área de trabalho ou espelhar
   outro monitor), **Resolução**, **Frequência**, **Escala** (Wayland), **Orientação**, **Imagem
   espelhada** e **Posição**.
4. **Aplicar** pergunta "Manter estas configurações de monitores?": **Manter** grava o perfil deste
   conjunto de monitores; **Reverter**, ou 15 s sem resposta, volta à configuração anterior.
   **Redefinir** descarta o que ainda não foi aplicado.

A barra amarela embaixo mostra o estado: quantos monitores, se há perfil salvo, mudanças ainda não
aplicadas e os erros que impedem aplicar (vão entre monitores, sobreposição, modo que o monitor não
anuncia).

**Perfis**

- Ficam em `~/.config/big-wm/display-resolution/profiles.json` (JSON legível). Cada gravação guarda a
  versão anterior em `profiles.json.bak`, usada se o principal quebrar.
- **Salvar como…**, **Renomear…** e **Excluir** na linha **Perfil**; o perfil mantido depois de
  "Manter" volta no login e quando aquele conjunto de monitores é conectado.
- Na sessão X11, o `startbigwm` chama o `big-wm-monitors --restore` antes do Window Maker, para ele já
  começar com as telas no lugar.

**Aba Inatividade**

Cada mudança é gravada na hora em `~/.config/big-wm/idle.conf`, sem Aplicar. **Padrão** volta ao
padrão (monitor desligado e tela bloqueada após 10 minutos, escurecendo antes; sem suspensão
automática; vídeos, jogos e o controle mantêm a tela ligada) e **Atualizar** relê quem está mantendo
a tela ligada.

**Linha de comando**

| Comando | O que faz |
|---|---|
| `big-wm-display-resolution` | abre a janela (ou traz a que já está aberta) |
| `big-wm-display-resolution --restore` | no login: aplica o perfil do conjunto conectado, sem janela |
| `big-wm-display-resolution --watch` | vigia de conexão de monitores (autostart nas duas sessões) |
| `big-wm-display-resolution --hotplug` | o mesmo do `--restore`, chamado pelo vigia |
| `big-wm-display-resolution --show` | o que está conectado e o perfil que vale |
| `big-wm-display-resolution --profiles` | lista os perfis |
| `big-wm-display-resolution --apply-profile NOME` | aplica um perfil, sem confirmação |
| `big-wm-display-resolution --version` | a versão |

```console
$ big-wm-display-resolution --show
sessão: wayland
DP-1      dell inc.|dell p2422h|…     DP-1: 1920x1080@60.00 em 0,180
DP-2      ancor communications inc|…  DP-2: 2560x1440@59.95 em 1920,0
perfil: nenhum para este conjunto de monitores
```

Documentação completa:
[docs/display-resolution.md](https://github.com/big-windowmaker/big-wm/blob/main/docs/display-resolution.md)
no repositório big-wm.

## 🆘 Ajuda e problemas

- **A tela ficou preta ou ilegível depois de Aplicar:** não faça nada. Sem "Manter" em 15 s, o vigia
  (um processo separado da janela) volta à configuração anterior.
- **O perfil não voltou no login:** `big-wm-display-resolution --show` mostra o conjunto conectado e o
  perfil que vale para ele. O perfil é do conjunto (fabricante + modelo + serial de cada monitor), não
  do conector.
- **O que ele fez:** cada perfil aplicado, e cada falha, vai para o diário com a etiqueta
  `big-wm-display-resolution`: `journalctl -b -t big-wm-display-resolution`.
- **`profiles.json` quebrado:** o programa usa o `profiles.json.bak`, a versão de antes da última
  gravação (depois da primeira gravação ainda não há cópia, e os perfis começam vazios).
- **Texto maior no X11:** o X11 não tem escala por monitor; use a escala do GTK/Qt.

Ainda com problema? Abra uma
[issue](https://github.com/big-windowmaker/big-wm-display-resolution/issues) com a sessão (X11 ou
Wayland) e a saída de `big-wm-display-resolution --show`, sem os números de série dos monitores.

## 🤝 Contribuir

- Código: *pull request* com `make check` passando; leia o
  [guia de contribuição](https://github.com/big-windowmaker/.github/blob/main/CONTRIBUTING.md).
- Tradução: edite o dicionário `T` em `po/make-pt_BR.py` (o glossário fica em `po/glossary/pt_BR.tsv`);
  `make po` regenera o `.pot` e o `po/pt_BR.po`, e o teste confere que os dois estão em dia.
- Interface: teste num servidor X próprio (Xvfb ou `tests/lab/xdummy.sh`) com o backend de teste, que não
  muda os monitores.

## 🙏 Créditos

**Mantenedores do Big WindowMaker:** Rafael Ruscher <rruscher@gmail.com> e
Barnabé Di Kartola <barnabedikartola@gmail.com>.

**Agradecimentos especiais:** Alfredo Kojima (pelo [Window Maker](https://www.windowmaker.org/)),
Philipp Kaeser (pelo [wlmaker](https://github.com/phkaeser/wlmaker)), Bruno Gonçalves (pelo
[BigLinux](https://www.biglinux.com.br/)) e Tales A. Mendonça (pela BigCommunity).

Os nomes dos fabricantes vêm do `pnp.ids` do pacote `hwdata`.

## 📄 Licença

GPL-2.0-or-later. Veja [LICENSE](LICENSE).

## 🌐 In English

**Big WM Display Resolution** is the monitor manager of Big WindowMaker, for the X11 (Window Maker,
XRandR) and Wayland (wlmaker, wlr-output-management) sessions. It draws the monitors to scale, offers
only the modes each monitor announces, and shows the monitor information (manufacturer, model, serial
number, native and current modes, size, EDID). Profiles are applied at login and on hotplug, through
events with no polling. Every change applied in the window asks "Keep these display settings?" and reverts by itself after 15 s,
from a separate watchdog process. The Inactivity tab sets when the screen locks and suspends in
both sessions, and when it turns off on X11 (on Wayland the monitor stays on).

- **Install:** it ships with the Big WindowMaker ISO. On another Manjaro or BigLinux, enable the signed
  [`[big-wm]` repository](https://github.com/big-windowmaker/repo#ativar), then run
  `sudo pacman -S big-wm-display-resolution`.
- **Build:** `make && make check`; package with `pkgbuild/PKGBUILD`.
- **Use:** open **Settings &gt; Displays** in the Big WindowMaker menu, or run
  `big-wm-display-resolution` (`--help` lists the command line options).

Maintainers: Rafael Ruscher and Barnabé Di Kartola. License: GPL-2.0-or-later.
