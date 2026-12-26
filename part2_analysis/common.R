# 全ステップで共通に使う部品: 図の見た目、数値の書式、効果量
library(ggplot2)

# ---------- 図の見た目 ----------

GROUP_JA <- c(Beauty = "美しさ", Liking = "好み")

# パソコンに入っている日本語フォントを 1 つ選ぶ（文字化けを防ぐ）
FONT <- intersect(c("Yu Gothic", "Meiryo", "Hiragino Sans", "Noto Sans CJK JP", "IPAexGothic"),
                  systemfonts::system_fonts()$family)[1]
if (is.na(FONT)) FONT <- ""

theme_set(theme_minimal(base_size = 11, base_family = FONT) +
  theme(panel.grid.minor = element_blank(), panel.grid.major = element_line(colour = "#e7e7e7", linewidth = 0.3),
        plot.title = element_text(face = "bold", size = 12), plot.title.position = "plot",
        strip.text = element_text(face = "bold", hjust = 0), legend.position = "top", legend.justification = "left"))

# ---------- 数値 ----------

# p 値を論文の書き方（.012、<.001）にする
format_p <- function(p) ifelse(p < .001, "<.001", sub("^0", "", formatC(p, digits = 3, format = "f")))

# 表を見やすく表示する（p 値の列だけ書式を変える）
show_table <- function(d, digits = 3) {
  for (k in intersect(c("p", "Holm_p"), names(d))) d[[k]] <- format_p(d[[k]])
  knitr::kable(d, digits = digits, row.names = FALSE)
}

# 2 群の差の大きさ（Hedges の g。人数が少ないときの偏りを補正した効果量）
hedges_g <- function(a, b) {
  n1 <- length(a); n2 <- length(b)
  sd_pooled <- sqrt(((n1 - 1) * var(a) + (n2 - 1) * var(b)) / (n1 + n2 - 2))
  (mean(a) - mean(b)) / sd_pooled * (1 - 3 / (4 * (n1 + n2 - 2) - 1))
}
