# Builds determinants_chapter_test.json (the question data lives here). Run: python3 build_json.py
# Adapted from tests/straight-lines/build_json.py (same fields, same order rule: MCQs first, then numericals).
import json, os
D = os.path.dirname(os.path.abspath(__file__))
Q = []
def mcq(types, level, shape, ideas, q, opts, ans, sol, oi):
    Q.append(dict(kind='mcq', type_ids=types, level=level, shape=shape, ideas=ideas, question=q,
                  options=dict(zip('ABCD', opts)), answer=ans, worked_solution=sol, option_ideas=oi))
def num(types, level, shape, ideas, q, ans, sol, slips):
    Q.append(dict(kind='numerical', type_ids=types, level=level, shape=shape, ideas=ideas, question=q,
                  answer_int=ans, worked_solution=sol, slip_answers=[dict(value=v, idea=i) for v, i in slips]))

# ---------------- MCQ ----------------
mcq(['DT22'], 2, 'single', ['for order $n$, $\\operatorname{adj}(\\operatorname{adj}A)=|A|^{n-2}A$, so an entry-level question (not only a determinant) can be answered'],
 r"Let $A=\begin{bmatrix}1&2&3\\0&2&1\\0&0&-1\end{bmatrix}$ and $B=\operatorname{adj}(\operatorname{adj}A)$. The sum of all the entries of the matrix $B-A$ is",
 [r"$-72$", r"$-24$", r"$0$", r"$24$"], 'B',
 r"1. $A$ is upper triangular, so $|A|=1\cdot2\cdot(-1)=-2$. 2. For a matrix of order $3$, $\operatorname{adj}(\operatorname{adj}A)=|A|^{3-2}A=-2A$, so $B-A=-3A$. 3. The sum of the entries of $A$ is $1+2+3+2+1-1=8$. 4. The required sum is $-3\times8=-24$.",
 {'A': 'used the power $n$ instead of $n-2$: $\\operatorname{adj}(\\operatorname{adj}A)=|A|^{3}A=-8A$, giving $-9\\times8$', 'C': 'took $\\operatorname{adj}(\\operatorname{adj}A)=A$', 'D': 'used the power $n-1$: $|A|^{2}A=4A$, giving $3\\times8$'})

mcq(['DT20', 'DT19'], 3, 'chain', ['$\\sum_k a_{ik}A_{jk}=|A|\\delta_{ij}$, so $C=|A|I$ and $\\operatorname{tr}C=3|A|$', '$A^{-1}=\\frac{\\operatorname{adj}A}{|A|}$ with $\\operatorname{adj}A$ the TRANSPOSE of the cofactor matrix: $(A^{-1})_{23}=\\frac{A_{32}}{|A|}$'],
 r"Let $A=\begin{bmatrix}2&-1&1\\1&0&3\\0&1&\alpha\end{bmatrix}$, where $\alpha\in\mathbb{R}$, and let $A_{ij}$ denote the cofactor of the entry $a_{ij}$. Let $C=[c_{ij}]$ be the $3\times3$ matrix with $c_{ij}=\sum_{k=1}^{3}a_{ik}A_{jk}$. If the sum of the diagonal entries of $C$ is $15$, then the entry in the second row and third column of $A^{-1}$ is",
 [r"$-1$", r"$-\frac{2}{5}$", r"$-\frac{1}{3}$", r"$1$"], 'A',
 r"1. The sum of the products of the entries of row $i$ with the cofactors of row $j$ is $|A|$ when $i=j$ and $0$ otherwise, so $C=|A|\,I$ and its trace is $3|A|=15$, i.e. $|A|=5$ (indeed $|A|=\alpha-5$, so $\alpha=10$). 2. $A^{-1}=\frac{1}{|A|}\operatorname{adj}A$, and $\operatorname{adj}A$ is the transpose of the cofactor matrix, so the $(2,3)$ entry of $A^{-1}$ is $\frac{A_{32}}{|A|}$. 3. $A_{32}=(-1)^{3+2}\begin{vmatrix}2&1\\1&3\end{vmatrix}=-5$. 4. The entry is $\frac{-5}{5}=-1$.",
 {'B': 'forgot the transpose: used $\\frac{A_{23}}{|A|}=\\frac{-2}{5}$', 'C': 'took the trace of $C$ as $|A|$ (missed that each of the 3 diagonal entries is $|A|$): $|A|=15$, entry $\\frac{-5}{15}$', 'D': 'used the minor $5$ without the sign $(-1)^{3+2}$'})

mcq(['DT35'], 3, 'single', ['$A(A-2I)=O$ with $A-2I\\neq O$: a non-zero column of $A-2I$ is sent to $0$ by $A$, so $A$ is singular; a matrix that may be singular must not be cancelled'],
 r"Let $A$ be a $3\times3$ real matrix such that $A^2=2A$ and $A\neq2I$, where $I$ is the identity matrix of order $3$. Which one of the following is necessarily true?",
 [r"$|A|=0$", r"$|A|=8$", r"$|A-2I|=0$", r"$A=O$"], 'A',
 r"1. $A^2-2A=O$ factors as $A(A-2I)=O$. 2. If $|A|\neq0$, multiplying on the left by $A^{-1}$ gives $A-2I=O$, which is excluded; hence $|A|=0$. 3. The other statements can fail: $A=\operatorname{diag}(2,0,0)$ satisfies the conditions with $A\neq O$ and $|A|=0\neq8$, and $A=O$ satisfies them with $|A-2I|=-8\neq0$.",
 {'B': 'took determinants, $|A|^2=8|A|$, and cancelled $|A|$ although it may be $0$', 'C': 'put the singular factor on the wrong side: $A-2I$ need not be singular ($A=O$)', 'D': 'cancelled the factor $A-2I$ as if $A(A-2I)=O$ forced $A=O$'})

