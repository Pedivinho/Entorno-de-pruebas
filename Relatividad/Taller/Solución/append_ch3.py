import sys
sys.stdout.reconfigure(encoding='utf-8')

ch3 = r'''
\section{C\'alculo Vectorial en Variedades (Cap\'itulo 3)}

\begin{tcolorbox}[title=Ejercicio 3.1: Bases y Leyes de Transformaci\'on]
Demuestre que, en general, $\mathbf{e}^a = g^{ab}\mathbf{e}_b$ y $\mathbf{e}_a = g_{ab}\mathbf{e}^b$. Demuestre que, bajo una transformaci\'on $x^a \to x^{a'}$, se tiene $\mathbf{e}_{a'} = \frac{\partial x^b}{\partial x^{a'}}\mathbf{e}_b$ y $\mathbf{e}^{a'} = \frac{\partial x^{a'}}{\partial x^b}\mathbf{e}^b$.
\end{tcolorbox}
\textbf{Soluci\'on:}
En una base coordenada $\{\mathbf{e}_b\}$, la m\'etrica es $g_{bc} = \mathbf{e}_b \cdot \mathbf{e}_c$. Expandiendo el vector dual $\mathbf{e}^a = C^{ab} \mathbf{e}_b$ y multiplicando por $\mathbf{e}_c$:
$\mathbf{e}^a \cdot \mathbf{e}_c = C^{ab} g_{bc} = \delta^a_c \implies C^{ab} = g^{ab} \implies \mathbf{e}^a = g^{ab} \mathbf{e}_b$.
An\'alogamente $\mathbf{e}_a = g_{ab} \mathbf{e}^b$.
Para transformaciones: $d\mathbf{s} = dx^a \mathbf{e}_a = dx^{a'} \mathbf{e}_{a'}$. Sustituyendo $dx^a = \frac{\partial x^a}{\partial x^{a'}} dx^{a'}$, igualamos coeficientes de $dx^{a'}$: $\mathbf{e}_{a'} = \frac{\partial x^b}{\partial x^{a'}} \mathbf{e}_b$.
Usando $\mathbf{e}^{a'} \cdot \mathbf{e}_{b'} = \delta^{a'}_{b'}$ con $\mathbf{e}^{a'} = \Lambda^{a'}_c \mathbf{e}^c$:
$\Lambda^{a'}_c \frac{\partial x^d}{\partial x^{b'}} \delta^c_d = \delta^{a'}_{b'} \implies \Lambda^{a'}_b = \frac{\partial x^{a'}}{\partial x^b} \implies \mathbf{e}^{a'} = \frac{\partial x^{a'}}{\partial x^b} \mathbf{e}^b$.

\begin{tcolorbox}[title=Ejercicio 3.2: Transformaci\'on del Ejercicio 2.3]
Calcule los vectores base $\mathbf{e}_{a'}$ para el sistema: $x^1 = x^{1'} + x^{2'}$, $x^2 = x^{1'} - x^{2'}$, $x^3 = 2x^{1'}x^{2'} + x^{3'}$ en t\'erminos de los cartesianos. Verifique la m\'etrica $g_{a'b'}$, calcule la base dual $\mathbf{e}^{a'}$ y $g^{a'b'}$. Verifique que $\mathbf{e}_1$ es unitario.
\end{tcolorbox}
\textbf{Soluci\'on:}
Vectores base: $\mathbf{e}_{a'} = \frac{\partial x^b}{\partial x^{a'}} \mathbf{e}_b$:
$\mathbf{e}_{1'} = \mathbf{e}_1 + \mathbf{e}_2 + 2x^{2'} \mathbf{e}_3$, $\mathbf{e}_{2'} = \mathbf{e}_1 - \mathbf{e}_2 + 2x^{1'} \mathbf{e}_3$, $\mathbf{e}_{3'} = \mathbf{e}_3$.
M\'etrica $g_{a'b'} = \mathbf{e}_{a'} \cdot \mathbf{e}_{b'}$:
$g_{1'1'} = 2 + 4(x^{2'})^2$, $g_{2'2'} = 2 + 4(x^{1'})^2$, $g_{3'3'} = 1$, $g_{1'2'} = 4x^{1'}x^{2'}$, $g_{1'3'} = 2x^{2'}$, $g_{2'3'} = 2x^{1'}$.
Inversa: $x^{1'} = \frac{1}{2}(x^1+x^2)$, $x^{2'} = \frac{1}{2}(x^1-x^2)$, $x^{3'} = x^3 - \frac{1}{2}(x^1{}^2-x^2{}^2)$.
Base dual $\mathbf{e}^{a'} = \frac{\partial x^{a'}}{\partial x^b} \mathbf{e}^b$:
$\mathbf{e}^{1'} = \frac{1}{2}(\mathbf{e}^1+\mathbf{e}^2)$, $\mathbf{e}^{2'} = \frac{1}{2}(\mathbf{e}^1-\mathbf{e}^2)$, $\mathbf{e}^{3'} = -x^1 \mathbf{e}^1 + x^2 \mathbf{e}^2 + \mathbf{e}^3$.
M\'etrica dual $g^{a'b'} = \mathbf{e}^{a'} \cdot \mathbf{e}^{b'}$:
$g^{1'1'} = 1/2$, $g^{2'2'} = 1/2$, $g^{1'2'} = 0$, $g^{1'3'} = -x^{2'}$, $g^{2'3'} = -x^{1'}$, $g^{3'3'} = 2x^{1'}{}^2 + 2x^{2'}{}^2 + 1$.
Para $\mathbf{e}_1$, componentes en base prima: $v^{a'} = (1/2, 1/2, -x^1)$ y $v_{a'} = (1, 1, 0)$.
Norma: $v^{a'}v_{a'} = \frac{1}{2}(1) + \frac{1}{2}(1) + 0 = 1$. Verificado.

\begin{tcolorbox}[title=Ejercicio 3.3: Traza de la M\'etrica]
Muestre que $g^{ab}g_{ab} = N$ para una variedad de dimensi\'on $N$.
\end{tcolorbox}
\textbf{Soluci\'on:}
Por definici\'on $g^{ab} g_{bc} = \delta^a_c$. Tomando la traza (poniendo $c=a$ y sumando): $g^{ab} g_{ba} = \delta^a_a$. Dado que $\delta^a_a$ es la suma de la unidad para $a=1 \dots N$, entonces $g^{ab} g_{ab} = N$.

\begin{tcolorbox}[title=Ejercicio 3.4: Conexi\'on Af\'in y Torsi\'on]
Muestre que $\Gamma^a{}_{bc} = \mathbf{e}^a \cdot \partial_c \mathbf{e}_b$. En una variedad sin torsi\'on, muestre que $\partial_c \mathbf{e}_b = \partial_b \mathbf{e}_c$.
\end{tcolorbox}
\textbf{Soluci\'on:}
De $\partial_c \mathbf{e}_b = \Gamma^a{}_{bc} \mathbf{e}_a$, proyectamos con $\mathbf{e}^d$: $\mathbf{e}^d \cdot \partial_c \mathbf{e}_b = \Gamma^a{}_{bc} \delta^d_a = \Gamma^d{}_{bc}$.
Sin torsi\'on, el tensor de torsi\'on $T^a{}_{bc} = \Gamma^a{}_{bc} - \Gamma^a{}_{cb} = 0 \implies \Gamma^a{}_{bc} = \Gamma^a{}_{cb}$.
Por tanto $\partial_c \mathbf{e}_b = \Gamma^a{}_{bc} \mathbf{e}_a = \Gamma^a{}_{cb} \mathbf{e}_a = \partial_b \mathbf{e}_c$.

\begin{tcolorbox}[title=Ejercicio 3.5: Transformaci\'on de la Conexi\'on]
Demuestre la ley de transformaci\'on de $\Gamma^a{}_{bc}$ bajo $x^a \to x^{a'}$.
\end{tcolorbox}
\textbf{Soluci\'on:}
$\Gamma^{a'}{}_{b'c'} = \mathbf{e}^{a'} \cdot \partial_{c'} \mathbf{e}_{b'}$. Sustituimos $\mathbf{e}_{b'} = \frac{\partial x^f}{\partial x^{b'}} \mathbf{e}_f$:
$\partial_{c'} \mathbf{e}_{b'} = \frac{\partial x^g}{\partial x^{c'}} \partial_g (\frac{\partial x^f}{\partial x^{b'}} \mathbf{e}_f) = \frac{\partial x^g}{\partial x^{c'}} \left[ \frac{\partial^2 x^f}{\partial x^g \partial x^{b'}} \mathbf{e}_f + \frac{\partial x^f}{\partial x^{b'}} \Gamma^d{}_{fg} \mathbf{e}_d \right]$.
Multiplicando por $\mathbf{e}^{a'} = \frac{\partial x^{a'}}{\partial x^h} \mathbf{e}^h$ y usando $\mathbf{e}^h \cdot \mathbf{e}_f = \delta^h_f$:
$\Gamma^{a'}{}_{b'c'} = \frac{\partial x^{a'}}{\partial x^d} \frac{\partial x^f}{\partial x^{b'}} \frac{\partial x^g}{\partial x^{c'}} \Gamma^d{}_{fg} + \frac{\partial x^{a'}}{\partial x^d} \frac{\partial^2 x^d}{\partial x^{b'} \partial x^{c'}}$.
Esta es la regla de transformaci\'on no tensorial.

\begin{tcolorbox}[title=Ejercicio 3.6: M\'etrica Diagonal]
Para m\'etrica diagonal, muestre: $\Gamma^a{}_{bc}=0$ ($a,b,c \neq$), $\Gamma^a{}_{ab} = \partial_b \ln \sqrt{|g_{aa}|}$, $\Gamma^b{}_{aa} = -\frac{1}{2g_{bb}}\partial_b g_{aa}$, $\Gamma^a{}_{aa} = \partial_a \ln \sqrt{|g_{aa}|}$.
\end{tcolorbox}
\textbf{Soluci\'on:}
Usando $\Gamma^a{}_{bc} = \frac{1}{2} g^{ad} (g_{dc,b} + g_{bd,c} - g_{bc,d})$ con $g^{ad} = \delta^a_d / g_{aa}$ (sin suma en $a$):
1) $a,b,c$ distintos: no hay t\'erminos diagonales, $\Gamma^a{}_{bc} = 0$.
2) $\Gamma^a{}_{ab} = \frac{1}{2g_{aa}} g_{aa,b} = \partial_b \ln \sqrt{|g_{aa}|}$.
3) $\Gamma^b{}_{aa} = \frac{1}{2g_{bb}} (g_{ba,a} + g_{ba,a} - g_{aa,b}) = -\frac{1}{2g_{bb}} \partial_b g_{aa}$.
4) $\Gamma^a{}_{aa} = \frac{1}{2g_{aa}} (g_{aa,a} + g_{aa,a} - g_{aa,a}) = \frac{1}{2g_{aa}} \partial_a g_{aa} = \partial_a \ln \sqrt{|g_{aa}|}$.

\begin{tcolorbox}[title=Ejercicio 3.7: Derivada del Determinante]
Muestre que $\partial_c g = g g^{ab} \partial_c g_{ab}$, donde $g = \det(g_{ab})$.
\end{tcolorbox}
\textbf{Soluci\'on:}
La derivada de un determinante $g$ respecto a sus elementos es $\frac{\partial g}{\partial g_{ab}} = C^{ab} = g g^{ab}$. Por regla de la cadena: $\partial_c g = \frac{\partial g}{\partial g_{ab}} \partial_c g_{ab} = g g^{ab} \partial_c g_{ab}$.

\begin{tcolorbox}[title=Ejercicio 3.12: Divergencia en Volumen]
Demuestre $\int_V (\nabla_a v^a) \sqrt{-g} d^N x = 0$ si $v^a$ anula en la frontera.
\end{tcolorbox}
\textbf{Soluci\'on:}
$\nabla_a v^a = \frac{1}{\sqrt{|g|}} \partial_a (\sqrt{|g|} v^a)$. Entonces $(\nabla_a v^a)\sqrt{|g|} = \partial_a (\sqrt{|g|} v^a)$. Integrando en $V$:
$\int_V \partial_a (\sqrt{|g|} v^a) d^N x = \oint_S \sqrt{|g|} v^a d\Sigma_a$. Como $v^a=0$ en $S$, la integral es nula.

\begin{tcolorbox}[title=Ejercicio 3.14: Invariancia de la Norma]
Muestre que $v_a w^a$ es constante bajo transporte paralelo. Concluya que el car\'acter de una geod\'esica es invariante.
\end{tcolorbox}
\textbf{Soluci\'on:}
$\frac{d}{du}(v_a w^a) = \frac{D}{Du}(g_{ab} v^a w^b) = g_{ab} (\frac{Dv^a}{Du}w^b + v^a\frac{Dw^b}{Du}) = 0$ pues $\frac{Dv^a}{Du}=0$.
En geod\'esicas, $\dot{x}^a$ se transporta paralelo, luego $\dot{x}^a \dot{x}_a = \text{cte}$. El signo de la norma se preserva.

\begin{tcolorbox}[title=Ejercicio 3.15: Par\'ametros Afines]
Muestre que la ecuaci\'on geod\'esica es covariante. Deducir relaci\'on $\lambda = Au+B$ entre par\'ametros afines.
\end{tcolorbox}
\textbf{Soluci\'on:}
Covarianza: $\frac{Du^a}{Du}=0$ es ecuaci\'on tensorial, forma preservada.
Reparametrizaci\'on $\lambda(u)$: $\frac{dx^a}{du} = \frac{dx^a}{d\lambda} \lambda'$, $\frac{d^2 x^a}{du^2} = \frac{d^2 x^a}{d\lambda^2} (\lambda')^2 + \frac{dx^a}{d\lambda} \lambda''$.
Sustituyendo: $\frac{d^2 x^a}{d\lambda^2} + \Gamma^a{}_{bc} \frac{dx^b}{d\lambda} \frac{dx^c}{d\lambda} = -\frac{\lambda''}{(\lambda')^2} \frac{dx^a}{d\lambda}$.
Para par\'ametro af\'in, el t\'ermino derecho debe ser cero $\implies \lambda''=0 \implies \lambda = Au+B$.

\begin{tcolorbox}[title=Ejercicio 3.17: M\'etodo Lagrangiano]
Derive la ecuaci\'on geod\'esica desde $L = g_{ab} \dot{x}^a \dot{x}^b$.
\end{tcolorbox}
\textbf{Soluci\'on:}
$\frac{\partial L}{\partial x^a} = g_{bc,a} \dot{x}^b \dot{x}^c$, $\frac{\partial L}{\partial \dot{x}^a} = 2 g_{ab} \dot{x}^b$.
$\frac{d}{d\lambda} (2 g_{ab} \dot{x}^b) - g_{bc,a} \dot{x}^b \dot{x}^c = 2 g_{ab} \ddot{x}^b + 2 g_{ab,c} \dot{x}^c \dot{x}^b - g_{bc,a} \dot{x}^b \dot{x}^c = 0$.
$2 g_{ab} \ddot{x}^b + (g_{ab,c} + g_{ac,b} - g_{bc,a}) \dot{x}^b \dot{x}^c = 0 \implies \ddot{x}^d + \Gamma^d{}_{bc} \dot{x}^b \dot{x}^c = 0$.

\begin{tcolorbox}[title=Ejercicio 3.19: Geod\'esicas en la Esfera]
Lagrangiano en la esfera, geod\'esicas y conexi\'on. \'Qu\'e latitudes son geod\'esicas?
\end{tcolorbox}
\textbf{Soluci\'on:}
$L = a^2 \dot{\theta}^2 + a^2 \sin^2\theta \dot{\phi}^2$.
Ec. $\theta$: $2a^2 \ddot{\theta} - 2a^2 \sin\theta\cos\theta \dot{\phi}^2 = 0 \implies \ddot{\theta} - \sin\theta\cos\theta \dot{\phi}^2 = 0$.
Ec. $\phi$: $\frac{d}{d\lambda}(2a^2 \sin^2\theta \dot{\phi}) = 0 \implies \ddot{\phi} + 2\cot\theta \dot{\theta}\dot{\phi} = 0$.
Conexi\'on: $\Gamma^\theta_{\phi\phi} = -\sin\theta\cos\theta$, $\Gamma^\phi_{\theta\phi} = \cot\theta$.
Para latitud constante $\theta = \theta_0$: $\dot{\theta}=0 \implies \sin\theta_0\cos\theta_0 \dot{\phi}^2 = 0$. Como $\dot{\phi} \neq 0$ en c\'irculo, $\cos\theta_0=0 \implies \theta_0 = \pi/2$ (Ecuador). Solo el Ecuador es geod\'esica.
'''

with open(r'D:\Usuario\Entorno-de-pruebas\Relatividad\Taller\Solución\taller.tex', 'a', encoding='utf-8') as f:
    f.write(ch3)
print('Capitulo 3 appended')