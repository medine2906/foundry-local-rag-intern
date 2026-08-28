# Microsoft Foundry Local Nedir?

Foundry Local, büyük dil modellerini kullanıcının kendi cihazında,
tamamen yerel olarak çalıştırmak için Microsoft'un sunduğu uçtan uca bir
çözümdür. Hafif bir runtime ve SDK sağlar; optimize edilmiş, küratörlü bir
model kataloğu içerir.

Bulut hesabına ya da GPU'ya ihtiyaç yoktur: Foundry Local, modelleri
otomatik olarak indirir, yönetir ve CPU/NPU hızlandırmasıyla inference
çalıştırır. Böylece uygulamalar sıfır ağ çağrısıyla yerel, offline yapay
zeka sunabilir.

Foundry Local; Windows, macOS ve (deneysel olarak) Linux üzerinde
çalışabilir. Python için resmi bir SDK (`foundry-local-sdk`) sunar; bu SDK
ile bir model indirilip başlatılır ve OpenAI-uyumlu bir yerel HTTP
endpoint üzerinden erişilebilir hale gelir.
