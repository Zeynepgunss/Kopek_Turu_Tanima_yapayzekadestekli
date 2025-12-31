
# Köpek Türü Tanıma AI
Bu proje, derin öğrenme tekniklerini kullanarak yüklenen fotoğraflardaki köpeklerin türünü yüksek doğrulukla tespit eden yapay zeka tabanlı bir web uygulamasıdır. Proje, modern bir görüntü sınıflandırma mimarisi olan Vision Transformer (ViT) kullanılarak geliştirilmiştir.

**Proje Yapısı**
Bu proje, yapay zeka eğitim süreci ve kullanıcı arayüzü olmak üzere iki ana modülden oluşmaktadır.

Dosya ve Dizin Açıklamaları

egitim.py:
Modelin eğitim süreçlerini yöneten ana dosyadır. Kaggle'dan alınan veri setini okur, görüntüleri ön işlemeden geçirir ve Vision Transformer (ViT) modelini eğiterek zeynep_model klasörüne kaydeder. Ayrıca eğitim sonundaki başarı metriklerini (Accuracy/Loss) grafik olarak sunar.


arayuz.py: Kullanıcıların bilgisayarlarından fotoğraf yükleyerek tahmin alabildiği web tabanlı arayüz dosyasıdır. Gradio kütüphanesi kullanılarak geliştirilmiştir ve eğitilen modeli  yükleyerek çalışır.


requirements.txt: Projenin çalışması için gerekli olan PyTorch, Transformers ve Gradio gibi tüm kütüphanelerin listesini ve sürümlerini içerir.


zeynep_model/: egitim.py tarafından oluşturulan, eğitilmiş model ağırlıklarının ve yapılandırma dosyalarının bulunduğu klasördür.


egitim_sonuclari.png: Modelin eğitim sırasındaki performansını gösteren doğruluk ve kayıp grafiklerini içeren görsel dosyadır.


README.md: Projenin tanıtımı, kurulum talimatları ve kullanım bilgilerinin yer aldığı dokümantasyon dosyasıdır.



## Özellikler

- Gelişmiş Görüntü İşleme: Fotoğraflar otomatik olarak 224x224 boyutuna getirilir, normalize edilir ve merkezi olarak kırpılır.

- Güven Analizi: Tahmin edilen türün doğruluk oranı (yüzde olarak) kullanıcıya sunulur.

- Görselleştirilmiş Sonuçlar: En olası ilk 5 köpek türü, grafik çubuklarıyla birlikte listelenir.

- Modern Web Arayüzü: Gradio tabanlı, hızlı ve kullanıcı dostu bir arayüz

  
## Kullanılan Teknolojiler

**Yapay Zeka:**  PyTorch, Hugging Face transformers (ViT-base-patch16-224).

**Veri Seti İşleme:** datasets, Pillow, NumPy.

**Arayüz:** Gradio.

**Eğitim Takibi:** matplotlib, scikit-learn (Accuracy metrikleri).

  
## Bilgisayarınızda Çalıştırın

Projeyi klonlayın



Gerekli paketleri yükleyin

```bash
  pip install -r requirements.txt
```


Uygulamayı çalıştırın:

```bash
  python arayuz.py
```

  
## Kullanım/Örnekler

Uygulama çalıştıktan sonra tarayıcınızda açılan arayüz üzerinden şu adımları izleyebilirsiniz:

**Fotoğraf Yükleme:** Tanınmasını istediğiniz köpeğin fotoğrafını yükleyin veya sürükleyin.

**Analiz Et:** Butona tıklayarak yapay zekanın görseli işlemesini bekleyin.

**Sonuçları İncele: **En üstteki tahmin edilen türü ve güven seviyesini görün.

  
## Testler

Modelin eğitim performansını test etmek ve metrikleri (Loss/Accuracy) görselleştirmek için şu komutu çalıştırın:

```bash
  python egitim.py
```

Bu işlem sonucunda eğitim sürecini gösteren egitim_sonuclari.png grafiği oluşturulacaktır.
  
## 📊 Veri Seti ve Proje Çıktıları

Bu projede modelin eğitimi için Kaggle üzerinde paylaşılan **70 Dog Breeds-Image Data Set** kullanılmıştır.

- **Veri Seti İsmi:** 70 Dog Breeds-Image Data Set  
- **Kaynak:** https://www.kaggle.com/datasets/gpiosenka/70-dog-breedsimage-data-set  
- **İçerik:** 70 farklı köpek ırkına ait etiketli görüntüler  
- **Görsel Boyutu:** 224x224 (RGB)  
- **Veri Bölünmesi:** Train / Validation / Test

Eğitim sonucunda elde edilen **eğitilmiş model dosyaları** ve  
**“Sektör Kampüste Dersi” kapsamında hazırlanan demo video**, aşağıdaki Google Drive bağlantısında paylaşılmıştır:

- **Google Drive:**  
  https://drive.google.com/drive/u/0/folders/13NrBI1Xkb36YefwfTztRr3Nbbhy13kZW
  
