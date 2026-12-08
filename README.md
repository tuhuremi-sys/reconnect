# Re:Connect 外部データ（配信用サンプル）

このフォルダ（末尾の ~ によりUnityには読み込まれない）の中身を GitHub Pages などに配置する。

```
https://<配信先>/reconnect/feed.json       … お知らせ・毎日のお題・交流会予定
https://<配信先>/reconnect/questions.json  … 追加の診断質問（内蔵質問と同じ形式）
https://<配信先>/reconnect/gallery.json    … 写真の説明（上から順に photos/01.jpg, 02.jpg … に対応）
https://<配信先>/reconnect/photos/01.jpg 〜 30.jpg
```

- URLはワールド側の Inspector（ExternalDataLoader / GalleryManager）で設定する。VRChatの仕様上、URLはワールド内で組み立てられないため、写真は固定の30枠。
- 写真は運営が確認したものだけを置く。大きさは長辺2048px以下を推奨。
- VRChatのURL許可リスト外のドメインは、利用者が「Untrusted URL」を許可していないと読み込まれない。GitHub Pages が許可リストに入っているかは公開前に公式ドキュメントで確認すること。
- 交流会予定の day は "毎日" / 曜日（"金土" など）/ 日付（"2026-12-24"）。
- 毎日のお題は、日付付きの項目が今日ならそれを、なければ日付なしの項目を日替わりで表示する。

## 写真ギャラリーの更新（自動）
1. `gallery_src/` に写真を入れて push する（jpg / png / webp、ファイル名は自由。ファイル名順に並ぶので `03_xxx.jpg` のように番号を付けると順番を決められる。最大30枚）
2. GitHub Actions が `photos/01.jpg`〜 と `gallery.json` を自動で作り直し、Pages に反映する（長辺2048pxに縮小・位置情報などのEXIFは削除）
3. タイトル・撮影者・ひとこと・タグは `gallery_src/info.json` に書く（キーはファイル名。書かなければファイル名がタイトルになる）

`photos/` と `gallery.json` は自動生成なので、手で編集しないこと。
