# 統計モデル: 群の比較（実験 1）、効果どうしの相関（実験 2・3）、絵の特徴との関係（探索的）

N_BOOT <- 10000             # ブートストラップの回数
N_BOOT_PAINTING <- 2000     # 絵ごとの標準誤差を求めるときの回数

# ---------- 実験 1 ----------

# 美しさ群と好み群で、プライミング効果が違うか
compare_groups <- function(effects, stimulus) {
  a <- effects$effect[effects$group == "Beauty" & effects$stimulus_type == stimulus]
  b <- effects$effect[effects$group == "Liking" & effects$stimulus_type == stimulus]
  tt <- t.test(a, b, var.equal = TRUE)
  # 95% 区間: 参加者を重複ありで選び直して、差のばらつきを調べる
  boot <- replicate(N_BOOT, mean(sample(a, replace = TRUE)) - mean(sample(b, replace = TRUE)))
  data.frame(Stimulus = stimulus, Difference = mean(a) - mean(b),
             CI_low = unname(quantile(boot, .025)), CI_high = unname(quantile(boot, .975)),
             t = unname(tt$statistic), df = unname(tt$parameter), p = tt$p.value, Hedges_g = hedges_g(a, b))
}

# 混合分散分析: 判断（参加者間）× 顔 × 刺激の種類（参加者内）の 3 要因交互作用
anova_three_way <- function(effects) {
  # 1. 「無表情」「笑顔」の平均評価を縦に並べ直す
  long <- reshape(effects[, c("participant_id", "group", "stimulus_type", "Neutral", "Positive")], direction = "long",
                  varying = c("Neutral", "Positive"), v.names = "rating", timevar = "prime",
                  times = c("Neutral", "Positive"), idvar = c("participant_id", "stimulus_type"))
  for (k in c("participant_id", "group", "prime", "stimulus_type")) long[[k]] <- factor(long[[k]])
  # 2. 分散分析を行い、交互作用の行だけを取り出す
  s <- summary(aov(rating ~ group * prime * stimulus_type + Error(participant_id / (prime * stimulus_type)), long))
  s <- s[["Error: participant_id:prime:stimulus_type"]][[1]]
  rownames(s) <- trimws(rownames(s))
  i <- s["group:prime:stimulus_type", ]
  ss_error <- s["Residuals", "Sum Sq"]
  data.frame(F = i[["F value"]], df1 = i[["Df"]], df2 = s["Residuals", "Df"], p = i[["Pr(>F)"]],
             partial_eta2 = i[["Sum Sq"]] / (i[["Sum Sq"]] + ss_error))
}

# 線形混合モデル: 平均せず、1 試行ごとの評価を使う。参加者ごと・刺激ごとの差はランダム切片で表す
fit_lmm <- function(trials) {
  d <- data.frame(rating      = trials$rating,
                  judgment    = factor(trials$group, c("Beauty", "Liking")),          # 先頭が基準になる
                  prime       = factor(trials$prime, c("Neutral", "Positive")),
                  stim_type   = factor(trials$stimulus_type, c("Painting", "Shape")),
                  participant = factor(trials$participant_id),
                  stimulus    = factor(trials$target_id))
  lme4::lmer(rating ~ judgment * prime * stim_type + (1 | participant) + (1 | stimulus), data = d, REML = FALSE)
}

# 固定効果の表（p 値は正規近似）
fixed_effects <- function(fit) {
  co <- summary(fit)$coefficients
  b <- co[, "Estimate"]; se <- co[, "Std. Error"]; z <- co[, "t value"]
  data.frame(Term = rownames(co), b = b, SE = se, z = z, p = 2 * pnorm(-abs(z)),
             CI_low = b - qnorm(.975) * se, CI_high = b + qnorm(.975) * se, row.names = NULL)
}

# ---------- 実験 2・3 ----------

