# Proje Mimarisi

Bu proje, tek bir makinede çalışan bir yerel RAG Q&A asistanıdır ve dört
katmandan oluşur:

1. **İstemci arayüzü**: kullanıcının soru sorduğu yer (bu projede basit
   bir konsol/CLI arayüzü, `python -m src.cli`).
2. **Pipeline katmanı**: kullanıcı sorgusunu alır, retrieval ve generation
   adımlarını orkestre eder (`src/qa.py`, `src/retrieval.py`).
3. **Veri katmanı**: belge parçalarının ve embedding'lerinin saklandığı
   SQLite veritabanı (`src/db.py`, `data/rag.db`).
4. **Yapay zeka katmanı**: Foundry Local üzerinde cihaz içinde çalışan
   embedding ve chat modelleri (`src/providers/foundry_provider.py`).

Akış şu şekildedir: kullanıcının sorusu yerel bir uygulama tarafından
işlenir, SQLite vektör deposundan ilgili belge parçaları bulunur (vektör
arama), soru ve bulunan bağlam birlikte yerel LLM'e Foundry Local SDK
üzerinden gönderilir (bağlam zenginleştirme), modelin cevabı kullanıcıya
döndürülür — tüm bunlar internet bağlantısı olmadan gerçekleşir.
