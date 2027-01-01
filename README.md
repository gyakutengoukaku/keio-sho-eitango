# 慶應商 英単語（個人用）

慶應義塾大学商学部の英語過去問（1996–2026）から作った英単語アプリ。
例文の一部は東進の過去問データ（個人利用限定）なので、このリポジトリは非公開で使うこと。

- `app/index.html` … アプリ本体（Claude アーティファクトとして公開中・本人専用）
- `app/words.json` … 単語データ（出題回数の多い順）。単語の差し替えはこのファイル
- `tools/` … 生成スクリプト
  - `load.py` 集計Excel → allrows.json
  - `base.py` 単語の選別・明治版データとの統合 → base.json
  - `gen/*.txt` 意味・例文など（`単語|意味|フレーズ|フレーズ訳|例文|例文訳|関連語|注`、`単語|-` は除外）
  - `build.py` base.json + gen → words.json
  - `patch.py` / `v2.py` / `v2js.py` 明治版 index.html を慶應版に書き換える

## 音声
単語・例文の音声は [Piper](https://github.com/rhasspy/piper)（音声モデル en-us-lessac-medium）で生成したものです。音声モデルの元データ（Blizzard 2013 / Lessac）は非商用利用に限られるため、この音声は個人の学習用です。

## 東大リスニング演習
`todai-listening/` は東大英語のリスニング練習アプリです。https://gyakutengoukaku.github.io/keio-sho-eitango/todai-listening/
