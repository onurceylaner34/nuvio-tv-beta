# NuvioTV Beta — Cloudstream

Android TV için NuvioTV Full beta sürümü. Paket kimliği `com.nuvio.tv.beta`.

[İmzalı APK sürümleri](https://github.com/onurceylaner34/nuvio-tv-beta/releases)

Mevcut özel beta kurulumu varsa APK'yı üstüne kurun. Uygulama verilerini silmeyin. NuvioTV'nin resmî sürümü ayrı paket kimliği kullanır.

1. TV'de NuvioTV'ye bilinmeyen uygulamaları yükleme izni verin.
2. Hakkında bölümünde Beta kanalını ve otomatik yüklemeyi etkinleştirin.
3. Android 12 ve üzeri cihazlarda NuvioTV, güncellemeleri arka planda kontrol eder ve cihaz boştayken kurmayı dener. Üreticiye bağlı olarak kurulum onayı istenebilir.

GitHub Actions, NuvioMedia/NuvioTV beta sürümlerini altı saatte bir kontrol eder. Uyum yaması uygulanamazsa derleme durur. Başarılı derlemeler ayrı bir işte imzalanır. NuvioTV'nin mevcut güncelleme mekanizması bu deponun sürümlerini kontrol eder. Android, güncellemelerde paket kimliğini ve imzayı doğrular.

Bu bağımsız derleme [NuvioTV](https://github.com/NuvioMedia/NuvioTV) ve [Cloudstream](https://github.com/recloudstream/cloudstream) projelerini kullanır. Kaynak değişiklikleri `compat.patch` dosyasındadır. Eklenti depoları kullanıcı tarafından eklenir.

