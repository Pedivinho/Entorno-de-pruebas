import sys
sys.stdout.reconfigure(encoding='utf-8')

ch5 = r'''
\section{Relatividad Especial (Cap\'itulo 5)}

\begin{tcolorbox}[title=Ejercicio 5.5: Movimiento Hiperb\'olico -- 4-Velocidad]
Para una nave con aceleraci\'on propia constante $a$ en direcci\'on $x$: $t(\tau) = \frac{c}{a} \sinh(a\tau/c)$, $x(\tau) = \frac{c^2}{a} (\cosh(a\tau/c) - 1)$.
Muestre que la 4-velocidad es $u^\mu = (c \cosh(a\tau/c), c \sinh(a\tau/c), 0, 0)$.
Verifique $u_\mu u^\mu = -c^2$ y que la 3-velocidad es $\mathbf{v} = (c \tanh(a\tau/c), 0, 0)$.
\end{tcolorbox}
\textbf{Soluci\'on:}
$u^\mu = \frac{dx^\mu}{d\tau}$:
$u^0 = \frac{d}{d\tau}(c t) = c \cosh(a\tau/c)$,
$u^1 = \frac{d}{d\tau} x = c \sinh(a\tau/c)$,
$u^2 = u^3 = 0$.
Norma con signatura $(- + + +)$: $u_\mu u^\mu = -(u^0)^2 + (u^1)^2 = -c^2 \cosh^2 + c^2 \sinh^2 = -c^2$.
3-velocidad: $v^x = \frac{dx}{dt} = \frac{dx/d\tau}{dt/d\tau} = \frac{c \sinh}{c \cosh} = c \tanh(a\tau/c)$.

\begin{tcolorbox}[title=Ejercicio 5.6: Movimiento Hiperb\'olico -- 4-Aceleraci\'on]
Muestre que la 4-aceleraci\'on es $a^\mu = (a \sinh(a\tau/c), a \cosh(a\tau/c), 0, 0)$.
Verifique $a_\mu a^\mu = a^2$ y que la magnitud de la 3-aceleraci\'on en el sistema de reposo instant\'aneo es $a$.
\end{tcolorbox}
\textbf{Soluci\'on:}
$a^\mu = \frac{du^\mu}{d\tau}$:
$a^0 = \frac{d}{d\tau}(c \cosh(a\tau/c)) = a \sinh(a\tau/c)$,
$a^1 = \frac{d}{d\tau}(c \sinh(a\tau/c)) = a \cosh(a\tau/c)$,
$a^2 = a^3 = 0$.
Norma: $a_\mu a^\mu = -(a^0)^2 + (a^1)^2 = -a^2 \sinh^2 + a^2 \cosh^2 = a^2$.
En el SRI ($\tau=0$): $u^\mu = (c, 0, 0, 0)$, $a^\mu = (0, a, 0, 0)$, luego la 3-aceleraci\'on tiene magnitud $a$.

\begin{tcolorbox}[title=Ejercicio 5.13: Efecto Compton]
Un fot\'on de energ\'ia $E$ choca con un electr\'on en reposo de masa $m_0$. El fot\'on se desv\'ia un \'angulo $\theta$ y su energ\'ia reduce a $E'$. Demuestre:
$\frac{1}{m_0 c^2}\left(\frac{1}{E'} - \frac{1}{E}\right) = 1 - \cos\theta$.
Deduce $\Delta\lambda = \frac{h}{m_0 c}(1 - \cos\theta)$ y halle el \'angulo de m\'aximo incremento de longitud de onda.
\end{tcolorbox}
\textbf{Soluci\'on:}
Conservaci\'on del 4-momento: $P_\gamma + P_e = P_\gamma' + P_e'$.
$P_\gamma = (E/c, \mathbf{p})$, $P_e = (m_0 c, \mathbf{0})$, $P_\gamma' = (E'/c, \mathbf{p}')$.
Elevando al cuadrado la reorganizaci\'on $(P_\gamma - P_\gamma' + P_e)^2 = P_e'^2 = -m_0^2 c^2$:
$P_\gamma^2 + P_\gamma'^2 + P_e^2 - 2 P_\gamma \cdot P_\gamma' + 2 P_\gamma \cdot P_e - 2 P_\gamma' \cdot P_e = -m_0^2 c^2$.
Como $P_\gamma^2 = 0$, $P_\gamma'^2 = 0$, $P_e^2 = -m_0^2 c^2$:
$-2 P_\gamma \cdot P_\gamma' + 2 P_\gamma \cdot P_e - 2 P_\gamma' \cdot P_e = 0$.
En el sistema del electr\'on inicial: $P_\gamma \cdot P_e = -E m_0$, $P_\gamma' \cdot P_e = -E' m_0$,
$P_\gamma \cdot P_\gamma' = -\frac{EE'}{c^2}(1 - \cos\theta)$.
Sustituyendo: $2\frac{EE'}{c^2}(1 - \cos\theta) - 2E m_0 + 2E' m_0 = 0$.
Dividiendo por $2 m_0 E E'$: $\frac{1}{m_0 c^2}\left(\frac{1}{E'} - \frac{1}{E}\right) = 1 - \cos\theta$.
Usando $E = hc/\lambda$: $\Delta\lambda = \lambda' - \lambda = \frac{h}{m_0 c}(1 - \cos\theta)$.
M\'aximo incremento: $\cos\theta = -1 \implies \theta = \pi$, $\Delta\lambda_{\text{max}} = \frac{2h}{m_0 c}$.

\begin{tcolorbox}[title=Ejercicio 5.16: 4-Fuerza Pura]
Para una 4-fuerza pura $f^\mu$ actuando sobre una part\'icula de masa $m_0$, demuestre que $u_\mu f^\mu = 0$.
\end{tcolorbox}
\textbf{Soluci\'on:}
La 4-velocidad satisface $u_\mu u^\mu = -c^2$.
Derivando respecto al tiempo propio $\tau$: $\frac{d}{d\tau}(u_\mu u^\mu) = 2 u_\mu a^\mu = 0 \implies u_\mu a^\mu = 0$.
Para una fuerza pura, $f^\mu = m_0 a^\mu$ (sin t\'ermino de masa variable).
Por tanto $u_\mu f^\mu = m_0 u_\mu a^\mu = 0$.
'''

with open(r'D:\Usuario\Entorno-de-pruebas\Relatividad\Taller\Solución\taller.tex', 'a', encoding='utf-8') as f:
    f.write(ch5)
print('Capitulo 5 appended')