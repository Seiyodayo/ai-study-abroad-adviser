# AI留学アドバイザー

日本人学生向けに、海外大学出願の戦略をAIで整理するStreamlitアプリです。

志望国、志望専攻、IELTSスコア、年間予算、学歴、志望大学、将来の目標を入力すると、Gemini APIを使って、出願戦略・足りない条件・おすすめ準備・志望理由書の方向性・今後30日間の行動プランを日本語で提案します。

## 特徴

- 日本人学生向けの海外大学出願アドバイス
- IELTSスコアや予算に基づくリスク整理
- 志望大学に合わせた出願戦略の提案
- 志望理由書でアピールすべき方向性の提案
- 今後30日間でやるべき行動プランの作成
- StreamlitによるシンプルなWeb UI
- Gemini APIによるAI生成

## 使用技術

- Python
- Streamlit
- Gemini API
- python-dotenv

## セットアップ方法

このリポジトリをクローンします。

```bash
git clone git@github.com:Seiyodayo/ai-study-abroad-adviser.git
cd ai-study-abroad-adviser