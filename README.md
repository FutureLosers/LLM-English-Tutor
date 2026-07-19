# LLM English Tutor

LM Studioで動かすローカルLLMを利用して、英語学習用の「今日の一言」「英文」「クイズ」「翻訳」を生成するWebアプリケーションです。生成した内容はローカルのExcelへ保存でき、設定によりGoogleスプレッドシートにも送信できます。

## 主な機能

- 今日の一言の生成
- 英語学習用英文の生成
- 英文に基づくクイズの生成
- 英文の日本語翻訳
- 生成結果のExcel保存
- Googleスプレッドシートへの任意送信
- Replayによる学習データの再生成

## 動作環境

- Python 3.11を推奨
- [LM Studio](https://lmstudio.ai/)
- LM Studioで利用できるチャットモデル
- Googleスプレッドシート連携を使う場合はGoogleアカウント

主なPythonパッケージは次のとおりです。

```text
Flask
pandas
openpyxl
requests
deep-translator
```

必要に応じて、仮想環境内でインストールしてください。

```powershell
pip install flask pandas openpyxl requests deep-translator
```

## セットアップ

### 1. LM Studioの準備

1. LM Studioを起動します。
2. 使用するモデルをダウンロードして読み込みます。
3. LM StudioのLocal Serverを起動します。
4. OpenAI互換APIのURLとポートを確認します。

初期設定では、次のモデルを使用します。

```text
openai/gpt-oss-20b
```

[llm_api.py](llm_api.py) の設定は次のようになっています。

```python
URL = "http://192.168.11.4:1234/v1/chat/completions"
MODEL = "openai/gpt-oss-20b"
```

別のモデルを使う場合は、`llm_api.py` 10行目付近の `MODEL` をLM Studioに表示されるモデルIDへ変更してください。

```python
MODEL = "使用するモデルID"
```

LM Studioを別のPC、IPアドレス、またはポートで動かす場合は、9行目付近の `URL` も変更してください。同じPCで標準ポートを使う場合の例は次のとおりです。

```python
URL = "http://127.0.0.1:1234/v1/chat/completions"
```

> アプリを使う間は、LM StudioとLocal Serverを起動したままにしてください。

### 2. config.txtの作成

実際の接続先を含む `config.txt` は、Gitからプルする対象にしません。付属の [config_sample.txt](config_sample.txt) をコピーして `config.txt` を作成してください。

```powershell
Copy-Item config_sample.txt config.txt
```

設定例：

```text
spreadsheet_url=https://script.google.com/macros/s/AAA/exec
spreadsheet_on_off=false
```

| 設定項目 | 説明 |
|---|---|
| `spreadsheet_url` | デプロイしたGoogle Apps ScriptのウェブアプリURL |
| `spreadsheet_on_off` | `true`でスプレッドシート送信、`false`で送信しない |

Googleスプレッドシートを使わない場合は、`spreadsheet_on_off=false` のままで利用できます。

## Googleスプレッドシート連携

### シートの準備

[English Study Report_Sample.xlsx](English%20Study%20Report_Sample.xlsx) は、Googleスプレッドシートで使用するシート名と列構成のサンプルです。Googleドライブへアップロードするなどして、次の構成を用意してください。

- シート名：`data`
- 1行目：見出し行
- 列順：`NO`、`Time`、`today_word`、`english`、`quiz`、`translation`、`keyword`

シート名が `data` 以外の場合、付属のApps Scriptでは保存できません。

### Apps Scriptの設定

1. 対象のGoogleスプレッドシートを開きます。
2. 「拡張機能」→「Apps Script」を開きます。
3. [GAS_APPS_Code.txt](GAS_APPS_Code.txt) の内容をスクリプトエディタへ貼り付けます。
4. ウェブアプリとしてデプロイします。
5. アプリからアクセスできる実行権限を設定します。
6. 発行された `/exec` で終わるURLを `config.txt` の `spreadsheet_url` に設定します。
7. `spreadsheet_on_off=true` に変更します。

Apps Scriptは、受信したデータを `data` シートの最終行へ追加します。

## アプリの起動

最初にLM StudioとLocal Serverが起動していることを確認してください。その後、プロジェクトのフォルダーで次を実行します。

```powershell
python api_server.py
```

ブラウザで次のURLを開きます。

```text
http://127.0.0.1:5000/
```

> 起動ファイルの実名は `api_server.py` です。`app_server.py` ではありません。

## 基本的な使い方

1. 最初の画面で必要に応じてGoogleスプレッドシートの送信設定を変更します。
2. `Exit` ボタンを押すと、LLMによる学習データ生成が始まります。
3. 2ページ目に生成された「今日の一言」が表示されます。
4. 今日の一言をクリックすると、英文とクイズを表示します。
5. `Translation` ボタンを押すと日本語訳を表示します。
6. `Replay` を押すと、新しい学習データを生成します。
7. `Back` を押すと最初の画面へ戻ります。

## 保存データ

生成に成功したデータは、プロジェクト直下の `data.xlsx` に保存されます。

Googleスプレッドシート送信がONの場合は、同じ内容を設定先のスプレッドシートにも送信します。ローカルExcelへの保存に成功し、スプレッドシート送信だけが失敗した場合は、画面に赤色のメッセージが表示されます。

## トラブルシューティング

### LLMへ接続できない

- LM Studioが起動しているか確認してください。
- LM StudioのLocal Serverが開始されているか確認してください。
- `llm_api.py` の `URL`、IPアドレス、ポートを確認してください。
- `MODEL` がLM Studioで読み込んだモデルIDと一致しているか確認してください。

### data.xlsxへ保存できない

`data.xlsx` をExcelで開いていると保存できない場合があります。Excelを閉じてから再実行してください。

### Googleスプレッドシートへ保存できない

- `config.txt` の `spreadsheet_on_off` が `true` か確認してください。
- `spreadsheet_url` がデプロイ済みウェブアプリの `/exec` URLか確認してください。
- Googleスプレッドシートのシート名が `data` か確認してください。
- Apps Scriptの実行権限とデプロイ設定を確認してください。

## 関連ファイル

| ファイル | 用途 |
|---|---|
| `api_server.py` | Flask WebサーバーとAPI |
| `llm_api.py` | LM Studioへの接続先と使用モデルの設定 |
| `llm_create.py` | LLMへ送るプロンプトの作成 |
| `exit.py` | 学習データ生成と保存処理 |
| `data_operation.py` | Excel、スプレッドシート、設定ファイルの操作 |
| `config_sample.txt` | `config.txt` の設定例 |
| `English Study Report_Sample.xlsx` | Googleスプレッドシートのシート・列構成例 |
| `GAS_APPS_Code.txt` | Google Apps Scriptへ入力するコード |
| `Today_Keyword.csv` | 生成条件に使うキーワードデータ |
