# 2. データ分析

プライミング効果 = 笑顔の後の評価 − 無表情の後の評価

| 手順 | 内容 | プログラム |
|---|---|---|
| [2-1 前処理](step1_preprocessing/preprocessing.md) | 分析対象の選択、気づきの確認 | `load_data.R` |
| [2-2 プライミング効果の計算](step2_priming_effect/priming_effect.md) | 参加者ごとに、笑顔と無表情の差を計算 | `priming_effect.R` |
| [2-3 モデル分析](step3_modeling/modeling.md) | 群の比較、効果どうしの相関、絵の特徴との関係 | `models.R` |

`common.R` は、図の設定や効果量など、全ての手順で共通に使う部品です。

## 実行（リポジトリの一番上で）

```bash
Rscript part2_analysis/render_all.R
```
