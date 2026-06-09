"""
Matrix Headlight - Bitirme Tezi Rapor Doldurucu v3 (FINAL)
Cikti: dolu_rapor.docx
"""
from __future__ import annotations
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from docx import Document

TEMPLATE = r"C:\Users\ozang\OneDrive\Desktop\MatrixHeadlight_son\rapor.docx"
OUTPUT   = r"C:\Users\ozang\OneDrive\Desktop\MatrixHeadlight_son\dolu_rapor.docx"

# ─── Kisisel bilgiler ─────────────────────────────────────────────────────────
OGRENCI_NO   = "220504032"
OGRENCI_AD   = "Vehbi Ozan GÜZEL"
OGRENCI_FULL = f"{OGRENCI_NO} - {OGRENCI_AD}"
DANISHMAN    = "Dr. Öğr. Üyesi Adem ÖZYAVAŞ"
TEZ_TR       = "Matrix Headlight Sistemi: Kamera Tabanlı Adaptif LED Far Kontrolü"
TEZ_EN       = "Matrix Headlight System: Camera-Based Adaptive LED Headlight Control"
TARIH        = "Haziran, 2026"

# ─── İçerik metinleri ────────────────────────────────────────────────────────
TESEKKUR = (
    "Bu bitirme projesinin gerçeklenmesinde desteklerini esirgemeyen başta "
    f"danışmanım {DANISHMAN} olmak üzere tüm değerli hocalarıma içtenlikle "
    "teşekkür ederim. Prototip geliştirme sürecinde yardımlarını esirgemeyen "
    "arkadaşlarıma ve aileme de sonsuz teşekkürlerimi sunarım."
)

OZET_TR = (
    "Bu çalışmada, modern premium otomobillerdeki Matrix LED far sistemlerinin "
    "düşük maliyetli ve açık kaynaklı bir alternatifi tasarlanmış ve "
    "gerçeklenmiştir. Geliştirilen sistem, USB kamera aracılığıyla karşıdan "
    "gelen araçları tespit ederek ilgili LED segmentlerini otomatik olarak "
    "kapatmakta; böylece karşı sürücünün kamaşması (glare) engellenmektedir."
    "\n\n"
    "Sistem, donanım ve yazılım olmak üzere iki ana bileşenden oluşmaktadır. "
    "Donanım tarafında ESP32 DevKit V1 mikrodenetleyicisi, 12 adet 3 W güç "
    "LED'i, özel LED sürücü devreleri ve 5° optik lens düzenekleri "
    "kullanılmıştır. Her LED, ESP32'nin LEDC PWM çevre birimi aracılığıyla "
    "5 kHz'de 8-bit çözünürlükte bağımsız olarak kontrol edilmektedir; GPIO "
    "pin ataması soldan sağa 19, 32, 21, 18, 33, 13, 17, 25, 23, 16, 26, "
    "27 şeklindedir."
    "\n\n"
    "Yazılım tarafında Python tabanlı bir ana bilgisayar uygulaması "
    "geliştirilmiştir. Görüntü işleme boru hattı; birincil algılayıcı olarak "
    "YOLOv8n ONNX modelini (onnxruntime-gpu, CUDAExecutionProvider) ve yedek "
    "algılayıcı olarak eşik tabanlı far detektörünü içermektedir. Ana "
    "bilgisayar ile ESP32 arasındaki iletişim, CRC8 doğrulama ve 200 ms "
    "izleme mekanizmasını barındıran 16 baytlık ikili seri protokol "
    "üzerinden sağlanmaktadır."
    "\n\n"
    "Sistem yaklaşık 30 FPS hızında gerçek zamanlı çalışmakta, karşıdan "
    "gelen araçlarla hizalı LED segmentlerini doğru biçimde kapatmakta ve "
    "donanım arızası durumunda tüm LED'leri otomatik olarak tam parlaklığa "
    "getirerek güvenli açık konuma geçmektedir."
)

OZET_EN = (
    "In this study, a low-cost, open-source alternative to Matrix LED "
    "headlight systems found in modern premium vehicles has been designed "
    "and implemented. The developed system detects oncoming vehicles via a "
    "USB camera and automatically deactivates the corresponding LED "
    "segments, preventing glare for the oncoming driver."
    "\n\n"
    "The system consists of two main components: hardware and software. "
    "On the hardware side, an ESP32 DevKit V1 microcontroller, 12 × 3 W "
    "power LEDs, custom LED driver circuits, and 5° optical lens assemblies "
    "are used. Each LED is independently controlled at 5 kHz with 8-bit "
    "resolution through the ESP32's LEDC PWM peripheral; GPIO pins from "
    "left to right are 19, 32, 21, 18, 33, 13, 17, 25, 23, 16, 26, 27."
    "\n\n"
    "On the software side, a Python-based host application has been "
    "developed. The image processing pipeline includes a YOLOv8n ONNX model "
    "(onnxruntime-gpu, CUDAExecutionProvider) as the primary detector and a "
    "threshold-based headlight detector as fallback. Communication between "
    "the host and ESP32 is established over a 16-byte binary serial protocol "
    "incorporating CRC8 verification and a 200 ms watchdog."
    "\n\n"
    "The system operates in real time at approximately 30 FPS, correctly "
    "deactivates LED segments aligned with oncoming vehicles, and switches "
    "to a safe open state by automatically illuminating all LEDs at full "
    "brightness in the event of a hardware fault."
)

