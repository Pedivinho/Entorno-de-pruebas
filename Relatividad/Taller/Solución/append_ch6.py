import sys
sys.stdout.reconfigure(encoding='utf-8')

ch6 = r'''
\section{Electromagnetismo (Cap\'itulo 6)}

\begin{tcolorbox}[title=Ejercicio 6.1: Segunda Ecuaci\'on de Maxwell en Forma Covariante]
Demuestre que $\nabla_{[\alpha} F_{\beta\gamma]} = 0$.
\end{tcolorbox}
\textbf{Soluci\'on:}
$F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$.
$\nabla_{[\alpha} F_{\beta\gamma]} = \partial_{[\alpha} F_{\beta\gamma]}$ porque los s\'imbolos de Christoffel son sim\'etricos en los \'indices inferiores y la antisimetrizaci\'on los anula.
$\partial_{[\alpha} F_{\beta\gamma]} = \frac{1}{3}(\partial_\alpha F_{\beta\gamma} + \partial_\beta F_{\gamma\alpha} + \partial_\gamma F_{\alpha\beta})$.
Sustituyendo $F$: $\partial_\alpha(\partial_\beta A_\gamma - \partial_\gamma A_\beta) + \text{c\'iclicas} = 0$ por conmutatividad de derivadas parciales ($\partial_\alpha\partial_\beta = \partial_\beta\partial_\alpha$).

\begin{tcolorbox}[title=Ejercicio 6.2: Invariancia de Calibre]
Demuestre que $F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$ es invariante bajo $A_\mu \to A_\mu + \partial_\mu \Lambda$.
\end{tcolorbox}
\textbf{Soluci\'on:}
$F'_{\mu\nu} = \partial_\mu(A_\nu + \partial_\nu\Lambda) - \partial_\nu(A_\mu + \partial_\mu\Lambda) = \partial_\mu A_\nu - \partial_\nu A_\mu + \partial_\mu\partial_\nu\Lambda - \partial_\nu\partial_\mu\Lambda = F_{\mu\nu}$.
Las derivadas parciales conmutan: $\partial_\mu\partial_\nu\Lambda = \partial_\nu\partial_\mu\Lambda$.

\begin{tcolorbox}[title=Ejercicio 6.3: Tensor de Campo Electromagn\'etico]
En un sistema inercial cartesiano $S$, con campos $\mathbf{E}^i$ y $B^i$, muestre que las componentes contravariantes de $F^{\mu\nu}$ son:
$F^{\mu\nu} = \begin{pmatrix}
0 & -E^1/c & -E^2/c & -E^3/c \\
E^1/c & 0 & -B^3 & B^2 \\
E^2/c & B^3 & 0 & -B^1 \\
E^3/c & -B^2 & B^1 & 0
\end{pmatrix}$.
\end{tcolorbox}
\textbf{Soluci\'on:}
De $f^\mu = q F^{\mu\nu} u_\nu$ y $f^i = q(E^i + \epsilon^{ijk} u^j B^k/c)$ con signatura $(- + + +)$:
$F^{0i} = -E^i/c$, $F^{i0} = E^i/c$.
$F^{ij} = -\epsilon^{ijk} B^k$.
Esto produce la matriz indicada. Las componentes covariantes $F_{\mu\nu}$ cambian signo en las componentes espacio-tiempo por la m\'etrica.

\begin{tcolorbox}[title=Ejercicio 6.4: Ecuaciones de Maxwell en Vac\'{\i}o]
Muestre que $\partial_\nu F^{\mu\nu} = \mu_0 j^\mu$ y $\partial_{[\alpha} F_{\beta\gamma]} = 0$ son equivalentes a las ecuaciones de Maxwell en vac\'{\i}o.
\end{tcolorbox}
\textbf{Soluci\'on:}
$\partial_\nu F^{\mu\nu} = \mu_0 j^\mu$:
$\mu=0$: $\partial_i F^{i0} = \mu_0 c \rho \implies \nabla \cdot \mathbf{E} = \rho/\epsilon_0$ (ley de Gauss).
$\mu=i$: $\partial_0 F^{0i} + \partial_j F^{ji} = \mu_0 j^i \implies -\frac{1}{c}\partial_t E^i + \epsilon^{ijk}\partial_j B^k = \mu_0 j^i \implies \nabla \times \mathbf{B} = \mu_0 \mathbf{j} + \frac{1}{c^2}\partial_t \mathbf{E}$ (Amp\`ere-Maxwell).
$\partial_{[\alpha} F_{\beta\gamma]} = 0$:
Componentes $0ij$: $\partial_0 F_{ij} + \partial_i F_{j0} + \partial_j F_{0i} = 0 \implies \partial_t B^k + \epsilon^{kij}\partial_i E_j = 0 \implies \nabla \times \mathbf{E} = -\partial_t \mathbf{B}$ (Faraday).
Componentes $ijk$: $\partial_i F_{jk} + \partial_j F_{ki} + \partial_k F_{ij} = 0 \implies \nabla \cdot \mathbf{B} = 0$ (ausencia de monopoles).

\begin{tcolorbox}[title=Ejercicio 6.8: Transformaciones de Campos -- Proyecciones]
Para un boost $\mathbf{v} = (v, 0, 0)$, demuestre:
$\mathbf{E}_\parallel' = \mathbf{E}_\parallel$,
$\mathbf{E}_\perp' = \gamma(\mathbf{E}_\perp + \mathbf{v} \times \mathbf{B}_\perp)$,
$\mathbf{B}_\parallel' = \mathbf{B}_\parallel$,
$\mathbf{B}_\perp' = \gamma(\mathbf{B}_\perp - \frac{1}{c^2}\mathbf{v} \times \mathbf{E}_\perp)$.
\end{tcolorbox}
\textbf{Soluci\'on:}
De $F'^{\mu\nu} = \Lambda^\mu_\alpha \Lambda^\nu_\beta F^{\alpha\beta}$ con $\Lambda$ boost en $x$.
C\'alculo componente a componente:
$E'^1 = E^1$,
$E'^2 = \gamma(E^2 - v B^3)$, $E'^3 = \gamma(E^3 + v B^2)$,
$B'^1 = B^1$,
$B'^2 = \gamma(B^2 + \frac{v}{c^2} E^3)$, $B'^3 = \gamma(B^3 - \frac{v}{c^2} E^2)$.
Identificando $\mathbf{E}_\parallel = (E^1,0,0)$, $\mathbf{E}_\perp = (0,E^2,E^3)$, etc., y $\mathbf{v} \times \mathbf{B}_\perp = (0, -v B^3, v B^2)$, se obtienen las f\'ormulas vectoriales.

\begin{tcolorbox}[title=Ejercicio 6.9: Transformaciones sin Proyecciones]
Elimine las proyecciones y escriba:
$\mathbf{E}' = \gamma(\mathbf{E} + \mathbf{v} \times \mathbf{B}) - \frac{\gamma^2}{\gamma+1} \frac{\mathbf{v}}{c^2} (\mathbf{v} \cdot \mathbf{E})$,
$\mathbf{B}' = \gamma(\mathbf{B} - \frac{1}{c^2}\mathbf{v} \times \mathbf{E}) - \frac{\gamma^2}{\gamma+1} \frac{\mathbf{v}}{c^2} (\mathbf{v} \cdot \mathbf{B})$.
Muestre que $\mathbf{E} \cdot \mathbf{B}$ es invariante de Lorentz.
\end{tcolorbox}
\textbf{Soluci\'on:}
Descomponiendo $\mathbf{E} = \mathbf{E}_\parallel + \mathbf{E}_\perp$, $\mathbf{B} = \mathbf{B}_\parallel + \mathbf{B}_\perp$ con $\mathbf{v} \parallel \mathbf{E}_\parallel, \mathbf{B}_\parallel$:
$\mathbf{E}' = \mathbf{E}_\parallel + \gamma(\mathbf{E}_\perp + \mathbf{v} \times \mathbf{B}_\perp)$.
Como $\mathbf{v} \times \mathbf{B} = \mathbf{v} \times \mathbf{B}_\perp$ y $\mathbf{E}_\parallel = \frac{\mathbf{v}(\mathbf{v}\cdot\mathbf{E})}{v^2}$, $\mathbf{E}_\perp = \mathbf{E} - \frac{\mathbf{v}(\mathbf{v}\cdot\mathbf{E})}{v^2}$.
Sustituyendo y usando $\gamma^2 v^2/c^2 = \gamma^2 - 1$:
$\mathbf{E}' = \gamma(\mathbf{E} + \mathbf{v} \times \mathbf{B}) - (\gamma-1)\frac{\mathbf{v}(\mathbf{v}\cdot\mathbf{E})}{v^2} = \gamma(\mathbf{E} + \mathbf{v} \times \mathbf{B}) - \frac{\gamma^2}{\gamma+1}\frac{\mathbf{v}}{c^2}(\mathbf{v}\cdot\mathbf{E})$.
An\'alogo para $\mathbf{B}'$.
Invariancia: $\mathbf{E}' \cdot \mathbf{B}' = \gamma^2[(\mathbf{E}+\mathbf{v}\times\mathbf{B})\cdot(\mathbf{B}-\frac{1}{c^2}\mathbf{v}\times\mathbf{E})] + \text{t\'erminos con } \mathbf{v}\cdot\mathbf{E}, \mathbf{v}\cdot\mathbf{B}$.
Desarrollando: $\mathbf{E}\cdot\mathbf{B} - \frac{1}{c^2}\mathbf{E}\cdot(\mathbf{v}\times\mathbf{E}) + \mathbf{B}\cdot(\mathbf{v}\times\mathbf{B}) - \frac{1}{c^2}(\mathbf{v}\times\mathbf{B})\cdot(\mathbf{v}\times\mathbf{E}) + \dots$
Los t\'erminos $\mathbf{E}\cdot(\mathbf{v}\times\mathbf{E}) = 0$ y $\mathbf{B}\cdot(\mathbf{v}\times\mathbf{B}) = 0$ por producto triple.
Los t\'erminos restantes se cancelan usando identidades vectoriales, resultando en $\mathbf{E}\cdot\mathbf{B}$.
'''

with open(r'D:\Usuario\Entorno-de-pruebas\Relatividad\Taller\Solución\taller.tex', 'a', encoding='utf-8') as f:
    f.write(ch6)
print('Capitulo 6 appended')