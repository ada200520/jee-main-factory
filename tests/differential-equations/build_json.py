# Builds differential_equations_chapter_test.json (the question data lives here). Run: python3 build_json.py
# Adapted from tests/vector-algebra/build_json.py.
import json, os
D = os.path.dirname(os.path.abspath(__file__))
Q = []
BEYOND = {'DE03', 'DE04', 'DE34'}
def mcq(types, level, shape, ideas, q, opts, ans, sol, oi):
    Q.append(dict(kind='mcq', type_ids=types, level=level, shape=shape, ideas=ideas, question=q,
                  options=dict(zip('ABCD', opts)), answer=ans, worked_solution=sol, option_ideas=oi))
def num(types, level, shape, ideas, q, ans, sol, slips):
    Q.append(dict(kind='numerical', type_ids=types, level=level, shape=shape, ideas=ideas, question=q,
                  answer_int=ans, worked_solution=sol, slip_answers=[dict(value=v, idea=i) for v, i in slips]))

# 1
mcq(['DE01', 'DE32'], 2, 'single', ['degree is read only after fractional powers are cleared, and only from the highest derivative', 'a derivative inside $\\sin$ makes the degree not defined'],
 r"Which one of the following differential equations has degree $4$?",
 [r"$\left(\frac{d^{2}y}{dx^{2}}\right)^{4}+\sin\left(\frac{dy}{dx}\right)=x$", r"$\left(1+\frac{dy}{dx}\right)^{4}=\left(\frac{d^{2}y}{dx^{2}}\right)^{1/2}$", r"$\left(1+\left(\frac{dy}{dx}\right)^{2}\right)^{3/2}=\left(\frac{d^{2}y}{dx^{2}}\right)^{2}$", r"$\left(\frac{d^{2}y}{dx^{2}}\right)^{4}=\left(1+\left(\frac{dy}{dx}\right)^{2}\right)^{3}\frac{d^{3}y}{dx^{3}}$"], 'C',
 r"1. Squaring the third equation gives $\left(1+\left(\frac{dy}{dx}\right)^{2}\right)^{3}=\left(\frac{d^{2}y}{dx^{2}}\right)^{4}$: a polynomial in the derivatives, highest derivative $\frac{d^2y}{dx^2}$ with power $4$, so its degree is $4$. 2. The first has $\sin\left(\frac{dy}{dx}\right)$: not a polynomial in the derivatives, degree not defined. 3. The second, squared: $\left(1+\frac{dy}{dx}\right)^{8}=\frac{d^{2}y}{dx^{2}}$, degree $1$. 4. In the fourth the highest derivative is $\frac{d^3y}{dx^3}$, with power $1$: degree $1$.",
 {'A': 'missed that $\\sin(dy/dx)$ makes the degree not defined (read the power 4 of $y\'\'$)', 'B': 'read the power 4 of the lower derivative $dy/dx$ instead of clearing the power $1/2$ (degree 1)', 'D': 'read the power of $y\'\'$ although $y\'\'\'$ is the highest derivative (degree 1)'})
# 2
mcq(['DE03'], 2, 'single', ['one-parameter family $x^{2}+y^{2}-2hx+2h-2=0$: differentiate once, $h=x+yy\'$, eliminate $h$'],
 r"The differential equation of the family of all circles that pass through the point $(1,1)$ and have their centres on the $x$-axis is",
 [r"$\frac{dy}{dx}=\frac{2x(y-1)}{x^{2}-y^{2}+2y-2}$", r"$\frac{dx}{dy}=\frac{2y(1-x)}{y^{2}-x^{2}+2x-2}$", r"$2xy\frac{dy}{dx}=y^{2}-x^{2}-2$", r"$\left(y^{2}-x^{2}+2x-2\right)dx=2y(x-1)\,dy$"], 'D',
 r"1. Centre $(h,0)$, radius$^2=(1-h)^{2}+1$: $x^{2}+y^{2}-2hx+2h-2=0$, one parameter $h$. 2. Differentiate: $2x+2yy'-2h=0$, so $h=x+yy'$. 3. Substitute: $x^{2}+y^{2}-2x(x+yy')+2(x+yy')-2=0$, i.e. $y^{2}-x^{2}+2x-2=2y(x-1)\frac{dy}{dx}$.",
 {'A': 'took the centres on the $y$-axis (family $x^{2}+y^{2}-2ky+2k-2=0$)', 'B': 'sign slip in the derivative ($h=x-yy\'$)', 'C': 'lost the $2h$ term of the family ($x^{2}+y^{2}-2hx-2=0$)'})
# 3
mcq(['DE04'], 3, 'single', ['count the truly free constants: $ae^{x+b}=Ae^{x}$, so only two', 'differentiate twice and eliminate both'],
 r"The differential equation of least order satisfied by every member of the family of curves $y=a\,e^{x+b}+cx$, where $a$, $b$, $c$ are arbitrary constants, is",
 [r"$(1+x)\frac{d^{2}y}{dx^{2}}-x\frac{dy}{dx}-y=0$", r"$(1-x)\frac{d^{2}y}{dx^{2}}-x\frac{dy}{dx}+y=0$", r"$\frac{d^{3}y}{dx^{3}}=\frac{d^{2}y}{dx^{2}}$", r"$(1-x)\frac{d^{2}y}{dx^{2}}+x\frac{dy}{dx}-y=0$"], 'D',
 r"1. $ae^{x+b}=(ae^{b})e^{x}=Ae^{x}$, so $y=Ae^{x}+cx$ has only two free constants and its equation is of order $2$. 2. $y'=Ae^{x}+c$, $y''=Ae^{x}$, so $c=y'-y''$. 3. $y=y''+x(y'-y'')$, i.e. $(1-x)\frac{d^{2}y}{dx^{2}}+x\frac{dy}{dx}-y=0$.",
 {'A': 'sign slip: took $c=y\'\'-y\'$', 'B': 'sign slip in the final rearrangement (signs of $xy\'$ and $y$ swapped)', 'C': 'counted $a$, $b$, $c$ as three independent constants and wrote a third-order equation'})