mcq(['DT04', 'DT03'], 4, 'chain', ['the roots of $|A-xI|=0$ give $\\operatorname{tr}A$ and $|A|$; Cayley-Hamilton: $A^2-(\\operatorname{tr}A)A+|A|I=O$', 'reduce $A^6$ with that relation: $x^6=q(x)(x^2-x-2)+\\alpha x+\\beta$, evaluate at the roots'],
 r"Let $A$ be a $2\times2$ real matrix such that the roots of the equation $|A-xI|=0$ are $2$ and $-1$, where $I$ is the identity matrix of order $2$. If $A^{6}=\alpha A+\beta I$ for some real numbers $\alpha,\beta$, then $\alpha+\beta$ is equal to",
 [r"$1$", r"$7$", r"$22$", r"$43$"], 'D',
 r"1. $|A-xI|=x^2-(\operatorname{tr}A)x+|A|$ has roots $2$ and $-1$, so $\operatorname{tr}A=1$ and $|A|=-2$. 2. By Cayley-Hamilton, $A^2-A-2I=O$. 3. Write $x^6=q(x)(x^2-x-2)+\alpha x+\beta$; then $A^6=\alpha A+\beta I$. Putting $x=2$: $2\alpha+\beta=64$; putting $x=-1$: $-\alpha+\beta=1$. So $\alpha=21$, $\beta=22$ (unique, since $A$ is not a multiple of $I$: its two roots differ). 4. $\alpha+\beta=43$.",
 {'A': 'wrong sign of the trace term: used $A^2+A-2I=O$ ($\\alpha=-21$, $\\beta=22$)', 'B': 'wrong sign of the determinant term: used $A^2-A+2I=O$ ($\\alpha=5$, $\\beta=2$)', 'C': 'gave $\\beta$ alone'})

mcq(['DT06'], 3, 'single', ['a cyclic shift of three columns is an even permutation; adding a multiple of one row to another changes nothing; a factor of a row comes out once; one row interchange changes the sign'],
 r"If $\begin{vmatrix}x&y&z\\p&q&r\\a&b&c\end{vmatrix}=4$, then $\begin{vmatrix}y&z&x\\b+2q&c+2r&a+2p\\-3q&-3r&-3p\end{vmatrix}$ is equal to",
 [r"$-12$", r"$-4$", r"$12$", r"$108$"], 'C',
 r"1. Move the third column to the front: the columns $(y,z,x)$ become $(x,y,z)$ by a cyclic shift, which is two interchanges, so the value does not change: $\begin{vmatrix}x&y&z\\a+2p&b+2q&c+2r\\-3p&-3q&-3r\end{vmatrix}$. 2. $R_2\to R_2+\frac23R_3$ gives the row $(a,b,c)$. 3. Take $-3$ out of $R_3$: $-3\begin{vmatrix}x&y&z\\a&b&c\\p&q&r\end{vmatrix}$. 4. Interchanging $R_2$ and $R_3$ gives $-3\times(-4)=12$.",
 {'A': 'counted the cyclic shift of the columns as one interchange (one sign change too many)', 'B': 'did not take out the factor $-3$ of the last row', 'D': 'took out $(-3)^3$ from one row, as for the whole matrix'})

mcq(['DT34'], 2, 'single', ['$M^T=-M$ gives $|M|=(-1)^n|M|$: an odd-order skew-symmetric matrix has determinant $0$; an even-order one need not'],
 r"For $n\ge2$, let $M_n$ be the $n\times n$ matrix whose entry in row $i$ and column $j$ is $i^2-j^2$. The value of $\det(M_2)+\det(M_3)$ is",
 [r"$0$", r"$9$", r"$18$", r"$81$"], 'B',
 r"1. $m_{ji}=j^2-i^2=-m_{ij}$, so each $M_n$ is skew-symmetric. 2. $M_3^T=-M_3$ gives $|M_3|=(-1)^3|M_3|$, so $\det(M_3)=0$. 3. $M_2=\begin{bmatrix}0&-3\\3&0\end{bmatrix}$, so $\det(M_2)=0-(-3)(3)=9$ (order $2$ is even, so the zero rule does not apply). 4. The sum is $9$.",
 {'A': 'applied the odd-order rule to $M_2$ as well', 'C': 'took $\\det(M_3)$ to be $9$ too (no zero rule for odd order)', 'D': 'squared once more: took $\\det(M_2)=(3^2)^2$'})

mcq(['DT07'], 2, 'single', ['$\\cos\\theta+\\cos(\\theta+2\\beta)=2\\cos\\beta\\cos(\\theta+\\beta)$ in every row, so $C_1+C_3=2\\cos\\beta\\,C_2$: dependent columns give $0$'],
 r"For all real $\alpha,\beta,\gamma,\delta$, the determinant $\begin{vmatrix}\cos\alpha&\cos(\alpha+\beta)&\cos(\alpha+2\beta)\\\cos\gamma&\cos(\gamma+\beta)&\cos(\gamma+2\beta)\\\cos\delta&\cos(\delta+\beta)&\cos(\delta+2\beta)\end{vmatrix}$ is equal to",
 [r"$0$", r"$1$", r"$\cos\beta$", r"$2\cos\beta$"], 'A',
 r"1. In each row, $\cos\theta+\cos(\theta+2\beta)=2\cos(\theta+\beta)\cos\beta$. 2. So $C_1+C_3-2\cos\beta\,C_2$ is the zero column: the columns are dependent. 3. Hence the determinant is $0$ for all $\alpha,\beta,\gamma,\delta$.",
 {'B': 'treated it like a rotation-type trigonometric determinant, whose value is $1$', 'C': 'guessed from the single middle-column factor without expanding', 'D': 'took the multiplier in $C_1+C_3=2\\cos\\beta\\,C_2$ as the value of the determinant'})

