# 🎤 高校生探究 職業講話大図鑑

～先輩社会人のキャリアストーリー～

## 概要

「留学大図鑑」（https://tobitate-mext.jasso.go.jp/zukan/）を参考に、**高校生の探究学習における職業講話事例**を検索・参照できるWebアプリケーションです。

## 主な機能

1. **🏠 ホーム** - 人気キーワード、注目の講話、業界別ナビゲーション
2. **📖 講話を探す** - キーワード、業界、カテゴリ、学年で絞り込み検索
3. **👤 講師紹介** - 講師のプロフィールと担当講話一覧
4. **📅 スケジュール** - 年間の講話カレンダー
5. **💡 活用ガイド** - 事前準備・当日・事後学習のポイント

## 収録講話（7件）

| 講師 | 企業・機関 | テーマ |
|------|-----------|--------|
| 🎮 板垣 護 様 | ヤルキマントッキーズ㈱ | 「好き」を仕事にする方法 |
| 🖨️ 加藤 彰訓 様 | KinoArts | 3Dプリンティングクリエイターの世界 |
| 🎨 加藤 彰訓 様 | KinoArts | 3D制作のリアルと独自性 |
| 🎵 寺浦 黎 様 | タワーレコード㈱ | 広報の仕事とは |
| 🚗 青木 一郎 様 | マツダ㈱ | グローバル監査部の仕事 |
| 📱 匹田 篤 様 | 広島大学 | SNS時代のメディアリテラシー |
| 🏥 今田 寛人 様 | 広島大学バイオデザイン部門 | 医療機器イノベーションの起こし方 |

## セットアップ

```bash
# 1. 仮想環境作成（推奨）
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. 依存関係インストール
pip install -r requirements.txt

# 3. アプリ起動
streamlit run app.py
```

## デプロイ方法

### Hugging Face Spaces（GitHub不要・推奨）

1. https://huggingface.co/join でアカウント作成
2. New Space → Streamlit を選択
3. app.py と requirements.txt をアップロード
4. 自動でデプロイ完了！

### Streamlit Community Cloud

1. GitHubにリポジトリ作成
2. https://share.streamlit.io でデプロイ

## 対象ユーザー

- **高校生** - 将来のキャリアを考える参考に
- **教員** - 職業講話の企画・運営
- **保護者** - 探究活動の理解

## 技術スタック

- Python 3.9+
- Streamlit

## 連携機関

- 広島市立大学 PSI連携
- 広島大学バイオデザイン部門
- 広島大学人間社会科学研究科

## 参考

- [トビタテ！留学JAPAN 留学大図鑑](https://tobitate-mext.jasso.go.jp/zukan/)
