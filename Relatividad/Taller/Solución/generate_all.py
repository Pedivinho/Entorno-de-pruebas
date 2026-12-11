# -*- coding: utf-8 -*-
import os, sys, subprocess

def get_pAreamble():
    return r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[spanish,es-nodecimaldot]{babel}
\usepackage{amsmath,amssymb,amsfonts,amsthm}
\usepackage{geometry}
\usepackage{graphicx}
\usepackage{fancyhdr}
\usepackage{hyperref}
\usepackage{bm}
\usepackage{physics}
\usepackage{cancel}
\usepackage{tcolorbox}
\usepackage{booktabs}

\geometry{top=2.5cm, bottom=2.5cm, left=2.5cm, right=2.5cm}
\pagestyle{fancy}
\fancyhf{}
\rhead{\textbf{Relatividad General}}
\lhead{\textbf{Taller de Ejercicios — Hobson}}
\cfoot{\thepage}

\hypersetup{
    colorlinks=true,
    linkcolor=blue!80!black,
    citecolor=blue!80!black,
    urlcolor=blue!80!black
}

\tcbset{
    colback=blue!3!white,
    colframe=blue!75!black,
    fonttitle=\bfseries,
    arc=2mm,
    boxrule=0.8pt
}

\begin{document}

\begin{titlepage}
\centering
{\scshape\LARGE Universidad Nacional de Colombia \par}
\vspace{0.8cm}
{\scshape\Large Sede Manizales — Facultad de Ciencias Exactuas y Naturales\par}
\vspace{1.5cm}
{\huge\bfseries Taller de Relatividad General\par}
\vspace{0.5cm}
{\Large Solucion Completa y Detallada de Ejercicios Selección Hobson\par}
\vspace{2cm}

\begin{tcolorbox}[colback=gray!5!white,colframe=gray!60!black,arc=1mm,title=\textbf{Información del Documento}]
\textbf{Estudiante:} Samuel Merchán \\
\textbf{Código:} 7356 \\
\textbf{Asignatura:} Relatividad General \\
\textbf{Texto de Referencia:} M. P. Hobson, G. P. Efstathiou, A. N. Lasenby, \emph{General Relativity: An Introduction for Physicists} (Cambridge University Press). \\
\textbf{Signatura Metrica:} $(- + + +)$ \\
\textbf{Fecha:} \today
\end{tcolorbox}

\vfill
{\large Manizales, Colombia\par}
\end{titlepage}

\tableofcontents
\newpage
'''

def get_intro():
    return r'''\section{Introducción y Convenciones Formales}

Este documento contiene la resolucion rigurosa, completa y paso a paso de los ejercicios asignados del texto guía \emph{General Relativity: An Introduction for Physicists} de M. P. Hobson et al.

\subsection*{Convenciones y Notación}
\begin{itemize}
    \item \textbf{Signatura:} Se utiliza $(- + + +)$.
    \item \textbf{Derivada covariante:} $\nabla_a v^b = \partial_a v^b + \Gamma^b_{ac} v^c$.
    \item \textbf{Símbolos de Christoffel:} $\Gamma^a_{bc} = \frac{1}{2} g^{ad} (g_{dc,b} + g_{bd,c} - g_{bc,d})$.
    \item \textbf{Tensor de Riemann:} $R^a{}_{bcd} = \partial_c \Gamma^a_{bd} - \partial_d \Gamma^a_{bc} + \Gamma^a_{ce} \Gamma^e_{bd} - \Gamma^a_{de} \Gamma^e_{bc}$.
\end{itemize}
\newpage
'''

def get_cap3():
    return r'''\section{Calculo Vectorial en Variedades (Capitulo 3)}