mcq(['DT08'], 3, 'single', ['$1+\\omega+\\omega^2=0$ and $\\omega^3=1$: adding the columns takes out $x-1$; the circulant form $a^3+b^3+c^3-3abc$ gives the rest'],
 r"Let $\omega\neq1$ be a cube root of unity and, for real $x$, $\Delta(x)=\begin{vmatrix}x&\omega&\omega^2\\\omega&\omega^2&x\\\omega^2&x&\omega\end{vmatrix}$. The sum of all the distinct real values of $x$ for which $\Delta(x)=0$ is",
 [r"$-2$", r"$-1$", r"$0$", r"$1$"], 'B',
 r"1. The rows are cyclic shifts of $(a,b,c)=(x,\omega,\omega^2)$, so $\Delta=-(a^3+b^3+c^3-3abc)$. 2. With $\omega^3=1$: $a^3+b^3+c^3-3abc=x^3+1+1-3x\cdot\omega^3=x^3-3x+2$. 3. $x^3-3x+2=(x-1)^2(x+2)$ (adding the columns already shows the factor $x+\omega+\omega^2=x-1$). 4. The distinct real roots are $1$ and $-2$; their sum is $-1$.",
 {'A': 'took out $x-1$ by adding the columns and then kept only the root of the remaining factor', 'C': 'counted the repeated root $1$ twice', 'D': 'stopped after the factor $x-1$ from adding the columns'})

mcq(['DT10'], 3, 'single', ['every row is $(x,x,x)$ plus one diagonal term: subtract rows, $\\Delta(x)=abc+x(ab+bc+ca)=abc\\left(1+x\\sum\\frac1a\\right)$, linear in $x$'],
 r"For non-zero real numbers $a,b,c$, let $\Delta(x)=\begin{vmatrix}x+a&x&x\\x&x+b&x\\x&x&x+c\end{vmatrix}$. If $\Delta(1)=11$ and $\Delta(-1)=-5$, then $\frac1a+\frac1b+\frac1c$ is equal to",
 [r"$-\frac{8}{3}$", r"$\frac{3}{8}$", r"$\frac{8}{3}$", r"$\frac{11}{3}$"], 'C',
 r"1. $R_1\to R_1-R_3$, $R_2\to R_2-R_3$: the rows become $(a,0,-c)$, $(0,b,-c)$, $(x,x,x+c)$. 2. Expanding, $\Delta(x)=abc+x(ab+bc+ca)$: it is linear in $x$. 3. $abc+(ab+bc+ca)=11$ and $abc-(ab+bc+ca)=-5$ give $abc=3$, $ab+bc+ca=8$. 4. $\frac1a+\frac1b+\frac1c=\frac{ab+bc+ca}{abc}=\frac83$.",
 {'A': 'sign slip in the $x$-term of the expansion ($\\Delta=abc-x(ab+bc+ca)$)', 'B': 'inverted the ratio: $\\frac{abc}{ab+bc+ca}$', 'D': 'took $\\Delta(1)=abc\\sum\\frac1a$, dropping the $1$ in $abc\\left(1+x\\sum\\frac1a\\right)$'})

mcq(['DT12a'], 3, 'single', ['the rows share $\\sin^2x$, $\\cos^2x$, $\\sin4x$ plus constants: row differences are constant rows and $C_1+C_2$ uses $\\sin^2x+\\cos^2x=1$, so $f=5+4\\sin4x$'],
 r"Let $f(x)=\begin{vmatrix}\sin^2x&\cos^2x-2&2+\sin4x\\2+\sin^2x&\cos^2x&\sin4x-1\\\sin^2x-1&\cos^2x-1&2+\sin4x\end{vmatrix}$. The number of values of $x$ in $[0,\pi]$ for which $f(x)=3$ is",
 [r"$0$", r"$2$", r"$4$", r"$5$"], 'C',
 r"1. $R_1\to R_1-R_3$ and $R_2\to R_2-R_3$ leave the constant rows $(1,-1,0)$ and $(3,1,-3)$. 2. Then $C_1\to C_1+C_2$ makes the third row $(\sin^2x+\cos^2x-2,\ \cos^2x-1,\ 2+\sin4x)=(-1,\ \cos^2x-1,\ 2+\sin4x)$ and the first two rows $(0,-1,0)$, $(4,1,-3)$. 3. The first row has the single non-zero entry $-1$ in position $(1,2)$, whose sign is $-$, so $f(x)=\begin{vmatrix}4&-3\\-1&2+\sin4x\end{vmatrix}=8+4\sin4x-3=5+4\sin4x$. 4. $f(x)=3$ means $\sin4x=-\frac12$; for $x\in[0,\pi]$, $4x\in[0,4\pi]$ (two periods), with two solutions in each period: $4$ values.",
 {'A': 'lost the factor $4$: took $f=5+\\sin4x$, so $\\sin4x=-2$ has no solution', 'B': 'counted the solutions of $\\sin4x=-\\frac12$ over one period of $4x$ only', 'D': 'lost the constant $2$ from the constant rows: took $f=3+4\\sin4x$, so $\\sin4x=0$ ($5$ values)'})

