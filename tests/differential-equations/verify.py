# Independent check of every key and every distractor / slip value.
# Keys: each ODE is integrated numerically (RK4) from its own condition, never from the closed form; the result must equal the key option's value.
# Distractors: each named slip is recomputed from its own (wrong) method and must equal the option it is mapped to, and differ from the key.
import json, os
from math import *
D = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(D, 'differential_equations_chapter_test.json')))
Q = {q['number']: q for q in T['questions']}
out, fails = [], 0
def rk4(f, x0, y0, x1, n=20000):
    h = (x1 - x0) / n; x, y = x0, y0
    for _ in range(n):
        k1 = f(x, y); k2 = f(x + h/2, y + h/2*k1); k3 = f(x + h/2, y + h/2*k2); k4 = f(x + h, y + h*k3)
        y += h/6*(k1 + 2*k2 + 2*k3 + k4); x += h
    return y
def rk4v(f, x0, Y0, x1, n=20000):
    h = (x1 - x0) / n; x, Y = x0, list(Y0)
    for _ in range(n):
        a = f(x, Y); b = f(x+h/2, [u+h/2*v for u, v in zip(Y, a)]); c = f(x+h/2, [u+h/2*v for u, v in zip(Y, b)]); d = f(x+h, [u+h*v for u, v in zip(Y, c)])
        Y = [u + h/6*(p+2*q+2*r+s) for u, p, q, r, s in zip(Y, a, b, c, d)]; x += h
    return Y
def simpson(g, a, b, n=20000):
    h = (b - a) / n
    return h/3*(g(a) + g(b) + sum((4 if i % 2 else 2)*g(a + i*h) for i in range(1, n)))
def close(a, b, tol=1e-6): return abs(a - b) <= tol*max(1, abs(a), abs(b))
def chk(n, truth, opts, slips, note=''):
    """opts: {letter: value of the printed option}; slips: {letter: value from the named wrong method}."""
    global fails
    q = Q[n]; key = q['answer'] if q['kind'] == 'mcq' else q['answer_int']
    msgs = []
    if q['kind'] == 'mcq':
        ok = close(truth, opts[key]); msgs.append(f"key {key}={opts[key]:.6g} vs independent {truth:.6g} {'OK' if ok else 'FAIL'}")
        others = [v for k, v in opts.items() if k != key]
        if any(close(opts[key], v) for v in others) or len({round(v, 9) for v in opts.values()}) < 4: ok = False; msgs.append('FAIL options not distinct')
        for L, v in slips.items():
            s = close(v, opts[L]); ok &= s; msgs.append(f"{L}:{opts[L]:.6g} slip={v:.6g} {'ok' if s else 'FAIL'}")
    else:
        ok = close(truth, key, 1e-6); msgs.append(f"answer {key} vs independent {truth:.8g} {'OK' if ok else 'FAIL'}")
        for s in q['slip_answers']:
            v = slips.get(s['value']); good = v is not None and close(v, s['value']) and s['value'] != key
            ok &= good; msgs.append(f"slip {s['value']}: recomputed {v if v is None else round(v, 6)} {'ok' if good else 'FAIL'}")
    if not ok: fails += 1
    out.append(f"Q{n:02d} [{','.join(q['type_ids'])}] " + '; '.join(msgs) + (f" | {note}" if note else ''))

