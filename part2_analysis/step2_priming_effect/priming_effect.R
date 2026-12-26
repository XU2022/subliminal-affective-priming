# 指標: プライミング効果 = 笑顔の後の評価 − 無表情の後の評価
# 正なら「笑顔を一瞬見せると評価が上がった」、負なら「下がった」ことを表す

# 実験 1: 参加者 × 刺激の種類（絵画 / 図形）ごとに 1 つの値
priming_exp1 <- function(d) {
  # 1. 条件ごとの平均評価
  cell <- aggregate(rating ~ participant_id + group + stimulus_type + prime, d, mean)
  # 2. 笑顔と無表情を横に並べる
  w <- reshape(cell, idvar = c("participant_id", "group", "stimulus_type"), timevar = "prime", direction = "wide")
  names(w) <- sub("^rating\\.", "", names(w))
  # 3. 差をとる
  w$effect <- w$Positive - w$Neutral
  w
}

# 実験 2・3: 同じ人が同じ絵を 2 回（笑顔の後、無表情の後）評価しているので、絵ごとに差をとる
painting_differences <- function(d) {
  w <- reshape(d[, c("participant_id", "group", "task", "painting_id", "prime", "rating")],
               idvar = c("participant_id", "group", "task", "painting_id"), timevar = "prime", direction = "wide")
  names(w) <- sub("^rating\\.", "", names(w))
  w <- w[!is.na(w$Positive) & !is.na(w$Neutral), ]                # 両方そろっている絵だけを使う
  w$diff <- w$Positive - w$Neutral
  w
}

# 実験 2・3: 絵ごとの差を平均して、参加者 × 課題ごとに 1 つの値にする
priming_exp23 <- function(d) {
  s <- aggregate(diff ~ participant_id + group + task, painting_differences(d), mean)
  names(s)[names(s) == "diff"] <- "effect"
  s
}

# 効果の平均が 0 と違うか（t 検定、95% 信頼区間、効果量 dz）
test_effect <- function(x) {
  tt <- t.test(x)
  data.frame(n = length(x), Effect = mean(x), CI_low = tt$conf.int[1], CI_high = tt$conf.int[2],
             t = unname(tt$statistic), df = unname(tt$parameter), p = tt$p.value, dz = mean(x) / sd(x))
}