mcq(['DT12b'], 3, 'single', ['expand and combine with $\\sin^2\\theta+\\cos^2\\theta=1$: $f(\\theta)=\\sin2\\theta-1$', 'range on the interval: the maximum of $\\sin2\\theta$ is inside it, not at an end'],
 r"Let $f(\theta)=\begin{vmatrix}1&\sin\theta&1\\\sin\theta&1&\cos\theta\\1&\cos\theta&1\end{vmatrix}$. The set of all values of $f(\theta)$ for $\theta\in\left[\frac{\pi}{6},\frac{\pi}{2}\right]$ is",
 [r"$[-2,\,0]$", r"$\left[-1,\,\frac{\sqrt3}{2}-1\right]$", r"$[-1,\,0]$", r"$[0,\,1]$"], 'C',
 r"1. Expanding along the first row: $f=1(1-\cos^2\theta)-\sin\theta(\sin\theta-\cos\theta)+1(\sin\theta\cos\theta-1)$. 2. $=1-\cos^2\theta-\sin^2\theta+2\sin\theta\cos\theta-1=\sin2\theta-1$. 3. For $\theta\in\left[\frac\pi6,\frac\pi2\right]$, $2\theta\in\left[\frac\pi3,\pi\right]$, where $\sin2\theta$ takes every value in $[0,1]$ (the value $1$ at $\theta=\frac\pi4$, the value $0$ at $\theta=\frac\pi2$). 4. So $f$ takes every value in $[-1,0]$.",
 {'A': 'used the full range $[-1,1]$ of $\\sin2\\theta$, ignoring the interval', 'B': 'used only the values at the two ends of the interval', 'D': 'dropped the constant $-1$: took $f=\\sin2\\theta$'})

mcq(['DT13'], 3, 'single', ['expand the determinant into a cubic, factor it, and keep only its REAL roots (the quadratic factor has none)'],
 r"The product of all the real roots of the equation $\begin{vmatrix}x+1&-2&3\\-x&-2&2x\\-2&x+1&-x\end{vmatrix}=0$ is",
 [r"$-6$", r"$-3$", r"$2$", r"$6$"], 'B',
 r"1. Expanding along the first row: $(x+1)\big(2x-2x(x+1)\big)+2\big(x^2+4x\big)+3\big(-x^2-x-4\big)$. 2. $=-2x^3-3x^2+5x-12=-(x+3)(2x^2-3x+4)$. 3. The quadratic factor has discriminant $9-32<0$: no real root. 4. The only real root is $-3$, so the product is $-3$.",
 {'A': 'used Vieta for the cubic: the product of ALL three roots, $-\\frac{12}{2}$', 'C': 'took the product of the roots of the quadratic factor', 'D': 'sign slip in Vieta for the cubic'})

mcq(['DT17'], 3, 'single', ['area $=\\frac12\\left|\\begin{vmatrix}x_1&y_1&1\\\\x_2&y_2&1\\\\x_3&y_3&1\\end{vmatrix}\\right|$: the absolute value gives two equations'],
 r"The points $A(k,\,2k)$, $B(2,\,3)$ and $C(4,\,k)$ are the vertices of a triangle of area $3$ square units. The product of all the real values of $k$ is",
 [r"$6$", r"$18$", r"$108$", r"$135$"], 'C',
 r"1. $\begin{vmatrix}k&2k&1\\2&3&1\\4&k&1\end{vmatrix}=k(3-k)-2k(2-4)+(2k-12)=-k^2+9k-12$. 2. Area $3$: $|-k^2+9k-12|=6$. 3. $-k^2+9k-12=6$ gives $k^2-9k+18=0$ ($k=3,6$); $-k^2+9k-12=-6$ gives $k^2-9k+6=0$ (two real roots, product $6$). 4. All four values are real; the product is $18\times6=108$.",
 {'A': 'kept only the equation with $-6$ on the right', 'B': 'dropped the absolute value: kept only the equation with $+6$', 'D': 'forgot the factor $\\frac12$: used $|\\ldots|=3$, products $15\\times9$'})

mcq(['DT23'], 2, 'single', ['a square system has a unique solution exactly when its coefficient determinant is non-zero; exclude the roots of $\\Delta=0$'],
 r"The number of integers $k$ with $-5\le k\le5$ for which the system of equations $x+ky+z=1$, $2x+y+kz=2$, $x+y+z=k$ has a unique solution is",
 [r"$2$", r"$9$", r"$10$", r"$11$"], 'B',
 r"1. $\Delta=\begin{vmatrix}1&k&1\\2&1&k\\1&1&1\end{vmatrix}=(1-k)-k(2-k)+1=k^2-3k+2=(k-1)(k-2)$. 2. A unique solution exists exactly when $\Delta\neq0$, i.e. $k\neq1,2$. 3. There are $11$ integers from $-5$ to $5$; removing $1$ and $2$ leaves $9$.",
 {'A': 'counted the roots of $\\Delta=0$ instead of excluding them', 'C': 'excluded only one root of $\\Delta=0$', 'D': 'excluded nothing'})

mcq(['DT24b'], 3, 'single', ['two unknown coefficients: $\\Delta=0$ gives only one relation; write the third equation as $p(\\text{first})+q(\\text{second})$ using the known coefficients AND the constants'],
 r"If the system of equations $x+\alpha y+2z=3$, $2x-y+z=1$, $4x+3y+\beta z=7$ has infinitely many solutions, then $\alpha\beta$ is equal to",
 [r"$3$", r"$5$", r"$8$", r"$10$"], 'D',
 r"1. With infinitely many solutions, the third equation is $p(\text{first})+q(\text{second})$ (the first two are independent). 2. From the $x$-coefficients and the constants: $p+2q=4$, $3p+q=7$, so $p=2$, $q=1$. 3. $y$: $2\alpha-1=3$, so $\alpha=2$; $z$: $\beta=2\cdot2+1\cdot1=5$. 4. $\alpha\beta=10$. (Check: $\Delta=0$ and the system is consistent.)",
 {'A': 'sign slip in $q$ ($q=-1$): $\\alpha=1$, $\\beta=3$', 'B': 'slip solving $2\\alpha-1=3$ (took $\\alpha=1$), $\\beta=5$', 'C': 'left out the second equation in the $z$-coefficient: $\\beta=4$'})

