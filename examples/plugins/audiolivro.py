"""Plugin de exemplo: pequenos luxos para quem ouve audiolivros.

Copie para %APPDATA%\\ReproDoctor\\plugins e pressione F5.

- Quando o timer de suspensão pausa, volta 30 s: você retoma com contexto.
- Comando `voltar-frase`: volta 3 s corrigidos pela velocidade atual.
- Comando `capitulo-restante`: diz quanto falta do capítulo, em tempo real.
"""


def setup(api):
    @api.command("voltar-frase", "Voltar uma frase", "Audiolivro",
                 doc="Volta 3 s × velocidade — útil a 2×, onde 3 s passam voando.")
    def voltar_frase(args):
        api.run(f"seek -{3 * max(1.0, api.window.speed):.1f}")

    @api.command("capitulo-restante", "Quanto falta do capítulo", "Audiolivro")
    def restante(args):
        w = api.window
        end = w._chapter_end(w.cur_chapter)
        if end is None:
            api.osd("Sem capítulos aqui")
            return
        secs = (end - w.pos) / 1000 / max(w.speed, 0.01)
        api.osd(f"Faltam {int(secs // 60)} min {int(secs % 60)} s neste capítulo", "chapters")

    api.on("sleep-fired", lambda: api.run("seek -30"))