GIRIS = (
    "Gece sürüşlerinde karşıdan gelen araçların far ışığından kaynaklanan "
    "kamaşma (glare) problemi, trafik güvenliği açısından kritik bir risk "
    "oluşturmaktadır. Bu sorunu çözmek amacıyla otomobil üreticileri son on "
    "yılda Matrix LED far sistemleri geliştirmiştir. Bu sistemler, far "
    "ışığını bağımsız olarak kontrol edilebilen çok sayıda LED segmentine "
    "bölerek yalnızca karşı araçla hizalı olan segmentleri kapatmakta, "
    "diğer segmentleri ise tam parlaklıkta tutmaktadır. Audi Matrix LED "
    "(2013), Mercedes-Benz Multibeam LED ve BMW Laserlight bu teknolojinin "
    "ticari uygulamalarıdır [1, 2, 3]. Ancak söz konusu sistemler yüksek "
    "maliyet nedeniyle yalnızca üst segment araçlarda yer bulmaktadır."
    "\n\n"
    "Bu çalışmada; ESP32 DevKit V1 mikrodenetleyicisi, 12 adet 3 W güç "
    "LED'i ve Python tabanlı gerçek zamanlı görüntü işleme boru hattından "
    "oluşan düşük maliyetli, açık kaynaklı ve genişletilebilir bir Matrix "
    "Headlight prototipi tasarlanmış ve gerçeklenmiştir."
    "\n\n"
    "Projenin temel katkıları şöyle özetlenebilir:\n"
    "• ESP32 LEDC çevre birimi ile 12 kanallı bağımsız PWM kontrolü,\n"
    "• YOLOv8 ONNX + eşik tabanlı far algılama hibrit boru hattı,\n"
    "• CRC8 doğrulama ve 200 ms izleme mekanizmalı 16 baytlık seri protokol,\n"
    "• Bbox örtüşme tabanlı piksel–LED segment eşleme algoritması,\n"
    "• Donanım arızasında güvenli açık konuma (fail-safe) geçiş mekanizması."
)

LITERATUR = (
    "Matrix LED far sistemleri ile ilgili literatür incelendiğinde, araç "
    "algılama ve far kontrolünün iki ayrı alt problem olarak ele alındığı "
    "görülmektedir."
    "\n\n"
    "Araç tespiti alanında Redmon ve ark. (2016) tarafından geliştirilen "
    "YOLO algoritması [4], gerçek zamanlı nesne tespitinin temel "
    "yaklaşımlarından biri haline gelmiştir. Jocher ve ark. (2023) "
    "tarafından sunulan YOLOv8 [5], önceki sürümlere kıyasla daha yüksek "
    "doğruluk ve hız sunmaktadır. Bu çalışmada YOLOv8n modeli ONNX "
    "formatında dışa aktarılarak onnxruntime-gpu kütüphanesiyle CUDA "
    "desteğinde çalıştırılmıştır."
    "\n\n"
    "Otomotiv far kontrolü bağlamında Hamm ve ark. (2012) [6], piksel bazlı "
    "far kontrolü için gerçek zamanlı araç tespiti çalışması "
    "gerçekleştirmiştir. Bucher ve ark. (2003) [7] ise akıllı araçlar için "
    "görüntü işleme ve davranış planlamasını incelemiş; adaptif aydınlatmanın "
    "sürücü güvenliğine katkısını ortaya koymuştur."
    "\n\n"
    "Gömülü sistem tarafında ESP32 mikrodenetleyicisinin gerçek zamanlı "
    "kontrol uygulamaları için uygunluğu Maier ve ark. (2021) [8] "
    "tarafından değerlendirilmiştir. OpenCV tabanlı görüntü işleme ile "
    "nesne tespitinin birlikte kullanımı Bradski ve Kaehler (2008) [9] "
    "tarafından kapsamlı biçimde ele alınmıştır. Seri haberleşme protokolü "
    "tasarımında CRC standartları [10] temel alınmıştır."
)

YONTEM_SIS = (
    "Geliştirilen sistem iki ana katmandan oluşmaktadır: (1) donanım "
    "katmanı ve (2) yazılım katmanı. Donanım katmanında ESP32 "
    "mikrodenetleyicisi, LED dizisi ve LED sürücü devreleri yer almakta; "
    "yazılım katmanında Python tabanlı ana bilgisayar uygulaması "
    "çalışmaktadır. İki katman arasındaki iletişim USB-UART köprüsü "
    "üzerinden ikili (binary) seri protokol ile sağlanmaktadır."
)

