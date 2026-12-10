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


def main(argv=None):
    argv = list(sys.argv if argv is None else argv)
    if hasattr(Qt, "AA_EnableHighDpiScaling"):
        QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
        QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    app = QApplication(argv)
    app.setApplicationName("ReproDoctor")
    app.setStyle(AppStyle("Fusion"))
    app.setQuitOnLastWindowClosed(False)

    from .settings import Settings
    settings = Settings()
    files = argv[1:]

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
