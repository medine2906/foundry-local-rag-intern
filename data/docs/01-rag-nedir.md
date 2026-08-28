# RAG (Retrieval-Augmented Generation) Nedir?

RAG, bir yapay zeka tasarım desenidir: önce bir belge kümesinden ilgili
bilgiyi **retrieve** edersin (bulursun), sonra bu bilgiyi modelin girdi
promptuna **augment** edersin (eklersin), en sonunda modelden bir cevap
**generate** etmesini (üretmesini) istersin.

Bu sayede modelin cevapları kendi verinize dayanır: halüsinasyon (uydurma
bilgi) azalır ve kaynak gösterme imkanı doğar, çünkü embedding tabanlı
anlamsal arama ile büyük dil modelini birleştirmiş olursun.

RAG özellikle özel Q&A asistanları için faydalıdır: genel bir dil modeline
şirketinize veya projenize özel bir soru sorduğunuzda yanlış cevap alma
riski yüksektir; RAG, doğru belgeyi bulup modele context olarak vererek bu
riski azaltır.
