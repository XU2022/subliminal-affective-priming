2-1 前処理
================

分析に使うデータを決め、顔が見えていなかったかを確認しています。

1.  評価の記録がない試行を除外
2.  分析対象の参加者は、元の分析で確定したもの（`in_analysis_sample`）を使用

``` r
source("../common.R")
source("load_data.R")

counts <- do.call(rbind, lapply(1:3, function(e) {
  all <- read_trials(e); used <- valid_main(e)
  n_people <- function(d) tapply(d$participant_id, d$group, function(x) length(unique(x)))
  data.frame(実験 = e, 群 = names(n_people(all)), 参加者 = n_people(all), 分析対象 = n_people(used),
             使用試行 = as.vector(table(used$group)))
}))
show_table(counts)
```

| 実験 | 群     | 参加者 | 分析対象 | 使用試行 |
|-----:|:-------|-------:|---------:|---------:|
|    1 | Beauty |     36 |       33 |    11844 |
|    1 | Liking |     36 |       35 |    12581 |
|    2 | Beauty |     36 |       36 |    12951 |
|    2 | Liking |     36 |       36 |    12938 |
|    3 | Beauty |     36 |       36 |    12950 |
|    3 | Liking |     36 |       36 |    12949 |

実験 1 の除外 4 名は、理由の記録がない。

## 気づきの確認

一瞬見せた顔を 2 択で選ぶ課題。見えていなければ正答率は 50% 前後。

``` r
kinds <- c("Overall", "DE", "DP")      # 全体、同じ人の別の表情、別の人の同じ表情
awareness <- do.call(rbind, lapply(1:3, function(e) {
  d <- valid_awareness(e)
  do.call(rbind, lapply(names(GROUP_JA), function(g) do.call(rbind, lapply(kinds, function(k) {
    x <- d[d$group == g & (k == "Overall" | d$condition == k), ]
    cbind(Experiment = e, Group = g, Test = k, awareness_test(x))
  }))))
}))
awareness$Holm_p <- p.adjust(awareness$p, "holm")      # 18 回の検定
show_table(awareness[awareness$Test == "Overall", c("Experiment", "Group", "n", "Accuracy_M", "CI_low", "CI_high", "p", "Holm_p")], 1)
```

| Experiment | Group  |   n | Accuracy_M | CI_low | CI_high | p      | Holm_p |
|-----------:|:-------|----:|-----------:|-------:|--------:|:-------|:-------|
|          1 | Beauty |  33 |       48.2 |   46.4 |    50.1 | .069   | .824   |
|          1 | Liking |  35 |       50.1 |   48.3 |    51.9 | .916   | 1.000  |
|          2 | Beauty |  36 |       48.2 |   46.0 |    50.5 | .122   | 1.000  |
|          2 | Liking |  36 |       47.9 |   45.6 |    50.2 | .077   | .824   |
|          3 | Beauty |  36 |       44.7 |   42.7 |    46.8 | \<.001 | \<.001 |
|          3 | Liking |  36 |       47.5 |   44.9 |    50.2 | .065   | .824   |

50% を有意に上回った群はない。実験 3 の Beauty 群は 44.7% で、50%
より有意に低い（原因は不明）。
