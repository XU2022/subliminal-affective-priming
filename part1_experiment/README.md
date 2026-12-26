# 1. 実験プログラム

実際の実験で使用した PsychoPy のプログラムです。実験の内容は[トップの README](../README.md) にあります。

| ファイル | 内容 |
|---|---|
| `exp1/main_task.py` | 実験 1 本課題 |
| `exp1/awareness_test.py` | 実験 1 気づきの確認 |
| `exp1/practice_*.py` | 実験 1 練習 |
| `exp2_exp3/main_task_emo.py` | 実験 2 本課題（感情価） |
| `exp2_exp3/main_task_bri.py` | 実験 3 本課題（明るさ） |
| `exp2_exp3/awareness_test_*.py` | 実験 2・3 気づきの確認（aes 美しさ、like 好み、emo 感情価、bri 明るさ） |

- 顔の提示は 1 フレーム（60 Hz で約 17 ms）
- 画像と刺激リスト（`pattern/`）を含めていないため、このままでは動きません