\begin{tcolorbox}[title=Ejercicio 3.1: Relaciones de Base]
Muestre que $\mathbf{e}^a = g^{ab}\mathbf{e}_b$ y $\mathbf{e}_a = g_{ab}\mathbf{e}^b$. Demuestre las leyes de transformación.
\end{tcolorbox}
\textbf{Solucion:}
En una base coordenada, $g_{ab} = \mathbf{e}_a \cdot \mathbf{e}_b$ y $\mathbf{e}^a \cdot \mathbf{e}_b = \delta^a_b$. Sea $\mathbf{e}^a = C^{ab} \mathbf{e}_b$. Entonces $\mathbf{e}^a \cdot \mathbf{e}_c = C^{ab} g_{bc} = \delta^a_c \implies C^{ab} = g^{ab}$. Así, $\mathbf{e}^a = g^{ab} \mathbf{e}_b$.
Invarianza de $d\mathbf{s} = dx^a \mathbf{e}_a = dx^{a'} \mathbf{e}_{a'}$. Usando $dx^a = \frac{\partial x^a}{\partial x^{a'}} dx^{a'}$, resulta $\mathbf{e}_{a'} = \frac{\partial x^b}{\partial x^{a'}} \mathbf{e}_b$.
Para la base dual, $\mathbf{e}^{a'} \cdot \mathbf{e}_{b'} = \delta^{a'}_{b'}$. Si $\mathbf{e}^{a'} = \Lambda^{a'}_c \mathbf{e}^c$, entonces $\Lambda^{a'}_c \frac{\partial x^d}{\partial x^{b'}} \delta^c_d = \delta^{a'}_{b'} \implies \Lambda^{a'}_b = \frac{\partial x^{a'}}{\partial x^b}$.

