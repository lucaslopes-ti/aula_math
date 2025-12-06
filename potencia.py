from manim import *


class PotenciaFracionariaCompleta(Scene):
    def construct(self):
        # Título
        titulo = Text("Potenciação com Expoentes Fracionários", font_size=36, color=BLUE).to_edge(UP)
        self.play(Write(titulo))
        self.wait(1)

        # Exemplo 1: 16^(1/2) = √16 = 4
        eq1 = Text("16^(1/2) = √16", font_size=48).shift(UP * 0.5)
        self.play(Write(eq1))

        # Quadrado cresce até lado 4
        quadrado = Square(side_length=0.1, color=YELLOW, fill_opacity=0.7)
        self.play(Create(quadrado))
        self.play(quadrado.animate.scale(4), run_time=2)  # Lado 4

        resultado1 = Text("= 4", font_size=48, color=GREEN).next_to(eq1, RIGHT)
        self.play(Write(resultado1))
        self.wait(2)

        self.play(FadeOut(quadrado), FadeOut(resultado1))

        # Exemplo 2: 8^(1/3) = ∛8 = 2 (mais devagar)
        eq2 = Text("8^(1/3) = ∛8", font_size=48).shift(UP * 0.5)
        self.play(Transform(eq1, eq2))

        # Cubo 8^(1/3)
        cubo = Cube(side_length=1.5, fill_color=RED, fill_opacity=0.8)
        self.play(Create(cubo))
        self.play(Rotate(cubo, angle=TAU / 4), run_time=1)  # Mostra 3D

        self.play(cubo.animate.scale(0.5), run_time=2)  # = 2
        resultado2 = Text("= 2", font_size=48, color=GREEN).next_to(eq2, RIGHT)
        self.play(Write(resultado2))
        self.wait(2)

        # REGRA GERAL (clímax!)
        self.play(FadeOut(cubo), FadeOut(resultado2))
        regra = MathTex(r"a^{m/n} = \sqrt[n]{a^m}", font_size=60).center()
        self.play(Transform(eq2, regra))
        self.wait(3)

        exemplo_final = MathTex(r"16^{3/4} = \sqrt[4]{16^3} = \sqrt[4]{4096} = 8", font_size=48).shift(DOWN)
        self.play(Write(exemplo_final))
        self.wait(4)

        # Fechamento aula
        dica = Text("Dica: Sempre simplifique primeiro!", font_size=32, color=YELLOW).to_edge(DOWN)
        self.play(Write(dica))
        self.wait(3)
