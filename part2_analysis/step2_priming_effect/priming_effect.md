2-2 プライミング効果の計算
================

プライミング効果 = 笑顔の後の評価 −
無表情の後の評価。参加者ごとに計算しています。

``` r
source("../common.R")
source("../step1_preprocessing/load_data.R")
source("priming_effect.R")
```

## 実験 1（1〜7 の評価）

``` r
effects1 <- priming_exp1(valid_main(1))
write.csv(effects1, "../../results/step2_priming_exp1.csv", row.names = FALSE)

table1 <- do.call(rbind, lapply(split(effects1, list(effects1$group, effects1$stimulus_type)), function(w)
  cbind(Judgment = w$group[1], Stimulus = w$stimulus_type[1], test_effect(w$effect))))
table1$Holm_p <- p.adjust(table1$p, "holm")
show_table(table1)
```

| Judgment | Stimulus |   n | Effect | CI_low | CI_high |      t |  df | p    |     dz | Holm_p |
|:---------|:---------|----:|-------:|-------:|--------:|-------:|----:|:-----|-------:|:-------|
| Beauty   | Painting |  33 | -0.022 | -0.096 |   0.052 | -0.608 |  32 | .547 | -0.106 | 1.000  |
| Liking   | Painting |  35 | -0.017 | -0.102 |   0.068 | -0.401 |  34 | .691 | -0.068 | 1.000  |
| Beauty   | Shape    |  33 |  0.075 |  0.021 |   0.130 |  2.821 |  32 | .008 |  0.491 | .033   |
| Liking   | Shape    |  35 | -0.099 | -0.180 |  -0.018 | -2.494 |  34 | .018 | -0.422 | .053   |

``` r
ggplot(table1, aes(Effect, Judgment)) +
  geom_vline(xintercept = 0, linewidth = 0.4) +
  geom_pointrange(aes(xmin = CI_low, xmax = CI_high)) +
  facet_wrap(~Stimulus) +
  labs(x = "プライミング効果（95% 信頼区間）", y = NULL)
```

![](../../results/step2_exp1-1.png)<!-- -->

- 図形：Beauty は +0.08（補正後 p = .033）、Liking は −0.10（補正後 p =
  .053）
- 絵画：有意な効果なし

## 実験 2・3（0〜100 の評価）

絵画のみ。実験 2 は感情価（Emotion）、実験 3
は明るさ（Brightness）も評価。

``` r
effects23 <- do.call(rbind, lapply(2:3, function(e) {
  d <- valid_main(e)
  do.call(rbind, lapply(names(GROUP_JA), function(g) cbind(experiment = e, priming_exp23(d[d$group == g, ]))))
}))
write.csv(effects23, "../../results/step2_priming_exp2_exp3.csv", row.names = FALSE)

table2 <- do.call(rbind, lapply(split(effects23, list(effects23$task, effects23$group, effects23$experiment), drop = TRUE), function(w)
  cbind(Experiment = w$experiment[1], Group = w$group[1], Task = w$task[1], test_effect(w$effect))))
table2$Holm_p <- p.adjust(table2$p, "holm")
show_table(table2)
```

| Experiment | Group | Task | n | Effect | CI_low | CI_high | t | df | p | dz | Holm_p |
|---:|:---|:---|---:|---:|---:|---:|---:|---:|:---|---:|:---|
| 2 | Beauty | Beauty | 36 | -0.897 | -1.697 | -0.097 | -2.277 | 35 | .029 | -0.380 | .232 |
| 2 | Beauty | Emotion | 36 | 0.309 | -0.311 | 0.928 | 1.012 | 35 | .319 | 0.169 | 1.000 |
| 2 | Liking | Emotion | 36 | -0.075 | -0.649 | 0.499 | -0.266 | 35 | .792 | -0.044 | 1.000 |
| 2 | Liking | Liking | 36 | 0.001 | -0.556 | 0.557 | 0.003 | 35 | .998 | 0.000 | 1.000 |
| 3 | Beauty | Beauty | 36 | -0.151 | -0.754 | 0.451 | -0.510 | 35 | .613 | -0.085 | 1.000 |
| 3 | Beauty | Brightness | 36 | 0.142 | -0.359 | 0.642 | 0.575 | 35 | .569 | 0.096 | 1.000 |
| 3 | Liking | Brightness | 36 | -0.284 | -0.806 | 0.238 | -1.104 | 35 | .277 | -0.184 | 1.000 |
| 3 | Liking | Liking | 36 | -0.497 | -1.133 | 0.140 | -1.585 | 35 | .122 | -0.264 | .854 |

補正後に有意な効果はない。2-3 では、効果の個人差を調べる。
