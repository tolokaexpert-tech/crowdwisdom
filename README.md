# CrowdWisdomTrading Predictions Agent

A sophisticated multi-agent pipeline built with a **Hermes-compatible agent framework** to predict short-horizon (5-minute) crypto price movements and optimize position sizing.

## 🚀 Overview

This project implements a complete backend for crypto market research and prediction. It coordinates multiple specialized agents to analyze market sentiment, fetch historical data, forecast directional moves, and manage risk using the Kelly Criterion.

### Key Features
- **Multi-Agent Orchestration**: Specialized agents for Polymarket, Kalshi, Data Scraper, Kronos Forecasting, and Kelly Risk Management.
- **Hermes Closed-Loop Learning**: A `FeedbackAgent` that reviews past performance and generates calibration notes for future cycles.
- **Cross-Platform Arbitrage**: Automatically detects spread opportunities between Polymarket and Kalshi predictions.
- **Graceful Fallbacks**: Built-in synthetic data generation and LLM-proxy forecasting if external services (like Apify or real Kronos) are unavailable.
- **Developer-First Design**: Comprehensive logging, error handling, and a FastAPI-based monitoring API.

---

## 🛠 Architecture

The pipeline flows as follows for each asset (BTC, ETH):
1. **Polymarket/Kalshi Agents**: Discover the most relevant 5-minute prediction markets and extract "YES" probabilities.
2. **Data Agent**: Fetches the last 1000 OHLCV bars via Apify and generates market-structure commentary.
3. **Kronos Agent**: Produces a directional forecast (UP/DOWN) for the next 5-minute horizon.
4. **Kelly Agent**: Sizes the position based on edge and win probability, capped at 25% bankroll for safety.
5. **Feedback Agent**: Analyzes the pipeline's trajectory and persists decisions to `prediction_history.jsonl`.

---

## 🚦 Quick Start

### 1. Prerequisites
- Python 3.9+
- [Optional] GPU for real Kronos execution (otherwise fallbacks to LLM reasoning).

### 2. Setup
```bash
# Clone the repository
git clone <your-repo-url>
cd crowdwisdom

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate # Windows: .\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
Copy the example environment file and set your keys:
```bash
cp .env.example .env
```
> [!IMPORTANT]
> Ensure `OPENROUTER_API_KEY` and `APIFY_TOKEN` are correctly set in `.env`.

### 4. Running the Agent
**Run once (CLI):**
```bash
python main.py --asset BTC
```

**Run in continuous loop (every 5 mins):**
```bash
python main.py --loop --interval 5
```

**Start the Monitoring API:**
```bash
uvicorn app.api:app --reload
```
- **API Docs**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **Status Endpoint**: `GET /status`
- **History Endpoint**: `GET /decisions`

---

## 🧠 Scaling & "Outside the Box" Thinking

- **Multi-Asset Support**: Easily extended to any asset supported by Polymarket/Kalshi by adding to `SUPPORTED_ASSETS` in `app/pipeline.py`.
- **Arbitrage Hooks**: The `_arbitrage_signal` function implements logic to compare multi-platform sentiment, highlighting market inefficiencies.
- **Interface Compatibility**: The custom `AIAgent` implementation provides a stable, dependency-free interface for Hermes agents while maintaining full compatibility with the Hermes "Closed Loop" philosophy.

---

## 📝 Submission Metadata

- **APIFY tokens used**: Included in `.env` for review.
- **Repository**: [https://github.com/tolokaexpert-tech/crowdwisdom.git](https://github.com/tolokaexpert-tech/crowdwisdom.git)
- **Demo Video**: [Watch Demo](https://docs.google.com/videos/d/11CY79_NorCgvsz50xAUZ_3nG9pbzdFVTaj9YIGRU9ao/edit?usp=sharing)

Developed using **Antigravity AI Coding Assistant** as part of the CrowdWisdomTrading assessment.