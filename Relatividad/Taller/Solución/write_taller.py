import sys
sys.stdout.reconfigure(encoding='utf-8')

content = r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[spanish,es-nodecimaldot]{babel}
\usepackage{amsmath,amssymb,amsfonts,amsthm}
\usepackage{geometry}
\usepackage{graphicx}
\usepackage{fancyhdr}
\usepackage{hyperref}
\usepackage{bm}
\usepackage{cancel}
\usepackage{tcolorbox}
\usepackage{booktabs}

\geometry{top=2.5cm, bottom=2.5cm, left=2.5cm, right=2.5cm}
\pagestyle{fancy}
\fancyhf{}
\rhead{\textbf{Relatividad General}}
\lhead{\textbf{Taller de Ejercicios -- Hobson}}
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
{\scshape\Large Sede Manizales -- Facultad de Ciencias Exactas y Naturales\par}
\vspace{1.5cm}
{\huge\bfseries Taller de Relatividad General\par}
\vspace{0.5cm}
{\Large Soluci\'on Completa y Detallada de Ejercicios Selecci\'on Hobson\par}
\vspace{2cm}

\begin{tcolorbox}[colback=gray!5!white,colframe=gray!60!black,arc=1mm,title=\textbf{Informaci\'on del Documento}]
\textbf{Estudiante:} Samuel Merch\'an \\
\textbf{C\'odigo:} 7356 \\
\textbf{Asignatura:} Relatividad General \\
\textbf{Texto de Referencia:} M. P. Hobson, G. P. Efstathiou, A. N. Lasenby, \emph{General Relativity: An Introduction for Physicists} (Cambridge University Press). \\
\textbf{Signatura M\'etrica:} $(- + + +)$ \\
\textbf{Fecha:} \today
\end{tcolorbox}

\vfill
{\large Manizales, Colombia\par}
\end{titlepage}

\tableofcontents
\newpage
'''

with open(r'D:\Usuario\Entorno-de-pruebas\Relatividad\Taller\Solución\taller.tex', 'w', encoding='utf-8') as f:
    f.write(content)

print('Preamble written')