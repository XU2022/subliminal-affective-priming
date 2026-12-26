# データ

| ファイル | 内容 |
|---|---|
| `exp1_main.csv`、`exp2_main.csv`、`exp3_main.csv` | 本課題（1 行 = 1 試行） |
| `exp1_awareness.csv`、`exp2_awareness.csv`、`exp3_awareness.csv` | 気づきの確認（1 行 = 1 試行） |
| `stimuli_paintings.csv` | 絵画 180 枚の視覚的特徴（Iigaya et al., 2021） |
| `stimuli_shapes.csv` | 図形 180 個（Vanderplas & Garvin, 1959。連想価は石黒, 1972） |
| `stimuli_faces.csv` | 顔写真 90 枚の番号と表情（Yonsei Face Database; Chung et al., 2019） |

## 主な列

| 列 | 内容 |
|---|---|
| `in_analysis_sample` | 分析対象かどうか |
| `group` | Beauty（美しさ）、Liking（好み） |
| `task` | 実験 2・3 の評価：Beauty、Liking、Emotion（感情価）、Brightness（明るさ） |
| `prime` | 顔：Positive（笑顔）、Neutral（無表情） |
| `rating`、`rt` | 評価（実験 1：1〜7、実験 2・3：0〜100）、反応時間（秒） |
| `condition` | 気づきの確認の選択肢：DE（同じ人の別の表情）、DP（別の人の同じ表情） |
| `face_correct` | 顔の正誤（1 = 正解） |

年齢・性別・利き手、生データ、画像は含みません。

## 文献

- Chung et al. (2019). *Frontiers in Psychology, 10*, 2626.
- Iigaya et al. (2021). *Nature Human Behaviour, 5*, 743–755.
- Ishiguro (1972). *Gifu Daigaku Kyōyōbu Kenkyū Hōkoku, 8*, 14–26.
- Vanderplas & Garvin (1959). *Journal of Experimental Psychology, 57*(3), 147–154.