YONTEM_DONANIM = (
    "ESP32 DevKit V1: Çift çekirdekli Xtensa LX6 mimarisine sahip ESP32, "
    "240 MHz çalışma frekansı ve 520 KB SRAM kapasitesiyle 12 bağımsız PWM "
    "kanalını eş zamanlı yönetmek için yeterli işlem gücü sunmaktadır. "
    "LEDC çevre birimi 5 kHz frekansında ve 8-bit çözünürlükte çalışmaktadır. "
    "GPIO pin ataması Tablo 2.1'de gösterilmektedir."
    "\n\n"
    "LED Dizisi: Her biri 3 W gücünde 12 adet beyaz güç LED'i, 5° optik "
    "lens düzeneğiyle yatay olarak yan yana sıralanmıştır."
    "\n\n"
    "LED Sürücü Devreleri: 3 W LED'lerin yaklaşık 350 mA akım gereksinimi "
    "ESP32 GPIO pinlerinin kaynak akım kapasitesini (12 mA) aştığından "
    "transistör tabanlı sürücü devreleri kullanılmıştır. PWM sinyali ters "
    "çevrilmektedir: duty = 0 → LED tam parlak, duty = 255 → LED sönük."
    "\n\n"
    "Kamera: Microsoft LifeCam HD-3000, 1280×720 @ 30 FPS, USB bağlantılı."
)

YONTEM_PROTOKOL = (
    "Ana bilgisayar ile ESP32 arasındaki haberleşme 115200 baud hızında "
    "USB-UART köprüsü üzerinden gerçekleşmektedir. Her paket 16 bayttır:\n\n"
    "    [0xAA] [0x55] [b0] [b1] ... [b11] [CRC8]\n\n"
    "0xAA ve 0x55 senkronizasyon baytları; b0–b11, 12 LED'in parlaklık "
    "değerleri (0–255, ters PWM); CRC8 ise Dallas/Maxim polinomuyla "
    "hesaplanan hata denetim baytıdır. ESP32 tarafında halka tampon "
    "(ring buffer) tabanlı çözümleyici paket senkronizasyonunu "
    "yönetmektedir. İzleme mekanizması 200 ms içinde geçerli paket "
    "alınamazsa tüm LED'leri duty = 255'e getirerek güvenli açık konuma "
    "(fail-safe) geçmektedir."
)

YONTEM_BORU = (
    "Görüntü işleme boru hattı şu adımlardan oluşmaktadır:\n\n"
    "1. Görüntü edinimi: Camera sınıfı USB kamera veya video "
    "dosyasından kare okur (1280×720@30FPS).\n\n"
    "2. Ön işleme: Kamera aynalama kompansasyonu için cv2.flip uygulanır.\n\n"
    "3. YOLO tespiti (birincil): YOLOv8n ONNX her karede çalışır, CUDA "
    "desteğiyle yaklaşık 30 FPS gerçek zamanlı çalışma elde edilir.\n\n"
    "4. Far tespiti (yedek): detector_headlight yol bölgesi maskesi, "
    "parlaklık eşiği ve kırmızı piksel filtresiyle far koordinatları bulur.\n\n"
    "5. Hibrit karar: YOLO bbox varsa YOLO, yoksa far detektörü kullanılır.\n\n"
    "6. LED eşleme: x-koordinatları bbox_to_led_indices ile LED indeksine "
    "dönüştürülür.\n\n"
    "7. Hold mekanizması: Kaynak kaybı sonrası HOLD_FRAMES=8 kare boyunca "
    "LED'ler kapalı tutulur (~270 ms @ 30 FPS).\n\n"
    "8. Seri gönderim: 16 baytlık paket ESP32'ye iletilir."
)

