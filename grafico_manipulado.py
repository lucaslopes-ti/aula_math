from manim import *


class GraficoManipulado(Scene):
    def construct(self):
        # Eixos simples
        eixos = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 10, 2],
            x_length=6, y_length=4
        ).scale(0.8)

        self.play(Create(eixos))
        self.wait(1)

        # Dados reais
        dados_reais = [2, 3, 4, 5, 6]
        barras_reais = VGroup()
        for i in range(5):
            barra = Rectangle(
                height=dados_reais[i] * 0.4, width=0.4,
                color=GREEN, fill_opacity=0.8
            ).move_to(eixos.coords_to_point(i + 1, dados_reais[i] * 0.2))
            barras_reais.add(barra)

        # CORREÇÃO: SuccessionAnimation (v0.19.1)
        self.play(Succession(*[GrowFromCenter(b) for b in barras_reais], run_time=2))
        self.wait(1)

        # Título
        titulo = Text("Vendas Reais", font_size=32, color=BLUE).to_edge(UP)
        self.play(Write(titulo))

        # MANIPULAÇÃO
        self.play(
            barras_reais[1].animate.scale(3),
            barras_reais[3].animate.scale(2.5),
            run_time=2
        )

        fake = Text("VENDAS EXPLODIRAM!", font_size=28, color=RED).to_edge(UP)
        self.play(Transform(titulo, fake))

        correto = Text("Cuidado com manipulações!", font_size=24, color=YELLOW).to_edge(DOWN)
        self.play(Write(correto))
        self.wait(3)