# 4
mcq(['DE06', 'DE28'], 3, 'chain', ['$f(x+y)=f(x)f(y)$ with $f(0)\\neq0$ gives $f\'=f\'(0)f$, so $f=e^{2x}$', 'the DE has no $y$ on the right: integrate $\\frac{1}{1+e^{2x}}=1-\\frac{e^{2x}}{1+e^{2x}}$'],
 r"Let $f:\mathbb{R}\to\mathbb{R}$ be a differentiable function with $f(0)\neq0$, $f'(0)=2$ and $f(x+y)=f(x)f(y)$ for all real $x,y$. Let $y=y(x)$ satisfy $\frac{dy}{dx}=\frac{1}{1+f(x)}$ with $y(0)=0$. Then $y\left(\frac{1}{2}\ln7\right)$ is equal to",
 [r"$\frac{1}{2}\ln\frac{7}{16}$", r"$\frac{1}{2}\ln\frac{7}{8}$", r"$\frac{1}{2}\ln\frac{7}{4}$", r"$\frac{1}{2}\ln28$"], 'C',
 r"1. $x=y=0$: $f(0)=f(0)^{2}$, so $f(0)=1$. $f'(x)=\lim_{h\to0}\frac{f(x)(f(h)-1)}{h}=f'(0)f(x)=2f(x)$, so $f(x)=e^{2x}$. 2. $\frac{dy}{dx}=\frac{1}{1+e^{2x}}=1-\frac{e^{2x}}{1+e^{2x}}$, so $y=x-\frac12\ln(1+e^{2x})+C$; $y(0)=0$ gives $C=\frac12\ln2$. 3. At $x=\frac12\ln7$: $e^{2x}=7$, $y=\frac12\ln7-\frac12\ln8+\frac12\ln2=\frac12\ln\frac74$.",
 {'A': 'integrated $\\frac{e^{2x}}{1+e^{2x}}$ as $\\ln(1+e^{2x})$ (lost the $\\frac12$)', 'B': 'dropped the constant fixed by $y(0)=0$', 'D': 'sign slip in the split: wrote $1+\\frac{e^{2x}}{1+e^{2x}}$'})
# 5
mcq(['DE07'], 2, 'single', ['separate with partial fractions: $\\frac12\\ln\\left|\\frac{y-3}{y-1}\\right|=\\frac{x^{2}}{2}+c$, constant from $(0,2)$'],
 r"Let $y=y(x)$ be the solution of $\frac{dy}{dx}=x(y-1)(y-3)$ with $y(0)=2$. Then $y\left(\sqrt{\ln3}\right)$ is equal to",
 ['$0$', r"$\frac{3}{2}$", r"$\sqrt{3}$", r"$\frac{5}{2}$"], 'B',
 r"1. $\frac{dy}{(y-1)(y-3)}=x\,dx$, and $\frac{1}{(y-1)(y-3)}=\frac12\left(\frac{1}{y-3}-\frac{1}{y-1}\right)$, so $\frac{y-3}{y-1}=Ke^{x^{2}}$. 2. At $(0,2)$: $K=-1$, so $\frac{3-y}{y-1}=e^{x^{2}}$. 3. At $x^{2}=\ln3$: $3-y=3(y-1)$, $y=\frac32$.",
 {'A': 'dropped the modulus with the plus sign ($\\frac{y-3}{y-1}=3$)', 'C': 'lost the factor $\\frac12$ of the partial fractions', 'D': 'partial fractions with the wrong sign ($\\frac12\\ln\\left|\\frac{y-1}{y-3}\\right|$)'})
# 6
mcq(['DE08'], 3, 'single', ['use $\\cos(x+y)+\\cos(x-y)=2\\cos x\\cos y$ to separate'],
 r"Let $y=y(x)$, with $|y|<\frac{\pi}{2}$, satisfy $\frac{dy}{dx}=\cos(x+y)+\cos(x-y)$ and $y(0)=0$. Then $\tan\left(y\left(\frac{\pi}{6}\right)\right)$ is equal to",
 [r"$\frac{e^{2}-1}{2e}$", r"$\frac{e^{2}+1}{2e}$", r"$e-1$", r"$\sqrt{e^{2}-1}$"], 'A',
 r"1. $\cos(x+y)+\cos(x-y)=2\cos x\cos y$, so $\sec y\,dy=2\cos x\,dx$. 2. $\ln|\sec y+\tan y|=2\sin x+C$; $y(0)=0$ gives $C=0$. 3. At $x=\frac{\pi}{6}$: $\sec y+\tan y=e$, so $\sec y-\tan y=\frac1e$ and $\tan y=\frac12\left(e-\frac1e\right)=\frac{e^{2}-1}{2e}$.",
 {'B': 'gave $\\sec y$ instead of $\\tan y$', 'C': 'took $\\sec y=1$ (its value at $y=0$) in $\\sec y+\\tan y=e$', 'D': 'integrated $\\sec y$ as $\\ln|\\sec y|$'})
# 7
mcq(['DE10a'], 2, 'single', ['put $v=2x+y$; then $\\frac{dv}{dx}=2+\\frac{dy}{dx}=v^{2}$'],
 r"Let $y=y(x)$ be the solution of $\frac{dy}{dx}=(2x+y)^{2}-2$ with $y(0)=1$. Then $y\left(\frac{1}{2}\right)$ is equal to",
 [r"$-\frac{1}{3}$", '$0$', '$1$', '$2$'], 'C',
 r"1. $v=2x+y$: $\frac{dv}{dx}=2+\frac{dy}{dx}=v^{2}$. 2. $-\frac1v=x+C$; $v(0)=1$ gives $C=-1$, so $v=\frac{1}{1-x}$. 3. At $x=\frac12$: $v=2$, $y=v-2x=2-1=1$.",
 {'A': 'sign slip: wrote $\\int v^{-2}dv=+\\frac1v$', 'B': 'took $\\frac{dv}{dx}=1+\\frac{dy}{dx}$ (forgot the coefficient 2), giving $v\'=v^{2}-1$ and the constant solution $v=1$', 'D': 'gave $v$, forgot to subtract $2x$'})