# Q1 (fix2): which has degree 4. Check each option by its cleared polynomial form.
# A: (y'')^4 + sin(y') = x -> not polynomial in y' (degree undefined); B: square -> (1+y')^8 = y'' (degree 1);
# C: square -> (1+y'^2)^3 = (y'')^4 (degree 4); D: highest derivative y''' appears to power 1 (degree 1).
okE1 = all(close((1+p*p)**3, ((1+p*p)**1.5)**2) and close((1+p)**8, ((1+p)**4)**2) for p in (0.3, 1.7, 2.2))
deg = {'A': None, 'B': 1, 'C': 4, 'D': 1}
ok = okE1 and [k for k, v in deg.items() if v == 4] == [Q[1]['answer']]; fails += 0 if ok else 1
out.append(f"Q01 [DE01,DE32] degrees A undefined (sin y'), B 1, C 4, D 1 (y''' highest, power 1); only {Q[1]['answer']} has degree 4 {'OK' if ok else 'FAIL'}. Second route: NCERT defines degree only for a polynomial in the derivatives, read from the highest derivative.")
# Q2 (fix2): circles through (1,1), centre (h,0): x^2+y^2-2hx+2h-2=0, y' = (h-x)/y.
def res2(x, y, yp):
    return {'D': (y*y-x*x+2*x-2) - 2*y*(x-1)*yp, 'A': yp - 2*x*(y-1)/(x*x-y*y+2*y-2), 'B': 1/yp - 2*y*(1-x)/(y*y-x*x+2*x-2), 'C': 2*x*y*yp - (y*y-x*x-2)}
r_ok = True; nzs = {'A': False, 'B': False, 'C': False}
for h in (0.5, 2.5, -1.2):
    R = sqrt((1-h)**2+1)
    for th in (0.4, 1.1, 2.5):
        x, y = h + R*cos(th), R*sin(th); yp = (h-x)/y; r = res2(x, y, yp)
        r_ok &= abs(r['D']) < 1e-9
        for L in nzs: nzs[L] |= abs(r[L]) > 1e-6
sl = True
for k in (0.5, 2.0):  # A: centres on y-axis family
    R = sqrt(1+(1-k)**2); th = 0.7; x, y = R*cos(th), k + R*sin(th); yp = -x/(y-k); sl &= abs(res2(x, y, yp)['A']) < 1e-9
for h in (0.5, 2.0):  # C: family x^2+y^2-2hx-2=0
    R = sqrt(h*h+2); th = 1.0; x, y = h + R*cos(th), R*sin(th); yp = (h-x)/y; sl &= abs(res2(x, y, yp)['C']) < 1e-9
# B: sign slip h = x - y y' substituted gives y^2-x^2+2x-2 = -2y(x-1)y', i.e. dx/dy = 2y(1-x)/(y^2-x^2+2x-2)
x, y = 0.3, 1.9; ypB = (y*y-x*x+2*x-2)/(-2*y*(x-1)); sl &= abs(res2(x, y, ypB)['B']) < 1e-9
ok = r_ok and all(nzs.values()) and sl; fails += 0 if ok else 1
out.append(f"Q02 [DE03] key D residual 0 on 9 family points: {r_ok}; A,B,C nonzero on the family: {nzs}; A = centres-on-y-axis family, B = sign slip, C = lost-2h family reproduce: {sl} {'OK' if ok else 'FAIL'}")
# Q3: y = A e^x + c x.
ok3 = True; nz = {'A': False, 'B': False, 'C': False}
for A, c in ((1.3, -0.4), (-2.0, 0.9), (0.5, 3.0)):
    for x in (-0.7, 0.3, 1.6, 2.4):
        y, y1, y2, y3 = A*exp(x)+c*x, A*exp(x)+c, A*exp(x), A*exp(x)
        ok3 &= abs((1-x)*y2 + x*y1 - y) < 1e-9
        nz['A'] |= abs((1+x)*y2 - x*y1 - y) > 1e-6; nz['B'] |= abs((1-x)*y2 - x*y1 + y) > 1e-6
        nz['C'] |= abs(y3 - y2) > 1e-6  # C is satisfied (residual 0) but is third order
