import sys
sys.stdout.reconfigure(encoding='utf-8')

ch7c = r'''
\begin{tcolorbox}[title=Ejercicio 7.23: Desviaci\'on geod\'esica newtoniana]
En gravedad newtoniana, considere dos part\'iculas cercanas con trayectorias $x^i(t)$ y $\bar{x}^i(t)$. Muestre que el vector de separaci\'on $\xi^i = x^i - \bar{x}^i$ evoluciona como
\[
\frac{d^2\xi^i}{dt^2} = -\frac{\partial^2\Phi}{\partial x^i \partial x^j}\,\xi^j .
\]
\end{tcolorbox}
\textbf{Soluci\'on:}
Ambas trayectorias satisfacen la ecuaci\'on de movimiento newtoniana en el potencial $\Phi(\mathbf{x})$:
\[
\frac{d^2x^i}{dt^2} = -\frac{\partial\Phi}{\partial x^i}\bigg|_{\mathbf{x}}, \qquad
\frac{d^2\bar{x}^i}{dt^2} = -\frac{\partial\Phi}{\partial x^i}\bigg|_{\bar{\mathbf{x}}}.
\]
Restando y usando $\xi^i = x^i-\bar{x}^i$:
\[
\frac{d^2\xi^i}{dt^2} = -\frac{\partial\Phi}{\partial x^i}\bigg|_{\mathbf{x}} + \frac{\partial\Phi}{\partial x^i}\bigg|_{\bar{\mathbf{x}}}.
\]
Como las part\'iculas est\'an cercanas ($|\boldsymbol{\xi}|$ peque\~no), expandimos el potencial en $\bar{\mathbf{x}}=\mathbf{x}-\boldsymbol{\xi}$ en serie de Taylor a primer orden:
\[
\frac{\partial\Phi}{\partial x^i}\bigg|_{\bar{\mathbf{x}}} \approx \frac{\partial\Phi}{\partial x^i}\bigg|_{\mathbf{x}} - \xi^j\,\frac{\partial^2\Phi}{\partial x^i \partial x^j}\bigg|_{\mathbf{x}}.
\]
Sustituyendo:
\[
\frac{d^2\xi^i}{dt^2} = -\xi^j\,\frac{\partial^2\Phi}{\partial x^i \partial x^j},
\]
que es la ecuaci\'on de desviaci\'on newtoniana (ecuaci\'on de marea): el campo de mareas $\partial_i\partial_j\Phi$ es lo que separa (o junta) trayectorias vecinas.

\begin{tcolorbox}[title=Ejercicio 7.24: L\'imite newtoniano de la desviaci\'on geod\'esica]
En el l\'imite newtoniano de d\'ebil campo, $g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}$ con $|h_{\mu\nu}|\ll 1$ y velocidades peque\~nas, muestre mediante la ecuaci\'on de desviaci\'on geod\'esica que la fuerza de marea relativista reduce al l\'imite newtoniano del Ejercicio 7.23.
\end{tcolorbox}
\textbf{Soluci\'on:}
La ecuaci\'on de desviaci\'on geod\'esica es
\[
\frac{D^2\xi^a}{D\tau^2} = -R^a{}_{cbd}\,u^c u^d\, \xi^b .
\]
En el l\'imite no relativista, la 4-velocidad es $u^\mu \approx (c, 0, 0, 0)$ (con $x^0=ct$), as\'i que s\'olo sobrevive $c=b=0$:
\[
\frac{d^2\xi^i}{d\tau^2} \approx -R^i{}_{0j0}\,c^2\,\xi^j \approx \frac{d^2\xi^i}{dt^2},
\]
pues $d\tau\approx dt$ para velocidades peque\~nas.

\emph{Paso 1: conexi\'on en el l\'imite newtoniano.} A primer orden en $h$, con m\'etrica est\'atica ($\partial_0 h_{\mu\nu}=0$):
\[
\Gamma^i{}_{00} = \tfrac12 \eta^{ij}\left(\partial_0 h_{j0} + \partial_0 h_{0j} - \partial_j h_{00}\right) = -\tfrac12\,\partial_i h_{00}.
\]
La componente temporal de la ecuaci\'on geod\'esica para una part\'icula lenta da $d^2x^i/dt^2 \approx -c^2\Gamma^i{}_{00} = \tfrac{c^2}{2}\partial_i h_{00}$. Igualando con la gravedad newtoniana $d^2x^i/dt^2 = -\partial_i\Phi$:
\[
h_{00} = -\frac{2\Phi}{c^2} \qquad\Longrightarrow\qquad g_{00} = -\left(1 + \frac{2\Phi}{c^2}\right).
\]

\emph{Paso 2: componente relevante del tensor de curvatura.} Descartando los t\'erminos cuadr\'aticos en $\Gamma$ (orden $h^2$) y los t\'erminos con $\partial_0$ (m\'etrica est\'atica):
\[
R^i{}_{0j0} = \partial_j\Gamma^i{}_{00} - \partial_0\Gamma^i{}_{j0} + \cdots \approx \partial_j\Gamma^i{}_{00} = -\tfrac12\,\partial_j\partial_i h_{00} = \frac{1}{c^2}\frac{\partial^2\Phi}{\partial x^i\partial x^j}.
\]

\emph{Paso 3: sustituyendo en la desviaci\'on geod\'esica:}
\[
\frac{d^2\xi^i}{dt^2} = -c^2\,R^i{}_{0j0}\,\xi^j = -\frac{\partial^2\Phi}{\partial x^i \partial x^j}\,\xi^j,
\]
que es exactamente el resultado newtoniano del Ejercicio 7.23. La fuerza de marea relativista $-R^i{}_{0j0}c^2\xi^j$ reproduce la ecuaci\'on de mareas newtoniana en el l\'imite de d\'ebil campo y velocidades peque\~nas.
'''

with open(r'D:\Usuario\Entorno-de-pruebas\Relatividad\Taller\Solución\cap7c.tex', 'w', encoding='utf-8') as f:
    f.write(ch7c)
print('cap7c written')
