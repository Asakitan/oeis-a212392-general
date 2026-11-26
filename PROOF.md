# Hanna 自复合方程的一般系数整除性

**署名：** Chain.Ren · 独立研究

**版本：** [proof-v1.0.1](https://github.com/Asakitan/oeis-a212392-general/releases/tag/proof-v1.0.1) · 2026-11-27（Australia/Sydney）

OpenAI Codex 实质参与了证明推导、文稿和整数复核。

[Paul D. Hanna 的 A212392](https://oeis.org/A212392) 和 [A212425](https://oeis.org/A212425) 分别从平方和立方开始，在 COMMENTS 中提出同一个一般整除性猜想。设 $b\ge2$ 为整数，$\circ$ 表示形式幂级数复合。

**定理。** 取唯一的零常数项解
$$ F(x)=\bigl(x+F(F(x))\bigr)^b,\qquad
F(x)=\sum_{n\ge1}a_n x^{\,b+(b^2-1)(n-1)}. $$
则对于每个 $n\ge1$，
$$ (1+(b-1)(n-1))\mid a_n . $$
平方参数给出 $n\mid a_n$，立方参数给出 $(2n-1)\mid a_n$。

## 所用形式级数

为说明假设，自包含地验证解存在且整系数。定义 $\Phi(U)=(x+U(U(x)))^b$，从 $U_0=0$ 按 $U_{j+1}=\Phi(U_j)$ 迭代。$\Phi$ 保持 $x^b\mathbb Z[[x]]$。若 $U,V$ 在此理想中，$U-V=O(x^m)$，$m\ge b$，则
$$U(U)-V(V)=(U-V)(U)+V(U)-V(V)=O(x^{m+1}).$$
第一项阶数至少为 $bm$；第二项中每个 $U^i-V^i$（$i\ge b$）含因子 $U-V$ 和至少 $i-1$ 个阶数不低于 $b$ 的因子。再取 $b$ 次幂不降低差的阶数。因此每次迭代至少多稳定一个系数，逐项极限给出唯一不动点。任一零常数项解因其右端是 $b$ 次幂，必属阶数至少为 $b$ 的理想；同一逐阶唯一性证明也适用于有理系数，故该解就是整数系数的极限。

置 $h=b^2-1$。若 $U$ 所有非零项的次数均模 $h$ 同余于 $b$，则 $U(U(x))$ 中的次数均同余于 $b^2\equiv1\pmod h$，故 $\Phi(U)$ 中的次数均同余于 $b$。从零开始迭代，所得解正有定理所写的稀疏形式，首项为 $x^b$。这一存在性、稀疏性和原始系数的整性也见[Abbondandolo–Majer，第 7 节、Remark 7.2](https://arxiv.org/abs/2610.33287) 对 Cayley 树问题的分析。下面要证明的是**除以指定因子以后**的整性。

## 分部积分产生整系数的原函数

在 $\mathbb Q[[x]]$ 中令 $B=x+F\circ F$、$H=(b+1)\int_0^x F(t)\,dt$；原函数常数项均取零。因为 $F=B^b$，
$$
(b+1)\int BF'\,dx=bB^{b+1}=bFB .
$$
另一方面，用 $B=x+F(F(x))$ 分别作分部积分和复合换元，
$$
(b+1)\int BF'\,dx=(b+1)xF-H+H(F(x)).
$$
两式比较，恰好得到
$$
H(x)=P(x)+H(F(x)),\qquad
P(x)=xF(x)-bF(x)F(F(x))\in\mathbb Z[[x]].
$$
关键是这个方程的非复合项已经是整系数的，不含积分留下的分母。

以 $F^{\circ0}(x)=x$ 记复合迭代。对每个 $j\ge1$，
$$
H=\sum_{i=0}^{j-1}P\circ F^{\circ i}+H\circ F^{\circ j}.
$$
$F$ 的阶数是 $b$，故 $F^{\circ j}$ 的阶数为 $b^j$。$H(0)=0$，于是末项对任一固定次数的系数最终为零。每个有限和都在 $\mathbb Z[[x]]$ 中，逐系数取极限得 $H\in\mathbb Z[[x]]$。

最后写 $e_n=b+h(n-1)$。按积分定义，
$$[x^{e_n+1}]H=\frac{(b+1)a_n}{e_n+1}
=\frac{a_n}{1+(b-1)(n-1)}\in\mathbb Z.$$
这对所有指数参数 $b\ge2$ 和所有 $n\ge1$ 同时成立。∎

[复核脚本](verify.py)从原方程构造截断不动点，并逐系数检查归一化原函数及其复合恒等式；一般性的整除结论来自上述形式积分证明。
