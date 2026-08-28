# Foundry Local RAG — Yerel Q&A Asistanı

Microsoft Foundry Local üzerinde çalışan, tamamen **offline** bir RAG
(Retrieval-Augmented Generation) belge Q&A asistanı. Küçük bir belge
kümesinden (`data/docs/`) soru cevaplar; internet bağlantısına ihtiyaç
duymaz.

Referans: [Building Your First Local RAG Application with Foundry Local](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/building-your-first-local-rag-application-with-foundry-local/4501968)

## Mimari

```
Soru → embed → SQLite'ta kosinüs benzerliğiyle en alakalı parçaları bul (retrieval)
     → bulunan bağlam + soru, sistem promptuyla birlikte yerel LLM'e gönderilir (augment)
     → model cevabı üretir, bağlam dışına çıkmaz, bilmiyorsa "bilmiyorum" der (generate)
```

- `src/chunking.py` — belgeleri paragraf bazlı parçalara böler
- `src/db.py` — SQLite şeması: parça metni + embedding (JSON)
- `src/ingest.py` — `data/docs/*.md` dosyalarını okur, chunk'lar, embed eder, DB'ye yazar
- `src/retrieval.py` — sorguyu embed eder, kosinüs benzerliğiyle top-k parça döner
- `src/qa.py` — retrieval + prompt oluşturma + model çağrısı
- `src/cli.py` — konsoldan soru-cevap döngüsü
- `src/providers/` — embedding/chat sağlayan **Provider** soyutlaması (aşağıya bakın)

### Provider soyutlaması

`RAG_PROVIDER` ortam değişkeniyle iki sağlayıcı arasında seçim yapılır:

- **`foundry`** (varsayılan): gerçek Foundry Local runtime'ı üzerinden
  çalışır. Üretim/gerçek kullanım modu.
- **`mock`**: Foundry Local runtime'ı kurulu olmadan pipeline'ı uçtan uca
  test etmek için deterministik, kural tabanlı bir sağlayıcı. Gerçek bir
  dil modeli değildir — sadece geliştirme/CI amaçlıdır.

## Kurulum

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Gerçek Foundry Local ile çalıştırma

Foundry Local runtime'ı Windows ve macOS'ta resmi olarak desteklenir.

1. Foundry Local'i kurun (resmi talimatlar):
   [Get started with Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started)
2. `pip install -r requirements.txt` ile `foundry-local-sdk` ve `openai`
   paketlerinin kurulduğundan emin olun.
3. Modelleri belirtin (isteğe bağlı, varsayılanlar zaten uygundur):
   ```bash
   export RAG_EMBEDDING_MODEL=qwen3-embedding-0.6b
   export RAG_CHAT_MODEL=phi-3.5-mini
   ```
4. Belgeleri işleyin (ingestion):
   ```bash
   RAG_PROVIDER=foundry python -m src.ingest
   ```
5. Asistanla konuşun:
   ```bash
   RAG_PROVIDER=foundry python -m src.cli
   ```

`FoundryLocalManager`, modeli ilk çağrıda otomatik indirir; internet
bağlantısı yalnızca bu tek seferlik indirme için gereklidir, sonrasında
tüm inference cihaz üzerinde ve offline çalışır.

## Mock provider ile hızlı deneme (runtime gerektirmez)

Foundry Local kurulu değilken de pipeline'ı uçtan uca deneyebilirsiniz:

```bash
RAG_PROVIDER=mock python -m src.ingest
RAG_PROVIDER=mock python -m src.cli
```

## Testler

```bash
pytest tests/
```

## Kendi belgelerinizi eklemek

`data/docs/` altına `.md` dosyaları ekleyip tekrar ingestion çalıştırmanız
yeterlidir:

```bash
python -m src.ingest
```

## Ortam değişkenleri

| Değişken | Varsayılan | Açıklama |
| --- | --- | --- |
| `RAG_PROVIDER` | `foundry` | `foundry` veya `mock` |
| `RAG_EMBEDDING_MODEL` | `qwen3-embedding-0.6b` | Foundry Local embedding modeli |
| `RAG_CHAT_MODEL` | `phi-3.5-mini` | Foundry Local chat modeli |
| `RAG_DB_PATH` | `data/rag.db` | SQLite dosya yolu |
| `RAG_DOCS_DIR` | `data/docs` | Kaynak belgelerin klasörü |
| `RAG_TOP_K` | `3` | Retrieval'da dönecek parça sayısı |
