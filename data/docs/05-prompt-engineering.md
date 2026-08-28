# Prompt Engineering (Q&A için Temel Teknikler)

Sadece ilgili belgeyi bulmak yeterli değildir; bu bilgiyi modele nasıl
sunduğunuz da cevabın kalitesini belirler. Chat Completion API'lerinde iki
temel rol vardır: sistem mesajı (system message) modele nasıl davranması
gerektiğini anlatır, kullanıcı mesajı (user message) ise asıl soruyu
içerir.

Q&A asistanları için önerilen temel kurallar şunlardır:

- Modele yalnızca verilen bağlamdan (context) yararlanması söylenmelidir.
- Bağlamda cevap yoksa modelin uydurmak yerine açıkça "bilmiyorum"
  demesi istenmelidir.
- Mümkünse cevapta hangi kaynaktan (belge adından) yararlanıldığı
  belirtilmelidir; bu, kullanıcının cevabı doğrulamasını kolaylaştırır.

Bu kurallar, sistem promptunun içine net talimatlar olarak yazılarak
uygulanır.