# 8
mcq(['DE10b', 'DE24'], 3, 'chain', ['$dy+\\frac{dx}{x}=d(y+\\ln x)$: with $v=y+\\ln x$ the equation is $2v\\,dv=dx$', 'extremum from $y\'=0$ and the sign change of $y\'$'],
 r"Let $y=y(x)$, $x>0$, satisfy $\frac{dy}{dx}+\frac{1}{x}=\frac{1}{2(y+\ln x)}$, with $y+\ln x>0$ and $y(1)=1$. Then $y(x)$ has",
 [r"a local maximum value $2-2\ln2$", r"a local minimum value $\frac{1}{2}+2\ln2$", r"a local maximum value $\frac{1}{2}+2\ln2$", r"a local minimum value $2-2\ln2$"], 'D',
 r"1. $v=y+\ln x$: $\frac{dv}{dx}=\frac{dy}{dx}+\frac1x=\frac{1}{2v}$, so $v^{2}=x+C$; $v(1)=1$ gives $C=0$, $v=\sqrt x$. 2. $y=\sqrt x-\ln x$, $y'=\frac{1}{2\sqrt x}-\frac1x=\frac{\sqrt x-2}{2x}$: zero at $x=4$, negative before, positive after. 3. Local minimum $y(4)=2-\ln4=2-2\ln2$.",
 {'A': 'did not check the sign change (called the critical point a maximum)', 'B': 'solved $y\'=0$ as $\\sqrt x=\\frac12$, i.e. $x=\\frac14$', 'C': 'took $x=\\frac14$ and called it a maximum (both slips; balanced 2x2 grid)'})
# 9
mcq(['DE11a', 'DE13'], 3, 'chain', ['shift the origin to the meeting point $(1,-1)$ of $5y-3x+8=0$ and $x+y=0$', 'homogeneous: $Y=vX$, $X\\frac{dv}{dX}=-\\frac{(v-1)(v-3)}{1+v}$, partial fractions $\\frac{1+v}{(v-1)(v-3)}=-\\frac{1}{v-1}+\\frac{2}{v-3}$'],
 r"The solution curve of $\frac{dy}{dx}=\frac{5y-3x+8}{x+y}$ that passes through the point $(1,0)$ meets the line $y=3x-2$ at the point $(a,b)$. Then $a$ is equal to",
 [r"$\frac{1}{\sqrt2}$", r"$\frac{44}{49}$", '$1$', '$2$'], 'D',
 r"1. $5y-3x+8=0$ and $x+y=0$ meet at $(1,-1)$; put $X=x-1$, $Y=y+1$: $\frac{dY}{dX}=\frac{5Y-3X}{X+Y}$. 2. $Y=vX$: $X\frac{dv}{dX}=\frac{5v-3}{1+v}-v=-\frac{(v-1)(v-3)}{1+v}$, and $\frac{1+v}{(v-1)(v-3)}=-\frac{1}{v-1}+\frac{2}{v-3}$, so $2\ln|v-3|-\ln|v-1|=-\ln|X|+c$, i.e. $(Y-3X)^{2}=C(Y-X)$. 3. At $(1,0)$: $X=0$, $Y=1$, so $C=1$. 4. On $y=3x-2$: $Y=3X+2$, so $4=2X+2$, $X=1$, $a=2$.",
 {'A': 'swapped the partial-fraction coefficients ($(Y-X)^{2}=C(Y-3X)$)', 'B': 'shifted the origin to $(-1,1)$ (sign of the shift)', 'C': 'gave $X$, forgot to undo the shift'})
# 10
mcq(['DE11b', 'DE27'], 3, 'chain', ['the limit is $xf\'(x)-f(x)$', 'homogeneous with $v=f/x$ inside $\\cos^{2}$: $x\\,v\'=\\cos^{2}v$, $\\tan v=\\ln x+c$'],
 r"Let $f$ be differentiable on $[1,\infty)$ with $f(1)=\frac{\pi}{4}$, $0<f(x)<\frac{\pi x}{2}$, and $\lim_{t\to x}\frac{x\,f(t)-t\,f(x)}{t-x}=x\cos^{2}\left(\frac{f(x)}{x}\right)$ for all $x>1$. Then $\tan\left(\frac{f(\sqrt{e})}{\sqrt{e}}\right)$ is equal to",
 [r"$\frac{1}{2}$", r"$\frac{3}{2}$", r"$\sqrt{e}$", '$2$'], 'B',
 r"1. $xf(t)-tf(x)=x\left(f(t)-f(x)\right)-(t-x)f(x)$, so the limit is $xf'(x)-f(x)$. 2. $xf'-f=x\cos^{2}\frac fx$; with $f=vx$: $xv'=\cos^{2}v$, $\sec^{2}v\,dv=\frac{dx}{x}$, $\tan v=\ln x+c$; $v(1)=\frac{\pi}{4}$ gives $c=1$. 3. At $x=\sqrt e$: $\tan v=1+\frac12=\frac32$.",
 {'A': 'sign slip in the limit (took $f(x)-xf\'(x)$), giving $\\tan v=1-\\ln x$', 'C': 'integrated $\\frac{dx}{x}$ as $x$ ($\\tan v=x$)', 'D': 'took $\\ln\\sqrt e=1$'})
