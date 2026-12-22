<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg" />
  <img src=".github/assets/banner-light.svg" alt="Carla Braga, Data Scientist. Machine learning for water and engineering." width="100%" />
</picture>

I turn messy operational data into systems people rely on: predictive maintenance for pumps, hydraulic models of water networks, and regulatory reports that generate themselves. I audit the data before I model it, and I ship with tests.

Currently a Data Scientist at Concremat, in Brasília, Brazil, working on water supply projects.

**[Portfolio](https://tekhnedev.github.io/portofolio-developer-automation-cientista/)** · **[LinkedIn](https://www.linkedin.com/in/carlamabraga/)** · **[Email](mailto:tekhnedev@outlook.com)**

## In production

The code is private, so each project links to a case study (in Portuguese).

| Project | Problem | Result |
| :-- | :-- | :-- |
| **[Pump digital twin](https://tekhnedev.github.io/portofolio-developer-automation-cientista/projetos/gemeo-digital-de-bombas/)** | Predictive maintenance for three ~3,000 kW pumps, with sensor data scattered across sources | LightGBM forecasts hourly flow with **R² 0.793** on the test set and feeds a degradation alarm |
| **[HidroFlux](https://tekhnedev.github.io/portofolio-developer-automation-cientista/projetos/hidroflux/)** | Hydraulic models depended on 9 manual notebooks | One reproducible pipeline models **10 water supply systems**, with **70% less** peak memory |
| **[PGOQ Labs](https://tekhnedev.github.io/portofolio-developer-automation-cientista/projetos/pgoq-labs/)** | A lab database with 2.79 million rows and no declared foreign keys | Audited, consolidated and live in about **70 days**, with **12 dashboards** |
| **[PGOQ Reports](https://tekhnedev.github.io/portofolio-developer-automation-cientista/projetos/pgoq-reports/)** | Water quality reports assembled by hand in a regulated process | Generated end to end, with indices **identical to the official table** |

I set the quality standard for HidroFlux, PGOQ Labs and PGOQ Reports: **more than 1,700 automated tests**, plus continuous integration.

## Open research and code

**[rag-leis](https://github.com/TekhneDev/rag-leis)**: question answering over three Brazilian laws that cites the article behind each answer. I wrote the answer key before the system. The best retrieval setup found the right article in the top 5 for 94% of questions, up from 85%, on a 34-question development set. Hybrid search, the obvious idea, dropped it to 56%, and the repo documents that too.<br>
`Python` `FAISS` `bge-m3` `Ollama` `Streamlit`

**[fraud-drift-fairness](https://github.com/TekhneDev/fraud-drift-fairness)**: does a fraud model stay accurate *and* fair across age groups as applicants change month by month? Compares seven update policies on a public dataset of 1 million bank account applications. Drift detectors, model and metrics are written from scratch.<br>
`Java 21` `ADWIN` `Page-Hinkley` `Fairness metrics`

**[semaforo-inteligente-fuzzy](https://github.com/TekhneDev/semaforo-inteligente-fuzzy)**: a fuzzy logic controller that sets green light duration from traffic density and waiting time.<br>
`Python` `scikit-fuzzy`

**[Querido Diário](https://github.com/okfn-brasil/querido-diario)**, by Open Knowledge Brasil: I have two fixes under review in this project that opens up Brazil's official gazettes ([#1588](https://github.com/okfn-brasil/querido-diario/pull/1588), [#1589](https://github.com/okfn-brasil/querido-diario/pull/1589)).<br>
`Python` `Scrapy`

**[bewear](https://github.com/TekhneDev/bewear)**: a full-stack fashion store with login, cart and Stripe checkout. [See it live](https://bewear.onrender.com).<br>
`Next.js` `TypeScript` `PostgreSQL`

## Toolbox

| Area | Tools and methods |
| :-- | :-- |
| **Machine learning** | scikit-learn, LightGBM, XGBoost, Optuna |
| **Statistics** | hypothesis testing, bootstrap, CUSUM, time series |
| **Data engineering** | Python, SQL, pandas, SQL Server, PostgreSQL, MySQL, SCADA |
| **Networks and geodata** | NetworkX, GeoPandas, EPANET |
| **BI and automation** | Power BI, DAX, Power Query, Power Automate, SharePoint |
| **Delivery** | FastAPI, Flask, Streamlit, Docker, pytest, GitHub Actions |

## Background

- **MBA in Artificial Intelligence, Data Science and Big Data**, PUC-RS
- **BSc in Computer Science**, UDF
- **Degree in Systems Analysis and Development**, UAM
- Before Concremat: data analysis intern at EBSERH, where I led Power BI dashboards covering equipment across 41 university hospitals

## Away from the keyboard

I ride motorcycles, [take photographs](https://vsco.co/carlammariana/gallery), and answer to a cat named Jorge.

---

Working on a hard data problem? **[Write to me](mailto:tekhnedev@outlook.com)**, in English or Portuguese.
