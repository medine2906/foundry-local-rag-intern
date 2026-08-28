# SQLite ile Yerel Veri Saklama

SQLite, sunucu gerektirmeyen, tek bir dosyadan oluşan, kendi kendine
yeten bir SQL veritabanı motorudur ve dünyada en yaygın kullanılan
veritabanı motorudur.

Avantajları: ayrı bir sunucu süreci gerektirmemesi, platformlar arası
uyumluluğu ve basit entegrasyonu sayesinde yerel veri saklama için
idealdir.

Bu projede SQLite, belge parçalarının metnini ve bu parçalara ait
embedding vektörlerini saklamak için kullanılır: her satır bir kaynak
belge adı, metin parçası ve JSON olarak serileştirilmiş embedding vektörü
içerir. Retrieval sırasında bu tablo tamamen okunup sorgu vektörüyle
karşılaştırılır.