# 11
mcq(['DE11c', 'DE30'], 4, 'chain', ['the tangent at $(x,y)$ meets the $y$-axis at $y-xy\'$', 'homogeneous with a radical: $\\frac{dv}{\\sqrt{1+v^{2}}}=-\\frac{dx}{x}$'],
 r"A curve passes through $(4,3)$. For every point $P(x,y)$ of the curve with $x>0$, the tangent at $P$ meets the $y$-axis at a point $T$ on the positive $y$-axis such that $OT=OP$, where $O$ is the origin. The curve is",
 [r"$x^{2}=64-16y$", r"$x^{2}=4+4y$", r"$x^{2}+y^{2}=25$", r"$y^{2}=81-18x$"], 'A',
 r"1. The tangent $Y-y=y'(X-x)$ meets $X=0$ at $Y=y-xy'$, so $y-xy'=\sqrt{x^{2}+y^{2}}$. 2. $y=vx$: $v-(v+xv')=\sqrt{1+v^{2}}$, so $\frac{dv}{\sqrt{1+v^{2}}}=-\frac{dx}{x}$, $\ln\left(v+\sqrt{1+v^{2}}\right)=-\ln x+c$, i.e. $y+\sqrt{x^{2}+y^{2}}=C$. 3. At $(4,3)$: $C=3+5=8$. $\sqrt{x^{2}+y^{2}}=8-y$ gives $x^{2}=64-16y$.",
 {'B': 'took the intercept as $xy\'-y$ (sign of the intercept), giving $y+\\sqrt{x^{2}+y^{2}}=\\frac{x^{2}}{2}$', 'C': 'read $OT=OP$ as "every point is at the same distance from $O$" (a circle about $O$)', 'D': 'used the tangent\'s $x$-intercept $x-\\frac{y}{y\'}$ instead of its $y$-intercept'})
# 12
mcq(['DE12'], 3, 'single', ['$y^{2}$ is one variable: with $t=y^{2}$ the equation is homogeneous in $t$ and $x$ ($t=vx$)'],
 r"Let $y=y(x)$, $x\geq1$, satisfy $2y\frac{dy}{dx}=\frac{y^{2}}{x}+e^{-y^{2}/x}$ with $y(1)=1$. Then $y^{2}$ is equal to",
 [r"$-x\ln\left(\frac{1}{e}-\ln x\right)$", r"$x\ln(\ln x)$", r"$x\ln(x+e-1)$", r"$x\ln(e+\ln x)$"], 'D',
 r"1. Put $t=y^{2}$: $\frac{dt}{dx}=2y\frac{dy}{dx}=\frac tx+e^{-t/x}$, homogeneous in $t$ and $x$. 2. $t=vx$: $v+xv'=v+e^{-v}$, so $e^{v}dv=\frac{dx}{x}$, $e^{v}=\ln x+C$; $v(1)=1$ gives $C=e$. 3. $v=\ln(e+\ln x)$, so $y^{2}=x\ln(e+\ln x)$.",
 {'A': 'separated $xv\'=e^{-v}$ as $e^{-v}dv=\\frac{dx}{x}$', 'B': 'dropped the constant ($e^{v}=\\ln x$)', 'C': 'integrated $\\frac{dx}{x}$ as $x$ ($e^{v}=x+C$)'})
# 13
mcq(['DE16a', 'DE25b'], 3, 'chain', ['$P=\\tan x$: IF $=\\sec x$, $y\\sec x=x^{3}-\\cos x+c$', 'over $[-\\frac{\\pi}{2},\\frac{\\pi}{2}]$ the odd part $x^{3}\\cos x$ integrates to 0'],
 r"Let $y=y(x)$, $-\frac{\pi}{2}<x<\frac{\pi}{2}$, satisfy $\frac{dy}{dx}+y\tan x=3x^{2}\cos x+\sin x\cos x$ with $y(0)=0$. Then $\int_{-\pi/2}^{\pi/2}y(x)\,dx$ is equal to",
 [r"$-\frac{\pi}{2}$", r"$2-\pi$", r"$\frac{\pi}{2}-2$", r"$2-\frac{\pi}{2}$"], 'D',
 r"1. IF $=e^{\int\tan x\,dx}=\sec x$: $(y\sec x)'=3x^{2}+\sin x$, so $y\sec x=x^{3}-\cos x+c$; $y(0)=0$ gives $c=1$. 2. $y=x^{3}\cos x-\cos^{2}x+\cos x$. 3. $x^{3}\cos x$ is odd, so its integral is $0$; $\int_{-\pi/2}^{\pi/2}\cos^{2}x\,dx=\frac{\pi}{2}$, $\int_{-\pi/2}^{\pi/2}\cos x\,dx=2$. The integral is $2-\frac{\pi}{2}$.",
 {'A': 'dropped the constant $c$', 'B': 'took $\\int_{-\\pi/2}^{\\pi/2}\\cos^{2}x\\,dx=\\pi$', 'C': 'sign slip: $\\int\\sin x\\,dx=\\cos x$'})
# 14
mcq(['DE16b'], 3, 'single', ['$P=2\\cos x$: IF $=e^{2\\sin x}$, right side by parts in $t=\\sin x$'],
 r"Let $y=y(x)$ satisfy $\frac{dy}{dx}+2y\cos x=2\sin2x$ with $y(0)=0$. Then $y\left(\frac{\pi}{6}\right)$ is equal to",
 ['$0$', r"$\frac{1}{e}$", r"$\frac{4}{\sqrt{e}}-2$", r"$2-\frac{1}{e}$"], 'B',
 r"1. IF $=e^{2\sin x}$; $2\sin2x=4\sin x\cos x$. 2. With $t=\sin x$: $ye^{2t}=\int4te^{2t}dt=(2t-1)e^{2t}+c$; $y(0)=0$ gives $c=1$, so $y=2\sin x-1+e^{-2\sin x}$. 3. $y\left(\frac{\pi}{6}\right)=1-1+e^{-1}=\frac1e$.",
 {'A': 'dropped the constant $c$', 'C': 'took IF $=e^{\\sin x}$ (lost the coefficient 2)', 'D': 'by-parts sign slip: $\\int4te^{2t}dt=(2t+1)e^{2t}$'})
