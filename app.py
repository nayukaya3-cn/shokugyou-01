"""
🎤 高校生探究 職業講話大図鑑
～先輩社会人のキャリアストーリー～

留学大図鑑（https://tobitate-mext.jasso.go.jp/zukan/）を参考に、
高校生の探究学習における職業講話事例を検索・参照できるWebアプリ
"""

import streamlit as st
from datetime import datetime
import random

# ページ設定
st.set_page_config(
    page_title="職業講話大図鑑",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded"
)

# カスタムCSS
st.markdown("""
<style>
    /* ヘッダースタイル */
    .main-header {
        background: linear-gradient(135deg, #FF6B6B 0%, #4ECDC4 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .main-header h1 {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    .main-header p {
        font-size: 1.1rem;
        opacity: 0.9;
    }
    
    /* カードスタイル */
    .career-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border-left: 4px solid #FF6B6B;
        transition: transform 0.2s;
    }
    .career-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    .career-card h3 {
        color: #333;
        margin-bottom: 0.5rem;
    }
    .career-card .company {
        color: #FF6B6B;
        font-weight: bold;
        font-size: 0.95rem;
    }
    .career-card .role {
        color: #666;
        font-size: 0.9rem;
    }
    
    /* タグスタイル */
    .tag {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        margin: 0.2rem;
        font-weight: 500;
    }
    .tag-industry { background: #FFE5E5; color: #FF6B6B; }
    .tag-skill { background: #E5F9F6; color: #4ECDC4; }
    .tag-target { background: #FFF3E0; color: #FF9800; }
    .tag-format { background: #E3F2FD; color: #2196F3; }
    
    /* 講師プロフィール */
    .speaker-profile {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    .speaker-name {
        font-size: 1.5rem;
        font-weight: bold;
        color: #333;
    }
    .speaker-title {
        color: #FF6B6B;
        font-size: 1.1rem;
    }
    
    /* メッセージボックス */
    .message-box {
        background: #FFF8E1;
        border-left: 4px solid #FFC107;
        padding: 1rem 1.5rem;
        border-radius: 0 8px 8px 0;
        margin: 1rem 0;
    }
    
    /* 統計カード */
    .stat-card {
        background: white;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .stat-number {
        font-size: 2rem;
        font-weight: bold;
        color: #FF6B6B;
    }
    .stat-label {
        color: #666;
        font-size: 0.9rem;
    }
    
    /* キーワードバッジ */
    .keyword-badge {
        display: inline-block;
        background: linear-gradient(135deg, #FF6B6B, #4ECDC4);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 25px;
        margin: 0.3rem;
        font-size: 0.9rem;
        cursor: pointer;
        transition: transform 0.2s;
    }
    .keyword-badge:hover {
        transform: scale(1.05);
    }
    
    /* タイムライン */
    .timeline-item {
        border-left: 3px solid #4ECDC4;
        padding-left: 1.5rem;
        margin-bottom: 1.5rem;
        position: relative;
    }
    .timeline-item::before {
        content: '';
        position: absolute;
        left: -8px;
        top: 0;
        width: 13px;
        height: 13px;
        background: #4ECDC4;
        border-radius: 50%;
    }
    
    /* YouTube埋め込み風 */
    .video-placeholder {
        background: #000;
        border-radius: 8px;
        padding: 2rem;
        text-align: center;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# ========== データ定義 ==========
CAREER_TALKS = [
    {
        "id": 1,
        "title": "「好き」を仕事にする方法",
        "subtitle": "ゲーム好きが億円企業の社長になるまで",
        "speaker": "板垣 護",
        "speaker_reading": "いたがき まもる",
        "company": "ヤルキマントッキーズ株式会社",
        "role": "代表取締役社長",
        "industry": "IT・ゲーム",
        "category": "起業・経営",
        "date": "2025-10-09",
        "time": "14:25～15:15",
        "format": "対面",
        "venue": "AL305教室",
        "target": ["1年", "2年", "3年"],
        "capacity": 40,
        "icon": "🎮",
        "keywords": ["ゲーム開発", "eスポーツ", "起業", "Unity", "プログラミング", "地方創生"],
        "description": """
プロeスポーツチーム「広島 TEAM iXA」を運営し、ゲーム開発からeスポーツまで幅広く手がける板垣社長。
バンダイナムコ、KLab、Nexon等での豊富な開発経験を持ち、2015年に会社設立。
2021年に東京から広島県に本社移転し、地域活性化×IT企業のパイオニアとして活躍中。
        """,
        "topics": [
            "ゲーム好きが億円企業の社長になるまで",
            "広島発！世界レベルのeスポーツチーム運営の舞台裏",
            "プログラミング未経験→ゲーム開発者への最短ルート",
            "地方×IT企業の可能性（東京から広島移転の理由）"
        ],
        "message": "「好き」を探求することが、未来のキャリアや自己実現に繋がります。ゲームが好きなら、その情熱を仕事にする道は必ずあります！",
        "background": "広島県出身（修道中・高卒業）。バンダイナムコ、KLab、Nexon等で豊富な開発経験を積み、2015年に独立。",
        "skills_learned": ["キャリアデザイン", "起業マインド", "ゲーム業界理解", "地方創生"],
        "youtube_links": [],
        "related_university": "広島市立大学 PSI連携"
    },
    {
        "id": 2,
        "title": "3Dプリンティングクリエイターの世界",
        "subtitle": "デジタルからリアルへ〜モノづくりの可能性〜",
        "speaker": "加藤 彰訓",
        "speaker_reading": "かとう あきのり",
        "company": "KinoArts",
        "role": "代表・3Dプリンター造形師",
        "industry": "クリエイティブ・製造",
        "category": "クリエイター",
        "date": "2025-11-12",
        "time": "16:00～16:50",
        "format": "対面",
        "venue": "本校",
        "target": ["1年", "2年", "3年"],
        "capacity": 40,
        "icon": "🖨️",
        "keywords": ["3Dプリンター", "3DCAD", "デジタル製造", "クリエイター", "ものづくり", "Tinkercad"],
        "description": """
3Dプリンターを使った精密な模型制作を手がけるクリエイター。
「頭の中のアイデア」が「現実のモノ」になる具体的なプロセスを、実物を見せながら解説。
技術だけでなく、クリエイターとしての生存戦略や差別化の重要性も語る。
        """,
        "topics": [
            "3Dプリンティングクリエイターになったキッカケ",
            "デジタルからリアルへ：製造工程の紹介",
            "3Dスキャンの利活用デモンストレーション",
            "「好き」を溜めていくと良いよ"
        ],
        "message": "今回紹介した技術が、ゲーム、ファッション、医療など、様々な分野で活用されています。「好き」を探求することが未来に繋がります。",
        "background": "デジタル製造技術を活用した作品制作を行うクリエイター。精密な自転車模型やジオラマ作品を手がける。",
        "skills_learned": ["3DCAD基礎", "デジタル製造理解", "クリエイティブ思考", "キャリア設計"],
        "youtube_links": [
            {"title": "自己紹介・していること", "status": "限定公開中"},
            {"title": "3Dプリンティングクリエーターになったキッカケ", "status": "限定公開中"},
            {"title": "3Dスキャンの利活用", "status": "限定公開中"},
            {"title": "好きを溜めていくと良いよ", "status": "限定公開中"}
        ],
        "related_university": "広島市立大学 PSI連携"
    },
    {
        "id": 3,
        "title": "3D制作のリアルと独自性",
        "subtitle": "技術だけでは食っていけない〜クリエイター生存戦略〜",
        "speaker": "加藤 彰訓",
        "speaker_reading": "かとう あきのり",
        "company": "KinoArts",
        "role": "代表・3Dプリンター造形師",
        "industry": "クリエイティブ・製造",
        "category": "クリエイター",
        "date": "2025-12-10",
        "time": "16:00～16:50",
        "format": "対面",
        "venue": "本校",
        "target": ["1年", "2年", "3年"],
        "capacity": 40,
        "icon": "🎨",
        "keywords": ["トライ&エラー", "問題解決", "差別化", "属人性", "発信力", "STLファイル"],
        "description": """
第2回では、実際の制作過程における「失敗と成功」を題材に、問題解決能力の育成を目指す。
AIや他者による代替が容易な時代において、いかに「自分にしかできない仕事（属人性）」を作るかを語る。
        """,
        "topics": [
            "ケーススタディ：樹木制作のトライ＆エラー",
            "プロのデータ構造に触れる（iPad実習）",
            "モデリングの違いを知る（映像用 vs 3Dプリント用）",
            "クリエイター生存戦略：差別化と発信力"
        ],
        "message": "技術だけでは食っていけない時代。AIや他者による代替が容易な時代において、「自分にしかできない仕事」を作ることが大切です。",
        "background": "KinoArts代表として、3D技術を活用した作品制作と教育活動を行う。",
        "skills_learned": ["問題解決能力", "トライ&エラー思考", "差別化戦略", "発信力"],
        "youtube_links": [
            {"title": "ケーススタディ", "status": "限定公開中"},
            {"title": "完成したデータを観察", "status": "限定公開中"},
            {"title": "厳しい現実", "status": "限定公開中"},
            {"title": "好きなことを続ける", "status": "限定公開中"}
        ],
        "related_university": "広島市立大学 PSI連携"
    },
    {
        "id": 4,
        "title": "広報の仕事とは",
        "subtitle": "学校の文化祭の宣伝係みたいなもの",
        "speaker": "寺浦 黎",
        "speaker_reading": "てらうら れい",
        "company": "タワーレコード株式会社",
        "role": "広報",
        "industry": "エンタメ・音楽",
        "category": "広報・PR",
        "date": "2025-09-18",
        "time": "14:25～15:15",
        "format": "Zoom",
        "venue": "AL305教室",
        "target": ["1年", "2年", "3年"],
        "capacity": 40,
        "icon": "🎵",
        "keywords": ["広報", "PR", "SNS", "メディア対応", "音楽業界", "コミュニケーション"],
        "description": """
「NO MUSIC, NO LIFE.」でおなじみのタワーレコードで広報を担当。
広報の仕事を「学校の文化祭の宣伝係」に例えてわかりやすく解説。
SNSでの情報発信からメディア対応、トラブル時の説明まで、広報の多様な役割を紹介。
        """,
        "topics": [
            "広報とは「どうやったらたくさんの人に見てもらえるか」を考える仕事",
            "クラスの出し物をSNSで紹介したり、ポスターを作ってみんなに知らせる",
            "先生や地域の人たちに取材してもらうようお願いする",
            "トラブルが起きたら正しく説明して誤解を解く"
        ],
        "message": "広報は、企業や商品の魅力を世の中に伝える仕事。コミュニケーション力と創造力が活かせます！",
        "background": "タワーレコード株式会社の広報担当として、音楽業界の最前線で活躍中。",
        "skills_learned": ["広報・PR基礎", "SNS活用", "メディアリテラシー", "コミュニケーション"],
        "youtube_links": [],
        "related_university": ""
    },
    {
        "id": 5,
        "title": "グローバル監査部の仕事",
        "subtitle": "校則を守らせ、安全で信頼できる環境をつくる",
        "speaker": "青木 一郎",
        "speaker_reading": "あおき いちろう",
        "company": "マツダ株式会社",
        "role": "コーポレート業務本部グローバル監査部",
        "industry": "自動車・製造",
        "category": "コーポレート",
        "date": "2025-09-04",
        "time": "14:25～15:15",
        "format": "対面",
        "venue": "AL305教室",
        "target": ["3年"],
        "capacity": 40,
        "icon": "🚗",
        "keywords": ["監査", "コンプライアンス", "グローバル企業", "自動車業界", "ガバナンス"],
        "description": """
広島を代表するグローバル企業・マツダで、グローバル監査部として活躍。
「校則を守らせ、安全で信頼できる学校生活をつくる先生チーム」のような役割を、
企業のスケールで実践している仕事内容を紹介。
        """,
        "topics": [
            "グローバル監査部とは何か",
            "校則（ルール）をチェックし、違反があれば直し方を教える",
            "社員が安心して働ける環境づくりをサポート",
            "グローバル企業での働き方"
        ],
        "message": "ルールを守ることは、組織の信頼を守ること。監査の仕事は、会社全体を良くするための大切な役割です。",
        "background": "マツダ株式会社のコーポレート業務本部グローバル監査部で、企業のガバナンス強化に従事。",
        "skills_learned": ["コンプライアンス理解", "論理的思考", "グローバル視点", "組織理解"],
        "youtube_links": [],
        "related_university": ""
    },
    {
        "id": 6,
        "title": "SNS時代のメディアリテラシー",
        "subtitle": "フェイクニュースとの向き合い方",
        "speaker": "匹田 篤",
        "speaker_reading": "ひきた あつし",
        "company": "広島大学",
        "role": "大学院人間社会科学研究科・総合科学部 教授",
        "industry": "教育・研究",
        "category": "大学教授",
        "date": "2025-11-21",
        "time": "講演",
        "format": "対面",
        "venue": "本校",
        "target": ["1年", "2年", "3年"],
        "capacity": 100,
        "icon": "📱",
        "keywords": ["メディアリテラシー", "フェイクニュース", "SNS", "情報倫理", "批判的思考", "AI"],
        "description": """
SNS時代におけるメディアリテラシーの変遷と、フェイクニュースへの向き合い方を解説。
マスメディア時代→デジタル時代→SNS/AI時代と変化するメディア環境の中で、
デジタル市民として必要なスキルと態度を考える。
        """,
        "topics": [
            "メディアリテラシーの変遷〜SNS時代のリテラシーを概観する",
            "フェイクニュースというリスクとの向き合い方を考える",
            "リスクを伝える：リスク認識の5段階",
            "私たちがフェイクニュースをつくる？〜ミスリードのメカニズム"
        ],
        "message": "「クリティカル＝批判的」ではなく「クリティカル＝鵜呑みにしない」。情報を読み解く力がますます重要になります。",
        "background": "広島大学大学院人間社会科学研究科・総合科学部の教授。メディアリテラシー教育の専門家。",
        "skills_learned": ["メディアリテラシー", "批判的思考", "情報の見極め", "デジタルシチズンシップ"],
        "youtube_links": [],
        "related_university": "広島大学"
    },
    {
        "id": 7,
        "title": "医療機器イノベーションの起こし方",
        "subtitle": "バイオデザイン〜ニーズから始める開発〜",
        "speaker": "今田 寛人",
        "speaker_reading": "いまだ ひろと",
        "company": "広島大学",
        "role": "学術・社会連携室 オープンイノベーション本部 産学連携部 バイオデザイン部門",
        "industry": "医療・ヘルスケア",
        "category": "大学研究者",
        "date": "2025-10-27",
        "time": "講演",
        "format": "対面",
        "venue": "本校",
        "target": ["2年", "3年"],
        "capacity": 40,
        "icon": "🏥",
        "keywords": ["バイオデザイン", "医療機器開発", "イノベーション", "デザイン思考", "医工連携", "臨床工学"],
        "description": """
スタンフォード大学発祥の「バイオデザイン」手法を用いた医療機器開発のプロセスを紹介。
技術から始める開発（テックプッシュ）ではなく、医療現場のニーズから始める開発の重要性を解説。
多様性のあるチームによるイノベーション創出の方法論を学ぶ。
        """,
        "topics": [
            "バイオデザインとは〜医療機器開発におけるイノベーションを起こすプロセス",
            "ニーズ発・多様性のあるチーム",
            "開発が失敗するパターン（テックプッシュ、ウォンツ）",
            "医療・ヘルスケア機器開発の教育、人材育成"
        ],
        "message": "イノベーションとは、何らかの新しい取り組みや改善を行い、市場や社会に価値を提供すること。医療現場を徹底的に観察することから始めましょう。",
        "background": "広島大学バイオデザイン部門で、医療機器開発の教育・人材育成に従事。臨床工学技士としての経験を持つ。",
        "skills_learned": ["デザイン思考", "ニーズ探索", "医工連携", "イノベーション手法"],
        "youtube_links": [],
        "related_university": "広島大学バイオデザイン部門"
    }
]

# 業界リスト
INDUSTRIES = list(set([talk["industry"] for talk in CAREER_TALKS]))
CATEGORIES = list(set([talk["category"] for talk in CAREER_TALKS]))

# ========== ユーティリティ関数 ==========
def filter_talks(keyword="", industry="すべて", category="すべて", target="すべて"):
    """講話をフィルタリング"""
    results = CAREER_TALKS.copy()
    
    if keyword:
        keyword_lower = keyword.lower()
        results = [t for t in results if 
                   keyword_lower in t["title"].lower() or
                   keyword_lower in t["subtitle"].lower() or
                   keyword_lower in t["speaker"].lower() or
                   keyword_lower in t["company"].lower() or
                   keyword_lower in t["description"].lower() or
                   any(keyword_lower in k.lower() for k in t["keywords"])]
    
    if industry != "すべて":
        results = [t for t in results if t["industry"] == industry]
    
    if category != "すべて":
        results = [t for t in results if t["category"] == category]
    
    if target != "すべて":
        results = [t for t in results if target in t["target"]]
    
    return results

def render_talk_card(talk, show_detail=False):
    """講話カードを表示"""
    target_str = "・".join(talk["target"])
    
    st.markdown(f"""
    <div class="career-card">
        <div style="display: flex; align-items: center; gap: 1rem;">
            <span style="font-size: 2.5rem;">{talk["icon"]}</span>
            <div>
                <h3 style="margin: 0;">{talk["title"]}</h3>
                <p style="color: #666; margin: 0.3rem 0;">{talk["subtitle"]}</p>
            </div>
        </div>
        <div style="margin-top: 0.8rem;">
            <span class="company">{talk["company"]}</span>
            <span class="role"> / {talk["speaker"]}様（{talk["role"]}）</span>
        </div>
        <div style="margin-top: 0.8rem;">
            <span class="tag tag-industry">{talk["industry"]}</span>
            <span class="tag tag-skill">{talk["category"]}</span>
            <span class="tag tag-target">対象: {target_str}</span>
            <span class="tag tag-format">{talk["format"]}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    if show_detail:
        with st.expander("📋 詳細を見る", expanded=False):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown("#### 📅 開催情報")
                st.write(f"**日時**: {talk['date']} {talk['time']}")
                st.write(f"**会場**: {talk['venue']}")
                st.write(f"**形式**: {talk['format']}")
                st.write(f"**定員**: {talk['capacity']}名")
                
                st.markdown("#### 📝 内容")
                st.write(talk["description"])
                
                st.markdown("#### 🎯 トピック")
                for topic in talk["topics"]:
                    st.write(f"• {topic}")
            
            with col2:
                st.markdown("#### 🏷️ キーワード")
                keywords_html = "".join([f'<span class="tag tag-skill">{k}</span>' for k in talk["keywords"]])
                st.markdown(keywords_html, unsafe_allow_html=True)
                
                st.markdown("#### 💡 習得できるスキル")
                for skill in talk["skills_learned"]:
                    st.write(f"✅ {skill}")
                
                if talk["related_university"]:
                    st.markdown("#### 🎓 連携機関")
                    st.info(talk["related_university"])
            
            st.markdown("---")
            st.markdown(f"""
            <div class="message-box">
                <strong>💬 講師からのメッセージ</strong><br>
                {talk["message"]}
            </div>
            """, unsafe_allow_html=True)
            
            if talk["youtube_links"]:
                st.markdown("#### 🎬 関連動画")
                for video in talk["youtube_links"]:
                    st.write(f"📹 {video['title']}（{video['status']}）")

# ========== サイドバー ==========
with st.sidebar:
    st.markdown("## 🔍 検索・絞り込み")
    
    search_keyword = st.text_input("キーワード検索", placeholder="講師名、企業名、キーワード...")
    
    selected_industry = st.selectbox(
        "業界で絞り込み",
        ["すべて"] + sorted(INDUSTRIES)
    )
    
    selected_category = st.selectbox(
        "カテゴリで絞り込み",
        ["すべて"] + sorted(CATEGORIES)
    )
    
    selected_target = st.selectbox(
        "対象学年",
        ["すべて", "1年", "2年", "3年"]
    )
    
    st.markdown("---")
    
    # 統計情報
    st.markdown("### 📊 統計情報")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("講話数", len(CAREER_TALKS))
    with col2:
        st.metric("講師数", len(set([t["speaker"] for t in CAREER_TALKS])))
    
    st.markdown("---")
    st.markdown("### 🏢 参加企業・機関")
    companies = list(set([t["company"] for t in CAREER_TALKS]))
    for company in companies:
        st.write(f"• {company}")

# ========== メインコンテンツ ==========

# ヘッダー
st.markdown("""
<div class="main-header">
    <h1>🎤 高校生探究 職業講話大図鑑</h1>
    <p>～先輩社会人のキャリアストーリー～</p>
</div>
""", unsafe_allow_html=True)

# タブ
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏠 ホーム", 
    "📖 講話を探す", 
    "👤 講師紹介",
    "📅 スケジュール",
    "💡 活用ガイド"
])