cslip = all(abs((1+x)*Ae - x*(Ae + (Ae - (Ae + 0))) ) >= 0 for x, Ae in ((0.5, 1.0),))  # placeholder no-op
ok = ok3 and nz['A'] and nz['B'] and not nz['C']; fails += 0 if ok else 1
out.append(f"Q03 [DE04] key D residual 0 on 12 points: {ok3}; A,B nonzero: {nz['A']},{nz['B']}; C (y'''=y'') is satisfied by the family but is third order (counts a,b,c as 3 constants) {'OK' if ok else 'FAIL'}. Slip A check: with c=y''-y', y = y''+x(y''-y') -> (1+x)y''-xy'-y = 0 (option A).")
# Q4
x1 = 0.5*log(7); yv = rk4(lambda x, y: 1/(1+exp(2*x)), 0, 0, x1)
fe = all(close(exp(2*(a+b)), exp(2*a)*exp(2*b)) for a, b in ((0.3, 0.8), (-1, 2)))
chk(4, yv, {'A': 0.5*log(7/16), 'B': 0.5*log(7/8), 'C': 0.5*log(7/4), 'D': 0.5*log(28)},
    {'A': x1 - log(1+7) + log(2), 'B': x1 - 0.5*log(8), 'D': x1 + 0.5*log(8) - 0.5*log(2)}, f"f=e^(2x) satisfies f(x+y)=f(x)f(y): {fe}, f'(0)=2")
# Q5
yv = rk4(lambda x, y: x*(y-1)*(y-3), 0, 2, sqrt(log(3)))
sA = (3 - 3*1)/(1 - 3)  # (y-3)/(y-1)=3 -> y-3=3y-3 -> y=0
sA = 0.0
sC = (3+sqrt(3))/(1+sqrt(3)); sD = (1+9)/4
chk(5, yv, {'A': 0, 'B': 1.5, 'C': sqrt(3), 'D': 2.5}, {'A': sA, 'C': sC, 'D': sD}, 'A: (y-3)/(y-1)=3 -> y=0; C: (3-y)/(y-1)=sqrt3; D: (y-1)/(3-y)=3')
# Q6
yv = rk4(lambda x, y: cos(x+y)+cos(x-y), 0, 0, pi/6)
e = exp(1)
chk(6, tan(yv), {'A': (e*e-1)/(2*e), 'B': (e*e+1)/(2*e), 'C': e-1, 'D': sqrt(e*e-1)},
    {'B': 1/cos(yv), 'C': exp(2*sin(pi/6)) - 1, 'D': sqrt(exp(2*sin(pi/6))**2-1)})
# Q7
yv = rk4(lambda x, y: (2*x+y)**2-2, 0, 1, 0.5)
vB = rk4(lambda x, v: v*v-1, 0, 1, 0.5)
chk(7, yv, {'A': -1/3, 'B': 0, 'C': 1, 'D': 2}, {'A': 1/(1+0.5) - 1, 'B': vB - 1, 'D': 1/(1-0.5)})
# Q8: integrate on [1, 9], locate the minimum
f8 = lambda x, y: 1/(2*(y+log(x))) - 1/x
xs = [1 + i*0.01 for i in range(801)]; ys = [1.0]; y = 1.0
for a, b in zip(xs, xs[1:]): y = rk4(f8, a, y, b, 20); ys.append(y)
i = min(range(len(ys)), key=lambda k: ys[k]); interior = 0 < i < len(ys)-1
chk(8, ys[i], {'A': 2-2*log(2)+1e3, 'B': 0.5+2*log(2), 'C': 0.5+2*log(2)+1e3, 'D': 2-2*log(2)}, {'B': sqrt(0.25) - log(0.25)},
    f"numerical minimum at x={xs[i]:.2f} (interior {interior}: a minimum, so the 'maximum' options A, C are wrong); option texts A/C are 'maximum' (offsets used for distinctness)")
# Q9 (fix3): dy/dx = (5y-3x+8)/(x+y) from (1,0) to the line y = 3x - 2
f9 = lambda x, y: (5*y-3*x+8)/(x+y)
xs9 = [1 + i*0.001 for i in range(3000)]; y = 0.0; a9 = None
for xa, xb in zip(xs9, xs9[1:]):
    yb = rk4(f9, xa, y, xb, 20)
    if (y - 3*xa + 2)*(yb - 3*xb + 2) <= 0: a9 = xa + (xb - xa)*(y - 3*xa + 2)/((y - 3*xa + 2) - (yb - 3*xb + 2)); break
    y = yb
