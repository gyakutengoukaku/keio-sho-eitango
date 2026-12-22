# 最高水準英単語

慶應の志望学部を選ぶと、その学部向けの単語帳に切り替わる英単語アプリ（全2,368語・スマホ縦画面専用）。

- `app/` … アプリ本体。`index.html`・`words.json`・単語の音声 `aw/`・例文の音声 `ae/`
- `tools/` … 作成用。過去問の英文（OCR全文）は入れていない

## 動かす
`cd app && python3 -m http.server 8123` で http://localhost:8123/ を開く。
学習記録のクラウド同期は Claude のアーティファクト上だけで働く。それ以外では端末のブラウザに保存される。

## 作り直す順番
`build3.py`（words.json）→ `gen_new_audio.py w`（新語の音声）→ `pack3.py`（音声をまとめる）→ `ui.py`（index.html）→ `t2.js`（動作確認）

- 新語は `tools/fac/n1〜n5.txt`。行の順番がIDになるので、末尾にだけ足す
- 学部と関連分野の対応は `build3.py` の `FT`、分野のタグは `fac/tags.py`
- スクリプトの中のパスは作成時の環境（/home/user/sk など）のまま。`count.py` は別に保管しているOCR全文が必要

大学とは無関係の個人制作。