# 15
mcq(['DE17'], 3, 'single', ['$x$ appears only linearly: $\\frac{dx}{dy}-\\frac{2}{y}x=y^{2}e^{y}$, IF $=\\frac{1}{y^{2}}$'],
 r"The solution curve of $y\,dx=\left(2x+y^{3}e^{y}\right)dy$, $y>0$, that passes through $(0,1)$ meets the line $y=2$ at the point whose $x$-coordinate is",
 [r"$2e^{2}-\frac{9e}{4}$", r"$2e^{2}$", r"$4e(e-1)$", r"$4e^{2}$"], 'C',
 r"1. $\frac{dx}{dy}=\frac{2x}{y}+y^{2}e^{y}$, linear in $x$: $\frac{dx}{dy}-\frac2yx=y^{2}e^{y}$, IF $=e^{-2\ln y}=\frac{1}{y^{2}}$. 2. $\frac{x}{y^{2}}=\int e^{y}dy=e^{y}+c$; at $(0,1)$: $c=-e$. 3. $x=y^{2}(e^{y}-e)$; at $y=2$: $x=4(e^{2}-e)=4e(e-1)$.",
 {'A': 'sign of $P$ wrong (IF $=y^{2}$, then $xy^{2}=\\int y^{4}e^{y}dy$)', 'B': 'took IF $=\\frac1y$ (lost the 2), giving $x=y(y-1)e^{y}$', 'D': 'dropped the constant $c$'})
# 16
mcq(['DE26'], 2, 'single', ['$y=2$ is a solution; distinct solution curves of the same equation never meet'],
 r"Let $y_1(x)$ and $y_2(x)$ be the solutions of $\frac{dy}{dx}=(y-2)\left(x^{2}+y^{2}+1\right)$ with $y_1(0)=1$ and $y_2(0)=3$. Then, for every $x$ at which both $y_1(x)$ and $y_2(x)$ are defined,",
 [r"$y_1(x)+y_2(x)=4$", r"the curves $y=y_1(x)$ and $y=y_2(x)$ meet at exactly one point", r"$y_1(x)<2<y_2(x)$", r"both curves cross the line $y=2$"], 'C',
 r"1. $y=2$ makes the right side $0$, so $y\equiv2$ is a solution. 2. Two different solution curves of this equation cannot share a point (the same starting value would make them the same solution). 3. $y_1$ starts below $2$ and $y_2$ above $2$, and neither can meet the solution $y=2$, so $y_1(x)<2<y_2(x)$; in particular $y_1$ and $y_2$ never meet.",
 {'A': 'assumed the two curves are mirror images about $y=2$ (the factor $x^{2}+y^{2}+1$ is not symmetric about $y=2$)', 'B': 'assumed two solution curves must cross', 'D': 'ignored the constant solution $y=2$'})
# 17
mcq(['DE18b'], 3, 'single', ['normalise with the right sign: $P=\\frac{2}{x^{2}-1}$, $\\int P=\\ln\\frac{x-1}{x+1}$ (partial fractions), IF $=\\frac{x-1}{x+1}$'],
 r"Let $y=y(x)$, $x>1$, satisfy $(1-x^{2})\frac{dy}{dx}=2y-3(x^{2}-1)^{2}$ with $y(2)=6$. Then $y(3)$ is equal to",
 ['$9$', '$16$', '$18$', r"$\frac{55}{2}$"], 'C',
 r"1. Divide by $1-x^{2}$: $y'+\frac{2}{x^{2}-1}y=3(x^{2}-1)$. 2. $\frac{2}{x^{2}-1}=\frac{1}{x-1}-\frac{1}{x+1}$, so IF $=\frac{x-1}{x+1}$ ($x>1$). 3. $\left(\frac{x-1}{x+1}y\right)'=3(x-1)^{2}$, so $\frac{x-1}{x+1}y=(x-1)^{3}+c$; $y(2)=6$: $2=1+c$, $c=1$. 4. $y(3)=\frac42(8+1)=18$.",
 {'A': 'gave $y\\times$IF at $x=3$', 'B': 'dropped the constant $c$', 'D': 'sign of $P$ wrong (IF $=\\frac{x+1}{x-1}$)'})
# 18
mcq(['DE18d'], 3, 'single', ['$P=\\frac{1}{\\sqrt x}$: IF $=e^{2\\sqrt x}$; the right side integrates with $t=\\sqrt x$'],
 r"Let $y=y(x)$ be continuous on $[0,\infty)$ with $y(0)=1$ and $\sqrt{x}\,\frac{dy}{dx}+y=e^{-\sqrt{x}}$ for $x>0$. Then $y\left((\ln2)^{2}\right)$ is equal to",
 [r"$\frac{1}{2}$", r"$\frac{3}{4}$", '$1$', r"$\frac{1+2\ln2}{2}$"], 'B',
 r"1. $y'+\frac{1}{\sqrt x}y=\frac{e^{-\sqrt x}}{\sqrt x}$; IF $=e^{2\sqrt x}$. 2. $(ye^{2\sqrt x})'=\frac{e^{\sqrt x}}{\sqrt x}$, and with $t=\sqrt x$, $\int\frac{e^{\sqrt x}}{\sqrt x}dx=2e^{\sqrt x}$. So $ye^{2\sqrt x}=2e^{\sqrt x}+c$; $y(0)=1$ gives $c=-1$. 3. $y=2e^{-\sqrt x}-e^{-2\sqrt x}$; at $\sqrt x=\ln2$: $1-\frac14=\frac34$.",
 {'A': 'integrated $\\frac{e^{\\sqrt x}}{\\sqrt x}$ as $e^{\\sqrt x}$ (no substitution, lost the 2)', 'C': 'dropped the constant $c$', 'D': 'took IF $=e^{\\sqrt x}$ (integrated $x^{-1/2}$ as $\\sqrt x$)'})
