<div align="center">

![Jude K. Ramcharitar — trading terminal](assets/v2-trading-banner.svg)

<table><tr><td align="center" width="46%"><img src="assets/ascii-v5.png" alt="320-column ASCII portrait" width="100%" /></td><td align="center" width="54%"><img src="assets/trader-profile-v5.svg" alt="Trader profile: quantitative trader, systematic strategies, market microstructure, AI-assisted development" width="100%" /></td></tr></table>

# Jude Kriel Ramcharitar

**QUANTITATIVE TRADER · ALGORITHMIC TRADING · APPLIED AI**

Carnegie Mellon University · Business Administration, AI in Business · 2029

*I design quantitative trading systems through AI-assisted development, focusing on strategy formulation, system architecture, experimental validation and risk management.*

[Research paper](https://github.com/juderamcharitar/latency-compensating-mm/blob/main/paper_v4/main.pdf) · [Research code](https://github.com/juderamcharitar/latency-compensating-mm) · [Portfolio ↗](https://jude-ramcharitar.netlify.app/) · [Contact](mailto:j.k.ramcharitar@gmail.com)

</div>

---

## Trading systems

<div align="center">

[![J.U.D.E.-Terminal-Showcase](assets/v2-project-1.svg)](https://github.com/juderamcharitar/J.U.D.E.-Terminal-Showcase) [![portfolio-intelligence-dashboard](assets/v2-project-2.svg)](https://github.com/juderamcharitar/portfolio-intelligence-dashboard)

[![options-pricing-lab](assets/v2-project-3.svg)](https://github.com/juderamcharitar/options-pricing-lab) [![micro-exchange-cpp](assets/v2-project-4.svg)](https://github.com/juderamcharitar/micro-exchange-cpp)

</div>

## Trading philosophy

```text
MARKET OBSERVATION → HYPOTHESIS → BASELINE STRATEGY
       → SIMULATION / BACKTEST → RISK & ROBUSTNESS
       → AUTOMATION / MONITORING → SYSTEMATIC ITERATION
```

I care about **signal quality, execution realism, disciplined testing and whether an idea survives beyond a good-looking backtest**.

## Project showcase

### Trading, markets and quantitative modeling

| Project | Focus |
| :--- | :--- |
| [J.U.D.E. Terminal](https://github.com/juderamcharitar/J.U.D.E.-Terminal-Showcase) | Quantitative research platform |
| [Market making research](https://github.com/juderamcharitar/latency-compensating-mm) | Microstructure and quote crossing |
| [Micro exchange](https://github.com/juderamcharitar/micro-exchange-cpp) | Exchange simulation in C++ |
| [Order book imbalance](https://github.com/juderamcharitar/kraken-order-book-imbalance-research) | Market microstructure |
| [Options pricing](https://github.com/juderamcharitar/options-pricing-lab) | Derivatives modeling |
| [Portfolio intelligence](https://github.com/juderamcharitar/portfolio-intelligence-dashboard) | Portfolio analytics |
| [Stochastic lab](https://github.com/juderamcharitar/stochastic-lab) | Stochastic modeling |
| [Trade arrivals](https://github.com/juderamcharitar/BTCUSDT-Trade-Arrival-Research) | Crypto market research |
| [Macro event liquidity](https://github.com/juderamcharitar/kraken-btc-macro-event-liquidity) | Event-driven liquidity research |

### AI and numerical computing

| Project | Focus |
| :--- | :--- |
| [Neural network](https://github.com/juderamcharitar/neural-network-from-scratch) | ML fundamentals |
| [Fraud detection](https://github.com/juderamcharitar/fraud-detection-laboratory) | Applied ML |
| [Earnings sentiment](https://github.com/juderamcharitar/earnings-sentiment-lab) | Financial NLP |
| [Wave equation](https://github.com/juderamcharitar/wave-equation-simulator) | Numerical simulation |

## Edge research

### [How Much Does Limit Order Book Microstructure Add Beyond Quote Geometry?](https://github.com/juderamcharitar/latency-compensating-mm)

**Independent working paper · 2026**

Can order-book signals predict simulated limit-price crossings **beyond what quote placement already tells us**?

<div align="center">

| 269,330 | 3 markets | 63 features |
| :---: | :---: | :---: |
| Timestamped 10-level book snapshots | BTC/USD · ETH/USD · SOL/USD | Microstructure features in the reported GBT comparison |

</div>

**Out-of-sample results — improvement in AUC over a quote-geometry lookup baseline**

| Market | Blocked split | Forecasting-ordered temporal split |
| :--- | ---: | ---: |
| **BTC/USD** | **+0.048** | **+0.048** |
| **ETH/USD** | **+0.049** | **+0.060** |
| **SOL/USD** | **+0.027** | Negative; result does not generalize |

The study compares **gradient-boosted trees and LSTM models** with a simple quote-geometry baseline and includes corrected label construction, leakage audits, pre-experiment verification, and robustness tests.

> **Scope of the result:** The label measures a replay-defined *quote crossing*, not a verified trade fill, net trading P&L, or executable strategy. Earlier versions contained pipeline defects; the current paper documents their correction.

**[Paper (PDF) →](https://github.com/juderamcharitar/latency-compensating-mm/blob/main/paper_v4/main.pdf)** · **[Source code →](https://github.com/juderamcharitar/latency-compensating-mm)** · **[Reproduction guide →](https://github.com/juderamcharitar/latency-compensating-mm#reproducing)**

---

## Activity observatory

![Contribution city](assets/v2-city.svg)

[![Quark — permanent cyber dragon evolution](assets/quark-dashboard.svg)](quark/README.md)

The city uses rolling annual GitHub activity. Quark earns permanent XP from credited contributions and evolves through ten stages. Both refresh daily. [Explore the evolution gallery →](quark/README.md)

---

## Beyond the order book

| Focus | What I work on |
| :--- | :--- |
| **Quantitative trading research** | Limit-order-book modeling, execution-oriented questions, financial time series, and backtesting methodology |
| **Artificial intelligence** | Feature engineering, predictive modeling, machine-learning experiments, and research automation |
| **Business & consulting** | Entrepreneurship, analytical problem-solving, financial decisions, and translating technical ideas into useful systems |
| **Software** | Python research workflows and web products built with TypeScript, React, and Next.js |

### [Explore my personal portfolio ↗](https://jude-ramcharitar.netlify.app/)

Financial research, AI, entrepreneurship, and software projects in one place.

![Quantitative trader identity card](assets/v2-trader-card.svg)

## Tools & methods

**Technologies used in AI-assisted builds:** `Python` · `C++` · `TypeScript` · `JavaScript`  
**Research:** `Gradient-Boosted Trees` · `LSTM` · `Feature Engineering` · `Time-Series Validation`  
**Engineering:** `Data Pipelines` · `Model Diagnostics` · `Git` · `Reproducible Experiments`  
**Product:** `React` · `Next.js` · `Tailwind CSS`

---

<div align="center">

**Quantitative trading, market microstructure, applied AI and disciplined strategy evaluation.**

[Website](https://jude-ramcharitar.netlify.app/) · [Email](mailto:j.k.ramcharitar@gmail.com) · [ORCID](https://orcid.org/0009-0004-8190-1958)

</div>
