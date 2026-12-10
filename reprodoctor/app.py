"""Ponto de partida: prepara o Qt, garante instância única e abre a janela."""

import getpass
import json
import os
import sys

# O backend DirectShow do Qt não decodifica AAC/H.264; o Media Foundation sim.
os.environ.setdefault("QT_MULTIMEDIA_PREFERRED_PLUGINS", "windowsmediafoundation")

from PyQt5.QtCore import Qt  # noqa: E402
from PyQt5.QtNetwork import QLocalServer, QLocalSocket  # noqa: E402
from PyQt5.QtWidgets import QApplication, QProxyStyle, QStyle  # noqa: E402


class AppStyle(QProxyStyle):
    """Clique em qualquer ponto de um slider pula direto para lá."""

    def styleHint(self, hint, opt=None, widget=None, ret=None):
        if hint == QStyle.SH_Slider_AbsoluteSetButtons:
            return int(Qt.LeftButton)
        return super().styleHint(hint, opt, widget, ret)


def _server_name():
    try:
        user = getpass.getuser()
    except Exception:
        user = "user"
    return f"ReproDoctor-{user}"


def _forward_to_running(paths):
    sock = QLocalSocket()
    sock.connectToServer(_server_name())
    if not sock.waitForConnected(300):
        return False
    sock.write(json.dumps([os.path.abspath(p) if os.path.exists(p) else p for p in paths]).encode("utf-8"))
    sock.flush()
    sock.waitForBytesWritten(500)
    sock.disconnectFromServer()
    return True


def _selftest(app, argv):
    """ReproDoctor --selftest <mídia> --report <arquivo.json>

    Abre a mídia, toca por alguns segundos e grava um relatório em JSON:
    motor, estado, duração, posição, velocidade, temas e comandos. Serve para
    validar uma instalação ou um executável recém-gerado.
    """
    from PyQt5.QtCore import QTimer
    from .settings import Settings
    from .ui.main_window import MainWindow
    from . import theme, __version__
    media = argv[argv.index("--selftest") + 1] if len(argv) > argv.index("--selftest") + 1 else ""
    report = argv[argv.index("--report") + 1] if "--report" in argv else "reprodoctor-selftest.json"
    st = Settings()
    st["volume"], st["single_instance"], st["plugins_enabled"] = 0, False, False
    win = MainWindow(files=[media] if media else [], settings=st)
    win.show()

    def finish():
        data = {"version": __version__, "frozen": bool(getattr(sys, "frozen", False)), "engine": win.engine.name,
                "state": win.state, "duration_ms": win.duration, "position_ms": win.pos, "speed": win.speed,
                "default_speed": st["default_speed"], "chapters": len(win.chapters),
                "commands": len(win.commands.all(include_hidden=True)), "bindings": len(win.bindings),
                "themes": len(theme.available())}
        with open(report, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        win.quit()
    QTimer.singleShot(4500, finish)
    return app.exec_()


def main(argv=None):
    argv = list(sys.argv if argv is None else argv)
    if hasattr(Qt, "AA_EnableHighDpiScaling"):
        QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
        QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    app = QApplication(argv)
    app.setApplicationName("ReproDoctor")
    app.setStyle(AppStyle("Fusion"))
    app.setQuitOnLastWindowClosed(False)

    if "--selftest" in argv:
        return _selftest(app, argv)

    from .settings import Settings
    settings = Settings()
    files = [a for a in argv[1:] if not a.startswith("--")]

    server = None
    if settings.get("single_instance", True):
        if _forward_to_running(files or []):
            return 0
        QLocalServer.removeServer(_server_name())
        server = QLocalServer()
        server.listen(_server_name())

    from .ui.main_window import MainWindow
    win = MainWindow(files=files, settings=settings)
    win.show()

    if server is not None:
        def on_conn():
            sock = server.nextPendingConnection()

            def ready():
                try:
                    paths = json.loads(bytes(sock.readAll()).decode("utf-8") or "[]")
                except ValueError:
                    paths = []
                if paths:
                    win.open_paths(paths)
                win.showNormal()
                win.raise_()
                win.activateWindow()
            sock.readyRead.connect(ready)
            sock.disconnected.connect(sock.deleteLater)
        server.newConnection.connect(on_conn)

    return app.exec_()
