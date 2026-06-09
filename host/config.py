"""Ayarlanabilir sistem parametreleri.

Tum esikler ve ince ayarlar buradan yapilir; diger modullerde
bu degerleri import edin.
"""

# --- Kamera ---
CAMERA_INDEX  = 1       # LifeCam genellikle 0; birden fazla kamera varsa deneyin
CAMERA_WIDTH  = 1280
CAMERA_HEIGHT = 720
CAMERA_FPS    = 30
CAMERA_FLIP_H = True    # Kamera aynali geliyorsa True (LifeCam varsayilan aynali)

# --- Parlak nokta algilama ---
# Adaptif esikleme: karenin max parlakligi * PEAK_RATIO => esik degeri.
# Kamera otomatik pozlamadan bagimsiz calisir.
# 0.88 = en parlak noktanin %88'inden yukaris isaretlenir.
PEAK_RATIO = 0.88

# --- YOLO ---
YOLO_SKIP_FRAMES    = 1     # Her karede YOLO calistir (CUDA hizli)
YOLO_CONF           = 0.18  # Guven esigi. Uzak/yan gece araclari icin dusuk
YOLO_USE_CUDA       = True  # RTX 3060 -> True
MIN_BBOX_WIDTH      = 20    # Px
YOLO_PERSIST_FRAMES = 25    # YOLO arac kaybederse bu kadar kare bbox'i tutar

# --- LED eslemesi ---
NEIGHBOR_SPREAD = 1     # Tespit edilen LED'in kac komsusu da kapatilsin (0=sadece o, 1=3 LED, 2=5 LED)

# --- Titreme onleme (hysteresis) ---
HOLD_FRAMES = 8         # Kaynak kaybolduktan kac kare sonra LED'ler acilsin
                         # 8 kare @ 30fps = ~270ms. Detector gecisleri arasinda
                         # LED'in acik-kapali flicker yapmasini onler.

# --- Debug ---
SHOW_DEBUG_WINDOW = True
