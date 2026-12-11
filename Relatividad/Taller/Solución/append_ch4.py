import sys
sys.stdout.reconfigure(encoding='utf-8')

ch4 = r'''
\section{Tensores (Cap\'itulo 4)}

\begin{tcolorbox}[title=Ejercicio 4.1: Linealidad del Tensor]
Si $t$ es un tensor de rango 2, demuestre que $t(\mathbf{u}+\mathbf{v}, \mathbf{w}+\mathbf{z}) = t_{ab} (u^a+v^a)(w^b+z^b)$.
\end{tcolorbox}
\textbf{Soluci\'on:}
Por definici\'on, un tensor es una forma multilineal. Para un tensor de rango $(0,2)$, act\'ua sobre dos vectores: $t(\mathbf{A}, \mathbf{B}) = t_{ab} A^a B^b$. Aplicando la propiedad distributiva de los n\'umeros reales (componentes):
$t(\mathbf{u}+\mathbf{v}, \mathbf{w}+\mathbf{z}) = t_{ab} (u+v)^a (w+z)^b = t_{ab} (u^a+v^a)(w^b+z^b) = t_{ab}u^aw^b + t_{ab}u^az^b + t_{ab}v^aw^b + t_{ab}v^az^b$.
Esto demuestra que la linealidad en cada argumento se traduce en la distributividad sobre las componentes.

\begin{tcolorbox}[title=Ejercicio 4.2: Contracci\'on Sim\'etrico-Antisim\'etrico]
Demuestre que $s_{ab} t^{ab} = 0$ si $s_{ab}$ es sim\'etrico y $t_{ab}$ es antisim\'etrico.
\end{tcolorbox}
\textbf{Soluci\'on:}
Tenemos $s_{ab} = s_{ba}$ y $t^{ab} = -t^{ba}$. Realizamos un cambio de \'indices mudos $a \leftrightarrow b$:
$S = s_{ab} t^{ab} = s_{ba} t^{ba}$. Sustituyendo las simetr\'ias: $S = s_{ab} (-t^{ab}) = -s_{ab} t^{ab} = -S$.
$S = -S \implies 2S = 0 \implies S = 0$.

\begin{tcolorbox}[title=Ejercicio 4.3: Antisimetrizaci\'on]
Si $t_{ab}$ son las componentes de un tensor antisim\'etrico y $v_a$ las de un vector, demuestre que $v_{[a} t_{bc]} = \frac{1}{3} (v_a t_{bc} + v_c t_{ab} + v_b t_{ca})$.
\end{tcolorbox}
\textbf{Soluci\'on:}
Por definici\'on de antisimetrizaci\'on: $v_{[a} t_{bc]} = \frac{1}{3!} \sum_{\sigma \in S_3} \text{sgn}(\sigma) v_{\sigma(a)} t_{\sigma(b)\sigma(c)}$.
Como $t_{bc}$ es antisim\'etrico, los 6 t\'erminos se reducen a 3 pares iguales: $v_a t_{bc} + v_b t_{ca} + v_c t_{ab}$. Dividiendo por 3 se obtiene el resultado.

\begin{tcolorbox}[title=Ejercicio 4.4: Vector y Tensor Sim\'etrico]
Si $t_{ab}$ es sim\'etrico y $v_a t_{bc} + v_c t_{ab} + v_b t_{ca} = 0$, demuestre que $t_{ab}=0$ o $v_a=0$.
\end{tcolorbox}
\textbf{Soluci\'on:}
Contraiga con $v^a$: $v^a v_a t_{bc} + v_c v^a t_{ab} + v_b v^a t_{ac} = |v|^2 t_{bc} + 2 v_c (v^a t_{ab}) = 0$.
Si $v \neq 0$, entonces $t_{bc} = -\frac{2}{|v|^2} v_c (v^a t_{ab})$. Sustituyendo en la ecuaci\'on original y usando simetr\'ia se llega a $t_{ab}=0$.

\begin{tcolorbox}[title=Ejercicio 4.5: Simetr\'ia en 4 \'Indices]
Si $t_{abcd} v^a w^b v^c w^d = 0$ para vectores arbitrarios, demuestre que $t_{abcd} + t_{cdab} + t_{cbad} + t_{adcb} = 0$.
\end{tcolorbox}
\textbf{Soluci\'on:}
La expresi\'on es una forma cuadr\'atica en $(v^a w^b)$ y $(v^c w^d)$. Al ser nula para cualquier par, la parte sim\'etrica bajo intercambio de pares $(ab) \leftrightarrow (cd)$ debe anularse. Polarizando sucesivamente se llega a la combinaci\'on de permutaciones indicada.

\begin{tcolorbox}[title=Ejercicio 4.6: Transformaci\'on Infinitesimal de la M\'etrica]
Para $x^{a'} = x^a + \epsilon v^a$, demuestre que $g_{a'b'}(x') = g_{ab}(x) - \epsilon(g_{ac} \partial_b v^c + g_{cb} \partial_a v^c) - \epsilon v^c \partial_c g_{ab}$.
\end{tcolorbox}
\textbf{Soluci\'on:}
$g_{a'b'}(x') = g_{cd}(x) \frac{\partial x^c}{\partial x^{a'}} \frac{\partial x^d}{\partial x^{b'}}$.
Jacobiano: $\frac{\partial x^c}{\partial x^{a'}} = \delta^c_a - \epsilon \partial_a v^c + O(\epsilon^2)$.
Sustituyendo y expandiendo a primer orden en $\epsilon$ se obtiene el resultado.

\begin{tcolorbox}[title=Ejercicio 4.7: Tensoridad de la Derivada Covariante]
Muestre que $\nabla_b v^a$ transforma como tensor de rango 2 mixto.
\end{tcolorbox}
\textbf{Soluci\'on:}
$\nabla_b v^a = \partial_b v^a + \Gamma^a_{bc} v^c$. Bajo transformaci\'on, el t\'ermino no tensorial de $\partial_b v^a$ es exactamente cancelado por el t\'ermino no tensorial de la transformaci\'on de $\Gamma^a_{bc}$, dejando una ley de transformaci\'on tensorial completa.

\begin{tcolorbox}[title=Ejercicio 4.8: Derivada Covariante Antisim\'etrica]
Si $v_a$ son covariantes de un vector, demuestre que $\nabla_{[a} v_{b]} = \partial_{[a} v_{b]}$. Si $A_{ab}$ antisim\'etrico, demuestre $\nabla_{[a} A_{bc]} = \partial_{[a} A_{bc]}$. Determine simetr\'ias de $B_{abc} = \partial_a A_{bc} + \partial_c A_{ab} + \partial_b A_{ca}$.
\end{tcolorbox}
\textbf{Soluci\'on:}
$\nabla_a v_b - \nabla_b v_a = \partial_a v_b - \Gamma^c_{ab} v_c - \partial_b v_a + \Gamma^c_{ba} v_c = \partial_a v_b - \partial_b v_a$ porque $\Gamma^c_{ab} = \Gamma^c_{ba}$.
Para $A_{ab}$ antisim\'etrico, los t\'erminos con $\Gamma$ se cancelan por antisimetr\'ia. $B_{abc}$ es totalmente antisim\'etrico: $B_{[abc]} = B_{abc}$.

\begin{tcolorbox}[title=Ejercicio 4.9: Regla del Producto]
Demuestre $\nabla_a (B_{bc} C_{de}) = (\nabla_a B_{bc}) C_{de} + B_{bc} (\nabla_a C_{de})$.
\end{tcolorbox}
\textbf{Soluci\'on:}
En coordenadas cartesianas locales, $\nabla_a = \partial_a$ y la regla del producto ordinaria se cumple. Como la igualdad es tensorial, se cumple en cualquier sistema de coordenadas.

\begin{tcolorbox}[title=Ejercicio 4.10: Divergencia Covariante]
Para un tensor $T^{ab}$ general, demuestre $\nabla_a T^{ab} = \frac{1}{\sqrt{|g|}} \partial_a (\sqrt{|g|} T^{ab}) + \Gamma^b_{ca} T^{ac}$.
Si $A^{ab}$ es antisim\'etrico, demuestre $\nabla_a A^{ab} = \frac{1}{\sqrt{|g|}} \partial_a (\sqrt{|g|} A^{ab})$.
Demuestre que $\int_V \nabla_a A^{ab} \sqrt{-g} d^N x = 0$ si $A^{ab}$ anula en la frontera.
\end{tcolorbox}
\textbf{Soluci\'on:}
$\nabla_a T^{ab} = \partial_a T^{ab} + \Gamma^a_{ac} T^{cb} + \Gamma^b_{ac} T^{ac}$.
Usando $\Gamma^a_{ac} = \partial_c \ln \sqrt{|g|}$ (Ej. 3.7):
$\nabla_a T^{ab} = \partial_a T^{ab} + (\partial_c \ln \sqrt{|g|}) T^{cb} + \Gamma^b_{ac} T^{ac} = \frac{1}{\sqrt{|g|}} \partial_a (\sqrt{|g|} T^{ab}) + \Gamma^b_{ca} T^{ac}$.
Para $A^{ab} = -A^{ba}$, $\Gamma^b_{ca} A^{ac} = 0$ (contracci\'on sim\'etrico-antisim\'etrico).
La integral se reduce a $\int_V \partial_a (\sqrt{|g|} A^{ab}) d^N x = \oint_S \sqrt{|g|} A^{ab} d\Sigma_a = 0$.

\begin{tcolorbox}[title=Ejercicio 4.11: Ecuaci\'on de Killing]
Una transformaci\'on infinitesimal $x^{a'} = x^a + \epsilon v^a$ es una isometr\'ia si $\delta g_{ab} = 0$. Demuestre que esto implica $\nabla_a v_b + \nabla_b v_a = 0$.
Si $v_a$ y $w_a$ son vectores de Killing, demuestre que $\alpha v_a + \beta w_a$ tambi\'en lo es.
\end{tcolorbox}
\textbf{Soluci\'on:}
De $\delta g_{ab} = -\epsilon (g_{ac} \partial_b v^c + g_{cb} \partial_a v^c + v^c \partial_c g_{ab}) = 0$.
Reescribiendo con derivadas covariantes:
$\nabla_a v_b + \nabla_b v_a = \partial_a v_b + \partial_b v_a - 2\Gamma^c_{ab} v_c$.
Sustituyendo $\Gamma^c_{ab} = \frac{1}{2} g^{cd} (g_{da,b} + g_{db,a} - g_{ab,d})$ se verifica que la expresi\'on coincide con $\mathcal{L}_v g_{ab} = 0$.
Linealidad: si $\nabla_a v_b + \nabla_b v_a = 0$ y $\nabla_a w_b + \nabla_b w_a = 0$, entonces $\nabla_a (\alpha v_b + \beta w_b) + \nabla_b (\alpha v_a + \beta w_a) = \alpha(\nabla_a v_b + \nabla_b v_a) + \beta(\nabla_a w_b + \nabla_b w_a) = 0$.
'''

with open(r'D:\Usuario\Entorno-de-pruebas\Relatividad\Taller\Solución\taller.tex', 'a', encoding='utf-8') as f:
    f.write(ch4)
print('Capitulo 4 appended')