# 2 つの課題のプライミング効果の相関。effects: 参加者 × 課題の表、aux: 比べる課題
effect_correlation <- function(effects, group, aux) {
  s <- reshape(effects[effects$group == group, c("participant_id", "group", "task", "effect")],
               idvar = c("participant_id", "group"), timevar = "task", direction = "wide")
  x <- s[[paste0("effect.", group)]]; y <- s[[paste0("effect.", aux)]]
  ct <- cor.test(x, y)
  # 1 人ずつ除いて計算し直す（特定の 1 人だけで決まった相関ではないかの確認）
  loo <- sapply(seq_along(x), function(i) cor(x[-i], y[-i]))
  list(x = x, y = y, n = length(x),
       row = data.frame(Comparison = paste(group, "-", aux), r = unname(ct$estimate),
                        CI_low = ct$conf.int[1], CI_high = ct$conf.int[2], p = ct$p.value,
                        LOO_min = min(loo), LOO_max = max(loo)))
}

# 美しさ群と好み群で、相関の強さが違うか
compare_correlations <- function(effects, aux) {
  A <- effect_correlation(effects, "Beauty", aux)
  B <- effect_correlation(effects, "Liking", aux)
  # Fisher の z 変換を使った、2 つの相関の差の検定
  z <- (atanh(B$row$r) - atanh(A$row$r)) / sqrt(1 / (A$n - 3) + 1 / (B$n - 3))
  boot <- replicate(N_BOOT, {
    i <- sample(A$n, replace = TRUE); j <- sample(B$n, replace = TRUE)
    cor(B$x[j], B$y[j]) - cor(A$x[i], A$y[i])
  })
  rbind(A$row, B$row,
        data.frame(Comparison = "Liking - Beauty (difference)", r = B$row$r - A$row$r,
                   CI_low = unname(quantile(boot, .025)), CI_high = unname(quantile(boot, .975)),
                   p = 2 * pnorm(-abs(z)), LOO_min = NA, LOO_max = NA))
}

# ---------- 絵の特徴との関係（探索的） ----------

# 誤差の小さい絵を重くする。極端な重みにならないように、上限と下限を付ける
capped_weights <- function(se) {
  v <- se^2
  floor <- median(v[is.finite(v) & v > 0]) * 0.05
  w <- 1 / pmax(v, floor)
  w <- pmin(w, quantile(w, .95))
  w / mean(w)
}

# 絵ごとのプライミング効果を、絵の特徴 1 つずつで説明する（重み付き回帰、HC3 の頑健な標準誤差）
feature_regressions <- function(differences, paintings, seed) {
  set.seed(seed)
  features <- setdiff(names(paintings), "painting_id")
  paintings[features] <- lapply(paintings[features], function(v) (v - mean(v)) / sd(v))
  out <- list()
  for (task in unique(differences$task)) {
    # 1. 絵ごとに、効果の平均と標準誤差（ブートストラップ）を求める
    d <- differences[differences$task == task, ]
    by_painting <- split(d$diff, d$painting_id)
    by_painting <- by_painting[lengths(by_painting) >= 2]
    effect <- sapply(by_painting, mean)
    se <- sapply(by_painting, function(v)
      sd(colMeans(matrix(sample(v, length(v) * N_BOOT_PAINTING, replace = TRUE), nrow = length(v)))))
    # 2. 効果を標準化して、絵の特徴の表とつなげる
    m <- merge(data.frame(painting_id = names(by_painting), z = (effect - mean(effect)) / sd(effect)),
               paintings, by = "painting_id")
    weight <- capped_weights(se[m$painting_id])
    # 3. 特徴ごとに回帰する
    for (f in features) {
      fit <- lm(m$z ~ m[[f]], weights = weight)
      b <- unname(coef(fit)[2])
      s <- sqrt(sandwich::vcovHC(fit, type = "HC3")[2, 2])
      out[[length(out) + 1]] <- data.frame(Task = task, Feature = f, n = nrow(m), beta = b, SE = s,
                                           CI_low = b - qnorm(.975) * s, CI_high = b + qnorm(.975) * s,
                                           p = 2 * pnorm(-abs(b / s)))
    }
  }
  do.call(rbind, out)
}
