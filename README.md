# 自复合幂级数的系数为什么能整除？

Chain.Ren · 独立研究 · 2026-11-27

对每个整数 $b\ge2$，若 $F=(x+F\circ F)^b$，则 $(b+1)\int F$ 具有整系数。一次分部积分把原函数写成沿 $F$ 的复合迭代的整数级数和。这证明 [A212392](https://oeis.org/A212392) 和 [A212425](https://oeis.org/A212425) 中同一个一般 $b$ 猜想。

[完整证明](PROOF.md) · [复核脚本](verify.py) · [文献核对](PRIOR.md) · [公开版本](https://github.com/Asakitan/oeis-a212392-general/releases/tag/proof-v1.0.1) · [引用](CITATION.cff)

用 `python -B verify.py` 在整数多项式截断环中验证 $b=2,3,4,5$ 的前八项。
