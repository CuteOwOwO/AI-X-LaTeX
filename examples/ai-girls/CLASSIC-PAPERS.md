# 第四頁：六篇經典論文與公式核對

這一頁使用真實論文中的標準公式，搭配虛構的 AI 娘下午茶旁白。沒有宣稱已訓練這些模型，也沒有把它們推導成同一套理論。各作者年份在 PDF 中可點擊回到原文。

## 1. Shannon：資訊熵

Claude E. Shannon. **A Mathematical Theory of Communication**. *Bell System Technical Journal*, 27, 379-423 and 623-656, 1948.

- [原文校正版重印 PDF](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)
- 核對位置：第 6 節、Theorem 2 及其後的 entropy 定義；log 底數選 2 時以 bit 為單位。
- 範例使用 `H(p) = -Σ pᵢ log₂ pᵢ`，是原文 `-K Σ pᵢ log pᵢ` 的標準位元形式。
- `pᵢ=cᵢ/N` 由現有 CSV 取得；0 log₂ 0 定義為 0。預設分配 [4,2,3,1] 對應約 **1.846 bits**，改為 [3,2,3,2] 後約 **1.971 bits**。
- 示範功能：求和、對數、資料計算與正文同步更新。

## 2. Transformer：Scaled Dot-Product Attention

Ashish Vaswani et al. **Attention Is All You Need**. NeurIPS, 2017.

- [論文](https://arxiv.org/abs/1706.03762) · [核對用 HTML v7](https://arxiv.org/html/1706.03762v7)
- 核對位置：第 3.2.1 節，原文式 (1)。
- `Attention(Q,K,V) = softmax(QKᵀ/√dₖ)V`；保留轉置、縮放與最後的 V 乘法。Q、K、V 分別代表 query、key、value，softmax 按列作用於 attention scores。
- 示範功能：矩陣乘法、轉置、根號、具名運算子。

## 3. GAN：原始極小極大目標

Ian J. Goodfellow et al. **Generative Adversarial Nets**. NeurIPS, 2014.

- [論文](https://arxiv.org/abs/1406.2661) · [核對用 HTML v1](https://arxiv.org/html/1406.2661v1)
- 核對位置：原文式 (1)。
- 範例保留 `min_G max_D`、真實資料期望與潛在雜訊期望，以及 `log(1-D(G(z)))`。這是原始 minimax 目標，沒有替換成後來常見的 non-saturating generator loss。
- 示範功能：巢狀最佳化、期望值、資料分布下標。

## 4. VAE：ELBO 與重參數化

Diederik P. Kingma and Max Welling. **Auto-Encoding Variational Bayes**. 2013 預印本；ICLR 2014。

- [論文](https://arxiv.org/abs/1312.6114) · [核對用 HTML v11](https://arxiv.org/html/1312.6114v11)
- 核對位置：原文式 (3) 的重建期望減 KL，以及第 3 節、式 (10) 的高斯重參數化。
- `L = E_q[log pθ(x|z)] - KL(qφ(z|x) || pθ(z))`，滿足 `L ≤ log pθ(x)`。KL 的方向是近似後驗到先驗；負號保留。
- `z = μφ(x) + σφ(x) ⊙ ε`，`ε~N(0,I)`；σ 是標準差，⊙ 是逐元素乘法。
- 示範功能：對齊多行公式、KL 散度、條件分布、希臘字母與逐元素運算。

## 5. DDPM：加噪重參數化與噪聲預測損失

Jonathan Ho, Ajay Jain, and Pieter Abbeel. **Denoising Diffusion Probabilistic Models**. NeurIPS, 2020.

- [論文](https://arxiv.org/abs/2006.11239) · [核對用 HTML v2](https://arxiv.org/html/2006.11239v2)
- 核對位置：原文式 (4) 的邊際分布／其取樣形式，以及式 (14) 的 `L_simple`。
- 先定義 `xₜ=√ᾱₜ x₀ + √(1-ᾱₜ) ε`，再將式 (14) 簡寫為 `E[||ε-εθ(xₜ,t)||²]`；是把同一個 xₜ 代入，沒有改變訓練目標。
- `ᾱₜ=Πₛ₌₁ᵗ(1-βₛ)`；t 在 1 到 T 均勻取樣、x₀ 來自資料、ε 為標準高斯。
- 示範功能：連乘、平方根、隨機變數、多重期望與向量範數。

## 6. Sinkhorn：熵正則化最優傳輸

Marco Cuturi. **Sinkhorn Distances: Lightspeed Computation of Optimal Transport**. NeurIPS, 2013。核對的 arXiv 版本標題為 *Sinkhorn Distances: Lightspeed Computation of Optimal Transportation Distances*。

- [論文](https://arxiv.org/abs/1306.0895) · [核對用 PDF](https://arxiv.org/pdf/1306.0895)
- 核對位置：第 2.1 節的 transport polytope，第 4 節原文式 (2) 與第 4.1 節的 scaling form。
- 將原文的成本矩陣 M 改名為 C、邊際 r/c 改名為 a/b；保留原文的 `〈P,C〉 - h(P)/λ` 與 `h(P)=-Σ Pᵢⱼ log Pᵢⱼ`。
- `P=diag(u) K diag(v)`，`Kᵢⱼ=exp(-λCᵢⱼ)`，指數逐元素計算，**不是矩陣指數**。
- a、b 為機率向量、λ>0。此處 log 採自然對數；與第一段以 bit 計算的 log₂ 分開。
- 示範功能：約束最佳化、矩陣邊際條件、Frobenius 內積與對角矩陣。

## 排版與引用方式

PDF 內的方程式編號接續本範例，並非原論文的式號；上列核對位置才是原文式號。符號已按此示範統一排版，數學意義維持上述對應。這一頁沒有計算 GAN、VAE、DDPM 或最優傳輸的新實驗結果；只有 Shannon 熵會從餅乾資料實際計算。