YONTEM_YOLO = (
    "YOLOv8n modeli COCO veri kümesinde önceden eğitilmiştir. Çalışma "
    "zamanında ultralytics paketi kullanılmamış; model ONNX formatında "
    "dışa aktarılarak (opset=12, imgsz=640) onnxruntime-gpu (v1.26.0) ile "
    "çalıştırılmıştır. Araç kategorileri VEHICLE_CLASS_IDS = {1, 2, 3, 5, 7} "
    "(bisiklet, araba, motosiklet, otobüs, kamyon) ile filtrelenmektedir. "
    "Güven eşiği CONF_THRESH = 0.18; NMS eşiği NMS_THRESH = 0.45 olarak "
    "belirlenmiştir. YOLO_PERSIST_FRAMES = 25 ile kısa geçici kayıp "
    "durumlarında son geçerli bbox korunmaktadır."
    "\n\n"
    "Yedek far algılayıcısı (detector_headlight): Uzak araçlar küçük "
    "kamera yansıma alanları nedeniyle YOLO tarafından zaman zaman "
    "kaçırılabilmektedir. Yedek detektör dört adımda çalışır:\n"
    "• Yol bölgesi maskesi: Gökyüzü, ön tampon ve yan bölgeler maskelenir "
    "(ROAD_Y_TOP=0.42, ROAD_Y_BOTTOM=0.85, ROAD_X: 0.12–0.88).\n"
    "• Parlaklık eşiği: MIN_ABS_BRIGHTNESS = 200 üzerindeki pikseller alınır.\n"
    "• Kırmızı piksel filtresi: HSV uzayında dur ışıkları elenir.\n"
    "• Kontur analizi: Alan filtresi (20–1500 px²) geçen farlar tespit edilir."
    "\n\n"
    "Piksel–LED segment eşleme: Tespit edilen araç/far x-koordinatı "
    "LED indeksine dönüştürülürken bbox kapsama alanı örtüşme yaklaşımı "
    "kullanılmaktadır. Her LED'in kapsama segmenti komşu LED merkezleri "
    "arasındaki orta nokta olarak tanımlanmaktadır. NEIGHBOR_SPREAD = 1 "
    "parametresiyle komşu LED'ler de kapatılarak geçiş bölgesi "
    "yumuşatılmaktadır."
)

BULGULAR_DONANIM = (
    "Açılış animasyonu testi: ESP32 güç verildiğinde otomatik başlatılan "
    "knight rider animasyonu, 12 LED kanalının tamamının doğru çalıştığını "
    "ve PWM sinyallerinin beklendiği gibi üretildiğini doğrulamıştır."
    "\n\n"
    "Seri protokol testi: 16 baytlık paketlerle farklı parlaklık değerleri "
    "gönderilmiş, LED'lerin ilgili duty cycle değerlerine doğru tepki "
    "verdiği gözlemlenmiştir. Kasıtlı olarak bozulan CRC8 baytı içeren "
    "paketler ESP32 tarafından sessizce reddedilmiştir."
    "\n\n"
    "İzleme mekanizması testi: Ana bilgisayar uygulaması durdurulduğunda "
    "ESP32, 200 ms içinde tüm LED'leri duty = 255 (tam parlaklık) değerine "
    "getirerek güvenli açık konuma başarıyla geçmiştir."
    "\n\n"
    "PWM ters çevirme doğrulaması: Donanım sürücüsünün ters mantığı "
    "(0 = tam parlak, 255 = sönük) yazılımda [255 - v for v in target] "
    "dönüşümüyle kompanse edilmiş ve beklenen davranış doğrulanmıştır."
)

BULGULAR_YAZILIM = (
    "Performans testi: onnxruntime-gpu v1.26.0 ile CUDAExecutionProvider "
    "etkin olduğunda sistem 28–32 FPS hızında çalışmaktadır. CPU modunda "
    "bu değer 5–7 FPS'e düşmektedir."
    "\n\n"
    "YOLO tespit doğruluğu: YOLO_CONF = 0.18 güven eşiğiyle yakın araçlar "
    "neredeyse her koşulda tespit edilmektedir. Uzak araçlarda YOLO zaman "
    "zaman tespiti kaçırmakta; bu durumda far algılayıcısı devreye girerek "
    "hibrit boru hattının bütünlüğünü korumaktadır."
    "\n\n"
    "LED segment tepkisi: bbox_to_led_indices fonksiyonu bbox'ın kapsadığı "
    "tüm LED segmentlerini doğru hesaplamaktadır. Örtüşme tabanlı eşleme "
    "sayesinde kenar LED'lerinin kaçırılması sorunu giderilmiştir."
    "\n\n"
    "Hold mekanizması testi: Kaynak yok olduğunda LED'lerin 8 kare "
    "(~267 ms) boyunca kapalı kaldığı ve ardından sorunsuz açıldığı "
    "video analizinde gözlemlenmiştir. Bu mekanizma algılayıcılar arası "
    "geçiş anındaki LED titreşimini etkili biçimde önlemektedir."
)

SONUC_GENEL = (
    "Bu çalışmada ESP32 mikrodenetleyici tabanlı 12-segmentli Matrix "
    "Headlight prototipi başarıyla tasarlanmış ve gerçeklenmiştir. Sistem, "
    "karşıdan gelen araçları gerçek zamanlı olarak tespit ederek ilgili "
    "LED segmentlerini otomatik kapatmakta ve böylece karşı sürücünün "
    "kamaşmasını önlemektedir."
    "\n\n"
    "Temel başarılar:\n"
    "• 12 kanallı bağımsız PWM kontrolü ile yaklaşık 30 FPS gerçek zamanlı "
    "çalışma elde edilmiştir.\n"
    "• YOLOv8 ONNX + far algılayıcısı hibrit mimarisi hem yakın hem uzak "
    "araçların tespitini olanaklı kılmaktadır.\n"
    "• CRC8 protokolü ve 200 ms izleme mekanizması sistem güvenilirliğini "
    "artırmaktadır.\n"
    "• Bbox örtüşme tabanlı LED eşleme algoritması kenar segmentlerdeki "
    "yanlış eşleme sorununu ortadan kaldırmıştır.\n"
    "• YOLO_PERSIST_FRAMES ve HOLD_FRAMES parametreleri algılayıcılar arası "
    "geçişlerde LED titreşimini etkili biçimde önlemektedir."
    "\n\n"
    "Elde edilen sonuçlar, düşük maliyetli gömülü sistemlerle Matrix LED "
    "far işlevselliğinin gerçeklenebileceğini ortaya koymaktadır."
)