# ========== ホームタブ ==========
with tab1:
    st.markdown("### 🔥 人気キーワード")
    
    popular_keywords = ["起業", "プログラミング", "クリエイター", "メディアリテラシー", 
                       "医療", "ゲーム", "広報", "グローバル"]
    
    cols = st.columns(4)
    for i, keyword in enumerate(popular_keywords):
        with cols[i % 4]:
            if st.button(keyword, key=f"kw_{keyword}", use_container_width=True):
                st.session_state["search_keyword"] = keyword
    
    st.markdown("---")
    
    # 統計サマリー
    st.markdown("### 📊 講話の特徴")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">7</div>
            <div class="stat-label">講話事例</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">6</div>
            <div class="stat-label">業界</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">5</div>
            <div class="stat-label">講師</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">3</div>
            <div class="stat-label">連携大学</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 新着・注目の講話
    st.markdown("### ⭐ 注目の講話")
    
    featured = CAREER_TALKS[:3]
    cols = st.columns(3)
    
    for i, talk in enumerate(featured):
        with cols[i]:
            st.markdown(f"""
            <div class="career-card" style="height: 100%;">
                <div style="text-align: center; font-size: 3rem;">{talk["icon"]}</div>
                <h4 style="text-align: center;">{talk["title"]}</h4>
                <p style="text-align: center; color: #FF6B6B; font-weight: bold;">{talk["company"]}</p>
                <p style="text-align: center; color: #666; font-size: 0.9rem;">{talk["speaker"]}様</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 業界別ナビゲーション
    st.markdown("### 🏢 業界別で探す")
    
    industry_icons = {
        "IT・ゲーム": "🎮",
        "クリエイティブ・製造": "🎨",
        "エンタメ・音楽": "🎵",
        "自動車・製造": "🚗",
        "教育・研究": "📚",
        "医療・ヘルスケア": "🏥"
    }
    
    cols = st.columns(3)
    for i, industry in enumerate(INDUSTRIES):
        with cols[i % 3]:
            icon = industry_icons.get(industry, "🏢")
            count = len([t for t in CAREER_TALKS if t["industry"] == industry])
            st.button(f"{icon} {industry} ({count}件)", key=f"ind_{industry}", use_container_width=True)

# ========== 講話を探すタブ ==========
with tab2:
    st.markdown("### 🔎 講話を探す")
    
    # フィルタリング実行
    filtered = filter_talks(search_keyword, selected_industry, selected_category, selected_target)
    
    st.write(f"**{len(filtered)}件** の講話が見つかりました")
    
    if filtered:
        for talk in filtered:
            render_talk_card(talk, show_detail=True)
    else:
        st.info("条件に合う講話が見つかりませんでした。検索条件を変更してください。")

# ========== 講師紹介タブ ==========
with tab3:
    st.markdown("### 👤 講師紹介")
    
    # 講師のユニークリスト作成
    speakers = {}
    for talk in CAREER_TALKS:
        if talk["speaker"] not in speakers:
            speakers[talk["speaker"]] = {
                "reading": talk["speaker_reading"],
                "company": talk["company"],
                "role": talk["role"],
                "icon": talk["icon"],
                "industry": talk["industry"],
                "background": talk["background"],
                "talks": []
            }
        speakers[talk["speaker"]]["talks"].append(talk["title"])
    
    for name, info in speakers.items():
        st.markdown(f"""
        <div class="speaker-profile">
            <div style="display: flex; align-items: center; gap: 1rem;">
                <span style="font-size: 3rem;">{info["icon"]}</span>
                <div>
                    <div class="speaker-name">{name}<span style="font-size: 0.9rem; color: #666;">（{info["reading"]}）</span></div>
                    <div class="speaker-title">{info["company"]} / {info["role"]}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        with st.expander("プロフィールを見る"):
            st.write(f"**業界**: {info['industry']}")
            st.write(f"**経歴**: {info['background']}")
            st.write("**担当講話**:")
            for title in info["talks"]:
                st.write(f"• {title}")
        
        st.markdown("")

# ========== スケジュールタブ ==========
with tab4:
    st.markdown("### 📅 講話スケジュール")
    
    # 日付でソート
    sorted_talks = sorted(CAREER_TALKS, key=lambda x: x["date"])
    
    st.markdown("#### 2025年度 職業講話カレンダー")
    
    for talk in sorted_talks:
        date_obj = datetime.strptime(talk["date"], "%Y-%m-%d")
        date_str = date_obj.strftime("%Y年%m月%d日")
        
        st.markdown(f"""
        <div class="timeline-item">
            <strong>{date_str}</strong> {talk["time"]}<br>
            <span style="font-size: 1.2rem;">{talk["icon"]} {talk["title"]}</span><br>
            <span style="color: #FF6B6B;">{talk["company"]}</span> / {talk["speaker"]}様<br>
            <span class="tag tag-format">{talk["format"]}</span>
            <span class="tag tag-target">対象: {"・".join(talk["target"])}</span>
        </div>
        """, unsafe_allow_html=True)

# ========== 活用ガイドタブ ==========
with tab5:
    st.markdown("### 💡 職業講話 活用ガイド")
    
    st.markdown("#### 📝 事前準備")
    st.markdown("""
    <div class="message-box">
        <strong>講話を最大限活用するために</strong><br>
        1. 講師の企業・業界について事前にリサーチする<br>
        2. 聞きたい質問を3つ以上用意する<br>
        3. 自分の興味・関心と照らし合わせてメモの準備をする
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("#### 🎯 当日のポイント")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **積極的に参加しよう**
        - メモを取りながら聞く
        - 疑問に思ったことはその場で質問
        - 講師の話と自分の将来を結びつけて考える
        """)
    
    with col2:
        st.markdown("""
        **こんな視点で聞こう**
        - なぜその仕事を選んだのか
        - 仕事のやりがいは何か
        - 高校時代にやっておくべきことは何か
        """)
    
    st.markdown("#### 📊 事後学習")
    st.markdown("""
    **STAR法でレポートを書こう**
    
    | 項目 | 内容 |
    |------|------|
    | **S**ituation（状況） | 講話の概要、講師について |
    | **T**ask（課題） | 講話から見つけた問い・課題 |
    | **A**ction（行動） | 自分が取るべき行動 |
    | **R**esult（結果） | 期待される成果・将来への活かし方 |
    """)
    
    st.markdown("#### 🔗 関連リンク")
    st.markdown("""
    - [トビタテ！留学JAPAN 留学大図鑑](https://tobitate-mext.jasso.go.jp/zukan/) - 本サイトの参考元
    - [広島大学バイオデザイン部門](https://www.hiroshima-u.ac.jp/oi/biodesign) - 医療機器開発
    - [広島市立大学](https://www.hiroshima-cu.ac.jp/) - PSI連携
    """)

# フッター
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>🎤 高校生探究 職業講話大図鑑</p>
    <p style="font-size: 0.8rem;">
        参考: <a href="https://tobitate-mext.jasso.go.jp/zukan/" target="_blank">トビタテ！留学JAPAN 留学大図鑑</a>
    </p>
</div>
""", unsafe_allow_html=True)
