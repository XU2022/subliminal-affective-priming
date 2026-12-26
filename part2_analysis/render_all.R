# 3 つの R Markdown を順に実行し、GitHub 表示用の .md と、ブラウザ用の .html を作る
# 実行（リポジトリの一番上で）: Rscript part2_analysis/render_all.R
for (f in c("step1_preprocessing/preprocessing.Rmd", "step2_priming_effect/priming_effect.Rmd", "step3_modeling/modeling.Rmd"))
  rmarkdown::render(file.path("part2_analysis", f), output_format = "all", quiet = TRUE)
