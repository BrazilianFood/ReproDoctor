"""Plugin de exemplo mínimo: o comando `hora` mostra o relógio no OSD.

Depois de instalado, crie um atalho:  bind H hora
"""

import time


def setup(api):
    @api.command("hora", "Que horas são?", "Plugins")
    def hora(args):
        api.osd(time.strftime("São %H:%M"), "clock")

    api.on("track-changed", lambda path: api.log(f"{time.strftime('%H:%M')} tocando {path}"))
