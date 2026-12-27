# 1. How much does screening favor a disk?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Equal contributions / Newly posed problem / 27 December 2026

Let $K$ be a compact convex plate in the plane with nonempty interior and perimeter $2\pi$. Let $B$ be the closed unit disk. Both sides of a plate see the same linear screening medium. At unit potential and permittivity one, define for $\kappa>0$
$$
 C_\kappa(K)=\min_{u\in H^1(\mathbb R^3;\mathbb R)}
 \int_{\mathbb R^3}(|\nabla u|^2+\kappa^2u^2)\,dx ,
 \qquad u(\cdot,0)=1\ \text{a.e. on }K .
$$
Use the Sobolev trace. The rest of the plane is free. Here $\kappa$ is inverse screening length, in units set by the rim length. Write
$$
 \delta=\pi-|K|,\qquad \Delta(\kappa)=C_\kappa(B)-C_\kappa(K).
$$

**Question.** Prove or disprove, for every such plate and every positive $\kappa$,
$$
 \boxed{\displaystyle \Delta'(\kappa)\ge\frac{32}{3\pi^2}\,\delta .}
$$

The prime holds the plate fixed. One strict violation suffices to disprove this. We show that no larger coefficient can hold uniformly. The proposed coefficient is about 1.08076; it is not a fitted finite-screening value.

The disk at fixed potential is a model for a limit of a screened oblate colloid [1]. This question concerns the response of the absolute capacitance difference to a change in screening, rather than a comparison at one salt concentration.

\newpage

# 2. Results accompanying the question

The underlying sign comparison is already settled. Physics Commons review [2] applied Borell's theorem [3] and rotation averaging. Our earlier correction [4] made the comparison strict for each nondisk, but its lower estimate loses powers of the area deficit.

Here are our new results for review. Take $\delta>0$ and put $D_\kappa=\Delta'(\kappa)/\delta$. Use $C_0$ for the ordinary Coulomb capacitance in the same units.

* There is an absolute $c>0$ with $D_\kappa\ge c$ for **all** plates and screening lengths. The proof does not identify the best $c$.
* Uniformly in the plate, $D_\kappa=2+O(1/\kappa)$ as $\kappa\to\infty$. At the opposite end, uniformly as $\kappa\downarrow0$,
$$
 D_\kappa=D_0+O(\kappa(1+|\log\kappa|)),\qquad
 D_0=\frac{64-C_0(K)^2}{4\pi\delta}.
$$
* Among all sequences with both $\delta\to0$ and $\kappa\to0$, the least possible limit inferior is $32/(3\pi^2)$. We compute all angular modes determining this limit and prove the proposed inequality at $\kappa=0$ (in the limiting sense) for every ellipse.

The joint limit gives no sign for the small remainder at positive screening. Even the limiting comparison at zero for arbitrary plates is not assumed.

Sections 3–15 prove the uniform estimates. Sections 16 onward address the coefficient, the checks and the sources. Constants implicit in uniform estimates do not depend on the eccentricity or rim regularity.

\newpage

# 3. Potentials and charges

Write $x=(X,z)\in\mathbb R^2\times\mathbb R$, and denote the minimizer by $u_K$, usually suppressing $\kappa$. At zero take the homogeneous energy space $\dot H^1(\mathbb R^3)$ embedded in $L^6$, with the local trace. In either case the constraint is a nonempty closed affine subspace: use a smooth cutoff as lift. Orthogonal projection gives the minimizer. Truncation to $[0,1]$ decreases energy, so $0\le u_K\le1$. It also minimizes for trace at least one, by that same truncation.

Consequently $\mu_K=(-\nabla^2+\kappa^2)u_K$ is a positive distribution (test nonnegative variations), hence a measure supported on the plate by unconstrained variations. Its mass is $C_\kappa(K)$: test on a smooth cutoff equal to one near the plate and use orthogonality of the difference from $u_K$. Thus
$$
 u_K(x)=\int G_\kappa(x-y)\,d\mu_K(y),\qquad
 G_\kappa(x)=\frac{e^{-\kappa|x|}}{4\pi|x|}.
$$
This follows by the fundamental solution and uniqueness in energy, or by Fourier transformation. For positive $\kappa$, comparison of the two energies at nearby parameters gives
$$
 C'_\kappa(K)=2\kappa\int u_K^2.
$$
Indeed the minimizers converge in $H^1$ there by coercivity after subtracting their weak equations on the zero-trace subspace. At zero, $C_\kappa\downarrow C_0$ as $\kappa\downarrow0$: test on large compact cutoffs of the homogeneous minimizer. The cutoff gradient error goes to zero by Hölder and the $L^6$ tail.

\newpage

# 4. The energy of a probability

For a probability $\lambda$ on $K$, let
$$
 I_\kappa(\lambda)=\iint\frac{e^{-\kappa|X-Y|}}{|X-Y|}\,d\lambda(X)d\lambda(Y).
$$
Then $\min I_\kappa=4\pi/C_\kappa(K)$, attained at $\mu_K/C_\kappa(K)$. Indeed the squared energy dual norm of a finite-energy measure is $I_\kappa/(4\pi)$, and this identity extends to signed differences by polarization. One proof integrates the heat kernels with weight $e^{-\kappa^2 t}$ to get $G_\kappa$, using Plancherel and positivity of the Fourier multiplier $(|\xi|^2+\kappa^2)^{-1}$.

To see the lower bound without a trace assumption on $\lambda$, one may test the dual norm on functions equal to one **near** the plate, of energy approaching the minimum. Translate an interior point to zero, dilate the minimizer slightly, and mollify in the planar coordinates within the resulting margin. Insert a slab of half-thickness $h$ by replacing $z$ with $\operatorname{sgn}(z)(|z|-h)_+$. For a mollified trace $v$ this adds
$$
 2h\int_{\mathbb R^2}(|\nabla v|^2+\kappa^2 v^2).
$$
Use compact cutoffs first at zero screening. Matching traces justify gluing. Ordinary smoothing and cutoffs can now preserve a smaller neighborhood. Send $h$ to zero before removing planar smoothing and dilation. Cauchy–Schwarz gives the bound, and §3 gives equality.

For $\kappa>0$, convolution gives $2\kappa G_\kappa*G_\kappa=e^{-\kappa|x|}/(4\pi)$ by differentiating the multiplier. Thus
$$
 C'_\kappa(K)=\frac1{4\pi}\iint e^{-\kappa|x-y|}\,d\mu_K(x)d\mu_K(y).
$$

\newpage

# 5. Two different comparisons

For $\kappa>0$ let $A_K(t)$ be the volume where $u_K>t$. We use the existing comparison [2–4]:
$$
 A_B(t)\ge A_K(t)\quad\text{for a.e. }0<t<1.             \tag{1}
$$

Here is the argument. First impose potential one on the open three-dimensional $h$-neighborhood of each plate. The exterior solution is the expectation of $\exp(-\kappa^2 T/2)$ for standard Brownian entrance time $T$ into the neighborhood. The parallel body has interior tangent balls; boundary points are regular, and stopping the discounted solution gives the formula. Borell [3, Theorem 3.1] with ambient space $\mathbb R^3$ and constant killing potential $\kappa^2/2$ gives quasi-concavity under simultaneous Minkowski interpolation of targets and starting points. The interpolated tubes are tubes of the same radius. Endpoint lower semicontinuity follows by coupling Brownian increments: any visit to the open target persists under a small displacement and small change of interpolation parameter.

Average equally spaced planar rotations of $K$ by Minkowski addition. On each horizontal slice the superlevel set for the average contains the corresponding average of rotated superlevel sets, by iteration. Brunn–Minkowski gives at least the original slice area. The support functions tend uniformly to the constant one by the perimeter formula. Enclose the average in $(1+\epsilon)B$, then remove $\epsilon,h$. The enlarged disk tube lies inside the $(h+\epsilon)$-tube of $B$. The construction in §4 and orthogonality give strong $H^1$ convergence for shrinking tubes. Layer indicators converge in $L^1(dx\,2t\,dt)$ since the squared fields converge in $L^1$. This proves (1).

We will combine (1) with a lower bound for the **first** moment. Merely integrating (1) with weight $2t$ gives no linear rate in $\delta$.

\newpage

# 6. The first moment has a linear gap

The following estimate uses the distance transplant of [2]. Let $U(r,z)=u_B(X,z)$ with $r=|X|$, and let $d$ be signed planar distance from the rim of $K$, negative inside. At almost every level $t$, the level length $p(t)$ equals $2\pi(1+t)$ outside and is at most that inside for $-1<t<0$. Indeed the inner body at depth $s$ plus $sB$ lies in $K$; use perimeter monotonicity and the parallel body formula. Use zero for absent levels. The inradius is at most one. By coarea,
$$
 \int_{-1}^0[2\pi(1+t)-p(t)]\,dt=\delta .
$$

Test with $U(1+d(X),z)$. As $|\nabla d|=1$ almost everywhere, its energy has weight $p(t)$ instead of $2\pi(1+t)$ on the column energy of $U$ at $r=1+t$. Smooth radial approximation is valid: this substitution is contractive for energy and planar trace $L^2$ by the same weight comparison. Thus it has trace one on $K$.

For $0<r<1$ each column starts at one a.e. and has value at most $1/2$ at $z=\pm2$ by comparison outside the unit ball with $1/|x|$ (an exterior supersolution). Cauchy–Schwarz on the two vertical intervals bounds the column energy below by $1/4$. Consequently, for every positive $\kappa$,
$$
 \Delta(\kappa)\ge\delta/4,\qquad
 \int(u_B-u_K)=\Delta(\kappa)/\kappa^2.                \tag{2}
$$
The second identity uses §3 and $\int G_\kappa=\kappa^{-2}$. The first also passes to $\kappa=0$.

\newpage

# 7. The geometry near equality

Throughout, translate $K$ to have centroid zero. As $\delta\to0$ the plates converge uniformly in Hausdorff distance to $B$: their diameters are at most $\pi$ by the two arcs between extreme points. Apply convex compactness, continuity of perimeter by widths, continuity of area and centroid at the positive-area limit, and the isoperimetric equality case.

Write the radial function as $1+f(\theta)$. Then $\eta=\|f\|_{W^{1,\infty}}\to0$. Indeed between disks of radii $1\pm\epsilon$, the outward normal at a regular radial point has scalar product at least $(1-\epsilon)/(1+\epsilon)$ with the radial unit vector. This controls $|f'|/(1+f)$; the radial function is Lipschitz by the positive inradius and convexity.

Use angular mean $\langle\cdot\rangle$, and set $b^2=\langle f^2+f'^2\rangle$. Expanding the perimeter, area and centroid gives
$$
 \begin{aligned}
 \langle f\rangle&=-\tfrac12\langle f'^2\rangle+O(\eta b^2),\\
 \delta/\pi&=\langle f'^2-f^2\rangle+O(\eta b^2),\\
 \langle f e^{i\theta}\rangle&=O(b^2).
 \end{aligned}                                             \tag{3}
$$
Use $\langle\sqrt{(1+f)^2+f'^2}\rangle=1$ and $\langle(1+f)^3e^{i\theta}\rangle=0$. On frequencies at least two the difference in (3) controls the full squared $H^1$ norm, by Parseval and $j^2-1\ge3(j^2+1)/5$. The omitted modes contribute $O(b^4)$. Hence $b^2\asymp\delta$ uniformly near the disk.

\newpage

# 8. Pulling the energy back to the disk

For $0\le\kappa\le L$ with $L$ fixed, use
$$
 T(X,z)=((1+\chi(|x|)f(\theta))X,z)
$$
with $\chi$ smooth, one on the ball of radius 2 and zero beyond 3. It is bi-Lipschitz for small $\eta$, since the displacement has Lipschitz constant $O(\eta)$; it maps the disk onto the plate. In cylindrical orthonormal frames its derivative is identity plus a matrix linear in $f,f'$ with bounded coefficients independent of angle. The axis is negligible.

In the energy norm $\|\cdot\|_\kappa$ of §1 write $a$ for the original bilinear form. The pulled form $a_T=a+E$ has gradient matrix $J(DT)^{-1}(DT)^{-\mathsf T}$ and mass coefficient $J=\det DT$. These are uniformly coercive and equal to identity or one plus terms of size $O(|f|+|f'|)$. Their deviations have angular means $O(b^2)$: the linear terms average by (3) and the remaining terms are bounded by $C(f^2+f'^2)$.

Consequently for any functions $v,w$ and any axisymmetric $p,q$,
$$
 \begin{aligned}
 |E(v,w)|&\le C\eta\|v\|_\kappa\|w\|_\kappa,\\
 |E(p,w)|&\le C b\|p\|_\kappa\|w\|_\kappa,\\
 |E(p,q)|&\le C b^2\|p\|_\kappa\|q\|_\kappa.
 \end{aligned}                                             \tag{4}
$$
Use angular Cauchy–Schwarz in the second line and angular averaging in the third. The same estimates apply to the individual gradient and mass terms, using the corresponding seminorms. All constants here can be chosen independent of $\kappa$.

\newpage

# 9. Why the angular mean matters

Let $U=u_B$ and $w=u_K\circ T-U$. On the subspace of functions with zero trace on $B$,
$$
 a_T(w,\psi)=-E(U,\psi).
$$
The disk energy is uniformly bounded for $\kappa\le L$ by a fixed lift. Thus $\|w\|_\kappa=O(b)$ by (4). Let $P$ denote angular averaging about the vertical axis. For axisymmetric tests on the same subspace,
$$
 a(Pw,\psi)=-E(U,\psi)-E(w,\psi).
$$
Each term on the right is bounded by $Cb^2\|\psi\|_\kappa$ using (4). Taking $\psi=Pw$ gives $\|Pw\|_\kappa=O(b^2)$. Both estimates control local $L^2$ norms by the three-dimensional Sobolev inequality, even as $\kappa\downarrow0$.

In particular, on the fixed ball $\Omega$ of radius 10,
$$
 \left|\int_\Omega (u_K^2-U^2)\right|\le C_L\delta .        \tag{5}
$$
In pulled coordinates integrate $(J-1)U^2+2Uw+2(J-1)Uw+Jw^2$. Use the angular mean of $J-1$ in the first term, $Pw$ in the second and Cauchy–Schwarz in the others. The ball maps to itself. Likewise
$$
 C_\kappa(K)-C_\kappa(B)=E(U,U)-a_T(w,w)=O_L(\delta)
$$
by orthogonality. Formula (5) also holds away from the near-disk regime after increasing the constant, since both fields are in $[0,1]$ and $\delta$ is then bounded below.

\newpage

# 10. Smooth observations of the charge

For any smooth test $h$ on the ball of radius 5 we have, uniformly for $0\le\kappa\le L$,
$$
 \left|\int h\,d(\mu_K-\mu_B)\right|
 \le C_L\|h\|_{C^3}
 \begin{cases}
 \delta,& h\ \text{axisymmetric},\\
 \sqrt{\delta},&\text{otherwise}.
 \end{cases}                                               \tag{6}
$$
Cut off radially between radii 4 and 5; the supports of all charges are within radius $\pi$. Masses are bounded by a fixed lift, so only small $\delta$ needs proof.

Put $H=h\circ T-h$ after cutoff. The chain rule gives $\|H\|_\kappa=O_L(b)$ for $\|h\|_{C^3}\le1$. For axisymmetric $h$ we also have $\|PH\|_\kappa=O_L(b^2)$. Indeed the linear displacement term is $\chi f X\cdot\nabla_X h$, whose mean uses (3). The remainder and its first derivatives in orthonormal frames are bounded by $C(f^2+|f f'|)$ by Taylor expansion, since the displacement is $O(|X||f|)$ and its gradient is $O(|f|+|f'|)$.

The difference on the left before taking absolute value is
$$
 a(w,h)+E(U,h)+E(w,h)+a(U,H)+a(w,H)+E(U+w,H).
$$
For general $h$ each term is $O_L(b)$ by (4) and §9. For axisymmetric $h$, use $Pw$ in the first term and $PH$ in the fourth. The second and third use the last two estimates of (4), and the last two terms already have two factors of order $b$. This proves (6).

\newpage

# 11. Weak screening, uniformly

Set $r=|x|\ge10$, $g=e^{-\kappa r}/(4\pi r)$ and $\lambda=\kappa+1/r$. For either plate write
$$
 u=C_\kappa g+v.
$$
For $0<\kappa\le L$, $G_\kappa(x-y)-g$ has $C^3$ norm in $|y|\le5$ at most $C_L g\lambda$. This follows by differentiating the radial kernel (for the zeroth order use the mean value theorem). Thus $|v|\le C_L g\lambda$, and by (6)
$$
 |v_K-v_B|\le C_L\sqrt\delta\,g\lambda,\qquad
 |P(v_K-v_B)|\le C_L\delta\,g\lambda .
$$
Indeed averaging in the observation angle makes the source test axisymmetric. In $P(u_B^2-u_K^2)$ the pure monopole term is $(C_\kappa(B)^2-C_\kappa(K)^2)g^2$. All remaining terms are $O_L(\delta g^2\lambda)$ by expanding around $v_B$, using §9 and squaring the first difference estimate.

Now $2\kappa\int_{r\ge10}g^2=e^{-20\kappa}/(4\pi)$. The same integral with $\lambda$ inserted costs $O(\kappa(1+|\log\kappa|))$ at small $\kappa$, by splitting at $1/\kappa$. Together with (5), this proves
$$
 \Delta'(\kappa)=\frac{C_\kappa(B)^2-C_\kappa(K)^2}{4\pi}
 +O(\delta\kappa(1+|\log\kappa|)).
$$
In particular $\Delta'=O(\delta)$ near zero. Integrating down to zero yields $\Delta(\kappa)-\Delta(0)=O(\delta\kappa)$. Individual derivatives are bounded by §4. Factoring the difference of squares therefore gives the weak estimate in §2, using $C_0(B)=8$ as verified below.

\newpage

# 12. Keeping the gap out of the far tail

Fix $0<l\le\kappa\le L$. By (2), $\int(U-u_K)\ge\delta/(4L^2)$. Let $F_\tau$ start at zero with smooth derivative in $[0,1]$, one below $\tau$ and zero above $2\tau$, with $|F_\tau''|\le C/\tau$. We claim
$$
 \left|\int(F_\tau(U)-F_\tau(u_K))\right|=o(\delta)
 \quad(\tau\downarrow0)
$$
uniformly on this screening interval.

For small $\delta$, both fields are bounded below on every fixed ball by a positive constant depending on the ball: their charges have bounded support and masses bounded below by §§3,9. Thus the difference vanishes there eventually. For $r\ge10$ both fields are between positive constant multiples of $g$ by the same argument. Taylor expansion at $U$ and §11 give
$$
 |P(F_\tau(U)-F_\tau(u_K))|
 \le C\delta(g+g^2/\tau)\,\mathbf1_{\{g\le C\tau\}} .
$$
The right side is bounded by $C'\delta g$ and supported beyond a radius tending uniformly to infinity. Use $e^{-lr}/r$ for domination. When $\delta$ is bounded below, use $0\le F_\tau(u)\le\min(u,2\tau)$, bounded masses and the same tail domination.

Choose $\tau$ so the truncated difference costs at most $\delta/(8L^2)$. The remaining first moment gap for $u-F_\tau(u)$ is at least this much. By (1), layer integration with weight $2t$ gives
$$
 \int(U^2-u_K^2)\ge 2\tau\,\delta/(8L^2)
$$
since $1-F_\tau'(t)$ vanishes below $\tau$. This gives the required linear bound on each compact screening interval.

\newpage

# 13. Strong screening: a reference layer

Fix a real $k\ge1$ and use a complex parameter $\zeta$ with $|\zeta-k|\le k/4$. Use bilinear, not sesquilinear, energies with mass term $\zeta^2$. The equation with trace one is uniquely solvable: test against the conjugate to get coercivity in the $k$-norm since $\Re(\zeta^2)\ge k^2/2$. Subtract a lift and apply the coercive form theorem. The solution and its bilinear energy $C_\zeta$ are holomorphic in a neighborhood of this disk, by local Neumann series for the inverse. They agree with the real quantities for positive real argument.

For any plate $S$ define
$$
 M_S(X,z)=(1-k\,\mathrm{dist}(X,S))_+\,e^{-\zeta|z|}.
$$
Its energy inside the vertical cylinder over $S$ is exactly $2\zeta |S|$. Outside that cylinder its squared $k$-norm is $O(1)$, since the horizontal strip has area $2\pi/k+\pi/k^2$ and the vertical integral of $|e^{-\zeta|z|}|^2$ is $O(1/k)$.

In the cylinder the pairing of $M_S$ with a zero-trace test vanishes by one-dimensional integration on both half-lines. On the complement its pairing is $O(1)$ times the test norm. Hence $\|u_{S,\zeta}-M_S\|_k=O(1)$ by coercivity. By orthogonality,
$$
 C_\zeta(S)=2\zeta |S|+O(1).
$$
This already gives a uniform bounded remainder for all shapes. For near disks we need the difference of the remainders to vanish at least as fast as $\delta$.

\newpage

# 14. Cancelling the common interior energy

For small $\delta$ now take $T(X,z)=((1+f(\theta))X,z)$ globally. It is bi-Lipschitz and preserves vertical lines, with $J=(1+f)^2$. The gradient matrix has vertical entry $J$ and no mixed vertical terms. All estimates in (4) hold with $k$-norms and the complex forms, by $|\zeta|\le5k/4$.

Write $U=u_{B,\zeta}=M_B+q$. Both summands are axisymmetric, $\|q\|_k=O(1)$, and $q$ has trace zero on the disk. For any such zero-trace test $\psi$ (no symmetry required), the interior cylinder contribution to $E(M_B,\psi)$ is zero. In fact $J-1$ is independent of $z$ and multiplies both vertical terms, while horizontal derivatives of $M_B$ vanish there. On the complement the reference layer has bounded norm. Thus
$$
 |E(U,\psi)|\le C b\|\psi\|_k,\qquad
 \|u_{K,\zeta}\circ T-U\|_k\le C b.
$$
The second estimate follows from the equation for the difference and coercivity. The angular estimates on a cylinder or its complement use only their rotation invariance.

In $E(U,U)$, the $q,q$ term and the exterior $M_B,M_B$ term are $O(b^2)$ by angular means. Both cross terms have this bound as well, since their interior integrals vanish. The remaining interior contribution is
$$
 2\zeta\int_B(J-1)\,dX=-2\zeta\delta .
$$
The energy identity of §9 therefore yields $\Delta(\zeta)=2\zeta\delta+O(\delta)$, defining $\Delta$ by the same subtraction at complex arguments.

\newpage

# 15. Uniform stability

For shapes bounded away from equality in area, §13 gives exactly the same error estimate as §14 with a larger constant. Apply Cauchy's derivative bound on the circle of radius $k/4$ to the holomorphic remainder:
$$
 |\Delta'(k)-2\delta|\le C\delta/k,\qquad k\ge1 .
$$
The auxiliary cutoff in §13 uses the fixed center $k$ throughout the circle. We have not differentiated an asymptotic bound known only for real arguments.

At the other end, the weak estimate of §11 and (2) give
$$
 D_0=\frac{\Delta(0)(8+C_0(K))}{4\pi\delta}
 \ge\frac1{2\pi}.
$$
Hence for all sufficiently small positive $\kappa$, $D_\kappa\ge1/(4\pi)$ uniformly. For all sufficiently large $\kappa$, $D_\kappa\ge1$ uniformly. On the intervening compact interval use §12 and the derivative formula. This proves existence of an absolute positive coefficient. It also gives the proposed stronger inequality for all sufficiently large $\kappa$, since $2>32/(3\pi^2)$.

A difficulty with determining the best constant is that the first moment comparison leaves open how the excess volume of the disk's level sets is distributed over the potential levels. The truncation argument retains a positive fraction but does not determine the optimum.

We next find the upper obstruction for a universal coefficient. Besides testing ellipses we will allow general convex plates converging to the disk, with no bound on boundary curvature or on the number of angular modes.

\newpage

# 16. The disk law and a random chord

Identify the plate plane with $\mathbb C$. Use the disk probability
$$
 d\nu(Z)=\frac{d^2 Z}{2\pi\sqrt{1-|Z|^2}}.
$$
At each $Z$ in the closed disk, its potential for $1/|Z-W|$ is $\pi/2$. Indeed integrate in polar coordinates about $Z$: the radial Jacobian cancels, and opposite rays pair into a chord. Along a chord at signed offset $d$, put $a=\sqrt{1-d^2}$. The integral of $(a^2-t^2)^{-1/2}$ from $-a$ to $a$ is $\pi$. Tangency directions have zero angular measure. Subtracting $\nu$ and using positivity in §4 proves optimality. Thus $C_0(B)=8$.

Normalize the joint law
$$
 d\mathbb P(Z,W)=\frac{2}{\pi}\frac{d\nu(Z)d\nu(W)}{|Z-W|}.
$$
It has marginal $\nu$. Given $Z$, take a uniform direction $\alpha$ modulo $\pi$, write $Z=e^{i\alpha}(s+id)$ and take $W=e^{i\alpha}(t+id)$ with $t$ arcsine on $[-a,a]$. This follows from the same chord integration. Equivalently first draw the direction, then $d$ uniformly in $[-1,1]$, then $s,t$ independently arcsine on that interval of half-length $a$. Indeed integrating $\nu$ along a chord gives constant density $1/2$ in $d$. One can equally use a uniform direction modulo $2\pi$ by the symmetry of the coordinates.

\newpage

# 17. The cost of a harmonic mode

For fixed $n\ge1$ try the map $T_t(Z)=Z+t\overline Z^n$ with small real $t$. It is bi-Lipschitz on the disk for $n|t|<1$ and gives a smooth convex image for sufficiently small $|t|$ by closeness in $C^2$. Put
$$
 H_n(Z,W)=\frac{Z^n-W^n}{Z-W},\qquad
 L_n=\frac{\overline Z^n-\overline W^n}{Z-W}.
$$
Then $|L_n|=|H_n|\le n$ on the disk. Under rotation $L_n$ has frequency $-(n+1)$. The energy of the transported probability divided by $\pi/2$ is
$$
 \mathbb E|1+t L_n|^{-1}
 =1+\tfrac14 t^2\mathbb E|H_n|^2+O_n(t^4)
$$
by rotation and the binomial expansion of each conjugate factor.

In fact $\mathbb E|H_n|^2=n$. For real $|q|<1$ sum the generating function $\sum_{n\ge1}q^{n-1} H_n=1/[(1-qZ)(1-qW)]$. Cross terms in its squared norm vanish by rotation. The automorphism $Z\mapsto(Z-q)/(1-qZ)$ multiplies $d\nu(Z)$ by $(1-q^2)^{3/2}/|1-qZ|^3$ and pair distances by $(1-q^2)/|(1-qZ)(1-qW)|$. Changing both variables in the probability integral gives
$$
 \sum_{n\ge1} q^{2n-2}\mathbb E|H_n|^2=(1-q^2)^{-2}.
$$
Comparison of coefficients proves the identity. This computation alone evaluates a trial probability, so we still need the next step.

\newpage

# 18. Controlling charge relaxation

At $T_t(Z)$ the potential of the trial law in §17, divided by $\pi/2$, is $\mathbb E[|1+tL_n|^{-1}\mid Z]$. We claim it is $1+O_n(t^2)$ in $C^1$ of the closed disk in the original coordinates.

In §16's chord coordinates $L_n$ is $e^{-i(n+1)\alpha}$ times the difference quotient of $(s-id)^n$ at $s$ and the second chord coordinate. The latter quotient is a polynomial of degree $n-1$. Averaging the second coordinate replaces odd powers by zero and even powers $2j$ by $\binom{2j}j(1-d^2)^j/4^j$. Thus only frequencies at most $n-1$ can multiply the phase, since $s,d$ are linear in the rotated coordinates of $Z$. The first variation vanishes pointwise.

For the remainder, at order $m$ each product of $L_n$ and its conjugate undergoes the same moment substitution. The polynomial degree is at most $m(n-1)$, with sum of absolute coefficients bounded by $C_n^m$: each factor has fixed coefficient sum, moment substitution costs at most $2^{m(n-1)}$, and linear rotation costs at most another exponential. Binomial coefficients of exponent $-1/2$ have magnitude at most one. Thus the series and first derivatives converge uniformly on a fixed larger disk for sufficiently small $t$, proving the claim.

Transfer the residual, after subtracting the constant, back to physical coordinates. It extends to a compactly supported Lipschitz function in space of energy norm $O_n(t^2)$, by Lipschitz extension, truncation to its value range and a fixed cutoff. This also covers points on the rim.

\newpage

# 19. The modal coefficients

For the trial probability $\lambda$ and any competing finite-energy probability $\lambda+\sigma$ on the image,
$$
 I_0(\lambda+\sigma)=I_0(\lambda)+2\int V_\lambda\,d\sigma+I_0(\sigma),
$$
where $V_\lambda$ uses the kernel $1/|X-Y|$. The signed measure $\sigma$ has mass zero. By §18 and duality (§4), the middle term is bounded in magnitude by $C_n t^2\sqrt{I_0(\sigma)}$. One can mollify the compact Lipschitz extension, converging uniformly and in energy. Completing the square shows that relaxation lowers the energy by at most $O_n(t^4)$.

For any unnormalized plate let $p$ be its perimeter divided by $2\pi$, $A$ its area and $c=C_0/8$. Then
$$
 D_0\ \text{after normalization}=
 \frac{16}{\pi^2}\frac{p^2-c^2}{p^2-A/\pi}.
$$
Indeed capacity scales as length. For $T_t(B)$ the Jacobian is $1-n^2t^2|Z|^{2n-2}$, and the boundary speed is $|1-nt e^{-i(n+1)\theta}|$. Thus
$$
 A/\pi=1-nt^2,\quad p=1+n^2t^2/4+O_n(t^4),
 \qquad c=1-nt^2/4+O_n(t^4)
$$
by §§17–18 and the probability formula. The first radial variation of the rim is $\cos((n+1)\theta)$; its tangential motion only changes the polar angle at first order. Consequently this family has limiting quotient $(16/\pi^2)(n+1)/(n+2)$. The minimum here occurs at $n=1$.

\newpage

# 20. Uniform expansion for rough rims

We justify passing from individual modes to general near disks. For arbitrary small Lipschitz radial perturbations $f$ (without imposing (3) yet), each of
$$
 \mathcal F=p^2-c^2,\qquad \mathcal D=p^2-A/\pi
$$
is a continuous quadratic form in $f$ on angular $H^1$, up to $O(\eta b^2)$. More precisely, the expansion at the disk has zero constant and linear terms. For area and perimeter use direct Taylor expansion. Here are details for capacity.

Use the compact pullback of §8 at zero screening and expand $E=E_1+E_2+E_{\rm rem}$ to second order in $f,f'$. The remainder matrix is bounded by $C\eta(f^2+f'^2)$. Let $w_1$ be the zero-trace solution of
$$
 a(w_1,\psi)=-E_1(U,\psi).
$$
Since $U$ is axisymmetric, angular Cauchy–Schwarz bounds $\|w_1\|_0$ by $Cb$, and $\|(E-E_1)(U,\cdot)\|_{\rm dual}$ by $C\eta b$. Coercivity in the difference equation then gives $\|w-w_1\|_0\le C\eta b$. The identity in §9 yields
$$
 C_0(K)-8= E_1(U,U)+E_2(U,U)-a(w_1,w_1)+O(\eta b^2).
$$
Each displayed term of positive order is continuous in angular $H^1$ by these estimates and angular integration. Squaring preserves the stated remainder. The linear terms in $\mathcal F,\mathcal D$ vanish: a rotation-invariant continuous linear form is proportional to the mean, and both quantities vanish on every scaled disk. No uniform smoothness of the rims beyond §7 was used.

\newpage

# 21. All nearly circular sequences

By rotation invariance, the quadratic forms of §20 have no cross terms between different frequencies and are scalar on each sine-cosine pair. This follows on trigonometric polynomials by averaging over rotations, then by $H^1$ density. Write $a_j,b_j$ for the ordinary real cosine and sine amplitudes at frequency $j\ge1$.

The constant coefficient vanishes by dilation and frequency one vanishes by translating the disk: its radial perturbation is a first harmonic plus a smooth quadratic error. The same argument using the smooth polar expansion of $T_t(B)$ in §19 determines all higher coefficients, since the linear forms vanish. Therefore
$$
 \begin{aligned}
 \mathcal F&=\tfrac12\sum_{j\ge2} j(j-1)(a_j^2+b_j^2)+O(\eta b^2),\\
 \mathcal D&=\tfrac12\sum_{j\ge2} (j^2-1)(a_j^2+b_j^2)+O(\eta b^2).
 \end{aligned}
$$

Reimpose perimeter and centroid normalization. Now $\mathcal D=\delta/\pi$ and $b^2=O(\delta)$. Since $j/(j+1)\ge2/3$, §§11 and 19 show
$$
 \liminf_{\delta\to0,\ \kappa\downarrow0} D_\kappa
 \ge \frac{32}{3\pi^2}.
$$
Equality in this limit inferior is possible: take normalized ellipses from $n=1$ and let $\kappa$ tend to zero at any rate. Along a sequence tending to the displayed value the fraction of the quadratic denominator carried by $j\ge3$ must tend to zero, since the next ratio is $3/4$. Large numbers of tiny corrugations cannot reduce this joint limiting value.

\newpage

# 22. Ellipses at any aspect ratio

For $0<t<1$ take semiaxes $1+t,1-t$, so $A/\pi=1-t^2$. In §18 the stretch on each chord for $n=1$ depends only on direction. Thus the trial potential is exactly constant on the ellipse, and
$$
 p=\langle|1-te^{2i\theta}|\rangle,\qquad
 c^{-1}=Q=\langle|1-te^{2i\theta}|^{-1}\rangle .
$$
Write $x=t^2$ and $d_j=\binom{2j}j/4^j$. The two binomial series give
$$
 p=\sum_{j\ge0}\frac{d_j^2}{(2j-1)^2}x^j,\qquad
 Q=\sum_{j\ge0}d_j^2 x^j .
$$
In particular $p^2>1+x/2$, and $Q\ge(1-x/2)^{-1/2}$ since $d_j\ge2^{-j}$ by the successive ratios. Consequently
$$
 p^2+2(1-x)>3(1-x/2)\ge3/Q^2.
$$
This is exactly $D_0>32/(3\pi^2)$ by §19. Each fixed nondisk ellipse therefore satisfies the proposed comparison for sufficiently weak screening. This last inference does not provide a common positive threshold as $t\downarrow0$.

As an algebra check, **modes.py** expands $(p^2+2(1-x))Q^2-3$ through order 100 with rational coefficients. It starts with $3x^2/8+11x^3/32$. The proof for all eccentricities uses the inequalities above, not a truncated series.

\newpage

# 23. Mixing in a fourth harmonic

Could a small distortion beat the elliptic limit? At zero screening take
$$
 Z\mapsto Z+t\overline Z+\beta t^2\overline Z^3
$$
with fixed real $\beta$ and small $t$. The trial potential is constant through order two: the pure elliptic part is constant and the linear third-power variation vanishes by §18. The same polynomial estimates and square completion give relaxation error $O_\beta(t^6)$.

In §16's coordinates write $H=(s-id)^2+(s-id)(v-id)+(v-id)^2$, using $v$ for the second chord coordinate. Then $\mathbb E H=-1/3$ by the arcsine moments and $\mathbb E|H|^2=3$ by §17. In the inverse stretch the squared modulus of the coefficient of $t^2 e^{-4i\alpha}$ in the inverse square root is $|3/8-\beta H/2|^2$. Hence, by averaging the angular series,
$$
 c^{-1}=1+t^2/4+(9/64+\beta/8+3\beta^2/4)t^4+O_\beta(t^6).
$$
Likewise the boundary speed is $|1-te^{-2i\theta}-3\beta t^2 e^{-4i\theta}|$, so
$$
 p=1+t^2/4+(1/8+3\beta/2)^2t^4+O_\beta(t^6).
$$
Only equal frequencies survive, giving even powers. The Jacobian gives $A/\pi=1-t^2-3\beta^2t^4$. Thus
$$
 p^2+2A/\pi-3c^2
 =(3/8+3\beta/2+3\beta^2)t^4+O_\beta(t^6).
$$
The coefficient has minimum $3/16$. This particular competition at fourth order does not violate the limiting inequality.

\newpage

# 24. What a counterexample can look like

A strict violation at any positive parameter persists for a rational polygon in suitable units. Indeed if $S_1\subset S_2$ then $u_{S_1}\le u_{S_2}$ by testing both equations on the positive part of their difference, which has zero trace on both sets. Thus derivatives are ordered under inclusion by §3. Dilation gives
$$
 C_\kappa(rS)=rC_{r\kappa}(S),\qquad
 C'_\kappa(rS)=r^2 C'_{r\kappa}(S).
$$
Around an interior point Hausdorff approximation by convex polygons gives sandwiching between dilates with factors tending to one, by comparing support functions and using positive inradius. Area and perimeter converge. Derivatives converge by the sandwich and continuity in $\kappa$. One may choose rational vertices and rational positive screening in the input units. Collinear redundant vertices may be dropped.

For a polygon of area $A$ and perimeter $2\pi R$, at input screening $k$, compare with the disk $B_R$ of radius $R$. The normalized excess to test at $\kappa=kR$ is
$$
 \frac{C'_k(B_R)-C'_k(K)}{R^2}
 -\frac{32}{3\pi^2}\left(\pi-\frac A{R^2}\right).             \tag{7}
$$
A strictly negative upper bound would suffice. This is a different target from the earlier sign checker [4]. A charge approximation with no signed bound on its error cannot certify a violation, particularly when $\delta$ is small.

Sections 25–26 give a procedure for (7). It is meant to verify a witness, not to exclude violations by a grid search.

\newpage

# 25. A one-sided charge test

Use a positive finite measure $\lambda$ spread uniformly on each of finitely many rectangular patches, with possibly different masses. Put
$$
 V(x)=\int \frac{e^{-k|x-y|}}{|x-y|}\,d\lambda(y),\qquad
 Z=\iint e^{-k|x-y|}\,d\lambda(x)d\lambda(y).
$$
If $0<m\le V\le M$ on the tested plate $S$, then
$$
 C'_k(S)\le4\pi Z/m^2,\qquad
 C'_k(S)\ge4\pi Z/M^2\quad\text{if }\mathrm{supp}\,\lambda\subset S.
$$
Indeed $V/m\ge u_S$ by the positive-source comparison principle. Test on $(u_S-V/m)_+$, which has zero trace on $S$. For the other inequality test on $(V/M-u_S)_+$ and use source support. These sources have planar densities, so their pairings use ordinary traces. Apply the convolution identity in §4.

**compare.py** requires polygon patches to be inside. For the disk it drops the charge-based lower estimate unless strict containment is verified. In normalized units the disk derivative is also at least $16e^{-2\kappa}/\pi$, by §4, the disk diameter and $C_\kappa(B)\ge8$.

To bound $Z$ use the nearest and farthest distances between each pair of patches. For potential bounds cover the target by observation boxes. Keep all boxes that might meet the disk or polygon, testing the polygon against its supporting half-planes. For each source patch separately let $a,b$ bound the Coulomb average of a unit mass over the observation box, and $d,D$ be the two extreme box-to-patch distances. Then the screened average lies between
$$
 \max(ae^{-kD},a-k)\quad\text{and}\quad
 \min(be^{-kd},b-ke^{-kD})
$$
by integration of $(1-e^{-kr})/r$ in the screening parameter.

\newpage

# 26. Coverage and convergence

For the Coulomb average on a rectangle, the mixed primitive
$$
 x\,\operatorname{arsinh}(y/|x|)+y\,\operatorname{arsinh}(x/|y|)
$$
is set to zero on the axes. Corner differences give the integral also at singular observations by splitting into quadrants and taking limits. The average decreases with either absolute displacement from the rectangle center, by integrating an even decreasing function on a shifted interval. Hence clamping the center to the observation box and choosing the farthest corner give its two extreme values.

If a strict counterexample exists, the one-sided bounds can certify one with sufficiently fine data. Use a slightly contracted polygon and a slightly enlarged disk as in [4]. Smooth their equilibrium measures horizontally with compact probability kernels, dividing masses by $4\pi$. Choose the smoothing radius within the inclusion margins. The first potential is at most one and its source lies inside the polygon; the second has trace one on the comparison disk and its source may lie outside. Their squared norms approach those required by §24, by $L^2$ convergence of smoothing and then continuity of the derivatives under dilation.

Approximate these smooth densities uniformly by positive rational step data on rational rectangles, omitting zero patches. Potential convergence is uniform on bounded boxes by local integrability of $1/r$ in two dimensions. The interaction $Z$ converges by continuity. With decreasing patch diameters the error from the exponential factor at a point is bounded by $k$ times the maximum diameter times the total Coulomb potential. For each fixed subdivision the observation bounds converge as the mesh is refined by continuity of the finitely many Coulomb averages. Retained boxes accumulate only on the target. The strict margins allow sufficiently high ball precision. This argument supplies no practical complexity guarantee.

\newpage

# 27. Exploratory and rigorous computations

**probe.py** is a floating-point check on ellipses. In §16's disk coordinates use real polynomials even in both axes, including the constant as first basis function. The others have zero $\nu$-mean by angular integration and Jacobi orthogonality. For a linear ellipse map scaled to unit mean boundary speed, let $L$ be its stretch on a chord, $r=L|Z-W|$ and $b$ the basis column. Form the symmetrized matrices
$$
 S=\mathbb E[b(Z)b(W)^{\mathsf T} e^{-\kappa r}/L],\qquad
 H=\mathbb E[b(Z)b(W)^{\mathsf T} r e^{-\kappa r}/L].
$$
With $q=S^{-1}e_1$ we estimate $C'_\kappa$ by $8q^{\mathsf T}Hq$, differentiating $8e_1^{\mathsf T}S^{-1}e_1$. Quadrature uses the chord direction, signed offset and two arcsine angles, split at equal angles. For $t=0.08,0.2,0.4,0.6,0.8$ and $\kappa=0.1,0.5,1,2,4,8$, the smallest estimated $D_\kappa$ was about 1.17188. We varied polynomial and quadrature orders. These estimates are not bounds.

**modes.py** independently checks the first 22 squared norms of §17 by rational moments on a chord. **compare.py** verifies a thin rectangular plate at the input data of **sample.json** with normalized excess above 0.35 by rigorous interval bounds. At twice that input screening the same evidence is inconclusive. **controls.py** checks rejection, dilation, charge rescaling and the singular integrals. These computations do not settle the universal inequality.

\newpage

# 28. Sources and scope

1. C. Álvarez and G. Téllez, [Screening of charged spheroidal colloidal particles](https://arxiv.org/abs/1006.1873v1), constant-potential disk preceding Eq. (39).
2. X. Zhang and Z. Cui, [original sign question and materials](https://github.com/OpenRSI-Foundation/physics-commons/issues/8541); [Physics Commons review credit for Borell and rotation averaging](https://github.com/OpenRSI-Foundation/physics-commons/issues/8541#issuecomment-8093703270).
3. C. Borell, [Hitting probabilities of killed Brownian motion: a study on geometric regularity](https://doi.org/10.24033/asens.1480), Ann. Sci. ENS **17** (1984), 451–467, Theorem 3.1.
4. X. Zhang and Z. Cui, [thin-plate correction and strict estimate](https://github.com/DelicateNorman/screened-plate-capacitance/blob/2937f307bd61ac549341b6834e424037c38a4d4c/resolution.pdf); [earlier tests](https://github.com/DelicateNorman/screened-plate-capacitance/tree/2937f307bd61ac549341b6834e424037c38a4d4c); [maintainer follow-up](https://github.com/OpenRSI-Foundation/physics-commons/issues/8541#issuecomment-8123146209).
5. C. B. Muratov, M. Novaga and B. Ruffini, [On Equilibrium Shape of Charged Flat Drops](https://pagine.dm.unipi.it/muratov/conductdrop2.pdf), Corollary 2.3. See also S. Luo and B. Shi, [Proposition 2.1](https://arxiv.org/abs/2612.16693v1).
6. L. Zhang, [The Hadamard variational formula for Riesz capacity and its applications](https://arxiv.org/abs/2404.04060v1).
7. K. Wang and J. Liu, [The sharp quantitative fractional isocapacitary inequality](https://arxiv.org/abs/2612.16692v1).
8. M. Su, Q. Sun and G. Xiong, [Sharp Riesz capacity inequalities and the Pólya–Szegő conjecture](https://arxiv.org/abs/2610.04811v2).

The fixed-perimeter Coulomb comparison [5], first variations [6], fixed-volume stability [7] and ratios of different capacities [8] do not give the screening derivative estimate here. We found no prior statement or decision of the proposed sharp inequality. Our theorems and tests are offered for review.