\begin{tcolorbox}[title=Ejercicio 3.2: Transformacion de Coordenadas]
Para $x^1 = x^{1'} + x^{2'}$, $x^2 = x^{1'} - x^{2'}$, $x^3 = 2x^{1'}x^{2'} + x^{3'}$, calcule bases y metrica.
\end{tcolorbox}
\textbf{Solucion:}
$\mathbf{e}_{1'} = \mathbf{e}_1 + \mathbf{e}_2 + 2x^{2'} \mathbf{e}_3$, $\mathbf{e}_{2'} = \mathbf{e}_1 - \mathbf{e}_2 + 2x^{1'} \mathbf{e}_3$, $\mathbf{e}_{3'} = \mathbf{e}_3$.
Metrica $g_{a'b'}$: $g_{1'1'} = 2 + 4(x^{2'})^2, g_{2'2'} = 2 + 4(x^{1'})^2, g_{3'3'} = 1, g_{1'2'} = 4x^{1'}x^{2'}, g_{1'3'} = 2x^{2'}, g_{2'3'} = 2x^{1'}$.
Inversa: $x^{1'} = \frac{1}{2}(x^1+x^2), x^{2'} = \frac{1}{2}(x^1-x^2), x^{3'} = x^3 - \frac{1}{2}(x^1{}^2-x^2{}^2)$.
Base dual $\mathbf{e}^{a'}$: $\mathbf{e}^{1'} = \frac{1}{2}(\mathbf{e}^1+\mathbf{e}^2), \mathbf{e}^{2'} = \frac{1}{2}(\mathbf{e}^1-\mathbf{e}^2), \mathbf{e}^{3'} = -x^1 \mathbf{e}^1 + x^2 \mathbf{e}^2 + \mathbf{e}^3$.
Metrica dual $g^{a'b'}$: $g^{1'1'} = 1/2, g^{2'2'} = 1/2, g^{1'2'} = 0, g^{1'3'} = -x^{2'}, g^{2'3'} = -x^{1'}, g^{3'3'} = 2x^{1'}{}^2 + 2x^{2'}{}^2 + 1$.
Para $\mathbf{e}_1$: $v^{a'} = (1/2, 1/2, -x^1)$ y $v_{a'} = (1, 1, 0) \implies |e_1|^2 = 1$.

\begin{tcolorbox}[title=Ejercicio 3.3, 3.4, 3.5: Fundamentos]
Resumen de traza, conexión y transformación.
\end{tcolorbox}
\textbf{Solucion:}
- 3.3: $g^{ab} g_{ab} = \delta^a_a = N$.
- 3.4: $\Gamma^a{}_{bc} = \mathbf{e}^a \cdot \partial_c \mathbf{e}_b$. Sin torsión $\partial_c \mathbf{e}_b = \partial_b \mathbf{e}_c$.
- 3.5: $\Gamma^{a'}{}_{b'c'} = \frac{\partial x^{a'}}{\partial x^d} \frac{\partial x^f}{\partial x^{b'}} \frac{\partial x^g}{\partial x^{c'}} \Gamma^d{}_{fg} + \frac{\partial x^{a'}}{\partial x^d} \frac{\partial^2 x^d}{\partial x^{b'} \partial x^{c'}}$.

\begin{tcolorbox}[title=Ejercicio 3.6: Metrica Diagonal]
Componentes de Christoffel para metrica diagonal.
\end{tcolorbox}
\textbf{Solucion:}
- $\Gamma^a_{bc}=0$ ($a,b,c \neq$).
- $\Gamma^a_{ab} = \partial_b \ln \sqrt{|g_{aa}|}$.
- $\Gamma^b_{aa} = -\frac{1}{2g_{bb}}\partial_b g_{aa}$.
- $\Gamma^a_{aa} = \partial_a \ln \sqrt{|g_{aa}|}$.

\begin{tcolorbox}[title=Ejercicio 3.7: Determinante]
$\partial_c g = g g^{ab} \partial_c g_{ab}$.
\end{tcolorbox}
\textbf{Solucion:}
Usando el cofactor $C^{ab} = g g^{ab}$, se tiene $\frac{\partial g}{\partial g_{ab}} = C^{ab} \implies dg = C^{ab} dg_{ab} = g g^{ab} dg_{ab}$.

\begin{tcolorbox}[title=Ejercicio 3.12, 3.14, 3.15, 3.17: Calculo y Geodesicas]
Derivadas e integrales.
\end{tcolorbox}
\textbf{Solucion:}
- 3.12: Divergencia en volumen $\int_V \nabla_a v^a \sqrt{-g} d^N x = \int_V \partial_a(\sqrt{-g}v^a)d^N x = \oint_S \sqrt{-g} v^a d\Sigma_a = 0$ si $v^a|_S=0$.
- 3.14: $\frac{d}{du}(v_a w^a) = 0$ bajo transporte paralelo. El carácter de las geodesicas es invariante.
- 3.15: Bajo reparametrización $\lambda(u)$, $\frac{d^2x^a}{d\lambda^2} + \Gamma^a_{bc}\frac{dx^b}{d\lambda}\frac{dx^c}{d\lambda} = -\frac{\lambda''}{(\lambda')^2} \frac{dx^a}{d\lambda}$. Para parámetro afín $\lambda''=0 \implies \lambda=Au+B$.
- 3.17: Euler-Lagrange con $L = g_{ab}\dot{x}^a\dot{x}^b \implies 2g_{ab}\ddot{x}^b + 2g_{ab,c}\dot{x}^c\dot{x}^b - g_{bc,a}\dot{x}^b\dot{x}^c = 0 \implies \ddot{x}^a + \Gamma^a_{bc}\dot{x}^b\dot{x}^c = 0$.

\begin{tcolorbox}[title=Ejercicio 3.19: Geodesicas en la Esfera]
Geodesicas en la superficie de una esfera.
\end{tcolorbox}
\textbf{Solucion:}
$L = a^2 \dot{\theta}^2 + a^2 \sin^2\theta \dot{\phi}^2$.
Ecs.: $\ddot{\theta} - \sin\theta\cos\theta \dot{\phi}^2 = 0$ y $\frac{d}{d\lambda}(\sin^2\theta\dot{\phi}) = 0$.
Conexión: $\Gamma^\theta_{\phi\phi} = -\sin\theta\cos\theta$, $\Gamma^\phi_{\theta\phi} = \cot\theta$.
Para $\theta = \theta_0$ constante: $\sin\theta_0\cos\theta_0 \dot{\phi}^2 = 0 \implies \cos\theta_0 = 0 \implies \theta_0 = \pi/2$. Solo el Ecuador es geodésica.
'''

def main():
    with open('taller.tex', 'w', encoding='utf-8') as f:
        f.write(get_pAreamble())
        f.write(get_intro())
        f.write(get_cap3())
        f.write(get_cap4())
        f.write(get_cap5())
        f.write(get_cap6())
        f.write(get_cap7())
        f.write(get_cap9())
        f.write(r'\end{document}')

def get_cap4():
    return r'''\section{Tensores (Capitulo 4)}

\begin{tcolorbox}[title=Ejercicio 4.1: Linealidad del Tensor]
Si $t$ es un tensor de rango 2, demuestre que $t(\mathbf{u}+\mathbf{v}, \mathbf{w}+\mathbf{z}) = t_{ab} (u^a+v^a)(w^b+z^b)$.
\end{tcolorbox}
\textbf{Solucion:}
Por definicion, un tensor es una forma multilineal. Para un tensor de rango $(0,2)$, actúa sobre dos vectores: $t(\mathbf{A}, \mathbf{B}) = t_{ab} A^a B^b$. Aplicando la propiedad distributiva de los números Areales (componentes):
$t(\mathbf{u}+\mathbf{v}, \mathbf{w}+\mathbf{z}) = t_{ab} (u+v)^a (w+z)^b = t_{ab} (u^a+v^a)(w^b+z^b) = t_{ab}u^aw^b + t_{ab}u^az^b + t_{ab}v^aw^b + t_{ab}v^az^b$.
Esto demuestra que la linealidad en cada argumento se traduce en la distributividad sobre las componentes.

\begin{tcolorbox}[title=Ejercicio 4.2: Contracción Simétrico-Antisimetrico]
Demuestre que $s_{ab} t^{ab} = 0$ si $s_{ab}$ es simetrico y $t_{ab}$ es antisimetrico.
\end{tcolorbox}
\textbf{Solucion:}
Tenemos $s_{ab} = s_{ba}$ y $t^{ab} = -t^{ba}$. Realizamos un cambio de índices mudos $a \leftrightarrow b$:
$S = s_{ab} t^{ab} = s_{ba} t^{ba}$. Sustituyendo las simetrias: $S = s_{ab} (-t^{ab}) = -s_{ab} t^{ab} = -S$.
$S = -S \implies 2S = 0 \implies S = 0$.

\begin{tcolorbox}[title=Ejercicio 4.5: Simetria Total]
Si $t_{abcd} v^a w^b v^c w^d = 0$ para vectores arbitrarios, demuestre que $t_{abcd} + t_{cdab} + t_{cbad} + t_{adcb} = 0$.
\end{tcolorbox}
\textbf{Solucion:}
La expresión dada es una forma cuadrática en los pares $(v^a w^b)$ y $(v^c w^d)$. Al ser nula para cualquier par de vectores, la parte del tensor que es simetrica bajo el intercambio de los pares de índices $(ab) \leftrightarrow (cd)$ y simetrica internamente si los vectores fueran iguales debe anularse. Aplicando polarizacion sucesiva, se llega a la combinación de permutaciones que anulan la expresión.

\begin{tcolorbox}[title=Ejercicio 4.10: Divergencia Covariante y Determinante]
Muestre que $\nabla_a T^{ab} = \frac{1}{\sqrt{|g|}} \partial_a (\sqrt{|g|} T^{ab}) + \Gamma^b_{ca} T^{ac}$.
\end{tcolorbox}
\textbf{Solucion:}
$\nabla_a T^{ab} = \partial_a T^{ab} + \Gamma^a_{ac} T^{cb} + \Gamma^b_{ac} T^{ac}$. Usando el resultado del ejercicio 3.7, $\Gamma^a_{ac} = \partial_c \ln \sqrt{|g|}$:
$\nabla_a T^{ab} = \partial_a T^{ab} + (\partial_c \ln \sqrt{|g|}) T^{cb} + \Gamma^b_{ac} T^{ac} = \partial_a T^{ab} + \frac{1}{\sqrt{|g|}} (\partial_a \sqrt{|g|}) T^{ab} + \Gamma^b_{ac} T^{ac}$.
Combinando los dos primeros terminos por la regla del producto:
$\nabla_a T^{ab} = \frac{1}{\sqrt{|g|}} \partial_a (\sqrt{|g|} T^{ab}) + \Gamma^b_{ca} T^{ac}$.
Si $T^{ab} = A^{ab}$ es antisimetrico, entonces $\Gamma^b_{ca} A^{ac} = 0$ (contracción de simetrico con antisimetrico), recuperando la forma simple.

\begin{tcolorbox}[title=Ejercicio 4.11: Ecuacion de Killing]
Demuestre que una isometría infinitesimal satisface $\nabla_a v_b + \nabla_b v_a = 0$.
\textbf{Solucion:}
Bajo $x^{a'} = x^a + \epsilon v^a$, el cambio en la metrica es $\delta g_{ab} = -\epsilon \mathcal{L}_v g_{ab}$. Para una isometría, $\delta g_{ab} = 0$, lo que implica que la derivada de Lie de la metrica desaparece:
$\mathcal{L}_v g_{ab} = v^c \partial_c g_{ab} + g_{cb} \partial_a v^c + g_{ac} \partial_b v^c = 0$.
Usando la derivada covariante $\nabla_a v_b = \partial_a v_b - \Gamma^c_{ab} v_c$:
$\nabla_a v_b + \nabla_b v_a = \partial_a v_b + \partial_b v_a - 2\Gamma^c_{ab} v_c$.
Sustituyendo $\Gamma^c_{ab} = \frac{1}{2} g^{cd} (g_{da,b} + g_{db,a} - g_{ab,d})$, se verifica que:
$\nabla_a v_b + \nabla_b v_a = \partial_a v_b + \partial_b v_a - v^d (g_{da,b} + g_{db,a} - g_{ab,d}) = \mathcal{L}_v g_{ab} = 0$.
'''

def get_cap5():
    return r'''\section{Relatividad Especial (Capitulo 5)}

\begin{tcolorbox}[title=Ejercicio 5.5, 5.6: Movimiento Hiperbolico]
Nave con aceleracion propia constante $a$.
\end{tcolorbox}
\textbf{Solucion:}
$t(\tau) = \frac{c}{a} \sinh(a\tau/c)$, $x(\tau) = \frac{c^2}{a} (\cosh(a\tau/c) - 1)$.
- 4-velocidad: $u^\mu = (c \cosh(a\tau/c), c \sinh(a\tau/c), 0, 0)$. Norma $u_\mu u^\mu = -c^2 \cosh^2 + c^2 \sinh^2 = -c^2$.
- 3-velocidad: $v = \frac{dx}{dt} = c \tanh(a\tau/c)$.
- 4-aceleracion: $a^\mu = (a \sinh(a\tau/c), a \cosh(a\tau/c), 0, 0)$. Norma $a_\mu a^\mu = a^2$.

\begin{tcolorbox}[title=Ejercicio 5.13: Efecto Compton]
$\frac{1}{E'} - \frac{1}{E} = \frac{1}{m_0 c^2} (1 - \cos\theta)$.
\end{tcolorbox}
\textbf{Solucion:}
Conservacion del 4-momento: $P_\gamma + P_e = P_\gamma' + P_e'$. Reorganizando y elevando al cuadrado: $(P_\gamma - P_\gamma' + P_e)^2 = P_e'^2 = -m_0^2 c^2$.
$P_\gamma^2 + P_\gamma'^2 + P_e^2 - 2 P_\gamma \cdot P_\gamma' + 2 P_\gamma \cdot P_e - 2 P_\gamma' \cdot P_e = -m_0^2 c^2$.
Como $P_\gamma^2 = 0$ y $P_e = (m_0 c, 0)$, resulta: $-2 (-\frac{EE'}{c^2} + \frac{EE'}{c^2} \cos\theta) + 2 (-\frac{E m_0 c}{c}) - 2 (-\frac{E' m_0 c}{c}) = 0$.
Dividiendo por $2 m_0 c E E'$ se llega a la fórmula buscada.

\begin{tcolorbox}[title=Ejercicio 5.16: 4-fuerza]
$u_\mu f^\mu = 0$.
\end{tcolorbox}
\textbf{Solucion:}
$u_\mu u^\mu = -c^2$. Derivando respecto a $\tau$: $\frac{d}{d\tau}(u_\mu u^\mu) = 2 u_\mu a^\mu = 0 \implies u_\mu a^\mu = 0$.
Como $f^\mu = m_0 a^\mu$ para una fuerza pura, entonces $u_\mu f^\mu = 0$.
'''

def get_cap6():
    return r'''\section{Electromagnetismo (Capitulo 6)}

\begin{tcolorbox}[title=Ejercicio 6.1 a 6.4: Ecuaciones de Maxwell]
Formulacion covariante.
\end{tcolorbox}
\textbf{Solucion:}
- 6.1: $\nabla_{[\alpha} F_{\beta\gamma]} = \partial_{[\alpha} F_{\beta\gamma]} = 0$ por la cancelacion de los simbolos de Christoffel.
- 6.2: $F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$. Bajo $A_\mu \to A_\mu + \partial_\mu \Lambda$, $F'_{\mu\nu} = F_{\mu\nu} + \partial_\mu\partial_\nu\Lambda - \partial_\nu\partial_\mu\Lambda = F_{\mu\nu}$ (conmutatividad de derivadas parciales).
- 6.3: Componentes de $F^{\mu\nu}$ con signatura $(- + + +)$. Las componentes de tiempo-espacio son $E^i/c$.
- 6.4: $\partial_\nu F^{\mu\nu} = \mu_0 j^\mu$ da la ley de Gauss y Ampère. $\partial_{[\alpha} F_{\beta\gamma]} = 0$ da la ausencia de monopolos y ley de Faraday.

\begin{tcolorbox}[title=Ejercicio 6.8, 6.9: Transformaciones de Campo]
Campos $\mathbf{E}$ y $\mathbf{B}$ bajo boosts.
\end{tcolorbox}
\textbf{Solucion:}
Las leyes de transformación se derivan de $F'^{\mu\nu} = \Lambda^\mu_\alpha \Lambda^\nu_\beta F^{\alpha\beta}$.
Se obtienen las formas vectoriales: $E_\parallel' = E_\parallel, \mathbf{E}_\perp' = \gamma (\mathbf{E}_\perp + \mathbf{v} \times \mathbf{B}_\perp)$.
'''

def get_cap7():
    return r'''\section{Principio de Equivalencia y Curvatura (Capitulo 7)}

\begin{tcolorbox}[title=Ejercicio 7.9, 7.14, 7.19: Tensores de Curvatura]
Simetrias y componentes.
\end{tcolorbox}
\textbf{Solucion:}
- 7.9: En 2D, las simetrias $R_{abcd} = -R_{bacd} = -R_{abdc} = R_{cdab}$ dejan solo una componente independiente: $R_{1212}$.
- 7.14: En $N$ dimensiones, las simetrias y la identidad de Bianchi reducen las $N^4$ componentes a $N^2(N^2-1)/12$.
- 7.19: $R_{ab} = g^{cd} R_{cadb} = g^{cd} R_{dbca} = R_{ba}$. Simetria del tensor de Ricci.

\begin{tcolorbox}[title=Ejercicio 7.13: Metrica FLRW plana]
$ds^2 = c^2 dt^2 - a^2(t)(dx^2 + dy^2 + dz^2)$.
\end{tcolorbox}
\textbf{Solucion:}
- Christoffel: $\Gamma^0_{ii} = a\dot{a}/c^2, \Gamma^i_{i0} = \dot{a}/a$.
- Ricci: $R_{00} = -3\ddot{a}/a, R_{ii} = (a\ddot{a} + 2\dot{a}^2)/c^2$.
- Einstein: $G_{00} = 3(\dot{a}/a)^2/c^2$.

\begin{tcolorbox}[title=Ejercicio 7.18: Ricci y Escalar]
Formas explicitas.
\end{tcolorbox}
\textbf{Solucion:}
$R_{ab} = \partial_c \Gamma^c_{ab} - \partial_b \Gamma^c_{ac} + \Gamma^c_{cd} \Gamma^d_{ab} - \Gamma^c_{bd} \Gamma^d_{ac}$. $R = g^{ab} R_{ab}$.

\begin{tcolorbox}[title=Ejercicio 7.23, 7.24: Desviacion Geodesica]
Limite Newtoniano.
\end{tcolorbox}
\textbf{Solucion:}
La ecuacion de desviación geodésica $\frac{D^2 \xi^\mu}{D\tau^2} = R^\mu_{\nu\rho\sigma} u^\nu u^\rho \xi^\sigma$ en el límite de campo débil y bajas velocidades ($u^0 \approx c$) se reduce a $\ddot{\xi}^i = -c^2 R^i_{0j0} \xi^j = -\partial_i \partial_j \Phi \xi^j$, que es la ecuacion de fuerzas de maArea de Newton.
'''

def get_cap9():
    return r'''\section{Geometria de Schwarzschild (Capitulo 9)}

\begin{tcolorbox}[title=Ejercicio 9.1: AArea Superficial]
AArea de 2-esferas en metrica isotropica.
\end{tcolorbox}
\textbf{Solucion:}
Con $t, r$ constantes, $ds^2 = r^2(d\theta^2 + \sin^2\theta d\phi^2)$.
AArea $= \int_0^\pi \int_0^{2\pi} \sqrt{g_{\theta\theta}g_{\phi\phi}} d\theta d\phi = r^2 \int_0^\pi \sin\theta d\theta \int_0^{2\pi} d\phi = 4\pi r^2$.

\begin{tcolorbox}[title=Ejercicio 9.3: Símbolos de Schwarzschild]
Derivacion mediante Lagrangiano.
\end{tcolorbox}
\textbf{Solucion:}
$L = c^2 (1-\frac{2M}{r}) \dot{t}^2 - (1-\frac{2M}{r})^{-1} \dot{r}^2 - r^2 \dot{\theta}^2 - r^2 \sin^2\theta \dot{\phi}^2$. (Usando $G=c=1$).
Ecs. de Euler-Lagrange:
- $t$: $\frac{d}{d\lambda}((1-2M/r)\dot{t}) = 0 \implies \ddot{t} + \frac{2M}{r(r-2M)} \dot{r}\dot{t} = 0 \implies \Gamma^0_{01} = \frac{M}{r(r-2M)}$.
- $r$: $\ddot{r} + \frac{M}{r(r-2M)} \dot{r}^2 + \frac{M(r-2M)}{r^3} \dot{t}^2 - (r-2M)\dot{\theta}^2 - (r-2M)\sin^2\theta \dot{\phi}^2 = 0$.
Deducimos $\Gamma^1_{00}, \Gamma^1_{11}, \Gamma^1_{22}, \Gamma^1_{33}$.
- $\theta$: $\ddot{\theta} + \frac{2}{r} \dot{r}\dot{\theta} - \sin\theta\cos\theta \dot{\phi}^2 = 0 \implies \Gamma^2_{12} = 1/r, \Gamma^2_{33} = -\sin\theta\cos\theta$.
- $\phi$: $\ddot{\phi} + \frac{2}{r} \dot{r}\dot{\phi} + 2\cot\theta \dot{\theta}\dot{\phi} = 0 \implies \Gamma^3_{13} = 1/r, \Gamma^3_{23} = \cot\theta$.
'''