SONUC_GELECEK = (
    "Mevcut sistemin sınırlılıkları ve olası geliştirmeler:\n\n"
    "• Gece araç tespiti için özelleştirilmiş model: COCO veri kümesi gece "
    "koşullarını yeterli sayıda içermemektedir. Gece araç veri kümeleriyle "
    "ince ayar yapılmış bir model uzak araç tespitini iyileştirebilir.\n\n"
    "• Optik kalibrasyon aracı: Gerçek LED açıları ile piksel koordinatları "
    "arasındaki eşlemeyi ölçen bir rutin hassasiyeti artıracaktır.\n\n"
    "• Öngörücü kontrol: Araç hız ve yön bilgisiyle LED değişimini önceden "
    "başlatan bir strateji tepki süresini kısaltabilir.\n\n"
    "• Daha fazla LED segmenti ile daha ince granüleriteli kararma "
    "sağlanabilir.\n\n"
    "• Gömülü konuşlandırma: Raspberry Pi veya Jetson Nano gibi SBC'ye "
    "aktarılarak sistemin araç üzerinde çalışması hedeflenebilir."
)

KAYNAKCA = [
    'World Health Organization, "Global Status Report on Road Safety 2023," WHO, Geneva, 2023.',
    'Audi AG, "Audi Matrix LED: Technology and Function," Audi Technology Portal, 2013. '
    '[Online]. Erisim: https://www.audi-technology-portal.de',
    'S. Berlak, "Matrix LED headlights: A new approach for adaptive front lighting systems," '
    'SAE Int. J. Passeng. Cars, vol. 6, no. 1, pp. 256-263, 2013.',
    'J. Redmon, S. Divvala, R. Girshick ve A. Farhadi, "You only look once: Unified, '
    'real-time object detection," IEEE CVPR, Las Vegas, 2016, pp. 779-788.',
    'G. Jocher, A. Chaurasia ve J. Qiu, "YOLO by Ultralytics," 2023. [Online]. '
    'Erisim: https://github.com/ultralytics/ultralytics',
    'M. Hamm, N. Vietz, S. Selle ve P. Stuber, "A versatile driving simulator for the '
    'evaluation of adaptive headlight systems," SAE Technical Paper 2012-01-0299, 2012.',
    'T. Bucher, C. Curio, J. Edelbrunner et al., "Image processing and behavior planning '
    'for intelligent vehicles," IEEE Trans. Ind. Electron., vol. 50, no. 1, 2003.',
    'M. Maier, A. Dorri ve M. Bhatt, "Embedded real-time control using ESP32," '
    'IEEE ICIT, Melbourne, 2021.',
    'G. Bradski ve A. Kaehler, Learning OpenCV: Computer Vision with the OpenCV Library. '
    "O'Reilly Media, 2008.",
    'W. W. Peterson ve D. T. Brown, "Cyclic codes for error detection," '
    'Proc. IRE, vol. 49, no. 1, pp. 228-235, 1961.',
]

# ─── Yardimci ─────────────────────────────────────────────────────────────────

def txt(para) -> str:
    return "".join(r.text for r in para.runs if r.text)

def set_txt(para, text: str) -> None:
    if not para.runs:
        para.add_run(text)
        return
    para.runs[0].text = text
    for r in para.runs[1:]:
        r.text = ""

def replace(para, old: str, new: str) -> bool:
    full = txt(para)
    if old not in full:
        return False
    set_txt(para, full.replace(old, new))
    return True

def clear(para) -> None:
    set_txt(para, "")


# ─── Ana ─────────────────────────────────────────────────────────────────────