# 19
mcq(['DE18e'], 3, 'single', ['the exponent on the right is $-h$ with $h=x\\tan^{-1}x$ and $h\'=P$, so IF $=e^{x\\tan^{-1}x}$'],
 r"Let $y=y(x)$ satisfy $\frac{dy}{dx}+\left(\tan^{-1}x+\frac{x}{1+x^{2}}\right)y=2x\,e^{-x\tan^{-1}x}$ with $y(0)=1$. Then $e^{\pi/4}\,y(1)$ is equal to",
 ['$1$', r"$\frac{8+\sqrt2}{6}$", '$2$', r"$2e^{\pi/2}$"], 'C',
 r"1. $\frac{d}{dx}\left(x\tan^{-1}x\right)=\tan^{-1}x+\frac{x}{1+x^{2}}=P$, so IF $=e^{x\tan^{-1}x}$. 2. $\left(ye^{x\tan^{-1}x}\right)'=2x$, so $ye^{x\tan^{-1}x}=x^{2}+c$; $y(0)=1$ gives $c=1$. 3. $y(1)=2e^{-\pi/4}$, so $e^{\pi/4}y(1)=2$.",
 {'A': 'dropped the constant $c$', 'B': 'integrated $P$ head-on and lost the $-\\frac12\\ln(1+x^{2})$ of $\\int\\tan^{-1}x\\,dx$ (IF $=\\sqrt{1+x^{2}}\\,e^{x\\tan^{-1}x}$)', 'D': 'sign of the exponent (multiplied by the IF instead of dividing)'})
# 20
mcq(['DE18f'], 3, 'single', ['$P=\\frac{3x-2}{x-1}=3+\\frac{1}{x-1}$, so IF $=e^{3x}(x-1)$'],
 r"Let $y=y(x)$, $x>1$, satisfy $(x-1)\frac{dy}{dx}+(3x-2)y=\frac{e^{-3x}}{x}$ with $y(2)=(1+\ln2)\,e^{-6}$. Then $y(3)$ is equal to",
 [r"$\frac{\ln3}{2}e^{-9}$", r"$\frac{1+\ln3}{2}e^{-9}$", r"$\left(1+\ln\frac{8}{3}\right)e^{-9}$", r"$\left(3+2\ln\frac{3}{2}\right)e^{-9}$"], 'B',
 r"1. $y'+\left(3+\frac{1}{x-1}\right)y=\frac{e^{-3x}}{x(x-1)}$; IF $=e^{3x}(x-1)$. 2. $\left(ye^{3x}(x-1)\right)'=\frac1x$, so $ye^{3x}(x-1)=\ln x+c$; at $x=2$: $1+\ln2=\ln2+c$, $c=1$. 3. $y(3)=\frac{1+\ln3}{2}e^{-9}$.",
 {'A': 'dropped the constant $c$', 'C': 'used only $e^{3x}$ as the IF (lost the factor $x-1$)', 'D': 'division slip: $\\frac{3x-2}{x-1}=3-\\frac{1}{x-1}$ (IF $=\\frac{e^{3x}}{x-1}$)'})
# 21
mcq(['DE20', 'DE23a'], 4, 'chain', ['Bernoulli: $z=\\frac1y$ gives $z\'-z=-2x$, $z=2(x+1)+ce^{x}$', 'the limit condition forces $c=0$ (any $c\\neq0$ breaks $xy\\to\\frac12$ or $y>0$)'],
 r"Let $y=y(x)>0$ on $(0,\infty)$ be a solution of $\frac{dy}{dx}+y=2xy^{2}$ with $\lim_{x\to\infty}x\,y(x)=\frac{1}{2}$. Then $y(2)$ is equal to",
 [r"$\frac{1}{6}$", r"$\frac{1}{4}$", r"$\frac{1}{2}$", '$6$'], 'A',
 r"1. Divide by $y^{2}$, $z=\frac1y$, $z'=-\frac{y'}{y^{2}}$: $z'-z=-2x$. 2. $(ze^{-x})'=-2xe^{-x}$, so $ze^{-x}=2(x+1)e^{-x}+c$, $z=2x+2+ce^{x}$. 3. If $c>0$, $xy\to0$; if $c<0$, $z$ becomes negative. So $c=0$, $y=\frac{1}{2x+2}$ (and $xy\to\frac12$). 4. $y(2)=\frac16$.",
 {'B': 'lost the constant term of $\\int2xe^{-x}dx$ ($z=2x$)', 'C': 'by-parts sign slip: $z=2(x-1)$', 'D': 'gave $z(2)$, forgot $y=\\frac1z$'})
# 22
mcq(['DE21'], 3, 'single', ['$z=e^{y}$: $xz\'+2z=4x^{2}$ is linear in $z$'],
 r"Let $y=y(x)$, $x>0$, satisfy $x\,e^{y}\frac{dy}{dx}+2e^{y}=4x^{2}$ with $y(1)=\ln2$. Then $e^{y(\sqrt2)}$ is equal to",
 ['$2$', r"$\frac{5}{2}$", r"$\frac{8+\sqrt2}{3}$", r"$\sqrt2\,e^{3/2}$"], 'B',
 r"1. $z=e^{y}$, $z'=e^{y}y'$: $xz'+2z=4x^{2}$, i.e. $z'+\frac2xz=4x$; IF $=x^{2}$. 2. $x^{2}z=x^{4}+c$; $z(1)=2$ gives $c=1$. 3. $z(\sqrt2)=2+\frac12=\frac52$.",
 {'A': 'dropped the constant $c$', 'C': 'took IF $=x$ (lost the 2)', 'D': 'substituted $z=y$ (treated the equation as linear in $y$)'})