mcq(['DT24c', 'DT25'], 4, 'chain', ['$\\Delta=0$ gives the candidates $\\lambda=-2,4$; the parameter is also on the right side, so each candidate must be put back', 'singular + consistent constants = infinitely many; singular + inconsistent = no solution'],
 r"Consider the system of equations $x-y-z=1$, $2x+3y+\lambda z=\lambda+1$, $x+\lambda y+(\lambda+1)z=\lambda$, where $\lambda\in\mathbb{R}$. Let $S$ be the set of all $\lambda$ for which the system has no solution, and $T$ the set of all $\lambda$ for which it has infinitely many solutions. Then",
 [r"$S=\{4\}$ and $T=\{-2\}$", r"$S=\{-2,4\}$ and $T=\varnothing$", r"$S=\varnothing$ and $T=\{-2,4\}$", r"$S=\{-2\}$ and $T=\{4\}$"], 'D',
 r"1. $\Delta=\begin{vmatrix}1&-1&-1\\2&3&\lambda\\1&\lambda&\lambda+1\end{vmatrix}=-\lambda^2+2\lambda+8=-(\lambda-4)(\lambda+2)$, so the system fails to have a unique solution only for $\lambda=4$ or $\lambda=-2$. 2. $\lambda=4$: the equations are $x-y-z=1$, $2x+3y+4z=5$, $x+4y+5z=4$; the third is $-(\text{first})+(\text{second})$ on both sides ($-1+5=4$), so the system is consistent: infinitely many solutions. 3. $\lambda=-2$: the equations are $x-y-z=1$, $2x+3y-2z=-1$, $x-2y-z=-2$; subtracting the first from the third gives $-y=-3$, so $y=3$; then the first gives $x-z=4$ and the second $2x-2z=-10$, i.e. $x-z=-5$: a contradiction, no solution. 4. $S=\{-2\}$, $T=\{4\}$.",
 {'A': 'put the two roots back but swapped the outcomes (checked the constants against the wrong equation)', 'B': 'took every root of $\\Delta=0$ as giving no solution', 'C': 'took every root of $\\Delta=0$ as giving infinitely many solutions'})

mcq(['DT26'], 3, 'single', ['the coefficient determinant is $0$ for every $m$; the system is consistent only if the constants obey the same row dependence $R_3=2R_1+R_2$'],
 r"Consider the system of equations $x+2y-z=m$, $2x-y+3z=m^2$, $4x+3y+z=m+6$, where $m\in\mathbb{R}$. The sum of the squares of all the values of $m$ for which the system is consistent is",
 [r"$4$", r"$6$", r"$12$", r"$13$"], 'D',
 r"1. The left sides satisfy $(4,3,1)=2(1,2,-1)+(2,-1,3)$, so the coefficient determinant is $0$ for every $m$, and the first two rows are independent. 2. The system is consistent exactly when the constants obey the same relation: $m+6=2m+m^2$. 3. $m^2+m-6=0$ gives $m=2$ or $m=-3$. 4. $2^2+(-3)^2=13$.",
 {'A': 'kept only the positive value $m=2$', 'B': 'used the wrong dependence $R_3=R_1+2R_2$ for the constants ($m^2=3$)', 'C': 'used the wrong dependence $R_3=R_1+R_2$ for the constants ($m^2=6$)'})

mcq(['DT27', 'DT28'], 3, 'chain', ['a homogeneous system always has the trivial solution and has a non-trivial one exactly when $\\Delta=0$', '$\\Delta$ simplifies to $ac-b^2$: $b^2=ac$, a G.P.'],
 r"Let $a,b,c$ be distinct non-zero real numbers. If the system of equations $-x+2ay-z=0$, $(a+b)x+ay=0$, $(b+c)x+by=0$ has a non-trivial solution, then $a,b,c$",
 [r"are in A.P.", r"are in G.P.", r"are in H.P.", r"satisfy $a+b+c=0$"], 'B',
 r"1. A homogeneous system has a non-trivial solution exactly when its coefficient determinant is $0$. 2. $\Delta=\begin{vmatrix}-1&2a&-1\\a+b&a&0\\b+c&b&0\end{vmatrix}$; expanding along the third column: $\Delta=-1\cdot\big((a+b)b-a(b+c)\big)=ac-b^2$. 3. $\Delta=0$ gives $b^2=ac$: $a,b,c$ are in G.P.",
 {'A': 'expected a linear relation and matched it to $2b=a+c$', 'C': 'confused the G.P. condition with the H.P. condition $\\frac2b=\\frac1a+\\frac1c$', 'D': 'took the condition from the sum of the coefficients instead of the determinant'})

mcq(['DT29'], 3, 'chain', ['the two equations without $k$ fix $x:y:z$ (cross product of their coefficient rows)', 'the third equation then gives $k$; the asked expression depends only on the ratios'],
 r"The system of equations $x+2y-z=0$, $3x-y+2z=0$, $kx+y+z=0$ has a non-trivial solution $(x,y,z)$. Then $k+\dfrac{x+y}{z}$ is equal to",
 [r"$-\frac{26}{7}$", r"$-\frac{10}{21}$", r"$\frac{26}{7}$", r"$\frac{30}{7}$"], 'D',
 r"1. The first two equations give $x:y:z=(1,2,-1)\times(3,-1,2)=(4-1,\,-3-2,\,-1-6)=(3,-5,-7)$, so $(x,y,z)=t(3,-5,-7)$ with $t\neq0$. 2. The third equation: $3k-5-7=0$, so $k=4$. 3. $\frac{x+y}{z}=\frac{3-5}{-7}=\frac27$. 4. $k+\frac{x+y}{z}=\frac{30}{7}$.",
 {'A': 'sign slip in the third equation ($3k+12=0$, $k=-4$)', 'B': 'sign slip in the middle component of the cross product ($x:y:z=3:5:-7$, then $k=\\frac23$)', 'C': 'sign slip in $\\frac{x+y}{z}$ (took $-\\frac27$)'})

