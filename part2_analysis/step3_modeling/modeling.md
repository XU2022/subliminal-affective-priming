2-3 モデル分析
================

プライミング効果が、美しさ（Beauty）と好み（Liking）の評価で違うかを調べています。

1.  群の比較（実験 1）：t 検定、分散分析、線形混合モデル
2.  効果どうしの相関（実験 2・3）
3.  絵の特徴との関係（探索的）

``` r
source("../common.R")
source("../step1_preprocessing/load_data.R")
source("../step2_priming_effect/priming_effect.R")
source("models.R")

effects1  <- read.csv("../../results/step2_priming_exp1.csv")
effects23 <- read.csv("../../results/step2_priming_exp2_exp3.csv")
```

## 1. 群の比較

``` r
set.seed(20260925)
groups <- rbind(compare_groups(effects1, "Shape"), compare_groups(effects1, "Painting"))
groups$Holm_p <- p.adjust(groups$p, "holm")
show_table(groups)
```

| Stimulus | Difference | CI_low | CI_high |      t |  df | p      | Hedges_g | Holm_p |
|:---------|-----------:|-------:|--------:|-------:|----:|:-------|---------:|:-------|
| Shape    |      0.174 |  0.078 |   0.263 |  3.601 |  66 | \<.001 |    0.864 | .001   |
| Painting |     -0.005 | -0.113 |   0.103 | -0.093 |  66 | .926   |   -0.022 | .926   |

図形では群の差あり（0.17、補正後 p = .001）、絵画ではなし。

判断 × 顔 × 刺激の交互作用：

``` r
show_table(anova_three_way(effects1))              # 参加者ごとの平均を使用
```

|     F | df1 | df2 | p    | partial_eta2 |
|------:|----:|----:|:-----|-------------:|
| 5.593 |   1 |  66 | .021 |        0.078 |

``` r
lmm <- fixed_effects(fit_lmm(valid_main(1)))       # 1 試行ごとの評価を使用
show_table(tail(lmm, 1))
```

| Term | b | SE | z | p | CI_low | CI_high |
|:---|---:|---:|---:|:---|---:|---:|
| judgmentLiking:primePositive:stim_typeShape | -0.161 | 0.067 | -2.391 | .017 | -0.293 | -0.029 |

どちらの方法でも有意（p = .021、p = .017）。

## 2. 効果どうしの相関

``` r
set.seed(20260925)
cor2 <- cbind(Experiment = 2, compare_correlations(effects23[effects23$experiment == 2, ], "Emotion"))
set.seed(20260925)
cor3 <- cbind(Experiment = 3, compare_correlations(effects23[effects23$experiment == 3, ], "Brightness"))
show_table(rbind(cor2, cor3)[, c("Experiment", "Comparison", "r", "CI_low", "CI_high", "p")])
```

| Experiment | Comparison                   |      r | CI_low | CI_high | p    |
|-----------:|:-----------------------------|-------:|-------:|--------:|:-----|
|          2 | Beauty - Emotion             | -0.150 | -0.456 |   0.188 | .384 |
|          2 | Liking - Emotion             |  0.512 |  0.221 |   0.720 | .001 |
|          2 | Liking - Beauty (difference) |  0.662 |  0.002 |   1.159 | .004 |
|          3 | Beauty - Brightness          |  0.420 |  0.106 |   0.658 | .011 |
|          3 | Liking - Brightness          |  0.087 | -0.249 |   0.404 | .616 |
|          3 | Liking - Beauty (difference) | -0.333 | -0.706 |   0.086 | .143 |

``` r
wide <- do.call(rbind, lapply(2:3, function(e) do.call(rbind, lapply(names(GROUP_JA), function(g) {
  aux <- c("Emotion", "Brightness")[e - 1]
  s <- effect_correlation(effects23[effects23$experiment == e, ], g, aux)
  data.frame(x = s$x, y = s$y, panel = sprintf("実験 %d: %s - %s", e, g, aux))
}))))
wide$panel <- factor(wide$panel, unique(wide$panel))
ggplot(wide, aes(x, y)) +
  geom_point(alpha = 0.7) +
  geom_smooth(method = "lm", formula = y ~ x, colour = "black", linewidth = 0.6) +
  facet_wrap(~panel) +
  labs(x = "Beauty / Liking への効果", y = "Emotion / Brightness への効果")
```

![](../../results/step3_correlations-1.png)<!-- -->

- 実験 2：感情価と相関したのは Liking（r = .51）。Beauty との差も有意（p
  = .004）
- 実験 3：明るさと相関したのは Beauty（r = .42）。Liking
  との差は有意ではない（p = .143）

## 3. 絵の特徴（探索的）

8 つの視覚的特徴で、絵ごとの効果を 1 つずつ回帰。

``` r
paintings <- read.csv(file.path(DATA, "stimuli_paintings.csv"))
runs <- list(list(2, "Beauty", 2026092803), list(2, "Liking", 2026092804),
             list(3, "Beauty", 2026092805), list(3, "Liking", 2026092806))       # 実験、群、乱数の種
features <- do.call(rbind, lapply(runs, function(r) {
  d <- valid_main(r[[1]])
  cbind(Experiment = r[[1]], Group = r[[2]],
        feature_regressions(painting_differences(d[d$group == r[[2]], ]), paintings, r[[3]]))
}))
features$Holm_p <- p.adjust(features$p, "holm")      # 64 回の検定
show_table(head(features[order(features$p), c("Experiment", "Group", "Task", "Feature", "beta", "p", "Holm_p")], 3))
```

| Experiment | Group | Task | Feature | beta | p | Holm_p |
|---:|:---|:---|:---|---:|:---|:---|
| 3 | Beauty | Brightness | brightness_contrast_low | 0.215 | \<.001 | .032 |
| 2 | Liking | Emotion | size_largest_segment_low | -0.141 | .062 | 1.000 |
| 3 | Beauty | Beauty | average_saturation_2nd_largest_segment_low | -0.118 | .079 | 1.000 |

補正後に有意なのは、実験 3 の Beauty
群の明るさ評価と、明暗の差（brightness_contrast）の 1 つだけ。

## 限界

- 1 群 33〜36 名で、相関の信頼区間が広い
- 実験 3 では、相関の差を確認できていない