# 23
num(['DE05'], 2, 'single', ['substitute the family: differentiate implicitly and match coefficients'],
 r"For every constant $c>0$, the curve $x^{2}+xy+2y^{2}=c$ satisfies the differential equation $(x+\beta y)\frac{dy}{dx}+\alpha x+y=0$. Then $10\alpha+\beta$ is equal to ______.",
 24,
 r"1. Differentiate: $2x+y+xy'+4yy'=0$, i.e. $(x+4y)y'+2x+y=0$. 2. Match: $\alpha=2$, $\beta=4$. 3. $10\alpha+\beta=24$.",
 [(22, 'took $\\frac{d}{dx}(2y^{2})=2yy\'$ ($\\beta=2$)'), (14, 'took $\\frac{d}{dx}(x^{2})=x$ ($\\alpha=1$)')])
# 24
num(['DE09', 'DE31'], 3, 'contrast', ['shifted exponential: $h-1=15e^{-kt}$', 'square-root law: $\\sqrt h$ falls linearly, the tank empties in finite time'],
 r"Two tanks each hold water to a depth of $16$ m at $t=0$ ($t$ in minutes). Tank $A$ drains through a pipe fixed $1$ m above its bottom, and its depth $h$ falls at a rate proportional to $h-1$. Tank $B$ drains through its bottom, and its depth $h$ falls at a rate proportional to $\sqrt{h}$. At $t=10$ both depths are $4$ m. If the depth in tank $A$ is $1.12$ m at $t=t_A$ and tank $B$ is empty at $t=t_B$, then $t_A+t_B$ is equal to ______.",
 50,
 r"1. Tank A: $\frac{dh}{dt}=-k(h-1)$, so $h-1=15e^{-kt}$; at $t=10$: $3=15e^{-10k}$, $e^{-10k}=\frac15$. $h=1.12$: $0.12=15e^{-kt}$, $e^{-kt}=\frac{1}{125}=\left(\frac15\right)^{3}$, so $t_A=30$. 2. Tank B: $\frac{dh}{dt}=-m\sqrt h$, so $2\sqrt h=8-mt$; at $t=10$: $4=8-10m$, $m=0.4$, so $\sqrt h=4-0.2t$ and $t_B=20$. 3. $t_A+t_B=50$.",
 [(30, 'gave only $t_A$'), (20, 'gave only $t_B$'), (60, 'worked out $t_A$ and doubled it'), (40, 'worked out $t_B$ and doubled it')])
# 25
num(['DE14', 'DE25a'], 3, 'chain', ['the solution is a circle only if the $xy$-type terms vanish: $\\alpha=2$, $\\beta=-1$', 'area of the circle by $\\pi r^{2}$'],
 r"For real constants $\alpha$ and $\beta$, the solution curve of $\frac{dy}{dx}=\frac{6-2x+(2-\alpha)y}{(\beta+1)x+2y-4}$ that passes through $(0,6)$ is a circle. If the area of the region enclosed by this circle is $k\pi$, then $k+\alpha+\beta$ is equal to ______.",
 26,
 r"1. Write $\left(2x-6-(2-\alpha)y\right)dx+\left((\beta+1)x+2y-4\right)dy=0$. A circle $x^{2}+y^{2}+\dots=C$ needs no $y\,dx$ and no $x\,dy$ terms, so $\alpha=2$, $\beta=-1$. 2. Then $(2x-6)dx+(2y-4)dy=0$: $(x-3)^{2}+(y-2)^{2}=r^{2}$; through $(0,6)$: $r^{2}=9+16=25$. 3. Area $=25\pi$, $k=25$; $k+\alpha+\beta=25+2-1=26$.",
 [(6, 'used the radius $5$ for $k$'), (74, 'centre taken as $(-3,-2)$ (sign slip), $r^{2}=73$'), (28, 'sign slip: $\\beta=1$')])
# 26
num(['DE15', 'DE23b'], 2, 'chain', ['constant $P$: IF $=e^{2x}$, $ye^{2x}=-\\frac{4}{1+x}+c$', 'the $0\\cdot\\infty$ limit of $e^{2x}y$ keeps only $c$, fixed by $y(0)=1$'],
 r"Let $y=y(x)$, $x\geq0$, satisfy $\frac{dy}{dx}+2y=\frac{4e^{-2x}}{(1+x)^{2}}$ with $y(0)=1$. Then $\lim_{x\to\infty}e^{2x}y(x)$ is equal to ______.",
 5,
 r"1. IF $=e^{2x}$: $(ye^{2x})'=\frac{4}{(1+x)^{2}}$, so $ye^{2x}=-\frac{4}{1+x}+c$; $y(0)=1$ gives $1=-4+c$, $c=5$. 2. $e^{2x}y=5-\frac{4}{1+x}\to5$ as $x\to\infty$.",
 [(0, 'took the limit of $y$ itself (or dropped $c$)'), (-3, 'sign slip: $\\int\\frac{4}{(1+x)^{2}}dx=+\\frac{4}{1+x}$'), (1, 'took $c=y(0)$, forgot the $-\\frac{4}{1+0}$ term')])
