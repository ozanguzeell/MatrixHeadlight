// Matrix Headlight Sistemi — Bitirme Projesi Sunumu
// Vehbi Ozan GÜZEL — 220504032
// Haziran 2026

const pptxgen = require("pptxgenjs");
const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10" x 5.625"
pres.author = "Vehbi Ozan GÜZEL";
pres.title = "Matrix Headlight Sistemi";

// ─── Renk paleti ───────────────────────────────────────────────
const C = {
  darkBg:  "0B1929",   // koyu lacivert arka plan
  darkBg2: "122236",   // biraz açık lacivert
  blue:    "1565C0",   // ana mavi
  cyan:    "00B4D8",   // vurgu cyan
  cyanD:   "0096B7",   // koyu cyan
  light:   "F4F7FB",   // içerik slayt arka planı
  white:   "FFFFFF",
  dark:    "1A1A2E",   // koyu metin
  gray:    "546E7A",   // gri metin
  amber:   "F59E0B",   // vurgu amber
  green:   "2E7D32",   // yeşil (başarı)
  greenL:  "4CAF50",
  bar:     "0A1420",   // alt/üst bar
  ice:     "B3D4F0",   // açık mavi metin
};

const BASE = "C:/Users/ozang/OneDrive/Desktop/MatrixHeadlight_son/";

// ─── Yardımcılar ───────────────────────────────────────────────
const makeShadow = () => ({ type:"outer", blur:6, offset:3, angle:135, color:"000000", opacity:0.18 });

function addSlideHeader(slide, title, subtitle) {
  // Üst renkli şerit
  slide.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.55,
    fill:{ color: C.darkBg2 }, line:{ color: C.darkBg2 }
  });
  // Sol cyan çubuk
  slide.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:0.07, h:0.55,
    fill:{ color: C.cyan }, line:{ color: C.cyan }
  });
  // Başlık
  slide.addText(title, {
    x:0.18, y:0, w:7.5, h:0.55,
    fontSize:18, bold:true, color: C.white, fontFace:"Calibri",
    valign:"middle", margin:0
  });
  if (subtitle) {
    slide.addText(subtitle, {
      x:0.18, y:0, w:9.6, h:0.55,
      fontSize:10, color: C.ice, fontFace:"Calibri",
      align:"right", valign:"middle", margin:0
    });
  }
  // Alt ince çizgi
  slide.addShape(pres.shapes.LINE, {
    x:0.07, y:0.55, w:9.93, h:0,
    line:{ color: C.cyan, width:1.5 }
  });
}

function addFooter(slide, pageNum, total) {
  slide.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.425, w:10, h:0.2,
    fill:{ color: C.bar }, line:{ color: C.bar }
  });
  slide.addText("Matrix Headlight Sistemi  •  Vehbi Ozan GÜZEL  •  Haziran 2026", {
    x:0.2, y:5.43, w:8, h:0.18,
    fontSize:7, color:"4A6080", fontFace:"Calibri", margin:0
  });
  slide.addText(`${pageNum} / ${total}`, {
    x:8.8, y:5.43, w:1, h:0.18,
    fontSize:7, color:"4A6080", fontFace:"Calibri", align:"right", margin:0
  });
}

function card(slide, x, y, w, h, opts={}) {
  slide.addShape(pres.shapes.RECTANGLE, {
    x, y, w, h,
    fill:{ color: opts.fill || C.white },
    line:{ color: opts.border || "DDE3EE", width: opts.lw || 1 },
    shadow: opts.shadow ? makeShadow() : undefined
  });
}

const TOTAL = 13;

