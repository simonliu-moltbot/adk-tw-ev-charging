# Taiwan EV Charging Station Advisor (台灣電動車充電小幫手) 🔌

A Google ADK Agent designed to help EV drivers find charging stations in Taiwan.
Supports searching by location (City/District) and filtering by connector type (J1772, CCS1, CCS2, Tesla).

這是一個基於 Google ADK 開發的 AI 代理，專為台灣電動車車主設計。
協助您快速尋找附近的充電站，並可依照地區（縣市/行政區）與接頭規格（J1772, CCS1, CCS2, Tesla）進行篩選。

## ✨ Features / 功能
*   📍 **Search by Location**: Find stations in specific cities and districts. (依地點搜尋)
*   ⚡ **Filter by Connector**: J1772 (AC), CCS1/CCS2 (DC Fast), Tesla. (依接頭篩選)
*   💰 **Price & Hours**: Get real-time info on parking fees and opening hours. (價格與營業時間)

## 🚀 Quick Start / 快速開始

### Prerequisites / 前置需求
*   Docker
*   Google Gemini API Key (`GOOGLE_API_KEY`)

### Setup / 設定
1.  Clone the repository:
    ```bash
    git clone https://github.com/simonliu-moltbot/adk-tw-ev-charging.git
    cd adk-tw-ev-charging
    ```
2.  Create `.env` file:
    ```bash
    echo "GOOGLE_API_KEY=your_key_here" > .env
    ```

### Run with Docker / 使用 Docker 執行
```bash
make build
make run
```
Open browser at: `http://localhost:8000`

### Run locally (Dev) / 本地開發
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
adk web . --reload_agents
```

## 🛠 Tech Stack
*   **Framework**: Google ADK (Agent Development Kit)
*   **Model**: Gemini 2.0 Flash
*   **Data**: Mocked Data (Simulating Open Data / MOEA)

## 📄 License
MIT