mcq(['DT30'], 3, 'single', ['$AX=2X$ with $X\\neq0$ is the homogeneous system $(A-2I)X=0$ with a non-trivial solution, so $|A-2I|=0$'],
 r"Let $A=\begin{bmatrix}3&1&a\\a&2&1\\1&a&3\end{bmatrix}$, where $a\in\mathbb{R}$. If $AX=2X$ for some non-zero column vector $X$, then the sum of the squares of all the possible values of $a$ is",
 [r"$1$", r"$2$", r"$3$", r"$4$"], 'D',
 r"1. $AX=2X$ means $(A-2I)X=0$ with $X\neq0$, so $|A-2I|=0$. 2. $|A-2I|=\begin{vmatrix}1&1&a\\a&0&1\\1&a&1\end{vmatrix}=1(0-a)-1(a-1)+a(a^2-0)=a^3-2a+1=(a-1)(a^2+a-1)$. 3. The roots are $a=1$ and the two real roots of $a^2+a-1=0$, whose squares add to $(-1)^2-2(-1)=3$. 4. The sum is $1+3=4$.",
 {'A': 'kept only the integer root $a=1$', 'B': 'used (sum of the roots)$^2=1$ for the quadratic factor instead of the sum of the squares', 'C': 'lost the root $a=1$ (kept only the quadratic factor)'})

mcq(['DT31'], 3, 'chain', ['the system is singular and consistent: its solutions form the family $(t,\\,2-t,\\,1-t)$', 'the extra condition $3t^2-6t+5\\le30$ is solved for integer $t$'],
 r"Consider the system of equations $x+2y-z=3$, $2x+y+z=3$, $y-z=1$. The number of its solutions $(x,y,z)$ for which $x,y,z$ are all integers and $x^2+y^2+z^2\le30$ is",
 [r"$1$", r"$5$", r"$6$", r"$7$"], 'D',
 r"1. $2(\text{first})-(\text{second})$ gives $3y-3z=3$, i.e. the third equation, so the system is singular and consistent. 2. With $x=t$: from the third, $y=z+1$; the first gives $t+2z+2-z=3$, so $z=1-t$, $y=2-t$. Solutions: $(t,\,2-t,\,1-t)$, $t\in\mathbb{R}$; they are integers exactly when $t$ is. 3. $t^2+(2-t)^2+(1-t)^2=3t^2-6t+5\le30$ gives $3t^2-6t-25\le0$, i.e. $1-\sqrt{28/3}\le t\le1+\sqrt{28/3}$, about $-2.06\le t\le4.06$. 4. $t=-2,-1,0,1,2,3,4$: $7$ solutions (check: $t=-2$ and $t=4$ give $29$; $t=-3$ and $t=5$ give $50$).",
 {'A': 'treated the system as having a unique solution', 'B': 'counted only the solutions with $x\\ge0$', 'C': 'lost one end of the integer range ($t=-2$ or $t=4$)'})

mcq(['DT33', 'DT15'], 4, 'chain', ['$a_0=\\Delta(0)$; the top coefficient comes from the highest-power terms only (with the sign of their permutation)', '$a_1=\\Delta\'(0)$: differentiate ONE row at a time and add the three determinants'],
 r"If $\begin{vmatrix}1+x&x^2&2\\x^3&2+x&x\\3&x&1-x\end{vmatrix}=a_0+a_1x+a_2x^2+\dots+a_6x^6$ for all real $x$, then $a_0+a_1+a_6$ is equal to",
 [r"$-16$", r"$-14$", r"$-11$", r"$-7$"], 'B',
 r"1. $a_0=\Delta(0)=\begin{vmatrix}1&0&2\\0&2&0\\3&0&1\end{vmatrix}=2-12=-10$. 2. $a_1=\Delta'(0)$ = sum of three determinants, each with one row replaced by its derivative at $0$: rows $(1,0,0)$, $(0,1,1)$, $(0,1,-1)$ give $\begin{vmatrix}1&0&0\\0&2&0\\3&0&1\end{vmatrix}+\begin{vmatrix}1&0&2\\0&1&1\\3&0&1\end{vmatrix}+\begin{vmatrix}1&0&2\\0&2&0\\0&1&-1\end{vmatrix}=2-5-2=-5$. 3. The degree is $6$, reached only by $x^2\cdot x^3\cdot(-x)$ from positions $(1,2),(2,1),(3,3)$, an odd permutation: $a_6=-(1)(1)(-1)=1$. 4. $a_0+a_1+a_6=-10-5+1=-14$.",
 {'A': 'lost the sign of the permutation: $a_6=-1$', 'C': 'differentiated all three rows at once: took $a_1$ as the determinant of the derivative rows at $0$, which is $-2$', 'D': 'differentiated only the first row: $a_1=2$'})