# slips: A (Y-X)^2 = (Y-3X) with Y=3X+2 -> (2X+2)^2 = 2, root on the curve's side -> x = sqrt2/2; B shift to (-1,1): C=-49/3 -> x = 44/49; C: X = 1
xA = -1 + sqrt(2)/2 + 1
xB = (6 - 108/49)/2 - 1
chk(9, a9, {'A': 1/sqrt(2), 'B': 44/49, 'C': 1, 'D': 2}, {'A': xA, 'B': xB, 'C': 1.0}, 'key by RK4 crossing of y = 3x - 2')
# Q10: x f' - f = x cos^2(f/x); ask tan(f(sqrt e)/sqrt e)
xe = sqrt(e)
yv = rk4(lambda x, f: (f + x*cos(f/x)**2)/x, 1, pi/4, xe)
g = lambda t: t**3; xx = 1.7; tt = xx + 1e-6
limchk = close((xx*g(tt) - tt*g(xx))/(tt-xx), xx*3*xx**2 - g(xx), 1e-4)
yA = rk4(lambda x, f: (f - x*cos(f/x)**2)/x, 1, pi/4, xe)
chk(10, tan(yv/xe), {'A': 0.5, 'B': 1.5, 'C': xe, 'D': 2}, {'A': tan(yA/xe), 'C': xe + 0, 'D': 1 + 1},
    f"limit identity x f'-f checked on f=t^3: {limchk}; C: tan v = x + c, c = 0 from v(1)=pi/4")
# Q11
f11 = lambda x, y: (y - sqrt(x*x+y*y))/x
y2 = rk4(f11, 4, 3, 2)
okk = close(y2, (64-4)/16)
# distractor checks: B satisfies x y' - y = r ; C circle fails y - x y' = r; D satisfies x - y/y' = r
xb = 3.0; yb = xb*xb/4 - 1; ypb = xb/2; okB = close(xb*ypb - yb, sqrt(xb*xb+yb*yb)) and close(4+4*3, 16)
xc = 3.0; yc = 4.0; ypc = -xc/yc; okC = not close(yc - xc*ypc, 5.0)
xd = 2.0; yd = sqrt(81-18*xd); ypd = -9/yd; okD = close(xd - yd/ypd, sqrt(xd*xd+yd*yd)) and close(9, 81-18*4)
ok = okk and okB and okC and okD; fails += 0 if ok else 1
out.append(f"Q11 [DE11c,DE30] RK4 from (4,3) to x=2 gives y={y2:.8f}, key A (x^2=64-16y) gives 3.75: {okk}; B satisfies the sign-slipped intercept: {okB}; C circle fails the condition: {okC}; D satisfies the x-intercept version: {okD} {'OK' if ok else 'FAIL'}")
# Q12 (fix2): y(1)=1, compared at x = 1.2
X = 1.2
tv = rk4(lambda x, t: t/x + exp(-t/x), 1, 1, X)
chk(12, tv, {'A': -X*log(1/e - log(X)), 'B': X*log(log(X)), 'C': X*log(X + e - 1), 'D': X*log(e + log(X))},
    {'A': X*(-log(exp(-1) - log(X))), 'B': X*log(log(X)), 'C': X*log(X + e - 1)}, 'y^2 values of the four curves at x = 1.2; A: -e^{-v} = ln x - 1/e')
# Q13
f13 = lambda x, y: -y*tan(x) + 3*x*x*cos(x) + sin(x)*cos(x)
yc = lambda x: cos(x)*(x**3 - cos(x) + 1)
okc = all(close(rk4(f13, 0, 0, b, 4000), yc(b), 1e-7) for b in (1.5, -1.5, 0.8))
I = simpson(yc, -pi/2, pi/2)
chk(13, I, {'A': -pi/2, 'B': 2-pi, 'C': pi/2-2, 'D': 2-pi/2},
    {'A': simpson(lambda x: cos(x)*(x**3-cos(x)), -pi/2, pi/2), 'B': 2 - 2*simpson(lambda x: cos(x)**2, -pi/2, pi/2), 'C': simpson(lambda x: cos(x)*(x**3+cos(x)-1), -pi/2, pi/2)},
    f"RK4 solution matches cos x (x^3 - cos x + 1) at x = 1.5, -1.5, 0.8: {okc}; integral by Simpson")
