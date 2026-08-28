# Embeddings ve Vektör Arama

Embedding, bir metnin anlamını sayısal bir vektör olarak temsil etmesidir.
Anlamca birbirine yakın metinlerin embedding vektörleri de birbirine
yakın olur; bu sayede "anlamsal benzerlik araması" (semantic search)
yapılabilir.

RAG sistemlerinde bir embedding modeli, belge parçalarını (chunk) vektöre
çevirip bir vektör deposunda saklamak için kullanılır. Kullanıcı sorusu da
aynı embedding modeliyle vektöre çevrilir; ardından sorgu vektörü ile
depodaki belge vektörleri arasında **kosinüs benzerliği** hesaplanarak en
alakalı parçalar bulunur.

Küçük veri setlerinde (birkaç yüz parçaya kadar), tüm embedding'leri
belleğe alıp brute-force kosinüs benzerliği hesaplamak tamamen yeterlidir;
büyük veri setlerinde özel vektör veritabanları veya SQL uzantıları
gerekebilir.