# ---------------- numerical ----------------
num(['DT21'], 3, 'single', ['for order $3$: $|\\operatorname{adj}X|=|X|^{2}$, $|\\operatorname{adj}(\\operatorname{adj}X)|=|X|^{4}$, $|X^{-1}|=\\frac1{|X|}$, applied layer by layer'],
 r"Let $A$ be a $3\times3$ matrix with $|A|=2$, and let $M=\operatorname{adj}\big(\operatorname{adj}(A^2)\big)\,(\operatorname{adj}A)^{-1}$. If $|\operatorname{adj}M|=2^{k}$, then $k$ is equal to ______.",
 12,
 r"1. $|A^2|=4$. 2. For order $3$, $|\operatorname{adj}X|=|X|^2$, so $|\operatorname{adj}(\operatorname{adj}(A^2))|=4^{4}=2^{8}$. 3. $|(\operatorname{adj}A)^{-1}|=\frac{1}{|A|^2}=2^{-2}$, so $|M|=2^{8}\cdot2^{-2}=2^{6}$. 4. $|\operatorname{adj}M|=|M|^2=2^{12}$, so $k=12$.",
 [(45, 'used the power $n=3$ instead of $n-1$ in every adjoint layer'), (4, 'used $|\\operatorname{adj}(\\operatorname{adj}X)|=|X|^2$ (one layer only)'), (20, 'did not invert: used $|\\operatorname{adj}A|$ for $|(\\operatorname{adj}A)^{-1}|$'), (14, 'took $|(\\operatorname{adj}A)^{-1}|=\\frac1{|A|}$')])

num(['DT18'], 2, 'single', ['$|kA|=k^n|A|$, $|A^T|=|A|$, $|A^{-1}|=\\frac1{|A|}$, $|AB|=|A||B|$'],
 r"Let $A$ and $B$ be $3\times3$ matrices with $|A|=-2$ and $|B|=3$. The value of $\left|3A^{-1}(-B)^{T}A^{2}\right|$ is ______.",
 162,
 r"1. $|3A^{-1}|=3^3\cdot\frac{1}{-2}=-\frac{27}{2}$. 2. $|(-B)^T|=|-B|=(-1)^3\cdot3=-3$. 3. $|A^2|=4$. 4. The product is $\left(-\frac{27}{2}\right)(-3)(4)=162$.",
 [(18, 'took $|3X|=3|X|$ instead of $3^3|X|$'), (-162, 'took $|-B|=|B|$'), (648, 'used $|A^{-1}|=|A|$')])

num(['DT02', 'DT05'], 3, 'chain', ['$AA^T=10I$: each row has squared length $10$ and the rows are orthogonal', '$|A|>0$ fixes which of the two orthogonal second rows: count by cases'],
 r"The number of $2\times2$ matrices $A$ with integer entries such that $AA^{T}=10I$ and $|A|>0$ is ______.",
 8,
 r"1. Rows $(a,b)$ and $(c,d)$: $a^2+b^2=10$, $c^2+d^2=10$, $ac+bd=0$. 2. Integer solutions of $a^2+b^2=10$: $(\pm1,\pm3)$, $(\pm3,\pm1)$, i.e. $8$ first rows. 3. The second row is orthogonal with the same length: $(c,d)=(-b,a)$ or $(b,-a)$, giving $|A|=a^2+b^2=10$ or $-10$. 4. $|A|>0$ leaves one choice for each first row: $8$ matrices.",
 [(16, 'ignored the condition $|A|>0$ (both orthogonal second rows)'), (4, 'missed the first rows $(\\pm3,\\pm1)$ (only $(\\pm1,\\pm3)$)'), (2, 'took only first rows with positive entries')])

num(['DT09', 'DT16'], 4, 'chain', ['equal row sums: $C_1+C_2+C_3$ takes out $a+2b$, and $\\Delta=(a+2b)(a-b)^2$', 'maximise on the constraint: with $a=6-b$, $g(b)=(6+b)(6-2b)^2$ on $[0,6]$; the maximum is at the end $b=6$, not at the diagonal matrix'],
 r"Let $a$ and $b$ be non-negative real numbers with $a+b=6$, and let $\Delta=\begin{vmatrix}a&b&b\\b&a&b\\b&b&a\end{vmatrix}$. The greatest value of $\Delta$ is ______.",
 432,
 r"1. Every row sums to $a+2b$: $C_1\to C_1+C_2+C_3$ takes it out, and subtracting rows gives $\Delta=(a+2b)(a-b)^2$. 2. With $a=6-b$, $0\le b\le6$: $\Delta=g(b)=(6+b)(6-2b)^2$. 3. $g'(b)=(6-2b)\big[(6-2b)-4(6+b)\big]=-6(6-2b)(b+3)$: on $[0,6]$, $g$ falls to $0$ at $b=3$ and then rises. 4. Compare the ends: $g(0)=216$, $g(6)=12\cdot36=432$. The greatest value is $432$ (at $a=0$, $b=6$).",
 [(216, 'assumed the extreme is at the diagonal matrix ($b=0$)'), (0, 'took the critical point $b=3$ as the maximum'), (36, 'lost the factor $a+2b$: maximised $(a-b)^2$ only')])

num(['DT11'], 3, 'single', ['the power-sum matrix is $VV^T$ with $V$ the Vandermonde matrix of $1,2,4$: the determinant is the square of the product of the differences'],
 r"For $k=0,1,2,3,4$, let $S_k=1^k+2^k+4^k$. The value of $\begin{vmatrix}S_0&S_1&S_2\\S_1&S_2&S_3\\S_2&S_3&S_4\end{vmatrix}$ is ______.",
 36,
 r"1. With $V=\begin{bmatrix}1&1&1\\1&2&4\\1&4&16\end{bmatrix}$ (columns $(1,t,t^2)$ for $t=1,2,4$), the $(i,j)$ entry of $VV^T$ is $\sum_t t^{i+j-2}=S_{i+j-2}$. 2. So the determinant is $|V|^2$. 3. $|V|$ is the Vandermonde determinant $(2-1)(4-1)(4-2)=6$. 4. The value is $6^2=36$.",
 [(6, 'gave the Vandermonde determinant $|V|$ instead of $|V|^2$')])