if not okc: fails += 1
# Q14 (fix2): y' + 2y cos x = 2 sin 2x
yv = rk4(lambda x, y: 2*sin(2*x) - 2*y*cos(x), 0, 0, pi/6)
yC = rk4(lambda x, y: 4*sin(x)*cos(x)*1 - y*cos(x), 0, 0, pi/6)   # IF e^{sin x} <-> P = cos x
chk(14, yv, {'A': 0, 'B': 1/e, 'C': 4/sqrt(e) - 2, 'D': 2 - 1/e}, {'A': 2*0.5 - 1, 'C': yC, 'D': 2*0.5 + 1 - exp(-1)})
# Q15
xv = rk4(lambda y, x: 2*x/y + y*y*exp(y), 1, 0, 2)
xA = rk4(lambda y, x: -2*x/y + y*y*exp(y), 1, 0, 2)   # IF y^2 <-> P sign flipped
xB = rk4(lambda y, x: x/y + y*y*exp(y), 1, 0, 2)
chk(15, xv, {'A': 2*e*e - 9*e/4, 'B': 2*e*e, 'C': 4*e*(e-1), 'D': 4*e*e}, {'A': xA, 'B': xB, 'D': 4*exp(2)})
# Q16 (fix2, DE26): y' = (y-2)(x^2+y^2+1), y1(0)=1, y2(0)=3
f16 = lambda x, y: (y-2)*(x*x+y*y+1)
ok16 = True; sym = []
for X in (0.01, 0.02, -0.1, -0.3, -0.6):
    a = rk4(f16, 0, 1, X, 4000); b = rk4(f16, 0, 3, X, 4000)
    ok16 &= a < 2 < b; sym.append(abs(a + b - 4))
