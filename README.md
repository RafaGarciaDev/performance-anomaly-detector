# 📈 Performance Anomaly Detector

Analisa histórico de execuções dos jobs do Control-M e detecta anomalias de tempo usando desvio padrão estatístico.

## 🛠️ Stack
`Python 3.11` `Pandas` `Supabase/PostgreSQL` `Control-M API` `Docker` `Linux`

## 🧠 Algoritmo
Usa média e desvio padrão do histórico de execuções. Quando a última execução desvia mais de 2x o desvio padrão da média, o job é flagado como anômalo.

## ⚙️ Como Rodar
```bash
git clone https://github.com/RafaGarciaDev/performance-anomaly-detector.git
cd performance-anomaly-detector
docker-compose up -d
python src/anomaly_detector.py
```

## 🧪 Testes
```bash
pytest tests/ -v
```

## 📌 Funcionalidades
- ✅ Detecção estatística de anomalias (std dev)
- ✅ Alertas SLOW/FAST por job
- ✅ Histórico de análises no Supabase
- ✅ Threshold configurável