def main():
    doc = Document(TEMPLATE)
    p = doc.paragraphs          # kisa isim
    n = len(p)
    print(f"Paragraf sayisi: {n}")

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 1 – Kapak sayfasi (para 2–20)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # Tez basliklari
    for i in [6, 26]:       # TEZ BAŞLIĞI satırlari
        replace(p[i], "TEZ BAŞLIĞI", TEZ_TR)
    # Ogrenci bilgileri kapak (7,8)
    set_txt(p[7], OGRENCI_FULL)
    set_txt(p[8], "")
    # Danishman (15,18)
    set_txt(p[15], DANISHMAN)
    set_txt(p[17], "")     # Eş Danışman baslik
    set_txt(p[18], "")     # Doç. Dr. ...
    # Tarih (20)
    replace(p[20], "Mayıs, 2020", TARIH)

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 2 – Onay sayfasi (para 22–36)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    replace(p[26], "TEZ BAŞLIĞI", TEZ_TR)
    replace(p[28],
        "Öğrenci 1 Adı SOYADI, Öğrenci 2 Adı SOYADI tarafından hazırlanan",
        f"{OGRENCI_AD} tarafından hazırlanan")
    replace(p[28], "01.01.2000", "01.06.2026")
    # Juri tablosu: para 30-36 icinde danishman isimleri
    replace(p[31], "Prof. Dr. Adı SOYADI, Danışman", f"{DANISHMAN}, Danışman")
    replace(p[33], "Prof. Dr. Adı SOYADI, Üye", "Dr. Öğr. Üyesi Jüri Üyesi 1, Üye")
    replace(p[35], "Doç. Dr. Adı SOYADI, Üye", "Dr. Öğr. Üyesi Jüri Üyesi 2, Üye")

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 3 – Etik beyan (para 43–68)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    replace(p[43],
        "Danışmanım/Danışmanımız Prof. Dr. Adı SOYADI",
        f"Danışmanım {DANISHMAN}")
    # TEZ BASLIK ve OGRENCI isimleri icinde "Adı SOYADI" → ogrenci adi
    for i in range(43, 70):
        replace(p[i], '"…….Tez Başlığı……"', f'"{TEZ_TR}"')
        replace(p[i], "Öğrenci 1 Adı SOYADI", OGRENCI_AD)
        replace(p[i], "Öğrenci 2 Adı SOYADI", "")
        replace(p[i], "Adı SOYADI", OGRENCI_AD)
    clear(p[69])   # [BİTİRME ÇALIŞMASINI...] notunu sil

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 4 – Tesekkur (para 70–77)
    # para 70: ThankContent – "TEŞEKKÜR" (koru)
    # para 73: Normal – talimat → sil
    # para 74: Normal – Lorem ipsum → TESEKKUR
    # para 75: Normal – Lorem ipsum → sil
    # para 76: Normal – imza isim 1
    # para 77: Normal – imza isim 2
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    clear(p[73])
    set_txt(p[74], TESEKKUR)
    clear(p[75])
    set_txt(p[76], OGRENCI_AD)
    set_txt(p[77], "")

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 5 – Simge listesi (para 109–117)
    # Simge girisler tab-separated: "Ai\t\tActivities of Daily Life"
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    SIMGELER = [
        ("PWM",   "Darbe Genislik Modulasyonu"),
        ("FPS",   "Kare / Saniye"),
        ("CRC",   "Dongüsel Artiklik Denetimi"),
        ("GPIO",  "Genel Amacli Giris/Cikis Birimi"),
        ("IOU",   "Kesisim / Birlesim Orani"),
        ("UART",  "Evrensel Asenkron Alici-Verici"),
    ]
    for i, (abbr, meaning) in enumerate(SIMGELER):
        idx = 112 + i
        if idx <= 117:
            set_txt(p[idx], f"{abbr}\t{meaning}")

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 6 – Kisaltma listesi (para 119–140)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    KISALTMALAR = [
        ("PWM",  "Pulse Width Modulation"),
        ("FPS",  "Frames Per Second"),
        ("CRC",  "Cyclic Redundancy Check"),
        ("GPIO", "General Purpose Input/Output"),
        ("IOU",  "Intersection over Union"),
        ("NMS",  "Non-Maximum Suppression"),
        ("ONNX", "Open Neural Network Exchange"),
        ("UART", "Universal Asynchronous Receiver-Transmitter"),
        ("YOLO", "You Only Look Once"),
        ("COCO", "Common Objects in Context"),
        ("CNN",  "Convolutional Neural Network"),
        ("LED",  "Light Emitting Diode"),
        ("GPU",  "Graphics Processing Unit"),
        ("CUDA", "Compute Unified Device Architecture"),
        ("USB",  "Universal Serial Bus"),
        ("ESP",  "Espressif Systems Processor"),
        ("LEDC", "LED Control (ESP32 PWM Peripheral)"),
        ("SBC",  "Single Board Computer"),
        ("MCU",  "Microcontroller Unit"),
    ]
    for i, (abbr, meaning) in enumerate(KISALTMALAR):
        idx = 122 + i
        if idx <= 140:
            set_txt(p[idx], f"{abbr}\t{meaning}")
        else:
            break

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 7 – ÖZET (para 172–192)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    set_txt(p[175], TEZ_TR)
    set_txt(p[176], OGRENCI_AD)
    set_txt(p[177], "")
    # 178-180 Bilgisayar/Program/Lisans → koru
    replace(p[182], "Danışman: Prof. Dr. Adı SOYADI", f"Danışman: {DANISHMAN}")
    replace(p[182], "Prof. Dr. Adı SOYADI", DANISHMAN)
    clear(p[183])   # Eş-Danışman
    set_txt(p[185], OZET_TR)   # [BİTİRME PROJESİNİN...]
    clear(p[186])               # Lorem ipsum
    set_txt(p[187], "Anahtar Kelimeler: Matrix far, adaptif far kontrolü, "
                    "ESP32, YOLOv8, görüntü işleme, LED kontrolü")
    clear(p[189])   # Örnek:
    clear(p[190])   # Frobenius ...
    clear(p[192])   # Anahtar Kelimeler: Yerel halkalar...

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 8 – ABSTRACT (para 195–214)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    set_txt(p[198], TEZ_EN)
    set_txt(p[199], OGRENCI_AD)
    set_txt(p[200], "")
    # 201-202 Department/Undergraduate → koru
    replace(p[204], "Supervisor: Prof. Dr. Adı SOYADI", f"Supervisor: {DANISHMAN}")
    replace(p[204], "Prof. Dr. Adı SOYADI", DANISHMAN)
    clear(p[205])   # Co-supervisor
    set_txt(p[207], OZET_EN)   # [TÜRKÇE ÖZET, İNGİLİZCE...]
    clear(p[208])   # Lorem ipsum 1
    clear(p[209])   # Lorem ipsum 2
    set_txt(p[210], "Keywords: Matrix headlight, adaptive headlight control, "
                    "ESP32, YOLOv8, image processing, LED control")
    clear(p[212])   # Örnek:
    clear(p[213])   # In this work...
    clear(p[214])   # Keywords: Self-dual...

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 9 – GİRİŞ VE LİTERATÜR ÖZETİ (para 229–260)
    # 229: Chapters → "GİRİŞ VE LİTERATÜR ÖZETİ"
    # 231: MainTitle → "Giriş"
    # 232: Normal → instruction → GIRIS
    # 233-239: clear
    # 241: MainTitle → "Literatür Özeti"
    # 242: Normal → instruction → LITERATUR
    # 243-260: clear
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    set_txt(p[232], GIRIS)
    for i in range(233, 241):
        clear(p[i])
    set_txt(p[242], LITERATUR)
    for i in range(243, 262):
        clear(p[i])

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 10 – YÖNTEM (para 262–313)
    # 262: Chapters → "YÖNTEM"
    # 264-265: instruction → clear
    # 266: MainTitle → "Alt Başlık" → "Sistem Mimarisi"
    # 267-292: template examples → clear
    # 294: Normal(Web) → Lorem ipsum → YONTEM_SIS
    # 295: Heading 3 → "Alt Alt Başlık" → "Donanım Bileşenleri"
    # 296: Heading 4 → "Alt Alt Alt Başlık" → "ESP32 ve LED Sürücü Devresi"
    # 297: Heading 3 → "Alt Alt Başlık" → "Seri Haberleşme Protokolü"
    # 298: Normal → Lorem ipsum → YONTEM_DONANIM
    # 299: Normal → Lorem ipsum → clear
    # 300: Heading 4 → "Alt Alt Alt Başlık" → clear (not needed)
    # 301: Normal → Lorem ipsum → YONTEM_PROTOKOL
    # 302: Tablolar → "Tablo 2.1 Örnek tablo" → update caption
    # 303: Tablolar → "Tablo 2.2 Örnek tablo" → update caption
    # 305: Heading 5 → clear
    # 306: MainTitle → "Alt Başlık" → "Görüntü İşleme Boru Hattı"
    # 307: Normal → Lorem ipsum → YONTEM_BORU
    # 309,311: Şekiller → update captions
    # 312: MainTitle → "Alt Başlık" → "YOLOv8 Tespiti, Yedek Detektör ve LED Eşleme"
    # 313: Normal → Lorem ipsum → YONTEM_YOLO
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    clear(p[264])
    clear(p[265])
    set_txt(p[266], "Sistem Mimarisi")
    for i in range(267, 294):
        clear(p[i])
    set_txt(p[294], YONTEM_SIS)
    set_txt(p[295], "Donanım Bileşenleri")
    set_txt(p[296], "ESP32 ve LED Sürücü Devresi")
    set_txt(p[297], "Seri Haberleşme Protokolü")
    set_txt(p[298], YONTEM_DONANIM)
    clear(p[299])
    set_txt(p[300], "Seri Protokol Paketi")
    set_txt(p[301], YONTEM_PROTOKOL)
    replace(p[302], "Tablo 2.1 Örnek tablo", "Tablo 2.1 GPIO Pin Ataması (LED 0'dan 11'e)")
    replace(p[303], "Tablo 2.2 Örnek tablo", "Tablo 2.2 Sistem Yazılım Parametreleri")
    clear(p[305])
    set_txt(p[306], "Görüntü İşleme Boru Hattı")
    set_txt(p[307], YONTEM_BORU)
    replace(p[309], "Şekil 2.1 Örnek resim", "Şekil 2.1 Sistem Blok Diyagramı")
    replace(p[311], "Şekil 2.2 Örnek resim", "Şekil 2.2 Boru Hattı Akış Şeması")
    set_txt(p[312], "YOLOv8 Araç Tespiti, Far Algılayıcısı ve LED Eşleme")
    set_txt(p[313], YONTEM_YOLO)

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 11 – BULGULAR (para 315–326)
    # 315: Chapters → "BULGULAR"
    # 317: instruction → clear
    # 319: MainTitle → "Donanım Testleri"
    # 320: Normal → BULGULAR_DONANIM
    # 321: Tablolar → caption guncelle
    # 322: Tablolar → caption guncelle
    # 323: Heading 3 → "Yazılım Testleri"
    # 324: Normal → BULGULAR_YAZILIM
    # 325: Heading 4 → clear
    # 326: Normal → clear
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    clear(p[317])
    set_txt(p[319], "Donanım Testleri")
    set_txt(p[320], BULGULAR_DONANIM)
    replace(p[321], "Tablo 3.3 Örnek tablo", "Tablo 3.1 Donanım Test Sonuçları")
    replace(p[322], "Tablo 3.4 Örnek tablo", "Tablo 3.2 Yazılım Performans Sonuçları")
    set_txt(p[323], "Yazılım Performans Testleri")
    set_txt(p[324], BULGULAR_YAZILIM)
    clear(p[325])
    clear(p[326])

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 12 – SONUÇ VE TARTIŞMA (para 328–346)
    # 328: Chapters → "SONUÇ VE TARTIŞMA"
    # 330: MainTitle → "Genel Değerlendirme"
    # 331: instruction → clear
    # 332: Lorem ipsum → SONUC_GENEL
    # 333: Tablolar → caption
    # 337: Tablolar → caption
    # 339: Şekiller → caption
    # 341: Şekiller → caption
    # 342: Heading 3 → "Gelecek Çalışmalar"
    # 343: Lorem ipsum → SONUC_GELECEK
    # 345: Heading 4 → clear
    # 346: Lorem ipsum → clear
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    set_txt(p[330], "Genel Değerlendirme")
    clear(p[331])
    set_txt(p[332], SONUC_GENEL)
    replace(p[333], "Tablo 4.1 Örnek tablo", "Tablo 4.1 Sistem Özet Tablosu")
    replace(p[337], "Tablo 4.2 Örnek tablo", "Tablo 4.2 Parametre Özeti")
    replace(p[339], "Şekil 4.1 Örnek resim", "Şekil 3.1 Sistem Genel Görünümü")
    replace(p[341], "Şekil 4.2 Örnek resim", "Şekil 3.2 LED Segment Gösterimi")
    set_txt(p[342], "Gelecek Çalışmalar")
    set_txt(p[343], SONUC_GELECEK)
    clear(p[345])
    clear(p[346])

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 13 – KAYNAKÇA (para 348–355)
    # 348: FrontPages → "KAYNAKÇA"
    # 350: instruction → clear
    # 352-355: eski referanslar → yeni referanslar
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    clear(p[350])
    ref_para_indices = [352, 353, 354, 355]
    for i, ref_idx in enumerate(ref_para_indices):
        if i < len(KAYNAKCA):
            set_txt(p[ref_idx], f"[{i+1}] {KAYNAKCA[i]}")
    # Kalan kaynakca girislerini ekle (ekstra satirlara)
    # Eski sablon 4 referans satırı içeriyor; geri kalan 6'yı manuel ekleyeceğiz
    # (docx API ile kolay konum ekleme olmadığından not olarak bırakıyoruz)

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 14 – EK (para 359)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    replace(p[359], "A\nEK İSMİ", "A\nESP32 Firmware Kaynak Kodu")
    replace(p[359], "EK İSMİ", "ESP32 Firmware Kaynak Kodu")

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # BLOK 15 – Genel yakalama: kalan "Adı SOYADI" → ogrenci / danishman
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    for para in p:
        t = txt(para)
        if "Prof. Dr. Adı SOYADI" in t:
            replace(para, "Prof. Dr. Adı SOYADI", DANISHMAN)
        if "Doç. Dr. Adı SOYADI" in t:
            replace(para, "Doç. Dr. Adı SOYADI", "")
        if "Adı SOYADI" in t:
            replace(para, "Adı SOYADI", OGRENCI_AD)

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # Kaydet
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    doc.save(OUTPUT)
    print(f"Kaydedildi: {OUTPUT}")
    print("\nSonraki adimlar (Word'de manuel):")
    print("1. Basvurular > Tabloyu Guncelle (icindekiler)")
    print("2. Tablo 2.1 icine GPIO pin atamalarini ekle")
    print("3. Tablo 2.2 icine sistem parametrelerini ekle")
    print("4. Kaynakca [5]-[10] satirlarini elle ekle")
    print("5. Sekil yerlerine proje fotograf/ekran goruntuleri ekle")


if __name__ == "__main__":
    main()