num(['DT14'], 3, 'single', ['$\\lfloor x+n\\rfloor=\\lfloor x\\rfloor+n$ for integer $n$: the determinant becomes a polynomial in $\\lfloor x\\rfloor$; then $x\\in[m,m+1)$'],
 r"For a real number $t$, let $\lfloor t\rfloor$ denote the greatest integer less than or equal to $t$. Let $A=\begin{bmatrix}\lfloor x+3\rfloor&\lfloor x+1\rfloor&\lfloor x+2\rfloor\\\lfloor x+1\rfloor&\lfloor x-1\rfloor&\lfloor x+3\rfloor\\\lfloor x+1\rfloor&\lfloor x\rfloor&\lfloor x-1\rfloor\end{bmatrix}$. If $\det A=30$, then the set of all such real $x$ is an interval $[\alpha,\beta)$. The value of $\alpha^2+\beta^2$ is ______.",
 85,
 r"1. With $n=\lfloor x\rfloor$, the entries are $n+3,n+1,n+2;\ n+1,n-1,n+3;\ n+1,n,n-1$. 2. $R_1\to R_1-R_3$, $R_2\to R_2-R_3$: rows $(2,1,3)$, $(0,-1,4)$, $(n+1,n,n-1)$. 3. Expanding: $\det A=9-3n$. 4. $9-3n=30$ gives $n=-7$, so $x\in[-7,-6)$ and $\alpha^2+\beta^2=49+36=85$.",
 [(113, 'wrote the interval as $[n-1,n)=[-8,-7)$'), (49, 'gave only the integer $\\lfloor x\\rfloor=-7$ ($\\alpha^2$ alone)')])

num(['DT24a'], 3, 'chain', ['$\\Delta=0$ fixes $\\lambda$', 'one more determinant, $\\Delta_z=0$ (constants in place of the $\\lambda$-column), fixes $\\mu$'],
 r"If the system of equations $x-y+2z=1$, $2x+y-z=4$, $x+5y+\lambda z=\mu$ has infinitely many solutions, then $\lambda^2+\mu^2$ is equal to ______.",
 89,
 r"1. $\Delta=\begin{vmatrix}1&-1&2\\2&1&-1\\1&5&\lambda\end{vmatrix}=(\lambda+5)+(2\lambda+1)+2(10-1)=3\lambda+24=0$, so $\lambda=-8$. 2. Replace the $z$-column (the one holding $\lambda$) by the constants: $\Delta_z=\begin{vmatrix}1&-1&1\\2&1&4\\1&5&\mu\end{vmatrix}=(\mu-20)+(2\mu-4)+(10-1)=3\mu-15=0$, so $\mu=5$. 3. (Check: the third equation is $-3(\text{first})+2(\text{second})$: $(-3+4,\,3+2,\,-6-2\mid-3+8)=(1,5,-8\mid5)$.) 4. $\lambda^2+\mu^2=64+25=89$.",
 [(164, 'combined the constants with the multipliers swapped ($\\mu=-3\\cdot4+2\\cdot1=-10$)'), (64, 'stopped at $\\Delta=0$ and gave $\\lambda^2$ only')])

num(['DT32'], 3, 'single', ['only the first column depends on $n$: the sum over $n$ is the same determinant with that column replaced by its sums'],
 r"For each natural number $n$, let $\Delta_n=\begin{vmatrix}n^2&2&1\\n&3&2\\1&3&3\end{vmatrix}$. The value of $\displaystyle\sum_{n=1}^{12}\Delta_n$ is ______.",
 1728,
 r"1. Only the first column depends on $n$, so $\sum_{n=1}^{12}\Delta_n=\begin{vmatrix}\sum n^2&2&1\\\sum n&3&2\\12&3&3\end{vmatrix}$ (the last entry of the column is $1$ added $12$ times). 2. $\sum n^2=\frac{12\cdot13\cdot25}{6}=650$ and $\sum n=78$. 3. The cofactors of the first column are $3,-3,1$, so the sum is $3\cdot650-3\cdot78+12=1728$. 4. (Check: $\Delta_n=3n^2-3n+1=n^3-(n-1)^3$, which telescopes to $12^3$.)",
 [(1717, 'kept the entry $1$ instead of summing it to $12$'), (248832, 'summed the fixed columns as well (each multiplied by $12$)')])

hdr = dict(title='JEE Main Chapter Test: Determinants', section='JEE Main', **{'class': '12'}, subject='Mathematics',
           chapter='Determinants', exam_target='jee_main', duration_minutes=120,
           marks=dict(correct=4, wrong=-1, blank=0), author='claude', date='2026-11-28',
           note='30 new questions covering 37 types (types.json), each type once; numerical answers are integers, wrong = -1.')
for i, q in enumerate(Q, 1):
    q['id'] = f'det-ct-{i:02d}'; q['number'] = i
    q['subject'] = 'Mathematics'; q['chapter'] = 'Determinants'; q['type'] = q['type_ids'][0]
    q['ncert_line'] = ''; q['inspired_by'] = []
    q['originality_note'] = 'New question written for the type; not a copy or number swap of any Bhokal PYQ.'
nm = sum(q['kind'] == 'mcq' for q in Q)
assert all(q['kind'] == 'mcq' for q in Q[:nm]) and all(q['kind'] == 'numerical' for q in Q[nm:]), [q['kind'] for q in Q]
json.dump(dict(header=hdr, questions=Q), open(os.path.join(D, 'determinants_chapter_test.json'), 'w'), indent=1, ensure_ascii=False)
print(len(Q), 'questions written')