# 27
num(['DE18c', 'DE29'], 3, 'chain', ['differentiate (Leibniz) and read the hidden value $f(e)=2$', '$P=\\frac{1}{x\\ln x}$: IF $=\\ln x$'],
 r"Let $f:(1,\infty)\to\mathbb{R}$ be differentiable with $f(x)=2+\int_{e}^{x}\left(\frac{3}{t}-\frac{f(t)}{t\ln t}\right)dt$ for all $x>1$. Then $4f(e^{2})$ is equal to ______.",
 13,
 r"1. $x=e$ gives $f(e)=2$; differentiating, $f'(x)+\frac{f(x)}{x\ln x}=\frac3x$. 2. IF $=e^{\ln(\ln x)}=\ln x$: $(f\ln x)'=\frac{3\ln x}{x}$, so $f\ln x=\frac32\ln^{2}x+c$; at $x=e$: $2=\frac32+c$, $c=\frac12$. 3. $f(e^{2})=\frac32\cdot2+\frac{1}{2\cdot2}=\frac{13}{4}$, so $4f(e^{2})=13$.",
 [(9, 'took $f(e)=0$ (missed the hidden value 2)'), (8, 'took $\\ln e^{2}=1$')])
# 28
num(['DE19'], 3, 'single', ['solve on each piece and join by continuity of $y$ at $x=\\ln2$'],
 r"Let $y=y(x)$ be continuous on $[0,\infty)$ with $y(0)=1$ and $\frac{dy}{dx}+2y=f(x)$, where $f(x)=0$ for $0\leq x<\ln2$ and $f(x)=4$ for $x\geq\ln2$. Then $16\,y(\ln4)$ is equal to ______.",
 25,
 r"1. On $[0,\ln2]$: $y=e^{-2x}$, so $y(\ln2)=\frac14$. 2. For $x\geq\ln2$: $y=2+Ae^{-2x}$, and continuity gives $2+\frac A4=\frac14$, $A=-7$. 3. $y(\ln4)=2-\frac{7}{16}=\frac{25}{16}$, so $16y(\ln4)=25$.",
 [(1, 'kept the first-piece formula $e^{-2x}$ beyond $\\ln2$'), (31, 'used $y(0)=1$ for the second piece'), (28, 'took $y(\\ln2)=1$ when joining')])
# 29
num(['DE22'], 2, 'single', ['normal slope $=-\\frac{1}{y\'}$, so $y\'=-\\frac{y}{kx}$; two points fix $k$ and the constant'],
 r"A curve passes through $(1,4)$ and $(2,1)$. At every point $P(x,y)$ of the curve ($x>0$, $y>0$), the slope of the normal is proportional to $\frac{x}{y}$. Then $y\left(\frac{1}{2}\right)$ is equal to ______.",
 16,
 r"1. Normal slope $-\frac{1}{y'}=k\frac xy$, so $\frac{dy}{dx}=-\frac{y}{kx}$ and $y=Cx^{-1/k}$. 2. $(1,4)$: $C=4$; $(2,1)$: $2^{-1/k}=\frac14$, so $\frac1k=2$ and $y=\frac{4}{x^{2}}$. 3. $y\left(\frac12\right)=16$.",
 [(1, 'sign slip in the exponent ($y=4x^{2}$)')])
# 30
num(['DE34'], 3, 'chain', ['shift: $g=f+1$ satisfies $g\'\'=4g$', 'reduce the order ($u=g\'+2g$, $u\'=2u$) and use both conditions'],
 r"Let $f:\mathbb{R}\to\mathbb{R}$ be twice differentiable with $f''(x)=4f(x)+4$ for all $x$, $f(0)=0$ and $f'(0)=0$. Then $8f(\ln2)$ is equal to ______.",
 9,
 r"1. $g=f+1$: $g''=4g$, $g(0)=1$, $g'(0)=0$. 2. $u=g'+2g$: $u'=g''+2g'=2u$, so $u=2e^{2x}$; then $(ge^{2x})'=2e^{4x}$, $ge^{2x}=\frac12e^{4x}+\frac12$, $g=\frac{e^{2x}+e^{-2x}}{2}$. 3. $f(\ln2)=\frac{4+\frac14}{2}-1=\frac98$, so $8f(\ln2)=9$.",
 [(24, 'used one condition only ($f+1=e^{2x}$)'), (26, 'lost the $\\frac12$ ($f+1=e^{2x}+e^{-2x}$)'), (0, 'left out the $+4$ ($f\'\'=4f$ with zero data gives $f=0$)')])

hdr = dict(title='JEE Main Chapter Test: Differential Equations', section='JEE Main', **{'class': '12'}, subject='Mathematics',
           chapter='Differential Equations', exam_target='jee_main', duration_minutes=120,
           marks=dict(correct=4, wrong=-1, blank=0), author='claude', date='2026-11-28',
           note='30 new questions covering 42 types (types.json), each type once; numerical answers are integers, wrong = -1. Questions tagged beyond_nta_text use formation of differential equations or a second-order equation, outside the 2024 NTA syllabus text but asked in JEE Main 2024-25.')
assert len(Q) == 30 and all(q['kind'] == 'mcq' for q in Q[:22]) and all(q['kind'] == 'numerical' for q in Q[22:])
seen = [t for q in Q for t in q['type_ids']]
assert len(seen) == len(set(seen)) == 42, (len(seen), len(set(seen)))
for i, q in enumerate(Q, 1):
    q['id'] = f'de-ct-{i:02d}'; q['number'] = i
    q['subject'] = 'Mathematics'; q['chapter'] = 'Differential Equations'; q['type'] = q['type_ids'][0]
    q['beyond_nta_text'] = bool(BEYOND & set(q['type_ids']))
    q['ncert_line'] = ''; q['inspired_by'] = []
    q['originality_note'] = 'New question written for the type; not a copy or number swap of any Bhokal PYQ.'
json.dump(dict(header=hdr, questions=Q), open(os.path.join(D, 'differential_equations_chapter_test.json'), 'w'), indent=1, ensure_ascii=False)
print(len(Q), 'questions written')
from collections import Counter
print('keys', Counter(q['answer'] for q in Q if q['kind'] == 'mcq'), 'levels', Counter(q['level'] for q in Q), 'shapes', Counter(q['shape'] for q in Q))
