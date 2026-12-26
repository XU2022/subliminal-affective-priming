# データの読み込みと、分析対象の選択

DATA <- "../../data"

# exp: 1, 2, 3   kind: "main"（本課題）または "awareness"（気づきの確認）
read_trials <- function(exp, kind = "main") {
  read.csv(file.path(DATA, sprintf("exp%d_%s.csv", exp, kind)), stringsAsFactors = FALSE)
}

# 本課題のうち、分析対象の参加者で、評価が記録されている試行だけを残す
valid_main <- function(exp) {
  d <- read_trials(exp)
  d[d$in_analysis_sample & !is.na(d$rating), ]
}

# 気づきの確認のうち、分析対象の参加者で、顔を選べている試行だけを残す
valid_awareness <- function(exp) {
  d <- read_trials(exp, "awareness")
  d[d$in_analysis_sample & !is.na(d$face_correct), ]
}

# 顔の正答率が、当てずっぽうの 50% と違うか（1 標本の t 検定）
awareness_test <- function(d) {
  accuracy <- tapply(d$face_correct, d$participant_id, mean)      # 参加者ごとの正答率
  tt <- t.test(accuracy, mu = .5)
  data.frame(n = length(accuracy), Valid_trials = nrow(d),
             Accuracy_M = 100 * mean(accuracy), Accuracy_SD = 100 * sd(accuracy),
             CI_low = 100 * tt$conf.int[1], CI_high = 100 * tt$conf.int[2],
             t = unname(tt$statistic), df = unname(tt$parameter), p = tt$p.value)
}
