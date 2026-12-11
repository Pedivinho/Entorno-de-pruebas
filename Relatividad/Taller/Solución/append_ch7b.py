import sys
sys.stdout.reconfigure(encoding='utf-8')

ch7b = r'''
\begin{tcolorbox}[title=Ejercicio 7.14: Componentes covariantes del tensor de curvatura]
Muestre que $R_{abcd}=\tfrac12(\partial_d\partial_a g_{bc}-\partial_d\partial_b g_{ac}+\partial_c\partial_b g_{ad}-\partial_c\partial_a g_{bd}) - g_{ef}(\Gamma^e{}_{ac}\Gamma^f{}_{bd}-\Gamma^e{}_{ad}\Gamma^f{}_{bc})$ y verifique sus simetr\'ias. Muestre adem\'as que en $N$ dimensiones tiene $N^2(N^2-1)/12$ componentes independientes.
\end{tcolorbox}
\textbf{Soluci\'on:}
Partimos de $R^a{}_{bcd}=\partial_c\Gamma^a{}_{db}-\partial_d\Gamma^a{}_{cb}+\Gamma^a{}_{ec}\Gamma^e{}_{db}-\Gamma^a{}_{ed}\Gamma^e{}_{cb}$ y bajamos el primer \'indice: $R_{abcd}=g_{ae}R^e{}_{bcd}$. Sustituyendo $\Gamma^a{}_{bc}=\tfrac12 g^{ae}(\partial_b g_{de}+\partial_c g_{be}-\partial_e g_{bc})$:
\[
g_{ae}\partial_c\Gamma^e{}_{db} = \tfrac12 g_{ae}g^{ef}\partial_c(\partial_d g_{bf}+\partial_b g_{df}-\partial_f g_{db})
= \tfrac12(\partial_c\partial_d g_{ab}+\partial_c\partial_b g_{ad}-\partial_c\partial_a g_{db}),
\]
pues $g_{ae}g^{ef}=\delta_a{}^f$ y $\partial_c g_{ae}$ se cancela con $-\partial_c\partial_f g_{db}$ al renombrar. An\'alogamente,
\[
g_{ae}\partial_d\Gamma^e{}_{cb} = \tfrac12(\partial_d\partial_c g_{ab}+\partial_d\partial_b g_{ac}-\partial_d\partial_a g_{cb}).
\]
Restando, los t\'erminos $\partial_c\partial_d g_{ab}$ se cancelan y queda la parte de segundas derivadas de la f\'ormula pedida. Los t\'erminos cuadr\'aticos ya est\'an bajados: $g_{ae}\Gamma^e{}_{ec}\Gamma^f{}_{db} - g_{ae}\Gamma^e{}_{ed}\Gamma^f{}_{cb}$, que reordenando \'indices da $-g_{ef}(\Gamma^e{}_{ac}\Gamma^f{}_{bd}-\Gamma^e{}_{ad}\Gamma^f{}_{bc})$. Esto completa la demostraci\'on.

\textbf{Simetr\'ias.}
\begin{itemize}
\item \emph{Antisimetr\'ia en los dos primeros \'indices} $(R_{abcd}=-R_{bacd})$: los cuatro t\'erminos de segundas derivadas se agrupan en pares $(ab)$ que se intercambian con signo, y los t\'erminos cuadr\'aticos tambi\'en cambian de signo.
\item \emph{Antisimetr\'ia en los dos \'ultimos} $(R_{abcd}=-R_{abdc})$: evidente de la definici\'on original $R^a{}_{[bcd]}=0$ (identidad de Bianchi primera, pues la torsi\'on es nula), o directamente de la f\'ormula expl\'icita.
\item \emph{Simetr\'ia por pares} $(R_{abcd}=R_{cdab})$: cada t\'ermino $\partial_d\partial_a g_{bc}$ tiene su compa\~nero $\partial_b\partial_c g_{ad}$ etc.; como las derivadas parciales conmutan y $g_{ef}$ es sim\'etrica, los pares $(ab)\leftrightarrow(cd)$ se intercambian sin alterar la suma.
\item \emph{Primera identidad de Bianchi}: $R_{abcd}+R_{acdb}+R_{adbc}=0$, verificable sumando la f\'ormula expl\'icita en las permutaciones c\'iclicas.
\end{itemize}

\textbf{Conteo de componentes.} Por la antisimetr\'ia en cada par, cada par $(ab)$ toma $M=N(N-1)/2$ valores. La simetr\'ia por pares da entonces $M(M+1)/2$ componentes. La identidad de Bianchi impone una constricci\'on por cada cu\'adruple de \'indices distintos: $\binom{N}{4}=N(N-1)(N-2)(N-3)/24$ restricciones. As\'i:
\[
\frac{M(M+1)}{2}-\binom{N}{4}
= \frac{N(N-1)(N^2-N+2)}{8} - \frac{N(N-1)(N-2)(N-3)}{24}
= \frac{2N^2(N-1)(N+1)}{24} = \frac{N^2(N^2-1)}{12}.
\]
Para $N=4$: $16\cdot 15/12 = 20$ componentes independientes, como es bien conocido.

\begin{tcolorbox}[title=Ejercicio 7.18: Formas expl\'icitas del tensor de Ricci]
Calcule formas expl\'icitas de $R_{ab}$ y del escalar $R$ en t\'erminos de la m\'etrica, la conexi\'on y sus derivadas parciales.
\end{tcolorbox}
\textbf{Soluci\'on:}
Bajando el \'indice del tensor de curvatura y contrayendo $c$ con $a$:
\[
R_{ab} = R^c{}_{acb} = \partial_c\Gamma^c{}_{ba} - \partial_a\Gamma^c{}_{cb} + \Gamma^c{}_{ec}\Gamma^e{}_{ba} - \Gamma^c{}_{ea}\Gamma^e{}_{cb},
\]
o, usando la simetr\'ia $\Gamma^c{}_{ab}=\Gamma^c{}_{ba}$,
\[
\boxed{R_{ab} = \partial_c\Gamma^c{}_{ab} - \partial_b\Gamma^c{}_{ac} + \Gamma^c{}_{ab}\Gamma^d{}_{cd} - \Gamma^d{}_{ac}\Gamma^c{}_{bd}.}
\]
Sustituyendo $\Gamma^c{}_{ab}=\tfrac12 g^{cd}(\partial_a g_{db}+\partial_b g_{da}-\partial_d g_{ab})$ y $\Gamma^d{}_{cd}=\partial_c(\ln\sqrt{|g|})$ (Ejercicio 3.7), se obtiene la forma puramente m\'etrica:
\[
R_{ab} = \tfrac12 g^{cd}\left(\partial_c\partial_b g_{ad} + \partial_d\partial_a g_{bc} - \partial_d\partial_b g_{ac} - \partial_c\partial_a g_{bd}\right) + g^{cd}\left(\Gamma^e{}_{ab}\Gamma_{dec} - \Gamma^e{}_{ac}\Gamma_{deb}\right).
\]
El escalar de curvatura es la traza:
\[
R = g^{ab}R_{ab} = g^{ab}\left(\partial_c\Gamma^c{}_{ab} - \partial_b\Gamma^c{}_{ac}\right) + g^{ab}\left(\Gamma^c{}_{ab}\Gamma^d{}_{cd} - \Gamma^d{}_{ac}\Gamma^c{}_{bd}\right).
\]

\begin{tcolorbox}[title=Ejercicio 7.19: Simetr\'ia del tensor de Ricci]
Demuestre que el tensor de Ricci $R_{ab}$ es sim\'etrico.
\end{tcolorbox}
\textbf{Soluci\'on:}
Usando la forma expl\'icita del Ejercicio 7.18, la parte antisim\'etrica es
\[
R_{ab}-R_{ba} = \tfrac12 g^{cd}\left(\partial_c\partial_b g_{ad} + \partial_d\partial_a g_{bc} - \partial_d\partial_b g_{ac} - \partial_c\partial_a g_{bd}\right) - (a\leftrightarrow b \text{ en los t\'erminos cuadr\'aticos}) .
\]
En el bloque de segundas derivadas, renombramos los \'indices mudos $c\leftrightarrow d$ en el segundo y cuarto t\'ermino: cada t\'ermino se cancela con su pareja porque $\partial_c\partial_d=\partial_d\partial_c$ y $g^{cd}$ es sim\'etrica. En los t\'erminos cuadr\'aticos,
\[
g^{cd}(\Gamma^e{}_{ab}\Gamma_{dec}-\Gamma^e{}_{ac}\Gamma_{deb}) - g^{cd}(\Gamma^e{}_{ba}\Gamma_{dbc}-\Gamma^e{}_{bc}\Gamma_{dba}),
\]
renombrando $d\leftrightarrow c$ en el segundo t\'ermino de cada par y usando $\Gamma_{dec}=g_{df}g_{eg}\Gamma^f{}_{ec}$ con la simetr\'ia de $\Gamma^e{}_{ab}$ en $(ab)$, los t\'erminos tambi\'en se cancelan dos a dos. Por tanto $R_{ab}-R_{ba}=0$, es decir, $R_{ab}=R_{ba}$: el tensor de Ricci de una conexi\'on Levi-Civita es sim\'etrico.
'''

with open(r'D:\Usuario\Entorno-de-pruebas\Relatividad\Taller\Solución\cap7b.tex', 'w', encoding='utf-8') as f:
    f.write(ch7b)
print('cap7b written')
