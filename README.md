# AI留学アドバイザー

日本人学生向けに、海外大学出願の戦略をAIで整理するStreamlitアプリです。

志望国、専攻、IELTSスコア、予算、学歴、志望大学、将来の目標を入力すると、Gemini APIを使って出願戦略・不足条件・準備内容・志望理由書の方向性を提案します。

## Features

- 日本人学生向けの海外大学出願アドバイス
- IELTS・予算・学歴に基づくリスク整理
- 出願戦略の提案
- 志望理由書の方向性提案
- 今後30日間の行動プラン作成
- StreamlitによるシンプルなWeb UI
- Gemini APIによるAI生成

## Tech Stack

- Python
- Streamlit
- Gemini API
- python-dotenv

## Setup

仮想環境を作成します。

```bash
python3 -m venv .venv
source .venv/bin/activate