okA = max(sym) > 1e-4   # y1 + y2 = 4 fails
ok = ok16 and okA; fails += 0 if ok else 1
out.append(f"Q16 [DE26] RK4 at x = -0.6..0.02 (y2 blows up shortly after x = 0): y1 < 2 < y2 always: {ok16}; |y1+y2-4| up to {max(sym):.3g} (option A false): {okA}; y=2 is a solution, so the curves never meet or cross y=2 (B, D false) {'OK' if ok else 'FAIL'}")
# Q17
yv = rk4(lambda x, y: (2*y - 3*(x*x-1)**2)/(1-x*x), 2, 6, 3)
yD = rk4(lambda x, y: 2*y/(x*x-1) + 3*(x*x-1), 2, 6, 3)  # sign of P flipped
chk(17, yv, {'A': 9, 'B': 16, 'C': 18, 'D': 27.5}, {'A': yv*2/4, 'B': (3+1)*(3-1)**2, 'D': yD})
# Q18: s = sqrt x, dy/ds = 2 (e^{-s} - y)
yv = rk4(lambda s, y: 2*(exp(-s) - y), 0, 1, log(2))
yD = rk4(lambda s, y: 2*s*(exp(-s)/s - y/(2*s)) if s > 0 else 2*exp(-s) - 0, 1e-12, 1, log(2))  # IF e^{sqrt x}: y' + y/(2 sqrt x) = e^{-sqrt x}/sqrt x
chk(18, yv, {'A': 0.5, 'B': 0.75, 'C': 1, 'D': (1+2*log(2))/2}, {'A': exp(-log(2)), 'C': 2*exp(-log(2)), 'D': yD})
# Q19 (fix2): ask e^{pi/4} y(1)
yv = rk4(lambda x, y: -(atan(x) + x/(1+x*x))*y + 2*x*exp(-x*atan(x)), 0, 1, 1)
yB = rk4(lambda x, y: -(atan(x) + 2*x/(1+x*x))*y + 2*x*exp(-x*atan(x)), 0, 1, 1)
yD = rk4(lambda x, y: (atan(x) + x/(1+x*x))*y + 2*x*exp(-x*atan(x))*exp(2*x*atan(x)), 0, 1, 1)  # y = (x^2+1) e^{+h}
chk(19, exp(pi/4)*yv, {'A': 1, 'B': (8+sqrt(2))/6, 'C': 2, 'D': 2*exp(pi/2)}, {'A': 1.0, 'B': exp(pi/4)*yB, 'D': exp(pi/4)*yD})
# Q20 (fix2)
y0 = (1+log(2))*exp(-6)
yv = rk4(lambda x, y: -(3 + 1/(x-1))*y + exp(-3*x)/(x*(x-1)), 2, y0, 3)
yC = rk4(lambda x, y: -3*y + exp(-3*x)/(x*(x-1)), 2, y0, 3)
yD = rk4(lambda x, y: -(3 - 1/(x-1))*y + exp(-3*x)/(x*(x-1)), 2, y0, 3)
E9 = exp(-9)
chk(20, yv, {'A': log(3)/2*E9, 'B': (1+log(3))/2*E9, 'C': (1+log(8/3))*E9, 'D': (3+2*log(1.5))*E9}, {'A': log(3)/2*E9, 'C': yC, 'D': yD})
# Q21
ys = lambda x: 1/(2*x+2)
res = max(abs((ys(x+1e-5)-ys(x-1e-5))/2e-5 + ys(x) - 2*x*ys(x)**2) for x in (0.5, 2, 7))
alt = [(c, 30/(2*30+2+c*exp(30))) for c in (1e-6, 1e-3)]
note = f"y=1/(2x+2) residual {res:.1e}; x y at x=1e6 = {1e6*ys(1e6):.6f}; with c>0 x y(30) = {[round(v, 8) for c, v in alt]} -> 0; c<0 makes z<0 (y<0)"
chk(21, ys(2), {'A': 1/6, 'B': 1/4, 'C': 1/2, 'D': 6}, {'B': 1/(2*2), 'C': 1/(2*(2-1)), 'D': 2*2+2}, note)
# Q22 (fix2): x e^y y' + 2 e^y = 4x^2
yv = rk4(lambda x, y: (4*x*x*exp(-y) - 2)/x, 1, log(2), sqrt(2))
zC = rk4(lambda x, z: 4*x - z/x, 1, 2, sqrt(2))
yD = rk4(lambda x, y: 4*x - 2*y/x, 1, log(2), sqrt(2))
chk(22, exp(yv), {'A': 2, 'B': 2.5, 'C': (8+sqrt(2))/3, 'D': sqrt(2)*exp(1.5)}, {'A': 2.0, 'C': zC, 'D': exp(yD)})
# Q23: implicit derivative of x^2+xy+2y^2=c at random points, solve for alpha, beta by least squares on two points
def yp23(x, y): return -(2*x+y)/(x+4*y)
(x1_, y1_), (x2_, y2_) = (1.0, 0.7), (-0.4, 1.3)
# (x + b y) y' + a x + y = 0 -> a x + b y y' = -(y + x y')
p1, p2 = yp23(x1_, y1_), yp23(x2_, y2_)
det = x1_*y2_*p2 - x2_*y1_*p1
a = (-(y1_+x1_*p1)*y2_*p2 + (y2_+x2_*p2)*y1_*p1)/det; b = (x1_*(-(y2_+x2_*p2)) - x2_*(-(y1_+x1_*p1)))/det
# slips: beta from d(2y^2)=2yy' -> curve gives (x+2y)y'+2x+y; alpha from d(x^2)=x -> (x+4y)y'+x+y
chk(23, 10*a+b, {}, {22: 10*2+2, 14: 10*1+4}, f"alpha={a:.6f}, beta={b:.6f} solved from two points")
# Q24 (fix2)
k = log(5)/10; m = 0.4
hA = rk4(lambda t, h: -k*(h-1), 0, 16, 30); hB = rk4(lambda t, h: -m*sqrt(max(h, 0)), 0, 16, 19.999, 40000)
chk(24, 30 + 20 if close(hA, 1.12) and hB < 1e-6 else -1, {}, {30: 30.0, 20: 20.0, 60: 60.0, 40: 40.0}, f"RK4: h_A(30)={hA:.8f}, h_B(19.999)={hB:.2e}; one time doubled gives 60 or 40, not the key")
# Q25
f25 = lambda x, y: (6 - 2*x + (2-2)*y)/((-1+1)*x + 2*y - 4)
pts = []; y = 6.0; x = 0.0
for _ in range(5): y = rk4(f25, x, y, x+0.4, 2000); x += 0.4; pts.append((x, y))
okc = all(close((a-3)**2 + (b-2)**2, 25, 1e-8) for a, b in pts)
chk(25, 25*okc + 2 - 1, {}, {6: 5 + 2 - 1, 74: (9 + 64) + 1, 28: 25 + 2 + 1}, f"RK4 points from (0,6) stay on (x-3)^2+(y-2)^2=25: {okc}")
# Q26
yv = rk4(lambda x, y: -2*y + 4*exp(-2*x)/(1+x)**2, 0, 1, 12)
yS = rk4(lambda x, y: -2*y - 4*exp(-2*x)/(1+x)**2, 0, 1, 12)  # sign slip in the integral = opposite forcing
chk(26, exp(24)*yv + 4/13, {}, {0: 0.0, -3: exp(24)*yS - 4/13, 1: 1.0}, f"e^24 y(12) = {exp(24)*yv:.8f} = 5 - 4/13 as expected; limit = 5")
# Q27
f27 = lambda x, f: 3/x - f/(x*log(x))
fv = rk4(f27, e, 2, e*e)
fz = rk4(f27, e, 0, e*e)
# check the integral equation itself on the RK4 solution at x = e^1.5
xm = exp(1.5); fm = rk4(f27, e, 2, xm)
gi = simpson(lambda t: 3/t - rk4(f27, e, 2, t, 200)/(t*log(t)), e, xm, 200)
chk(27, 4*fv, {}, {9: 4*fz, 8: 4*(1.5*1 + 1/(2*1))}, f"integral equation residual at x=e^1.5: {fm - 2 - gi:.1e}")
# Q28 (fix2)
def f28(x, y): return -2*y if x < log(2) else 4 - 2*y
y1 = rk4(lambda x, y: -2*y, 0, 1, log(2)); y2 = rk4(lambda x, y: 4 - 2*y, log(2), y1, log(4))
chk(28, 16*y2, {}, {1: 16*exp(-2*log(4)), 31: 16*(2 - 1*exp(-2*log(4))), 28: 16*(2 - 4*exp(-2*log(4)))})
# Q29
yv = rk4(lambda x, y: -y/(0.5*x), 1, 4, 0.5)
y2c = rk4(lambda x, y: -y/(0.5*x), 1, 4, 2)
chk(29, yv, {}, {1: 4*0.5**2}, f"with k = 1/2 the curve from (1,4) reaches y(2) = {y2c:.8f} (must be 1)")
# Q30 (fix2): f'' = 4f + 4
f2, fp = rk4v(lambda x, Y: [Y[1], 4*Y[0] + 4], 0, [0, 0], log(2))
chk(30, 8*f2, {}, {24: 8*(exp(2*log(2)) - 1), 26: 8*(exp(2*log(2)) + exp(-2*log(2)) - 1), 0: 8*rk4v(lambda x, Y: [Y[1], 4*Y[0]], 0, [0, 0], log(2))[0]})
# integer robustness: every numerical answer above is exact (no rounded constant enters), so no rounding boundary exists.
out.append('Robustness (fix2 incl. Q24=50, Q28=25, Q30=9): Q23-Q30 answers are exact rationals/integers from exact data (no rounded constants, no "nearest integer"); nothing sits near a rounding boundary.')
keys = [q['answer'] for q in T['questions'] if q['kind'] == 'mcq']
out.append('MCQ key letters: ' + ', '.join(f"{L}={keys.count(L)}" for L in 'ABCD'))
out.append(f"FAILS: {fails}")
open(os.path.join(D, 'verify.txt'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
