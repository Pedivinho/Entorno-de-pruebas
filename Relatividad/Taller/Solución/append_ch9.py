import sys
sys.stdout.reconfigure(encoding='utf-8')

ch9 = r'''
\section{La geometr\'ia de Schwarzschild (Cap\'itulo 9)}

\begin{tcolorbox}[title=Ejercicio 9.1: \'Area de las superficies $t,r$ constantes]
Muestre que las superficies de $t$ y $r$ constantes en la m\'etrica isotr\'opica general
\[
ds^2 = A(t,r)\,c^2dt^2 - B(t,r)\,dr^2 - r^2(d\theta^2 + \sin^2\theta\, d\phi^2)
\]
tienen \'area superficial $4\pi r^2$.
\end{tcolorbox}
\textbf{Soluci\'on:}
En una superficie de $t$ y $r$ constantes, $dt=dr=0$, de modo que la m\'etrica inducida sobre ella es la de una esfera bidimensional:
\[
d\sigma^2 = r^2 d\theta^2 + r^2\sin^2\theta\, d\phi^2 .
\]
El determinante de la m\'etrica inducida es $g^{(2)} = r^4\sin^2\theta$, as\'i que el elemento de \'area es
\[
dA = \sqrt{g^{(2)}}\, d\theta\, d\phi = r^2\sin\theta\, d\theta\, d\phi .
\]
Integrando sobre la esfera completa:
\[
A = \int_0^{2\pi}\!\!\int_0^{\pi} r^2\sin\theta\, d\theta\, d\phi = r^2\cdot 2 \cdot 2\pi = 4\pi r^2 .
\]
Obs\'ervese que el resultado es independiente de las funciones $A(t,r)$ y $B(t,r)$: la coordenada $r$ se define precisamente de modo que las esferas de simetr\'ia tengan \'area $4\pi r^2$ (\'area propia, no coordenada).

\begin{tcolorbox}[title=Ejercicio 9.3: Coeficientes de conexi\'on de Schwarzschild]
El elemento de l\'inea de Schwarzschild es
\[
ds^2 = -\Big(1-\tfrac{2\mu}{r}\Big)c^2dt^2 + \Big(1-\tfrac{2\mu}{r}\Big)^{-1}dr^2 + r^2 d\theta^2 + r^2\sin^2\theta\, d\phi^2 ,
\]
con $\mu = GM/c^2$ y signatura $(-+++)$. Considerando el ``lagrangiano'' $L = g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu$, calcule los coeficientes de conexi\'on y verifique las ecuaciones geod\'esicas.
\end{tcolorbox}
\textbf{Soluci\'on:}
Definimos $\Delta \equiv 1-\dfrac{2\mu}{r}$. El lagrangiano es
\[
L = -\Delta\, c^2\dot{t}^2 + \Delta^{-1}\dot{r}^2 + r^2\dot{\theta}^2 + r^2\sin^2\theta\,\dot{\phi}^2,
\]
donde el punto denota derivada respecto a un par\'ametro af\'in $\sigma$. Aplicamos las ecuaciones de Euler--Lagrange $\frac{d}{d\sigma}\left(\frac{\partial L}{\partial \dot{x}^\mu}\right) - \frac{\partial L}{\partial x^\mu}=0$ y comparamos con $\ddot{x}^\mu + \Gamma^\mu{}_{\nu\rho}\dot{x}^\nu\dot{x}^\rho = 0$.

\textbf{Coordenada $t$:} $\frac{\partial L}{\partial \dot{t}} = -2\Delta c^2\dot{t}$, $\frac{\partial L}{\partial t}=0$:
\[
\frac{d}{d\sigma}\left(\Delta\,\dot{t}\right) = 0 \;\Longrightarrow\; \ddot{t} + \frac{2\mu}{r^2\Delta}\,\dot{r}\,\dot{t} = 0
\;\Longrightarrow\; \Gamma^0{}_{10}=\Gamma^0{}_{01} = \frac{\mu}{r^2\Delta}.
\]

\textbf{Coordenada $\theta$:} $\frac{\partial L}{\partial\dot\theta}=2r^2\dot\theta$, $\frac{\partial L}{\partial\theta}=2r^2\sin\theta\cos\theta\,\dot\phi^2$:
\[
\ddot{\theta} + \frac{2\dot{r}}{r}\dot{\theta} - \sin\theta\cos\theta\,\dot{\phi}^2 = 0
\;\Longrightarrow\; \Gamma^2{}_{12}=\Gamma^2{}_{21}=\frac{1}{r}, \quad \Gamma^2{}_{33}=-\sin\theta\cos\theta .
\]

\textbf{Coordenada $\phi$:} $\frac{d}{d\sigma}(r^2\sin^2\theta\,\dot\phi)=0$:
\[
\ddot{\phi} + \frac{2\dot{r}}{r}\dot{\phi} + 2\cot\theta\,\dot{\theta}\dot{\phi} = 0
\;\Longrightarrow\; \Gamma^3{}_{13}=\Gamma^3{}_{31}=\frac{1}{r}, \quad \Gamma^3{}_{23}=\Gamma^3{}_{32}=\cot\theta .
\]

\textbf{Coordenada $r$:} $\frac{\partial L}{\partial\dot r} = 2\Delta^{-1}\dot r$, y
\[
\frac{\partial L}{\partial r} = -\frac{2\mu c^2}{r^2}\dot{t}^2 + \frac{2\mu}{r^2\Delta^2}\dot{r}^2 + 2r\dot{\theta}^2 + 2r\sin^2\theta\,\dot{\phi}^2 .
\]
Entonces
\[
\Delta^{-1}\ddot{r} + \frac{\mu}{r^2\Delta^2}\dot{r}^2\cdot\!\!\;\; \text{(tras simplificar)} + \frac{\mu c^2}{r^2}\dot{t}^2 - r\dot{\theta}^2 - r\sin^2\theta\,\dot{\phi}^2 = 0,
\]
es decir,
\[
\ddot{r} + \frac{\mu c^2}{r^2}\Delta\,\dot{t}^2 - \frac{3\mu}{r^2\Delta}\dot{r}^2 - r\Delta\left(\dot{\theta}^2 + \sin^2\theta\,\dot{\phi}^2\right) = 0,
\]
de donde
\[
\Gamma^1{}_{00} = \frac{\mu c^2}{r^2}\Delta, \qquad
\Gamma^1{}_{11} = -\frac{3\mu}{r^2\Delta}, \qquad
\Gamma^1{}_{22} = -r\Delta, \qquad
\Gamma^1{}_{33} = -r\Delta\sin^2\theta .
\]

\textbf{Resumen de los coeficientes no nulos:}
\[
\Gamma^0{}_{01}=\frac{\mu}{r^2\Delta},\quad
\Gamma^1{}_{00}=\frac{\mu c^2\Delta}{r^2},\quad
\Gamma^1{}_{11}=-\frac{3\mu}{r^2\Delta},\quad
\Gamma^1{}_{22}=-r\Delta,\quad
\Gamma^1{}_{33}=-r\Delta\sin^2\theta,
\]
\[
\Gamma^2{}_{12}=\frac{1}{r},\quad \Gamma^2{}_{33}=-\sin\theta\cos\theta,\quad
\Gamma^3{}_{13}=\frac{1}{r},\quad \Gamma^3{}_{23}=\cot\theta .
\]
Todas las ecuaciones geod\'esicas quedan as\'i verificadas; las ecuaciones para $t$ y $\phi$ muestran inmediatamente las conservaciones $\Delta\dot{t}=\text{cte}$ (energ\'ia) y $r^2\sin^2\theta\,\dot\phi=\text{cte}$ (momento angular), tal como se usa en el estudio de \'orbitas del cap\'itulo.
'''

with open(r'D:\Usuario\Entorno-de-pruebas\Relatividad\Taller\Solución\cap9.tex', 'w', encoding='utf-8') as f:
    f.write(ch9)
print('cap9 written')