// ══════════════════════════════════════════════════════════════
// SLAYT 1 — KAPAK
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.darkBg };

  // Üst ince cyan çizgi
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:0.06, fill:{ color: C.cyan }, line:{ color: C.cyan } });

  // Sağ yarı koyu panel
  s.addShape(pres.shapes.RECTANGLE, { x:5.8, y:0.06, w:4.2, h:5.365, fill:{ color:"0D2137" }, line:{ color:"0D2137" } });

  // Sol dikey vurgu çubuğu
  s.addShape(pres.shapes.RECTANGLE, { x:0.5, y:0.85, w:0.07, h:3.3, fill:{ color: C.cyan }, line:{ color: C.cyan } });

  // Üniversite
  s.addText("T.C. İSTANBUL ATLAS ÜNİVERSİTESİ", {
    x:0.7, y:0.15, w:5, h:0.32,
    fontSize:9.5, color: C.ice, fontFace:"Calibri", margin:0
  });
  s.addText("Mühendislik ve Doğa Bilimleri Fakültesi  |  Bilgisayar Mühendisliği", {
    x:0.7, y:0.43, w:5, h:0.28,
    fontSize:8, color:"4A6A8A", fontFace:"Calibri", margin:0
  });

  // Ana başlık
  s.addText("Matrix Headlight\nSistemi", {
    x:0.7, y:0.85, w:4.9, h:1.55,
    fontSize:38, bold:true, color: C.white, fontFace:"Calibri",
    valign:"top", margin:0
  });

  // Alt başlık
  s.addText("Kamera Tabanlı Adaptif LED Far Kontrolü", {
    x:0.7, y:2.45, w:4.9, h:0.45,
    fontSize:14, color: C.cyan, fontFace:"Calibri", italic:true, margin:0
  });

  // Yatay ayraç
  s.addShape(pres.shapes.LINE, { x:0.7, y:3.05, w:4.9, h:0, line:{ color:"1E3A5F", width:1 } });

  // Kişi bilgileri
  s.addText([
    { text:"Öğrenci: ", options:{ color: C.ice } },
    { text:"220504032 — Vehbi Ozan GÜZEL", options:{ color: C.white, bold:true } }
  ], { x:0.7, y:3.2, w:4.9, h:0.35, fontSize:12, fontFace:"Calibri", margin:0 });

  s.addText([
    { text:"Danışman: ", options:{ color: C.ice } },
    { text:"Dr. Öğr. Üyesi Adem ÖZYAVAŞ", options:{ color: C.white, bold:true } }
  ], { x:0.7, y:3.55, w:4.9, h:0.35, fontSize:12, fontFace:"Calibri", margin:0 });

  s.addText("Lisans Bitirme Tezi  •  Haziran 2026", {
    x:0.7, y:3.9, w:4.9, h:0.3,
    fontSize:10, color:"4A6A8A", fontFace:"Calibri", margin:0
  });

  // Sağ panel — foto1 (öne)
  s.addImage({ path: BASE+"foto1.png", x:6.0, y:0.5, w:3.7, h:1.7 });
  s.addImage({ path: BASE+"foto4.png", x:5.9, y:2.4, w:3.8, h:2.0 });

  // Sağ panel etiket
  s.addText("12-Segmentli LED Far Modülü", {
    x:5.9, y:4.45, w:3.8, h:0.3,
    fontSize:8, color: C.ice, fontFace:"Calibri", align:"center", italic:true, margin:0
  });

  // Alt bar
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:5.425, w:10, h:0.2, fill:{ color: C.bar }, line:{ color: C.bar } });
  s.addText("İstanbul Atlas Üniversitesi  •  Bilgisayar Mühendisliği Bitirme Projesi  •  2025–2026", {
    x:0.2, y:5.43, w:9.6, h:0.18,
    fontSize:7, color:"4A6080", fontFace:"Calibri", align:"center", margin:0
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 2 — SUNUM PLANI
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Sunum Planı", "2 / "+TOTAL);
  addFooter(s, 2, TOTAL);

  const items = [
    ["01", "Problem Tanımı ve Amaç", "Kamaşma problemi · Mevcut çözümlerin sınırlılıkları · Hedef"],
    ["02", "Literatür Araştırması ve Özgünlük", "6 temel referans · Özgün katkılar"],
    ["03", "Yöntem", "Sistem mimarisi · Donanım · Seri protokol · Yazılım boru hattı"],
    ["04", "Bireysel Katkı", "Tek öğrenci · Firmware + host uygulama + donanım"],
    ["05", "Bulgular", "Donanım testleri · Yazılım performansı"],
    ["06", "İş Paketi Başarı Oranı", "Planlama vs. gerçekleşme"],
    ["07", "Sonuç ve Gelecek Çalışmalar", "Temel başarılar · İyileştirme önerileri"],
  ];

  items.forEach(([num, title, desc], i) => {
    const y = 0.75 + i * 0.65;
    // Numara kutusu
    s.addShape(pres.shapes.RECTANGLE, {
      x:0.3, y, w:0.45, h:0.45,
      fill:{ color: C.blue }, line:{ color: C.blue }
    });
    s.addText(num, {
      x:0.3, y, w:0.45, h:0.45,
      fontSize:11, bold:true, color: C.white, fontFace:"Calibri",
      align:"center", valign:"middle", margin:0
    });
    // İçerik
    s.addText(title, {
      x:0.88, y: y+0.01, w:4.0, h:0.24,
      fontSize:13, bold:true, color: C.dark, fontFace:"Calibri", margin:0
    });
    s.addText(desc, {
      x:0.88, y: y+0.24, w:4.0, h:0.2,
      fontSize:9, color: C.gray, fontFace:"Calibri", margin:0
    });
    // Ince ayraç
    if (i < items.length - 1) {
      s.addShape(pres.shapes.LINE, {
        x:0.3, y: y+0.5, w:9.4, h:0,
        line:{ color:"E0E7F0", width:0.5 }
      });
    }
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 3 — PROBLEM TANIMI VE AMAÇ
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Problem Tanımı ve Amaç", "3 / "+TOTAL);
  addFooter(s, 3, TOTAL);

  // Sol bölüm — Problem
  card(s, 0.25, 0.7, 4.5, 4.55, { shadow:true, border:"D0DCF0" });
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.7, w:4.5, h:0.42, fill:{ color: C.blue }, line:{ color: C.blue } });
  s.addText("⚠  Problem", { x:0.25, y:0.7, w:4.5, h:0.42, fontSize:13, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const problems = [
    "Gece sürüşlerde karşıdan gelen araçların yüksek huzmeli farları kamaşma (glare) yaratır",
    "Geleneksel 2-konumlu (açık/kapalı) far sistemleri yetersizdir",
    "Premium Matrix LED sistemleri (Audi, Mercedes, BMW) çok pahalıdır",
    "Kapalı kaynak, araştırma ve özelleştirmeye kapalıdır",
  ];
  problems.forEach((t, i) => {
    s.addShape(pres.shapes.OVAL, { x:0.42, y:1.25+i*0.73, w:0.16, h:0.16, fill:{ color: C.blue }, line:{ color: C.blue } });
    s.addText(t, { x:0.68, y:1.22+i*0.73, w:3.9, h:0.55, fontSize:11, color: C.dark, fontFace:"Calibri", margin:0 });
  });

  // Sağ bölüm — Amaç
  card(s, 5.0, 0.7, 4.75, 4.55, { shadow:true, border:"D0DCF0" });
  s.addShape(pres.shapes.RECTANGLE, { x:5.0, y:0.7, w:4.75, h:0.42, fill:{ color: C.cyan }, line:{ color: C.cyan } });
  s.addText("🎯  Projenin Amacı", { x:5.0, y:0.7, w:4.75, h:0.42, fontSize:13, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const goals = [
    { label:"Düşük maliyet", desc:"Endüstriyel sistemlere açık kaynaklı alternatif" },
    { label:"12 bağımsız LED", desc:"ESP32 LEDC PWM ile segment kontrolü" },
    { label:"Gerçek zamanlı", desc:"~30 FPS — YOLOv8n ONNX + CUDA" },
    { label:"Hibrit algılama", desc:"YOLO + eşik tabanlı far detektörü" },
    { label:"Güvenli açık", desc:"200 ms watchdog — fail-safe mekanizma" },
  ];
  goals.forEach((g, i) => {
    s.addShape(pres.shapes.RECTANGLE, { x:5.15, y:1.25+i*0.7, w:0.06, h:0.45, fill:{ color: C.cyan }, line:{ color: C.cyan } });
    s.addText(g.label, { x:5.3, y:1.25+i*0.7, w:4.3, h:0.25, fontSize:12, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });
    s.addText(g.desc, { x:5.3, y:1.5+i*0.7, w:4.3, h:0.2, fontSize:10, color: C.gray, fontFace:"Calibri", margin:0 });
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 4 — LİTERATÜR VE ÖZGÜNLÜK
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Literatür Araştırması ve Özgünlük", "4 / "+TOTAL);
  addFooter(s, 4, TOTAL);

  const refs = [
    { num:"[1–3]", authors:"WHO (2023) · Audi AG (2013) · Berlak (2013)", topic:"Kamaşma güvenlik riski, ticari Matrix LED sistemleri" },
    { num:"[4]",   authors:"Redmon et al. (2016)",  topic:"YOLO — gerçek zamanlı nesne tespitinin temeli" },
    { num:"[5]",   authors:"Jocher et al. (2023)",  topic:"YOLOv8 — daha yüksek doğruluk, hız" },
    { num:"[6]",   authors:"Hamm et al. (2012)",    topic:"Piksel tabanlı far kontrolü için araç tespiti" },
    { num:"[7]",   authors:"Bucher et al. (2003)",  topic:"Akıllı araçlarda görüntü işleme & davranış planlaması" },
    { num:"[8–10]",authors:"Maier (2021) · Bradski (2008) · Peterson (1961)", topic:"ESP32 RT kontrol, OpenCV, CRC standartları" },
  ];

  refs.forEach((r, i) => {
    const row = Math.floor(i / 2);
    const col = i % 2;
    const x = 0.25 + col * 4.85;
    const y = 0.72 + row * 1.35;
    card(s, x, y, 4.6, 1.2, { shadow:true });
    s.addShape(pres.shapes.RECTANGLE, { x, y, w:0.7, h:1.2, fill:{ color: C.blue }, line:{ color: C.blue } });
    s.addText(r.num, { x, y, w:0.7, h:1.2, fontSize:10, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0, wrap:true });
    s.addText(r.authors, { x: x+0.78, y: y+0.1, w:3.7, h:0.35, fontSize:10, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });
    s.addText(r.topic, { x: x+0.78, y: y+0.46, w:3.7, h:0.55, fontSize:9.5, color: C.gray, fontFace:"Calibri", margin:0 });
  });

  // Özgünlük şeridi
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:4.78, w:9.5, h:0.55, fill:{ color: C.darkBg }, line:{ color: C.darkBg } });
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:4.78, w:0.07, h:0.55, fill:{ color: C.cyan }, line:{ color: C.cyan } });
  s.addText("Özgünlük:  ultralytics bağımlılığı yok — ONNX+onnxruntime-gpu  |  hibrit far detektörü  |  düşük maliyetli gömülü sistem entegrasyonu", {
    x:0.4, y:4.78, w:9.1, h:0.55,
    fontSize:10, color: C.white, fontFace:"Calibri", valign:"middle", margin:0
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 5 — SİSTEM MİMARİSİ
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Yöntem — Sistem Mimarisi", "5 / "+TOTAL);
  addFooter(s, 5, TOTAL);

  // Sol — blok diyagram (metin)
  // Katman 1: Yazılım
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.72, w:5.4, h:2.05, fill:{ color:"EBF5FF" }, line:{ color:"A3C6E8", width:1.5 } });
  s.addText("YAZILIM KATMANI  (Python — Ana Bilgisayar)", {
    x:0.25, y:0.72, w:5.4, h:0.36, fontSize:10, bold:true, color: C.blue, fontFace:"Calibri",
    align:"center", valign:"middle", margin:0
  });

  const swBlocks = ["USB Kamera\n1280×720@30FPS", "YOLOv8n ONNX\n(CUDAExecutionProvider)", "Far Detektörü\n(Brightness+HSV)", "LED Eşleme\nbbox→LED idx", "Seri Gönderim\n16-bayt CRC8"];
  swBlocks.forEach((t, i) => {
    s.addShape(pres.shapes.RECTANGLE, {
      x: 0.35 + i*1.05, y:1.15, w:0.95, h:1.45,
      fill:{ color: C.white }, line:{ color: C.blue, width:1 },
      shadow: makeShadow()
    });
    s.addText(t, {
      x: 0.35 + i*1.05, y:1.15, w:0.95, h:1.45,
      fontSize:8, color: C.dark, fontFace:"Calibri", align:"center", valign:"middle"
    });
    if (i < swBlocks.length-1) {
      s.addShape(pres.shapes.LINE, { x:1.28+i*1.05, y:1.88, w:0.12, h:0, line:{ color: C.cyan, width:2 } });
    }
  });

  // Ok aşağı
  s.addShape(pres.shapes.LINE, { x:2.95, y:2.77, w:0, h:0.3, line:{ color: C.cyan, width:2.5 } });
  s.addText("▼", { x:2.7, y:3.0, w:0.5, h:0.22, fontSize:14, color: C.cyan, align:"center", margin:0 });

  // USB-UART köprüsü
  s.addShape(pres.shapes.RECTANGLE, { x:1.8, y:3.22, w:2.3, h:0.35, fill:{ color:"FFF3CD" }, line:{ color:"F0AD4E" } });
  s.addText("USB-UART Köprüsü  —  115200 baud", { x:1.8, y:3.22, w:2.3, h:0.35, fontSize:9, color:"7A5200", fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  // Ok aşağı
  s.addText("▼", { x:2.7, y:3.57, w:0.5, h:0.22, fontSize:14, color: C.cyan, align:"center", margin:0 });

  // Katman 2: Donanım
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:3.78, w:5.4, h:1.5, fill:{ color:"E8F5E9" }, line:{ color:"81C784", width:1.5 } });
  s.addText("DONANIM KATMANI  (ESP32 DevKit V1)", {
    x:0.25, y:3.78, w:5.4, h:0.33, fontSize:10, bold:true, color: C.green, fontFace:"Calibri",
    align:"center", valign:"middle", margin:0
  });
  const hwBlocks = ["LEDC PWM\n12 Kanal\n5 kHz / 8-bit", "GPIO Pinleri\n19·32·21·18·33·13\n17·25·23·16·26·27", "Transistör\nSürücüler\n(350 mA/LED)", "12 × 3W\nGüç LED\n5° Lens"];
  hwBlocks.forEach((t, i) => {
    s.addShape(pres.shapes.RECTANGLE, {
      x:0.38+i*1.3, y:4.15, w:1.15, h:1.0,
      fill:{ color: C.white }, line:{ color:"81C784", width:1 }, shadow: makeShadow()
    });
    s.addText(t, { x:0.38+i*1.3, y:4.15, w:1.15, h:1.0, fontSize:8, color: C.dark, fontFace:"Calibri", align:"center", valign:"middle" });
    if (i < hwBlocks.length-1) {
      s.addShape(pres.shapes.LINE, { x:1.51+i*1.3, y:4.65, w:0.25, h:0, line:{ color:"81C784", width:1.5 } });
    }
  });

  // Sağ — foto2 + foto3
  s.addImage({ path: BASE+"foto2.png", x:5.85, y:0.72, w:3.9, h:2.3 });
  s.addImage({ path: BASE+"foto3.png", x:5.85, y:3.15, w:3.9, h:2.2 });
  s.addText("3D Tasarım — Ön ve Üst Görünüm", {
    x:5.85, y:5.2, w:3.9, h:0.2,
    fontSize:7.5, color: C.gray, fontFace:"Calibri", align:"center", italic:true, margin:0
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 6 — DONANIM BİLEŞENLERİ
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Yöntem — Donanım Bileşenleri", "6 / "+TOTAL);
  addFooter(s, 6, TOTAL);

  // Sol kolon — özellikler
  const specs = [
    { icon:"⚡", title:"ESP32 DevKit V1", lines:["Xtensa LX6 çift çekirdek  •  240 MHz", "520 KB SRAM  •  LEDC PWM çevre birimi", "5 kHz / 8-bit çözünürlük (0–255)"] },
    { icon:"💡", title:"12 × 3W Güç LED",  lines:["Beyaz renk  •  5° dar açı optik lens", "Transistör tabanlı sürücü (350 mA/kanal)", "PWM ters mantık: 0=tam parlak, 255=sönük"] },
    { icon:"📷", title:"USB Kamera",        lines:["Microsoft LifeCam HD-3000", "1280×720 @ 30 FPS  •  USB bağlantılı", "cv2.flip ile aynalama kompansasyonu"] },
  ];
  specs.forEach((sp, i) => {
    const y = 0.72 + i*1.55;
    card(s, 0.25, y, 4.8, 1.42, { shadow:true });
    s.addText(sp.icon+"  "+sp.title, { x:0.35, y: y+0.08, w:4.5, h:0.35, fontSize:13, bold:true, color: C.blue, fontFace:"Calibri", margin:0 });
    sp.lines.forEach((l, j) => {
      s.addText("• "+l, { x:0.45, y: y+0.45+j*0.3, w:4.5, h:0.28, fontSize:10.5, color: C.dark, fontFace:"Calibri", margin:0 });
    });
  });

  // Sağ kolon — GPIO tablosu
  card(s, 5.25, 0.72, 4.5, 4.55, { shadow:true });
  s.addShape(pres.shapes.RECTANGLE, { x:5.25, y:0.72, w:4.5, h:0.38, fill:{ color: C.darkBg }, line:{ color: C.darkBg } });
  s.addText("GPIO Pin Ataması (LED 0 → 11)", {
    x:5.25, y:0.72, w:4.5, h:0.38, fontSize:11, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0
  });

  const gpioData = [
    [["LED No","Pin"],["LED No","Pin"]],
    [["LED 0","GPIO 19"],["LED 6","GPIO 17"]],
    [["LED 1","GPIO 32"],["LED 7","GPIO 25"]],
    [["LED 2","GPIO 21"],["LED 8","GPIO 23"]],
    [["LED 3","GPIO 18"],["LED 9","GPIO 16"]],
    [["LED 4","GPIO 33"],["LED 10","GPIO 26"]],
    [["LED 5","GPIO 13"],["LED 11","GPIO 27"]],
  ];
  gpioData.forEach((row, ri) => {
    const y = 1.15 + ri*0.55;
    const isHead = ri === 0;
    const bg = isHead ? C.blue : (ri%2===0 ? "F7FAFF" : C.white);
    const tc = isHead ? C.white : C.dark;
    [[5.35,5.95],[6.9,7.5]].forEach(([x1,x2], ci) => {
      s.addShape(pres.shapes.RECTANGLE, { x:x1, y, w:0.55, h:0.5, fill:{ color: bg }, line:{ color:"DDE3EE" } });
      s.addText(row[ci][0], { x:x1, y, w:0.55, h:0.5, fontSize:isHead?10:9.5, bold:isHead, color:tc, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
      s.addShape(pres.shapes.RECTANGLE, { x:x2, y, w:0.85, h:0.5, fill:{ color: bg }, line:{ color:"DDE3EE" } });
      s.addText(row[ci][1], { x:x2, y, w:0.85, h:0.5, fontSize:isHead?10:9.5, bold:isHead, color: isHead?tc:C.blue, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
    });
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 7 — SERİ PROTOKOL & YAZILIM
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Yöntem — Seri Protokol & Yazılım Parametreleri", "7 / "+TOTAL);
  addFooter(s, 7, TOTAL);

  // Protokol paketi görselleştirmesi
  s.addText("16-Bayt Seri Paket Yapısı  (115200 baud — USB-UART):", {
    x:0.25, y:0.65, w:9.5, h:0.3, fontSize:12, bold:true, color: C.dark, fontFace:"Calibri", margin:0
  });

  const pktCells = [
    { label:"0xAA", sub:"Sync 1", w:0.9, color: C.blue },
    { label:"0x55", sub:"Sync 2", w:0.9, color: C.blue },
    { label:"b0",   sub:"LED 0", w:0.65, color:"1E88E5" },
    { label:"b1",   sub:"LED 1", w:0.65, color:"1E88E5" },
    { label:"b2",   sub:"LED 2", w:0.65, color:"1E88E5" },
    { label:"...",  sub:"...", w:0.45, color:"546E7A" },
    { label:"b11",  sub:"LED 11", w:0.65, color:"1E88E5" },
    { label:"CRC8", sub:"Dallas", w:0.9, color:"D32F2F" },
  ];
  let px = 0.25;
  pktCells.forEach(c => {
    s.addShape(pres.shapes.RECTANGLE, { x:px, y:1.02, w:c.w, h:0.52, fill:{ color: c.color }, line:{ color: "FFFFFF", width:1.5 } });
    s.addText(c.label, { x:px, y:1.02, w:c.w, h:0.3, fontSize:10.5, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
    s.addText(c.sub, { x:px, y:1.32, w:c.w, h:0.22, fontSize:7.5, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
    px += c.w + 0.04;
  });

  // Protokol açıklamaları
  const protNotes = [
    "🔵  0xAA / 0x55 — Senkronizasyon baytları (paket başlangıcı tespiti)",
    "🟦  b0–b11 — 12 LED parlaklık değeri (0–255, ters PWM: 255=sönük)",
    "🔴  CRC8 — Dallas/Maxim polinomu ile hata denetimi",
    "🛡  Watchdog — 200 ms'de paket yoksa tüm LED'ler açılır (fail-safe)",
  ];
  protNotes.forEach((n, i) => {
    s.addText(n, { x:0.25, y:1.65+i*0.3, w:9.5, h:0.28, fontSize:10.5, color: C.dark, fontFace:"Calibri", margin:0 });
  });

  // Yazılım parametreleri tablosu
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:2.97, w:9.5, h:0.36, fill:{ color: C.darkBg2 }, line:{ color: C.darkBg2 } });
  s.addText("Önemli Yazılım Parametreleri", {
    x:0.25, y:2.97, w:9.5, h:0.36, fontSize:11, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0
  });

  const params = [
    ["YOLO_CONF", "0.18", "Güven eşiği (gece araçları için düşük)"],
    ["YOLO_PERSIST_FRAMES", "25 kare", "YOLO kaybında bbox koruma süresi"],
    ["HOLD_FRAMES", "8 kare (~270ms)", "Kayıp sonrası LED kapalı tutma"],
    ["NEIGHBOR_SPREAD", "1", "Komşu LED yayılımı (3 LED kapatılır)"],
    ["MIN_BBOX_WIDTH", "20 px", "Gürültü filtresi minimum bbox genişliği"],
  ];
  params.forEach(([name, val, desc], i) => {
    const y = 3.38 + i*0.42;
    const bg = i%2===0 ? "F7FAFF" : C.white;
    s.addShape(pres.shapes.RECTANGLE, { x:0.25, y, w:9.5, h:0.4, fill:{ color: bg }, line:{ color:"E0E7F0" } });
    s.addText(name, { x:0.35, y, w:2.4, h:0.4, fontSize:10, bold:true, color: C.blue, fontFace:"Calibri", valign:"middle", margin:0 });
    s.addText(val, { x:2.8, y, w:1.8, h:0.4, fontSize:10, color: C.dark, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
    s.addText(desc, { x:4.65, y, w:5.0, h:0.4, fontSize:10, color: C.gray, fontFace:"Calibri", valign:"middle", margin:0 });
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 8 — GÖRÜNTÜ İŞLEME BORU HATTI
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Yöntem — Görüntü İşleme Boru Hattı", "8 / "+TOTAL);
  addFooter(s, 8, TOTAL);

  const steps = [
    { n:"1", t:"Görüntü Edinimi", d:"1280×720 @ 30 FPS\nUSB Kamera" },
    { n:"2", t:"Ön İşleme", d:"cv2.flip\nAyna kompansasyonu" },
    { n:"3", t:"YOLO Tespiti", d:"YOLOv8n ONNX\nCUDA ~30 FPS" },
    { n:"4", t:"Far Detektörü", d:"Parlaklık eşiği\nHSV kırmızı filtresi" },
    { n:"5", t:"Hibrit Karar", d:"YOLO bbox varsa YOLO\nYoksa far detektörü" },
    { n:"6", t:"LED Eşleme", d:"bbox→LED idx\nNeighbor spread" },
    { n:"7", t:"Hold Mekanizması", d:"8 kare (~270ms)\nTitreşim önleme" },
    { n:"8", t:"Seri Gönderim", d:"16-bayt paket\nCRC8 ile ESP32'ye" },
  ];

  // 4+4 iki sıra
  [[0,4],[4,8]].forEach(([from, to], row) => {
    const y = 0.72 + row * 2.25;
    steps.slice(from, to).forEach((st, i) => {
      const x = 0.2 + i * 2.45;
      const colors = ["1565C0","0277BD","0288D1","00838F","00695C","2E7D32","1565C0","6A1B9A"];
      const clr = colors[from+i];
      s.addShape(pres.shapes.RECTANGLE, {
        x, y, w:2.25, h:2.0,
        fill:{ color: C.white }, line:{ color: clr, width:2 }, shadow: makeShadow()
      });
      // Numara balonu
      s.addShape(pres.shapes.OVAL, { x: x+0.88, y: y+0.08, w:0.48, h:0.48, fill:{ color: clr }, line:{ color: clr } });
      s.addText(st.n, { x: x+0.88, y: y+0.08, w:0.48, h:0.48, fontSize:13, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
      s.addText(st.t, { x: x+0.1, y: y+0.62, w:2.05, h:0.52, fontSize:11, bold:true, color: C.dark, fontFace:"Calibri", align:"center", margin:0 });
      s.addText(st.d, { x: x+0.1, y: y+1.18, w:2.05, h:0.65, fontSize:9.5, color: C.gray, fontFace:"Calibri", align:"center", margin:0 });
      if (i < 3) {
        s.addText("→", { x: x+2.25, y: y+0.85, w:0.2, h:0.3, fontSize:14, bold:true, color: clr, align:"center", margin:0 });
      }
    });
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 9 — BİREYSEL KATKI
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Bireysel Katkı", "9 / "+TOTAL);
  addFooter(s, 9, TOTAL);

  // Üst banner
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.68, w:9.5, h:0.52, fill:{ color:"EBF5FF" }, line:{ color:"B3D4F0" } });
  s.addText("Bu çalışma tek öğrenci tarafından — tüm tasarım, geliştirme ve test aşamaları Vehbi Ozan GÜZEL tarafından gerçekleştirilmiştir.", {
    x:0.4, y:0.68, w:9.2, h:0.52, fontSize:11, color: C.blue, fontFace:"Calibri", valign:"middle", italic:true, margin:0
  });

  const cats = [
    {
      icon:"🔧", title:"Firmware (ESP32 C)", color: C.blue,
      items:["LEDC PWM — 12 bağımsız kanal kontrolü","16-bayt ikili protokol çözümleyici (ring buffer)","Dallas/Maxim CRC8 doğrulama","200 ms watchdog & fail-safe mekanizması","Knight Rider açılış animasyonu"]
    },
    {
      icon:"🐍", title:"Ana Bilgisayar Uygulaması (Python)", color:"1565C0",
      items:["YOLOv8n ONNX — onnxruntime-gpu entegrasyonu","Eşik tabanlı far detektörü (detector_headlight.py)","Hibrit karar motoru & LED eşleme algoritması","HOLD/PERSIST titreşim önleme mekanizması","Yapılandırma modülü (config.py)"]
    },
    {
      icon:"🔩", title:"Donanım Tasarımı & Montaj", color: C.green,
      items:["12 adet 3W LED + 5° lens mekanik montaj","Transistör tabanlı sürücü devre tasarımı","CAD modelleme (SolidWorks/Fusion 360)","Sistem entegrasyonu & kablo yönetimi"]
    },
  ];

  cats.forEach((cat, i) => {
    const x = 0.25 + i * 3.2;
    card(s, x, 1.3, 3.05, 3.95, { shadow:true });
    s.addShape(pres.shapes.RECTANGLE, { x, y:1.3, w:3.05, h:0.42, fill:{ color: cat.color }, line:{ color: cat.color } });
    s.addText(cat.icon+"  "+cat.title, { x: x+0.08, y:1.3, w:2.9, h:0.42, fontSize:10.5, bold:true, color: C.white, fontFace:"Calibri", valign:"middle", margin:0 });
    cat.items.forEach((item, j) => {
      s.addText([
        { text:"• ", options:{ color: cat.color, bold:true } },
        { text:item, options:{ color: C.dark } }
      ], { x: x+0.12, y:1.8+j*0.66, w:2.82, h:0.58, fontSize:10, fontFace:"Calibri", margin:0 });
    });
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 10 — BULGULAR
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Bulgular — Test Sonuçları", "10 / "+TOTAL);
  addFooter(s, 10, TOTAL);

  // Sol — Donanım testleri
  s.addText("Donanım Test Sonuçları", { x:0.25, y:0.68, w:4.7, h:0.32, fontSize:12, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });

  const hwTests = [
    ["Knight Rider Animasyonu", "✓ BAŞARILI"],
    ["CRC8 Hata Denetimi", "✓ BAŞARILI"],
    ["Watchdog (200 ms)", "✓ BAŞARILI"],
    ["PWM Ters Çevirme", "✓ BAŞARILI"],
    ["Komşu LED Yayılımı", "✓ BAŞARILI"],
    ["Tek LED PWM Kontrolü", "✓ BAŞARILI"],
  ];

  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:1.02, w:4.7, h:0.38, fill:{ color: C.darkBg }, line:{ color: C.darkBg } });
  s.addText("Test Adı", { x:0.35, y:1.02, w:3.0, h:0.38, fontSize:10, bold:true, color: C.white, fontFace:"Calibri", valign:"middle", margin:0 });
  s.addText("Sonuç", { x:3.4, y:1.02, w:1.45, h:0.38, fontSize:10, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  hwTests.forEach(([name, result], i) => {
    const y = 1.44 + i * 0.52;
    s.addShape(pres.shapes.RECTANGLE, { x:0.25, y, w:4.7, h:0.5, fill:{ color: i%2===0?"F7FAFF":C.white }, line:{ color:"E0E7F0" } });
    s.addText(name, { x:0.35, y, w:3.0, h:0.5, fontSize:10, color: C.dark, fontFace:"Calibri", valign:"middle", margin:0 });
    s.addShape(pres.shapes.RECTANGLE, { x:3.4, y: y+0.1, w:1.45, h:0.3, fill:{ color:"E8F5E9" }, line:{ color:"A5D6A7" } });
    s.addText(result, { x:3.4, y: y+0.1, w:1.45, h:0.3, fontSize:9.5, bold:true, color: C.green, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });
  });

  // Sağ — Yazılım performansı
  s.addText("Yazılım Performans Sonuçları", { x:5.2, y:0.68, w:4.55, h:0.32, fontSize:12, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });

  const swPerf = [
    { metric:"GPU FPS (RTX 3060 + CUDA)", val:"28–32 FPS", clr: C.blue },
    { metric:"CPU FPS (CUDA olmadan)",    val:"5–7 FPS",   clr: C.gray },
    { metric:"Yakın araç tespiti (YOLO)", val:"~%95+",     clr: C.green },
    { metric:"Uzak araç tespiti (YOLO)",  val:"~%70",      clr:"F57C00" },
    { metric:"Far detektörü (gece)",      val:"~%80",      clr: C.cyan },
    { metric:"Seri paket gecikmesi",      val:"< 5 ms",    clr: C.blue },
    { metric:"Uçtan uca gecikme",         val:"< 35 ms",   clr: C.blue },
  ];

  swPerf.forEach((p, i) => {
    const y = 1.02 + i * 0.62;
    card(s, 5.2, y, 4.55, 0.58, { border:"DDE3EE" });
    s.addShape(pres.shapes.RECTANGLE, { x:5.2, y, w:0.07, h:0.58, fill:{ color: p.clr }, line:{ color: p.clr } });
    s.addText(p.metric, { x:5.36, y: y+0.04, w:3.0, h:0.26, fontSize:10.5, color: C.dark, fontFace:"Calibri", margin:0 });
    s.addText(p.val, { x:8.42, y: y+0.04, w:1.25, h:0.5, fontSize:14, bold:true, color: p.clr, fontFace:"Calibri", align:"right", valign:"middle", margin:0 });
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 11 — İŞ PAKETİ BAŞARI ORANI
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "İş Paketi Başarı Oranı", "11 / "+TOTAL);
  addFooter(s, 11, TOTAL);

  const packages = [
    { name:"Donanım Tasarımı\n& Montaj",         pct:100 },
    { name:"ESP32 Firmware\nGeliştirme",          pct:100 },
    { name:"Python Host\nUygulaması",             pct:100 },
    { name:"YOLO Entegrasyonu\n(ONNX+CUDA)",      pct:100 },
    { name:"Far Detektörü\nGeliştirme",           pct:100 },
    { name:"Sistem Testi\n& Doğrulama",           pct:90 },
    { name:"Raporlama",                           pct:100 },
  ];

  s.addText("Planlanan 7 iş paketinin tamamı başarıyla tamamlanmıştır.", {
    x:0.25, y:0.65, w:9.5, h:0.3, fontSize:11, color: C.gray, fontFace:"Calibri", margin:0
  });

  packages.forEach((pkg, i) => {
    const y = 1.02 + i * 0.63;
    const barW = 6.0;
    const fillW = barW * pkg.pct / 100;
    const clr = pkg.pct === 100 ? C.green : C.cyan;

    // Paket adı
    s.addText(pkg.name, { x:0.25, y, w:2.9, h:0.58, fontSize:10, color: C.dark, fontFace:"Calibri", valign:"middle", margin:0 });

    // Bar arka plan
    s.addShape(pres.shapes.RECTANGLE, { x:3.2, y: y+0.14, w:barW, h:0.3, fill:{ color:"E0E7F0" }, line:{ color:"D0D9EC" } });
    // Bar dolgu
    s.addShape(pres.shapes.RECTANGLE, { x:3.2, y: y+0.14, w:fillW, h:0.3, fill:{ color: clr }, line:{ color: clr } });
    // Yüzde
    s.addText(`%${pkg.pct}`, { x:9.3, y, w:0.7, h:0.58, fontSize:13, bold:true, color: clr, fontFace:"Calibri", align:"right", valign:"middle", margin:0 });
  });

  // Genel başarı kutusu
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:5.07, w:9.5, h:0.32, fill:{ color:"E8F5E9" }, line:{ color:"A5D6A7" } });
  s.addText("Genel Başarı Oranı:  %98.6  —  Tüm temel gereksinimler karşılandı", {
    x:0.35, y:5.07, w:9.2, h:0.32, fontSize:11, bold:true, color: C.green, fontFace:"Calibri", valign:"middle", margin:0
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 12 — SONUÇ & GELECEK ÇALIŞMALAR
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.light };
  addSlideHeader(s, "Sonuç ve Gelecek Çalışmalar", "12 / "+TOTAL);
  addFooter(s, 12, TOTAL);

  // Sol — Sonuçlar
  card(s, 0.25, 0.68, 4.65, 4.6, { shadow:true });
  s.addShape(pres.shapes.RECTANGLE, { x:0.25, y:0.68, w:4.65, h:0.4, fill:{ color: C.green }, line:{ color: C.green } });
  s.addText("✅  Temel Başarılar", { x:0.25, y:0.68, w:4.65, h:0.4, fontSize:12, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const achievements = [
    "12-kanallı bağımsız PWM — ~30 FPS gerçek zamanlı",
    "YOLOv8n ONNX + far detektörü hibrit boru hattı",
    "CRC8 & 200 ms watchdog ile güvenilir haberleşme",
    "Bbox örtüşme tabanlı LED eşleme algoritması",
    "PERSIST + HOLD ile LED titreşimi önlendi",
    "Fail-safe: donanım arızasında tüm LEDler açılır",
    "Düşük maliyet — açık kaynak mimari",
  ];
  achievements.forEach((a, i) => {
    s.addShape(pres.shapes.OVAL, { x:0.38, y:1.16+i*0.52, w:0.16, h:0.16, fill:{ color: C.green }, line:{ color: C.green } });
    s.addText(a, { x:0.62, y:1.13+i*0.52, w:4.18, h:0.42, fontSize:10.5, color: C.dark, fontFace:"Calibri", margin:0 });
  });

  // Sağ — Gelecek çalışmalar
  card(s, 5.1, 0.68, 4.65, 4.6, { shadow:true });
  s.addShape(pres.shapes.RECTANGLE, { x:5.1, y:0.68, w:4.65, h:0.4, fill:{ color: C.cyan }, line:{ color: C.cyan } });
  s.addText("🔭  Gelecek Çalışmalar", { x:5.1, y:0.68, w:4.65, h:0.4, fontSize:12, bold:true, color: C.white, fontFace:"Calibri", align:"center", valign:"middle", margin:0 });

  const future = [
    { t:"Gece Eğitimli Model", d:"COCO yetersiz — gece araç veri kümesiyle ince ayar" },
    { t:"Optik Kalibrasyon", d:"LED açısı ↔ piksel koordinatı eşleme aracı" },
    { t:"Öngörücü Kontrol", d:"Araç hız/yön bilgisiyle önceden LED geçişi" },
    { t:"Daha Fazla Segment", d:"Daha ince granüleriteli kararma" },
    { t:"Gömülü Konuşlandırma", d:"Raspberry Pi / Jetson Nano ile araç üstü çalışma" },
  ];
  future.forEach((f, i) => {
    s.addShape(pres.shapes.RECTANGLE, { x:5.2, y:1.16+i*0.78, w:0.06, h:0.6, fill:{ color: C.cyan }, line:{ color: C.cyan } });
    s.addText(f.t, { x:5.36, y:1.16+i*0.78, w:4.25, h:0.28, fontSize:11, bold:true, color: C.dark, fontFace:"Calibri", margin:0 });
    s.addText(f.d, { x:5.36, y:1.44+i*0.78, w:4.25, h:0.3, fontSize:10, color: C.gray, fontFace:"Calibri", margin:0 });
  });
}

// ══════════════════════════════════════════════════════════════
// SLAYT 13 — TEŞEKKÜRLER / SORULAR
// ══════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.darkBg };

  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:0.06, fill:{ color: C.cyan }, line:{ color: C.cyan } });

  // Logo alan fotoğraf
  s.addImage({ path: BASE+"foto1.png", x:0.4, y:0.5, w:4.5, h:2.1 });
  s.addImage({ path: BASE+"foto4.png", x:0.4, y:2.8, w:4.5, h:2.0 });
  s.addText("Matrix Headlight — 12-Segmentli LED Far Modülü", {
    x:0.4, y:4.88, w:4.5, h:0.22,
    fontSize:8, color:"4A6A8A", fontFace:"Calibri", align:"center", italic:true, margin:0
  });

  // Sağ içerik
  s.addShape(pres.shapes.RECTANGLE, { x:0.0, y:0.06, w:0.06, h:5.565, fill:{ color:"0A1420" }, line:{ color:"0A1420" } });
  s.addShape(pres.shapes.RECTANGLE, { x:5.15, y:0.06, w:0.04, h:5.565, fill:{ color:"1E3A5F" }, line:{ color:"1E3A5F" } });

  s.addText("Dinlediğiniz için\nTeşekkürler", {
    x:5.3, y:1.0, w:4.4, h:1.2,
    fontSize:34, bold:true, color: C.white, fontFace:"Calibri", align:"center", margin:0
  });

  s.addShape(pres.shapes.LINE, { x:5.5, y:2.32, w:4.0, h:0, line:{ color: C.cyan, width:2 } });

  s.addText("Sorularınız?", { x:5.3, y:2.45, w:4.4, h:0.5, fontSize:22, color: C.cyan, fontFace:"Calibri", align:"center", italic:true, margin:0 });

  s.addText("Vehbi Ozan GÜZEL  —  220504032", { x:5.3, y:3.15, w:4.4, h:0.35, fontSize:13, color: C.white, bold:true, fontFace:"Calibri", align:"center", margin:0 });
  s.addText("Dr. Öğr. Üyesi Adem ÖZYAVAŞ  (Danışman)", { x:5.3, y:3.5, w:4.4, h:0.3, fontSize:11, color: C.ice, fontFace:"Calibri", align:"center", margin:0 });
  s.addText("Bilgisayar Mühendisliği  •  Haziran 2026", { x:5.3, y:3.82, w:4.4, h:0.3, fontSize:10, color:"4A6A8A", fontFace:"Calibri", align:"center", margin:0 });

  // Alt bar
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:5.425, w:10, h:0.2, fill:{ color: C.bar }, line:{ color: C.bar } });
  s.addText("İstanbul Atlas Üniversitesi  •  Mühendislik ve Doğa Bilimleri Fakültesi  •  2025–2026", {
    x:0.2, y:5.43, w:9.6, h:0.18,
    fontSize:7, color:"4A6080", fontFace:"Calibri", align:"center", margin:0
  });
}

// ══════════════════════════════════════════════════════════════
// KAYDET
// ══════════════════════════════════════════════════════════════
pres.writeFile({ fileName: BASE + "MatrixHeadlight_Sunum.pptx" })
  .then(() => console.log("✅  MatrixHeadlight_Sunum.pptx kaydedildi!"))
  .catch(e => console.error("HATA:", e));
