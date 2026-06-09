"""Ayarlanabilir sistem parametreleri.

Tum esikler ve ince ayarlar buradan yapilir; diger modullerde
bu degerleri import edin.
"""

# --- Kamera ---
CAMERA_INDEX  = 0       # LifeCam genellikle 0; birden fazla kamera varsa deneyin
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
YOLO_SKIP_FRAMES = 3    # Her N karede bir YOLO calisir (ara karelerde onceki sonuc kullanilir)
YOLO_CONF        = 0.40
YOLO_USE_CUDA    = True  # RTX 3060 -> True

# --- LED eslemesi ---
NEIGHBOR_SPREAD = 1     # Tespit edilen LED'in kac komsusu da kapatilsin (0=sadece o, 1=3 LED, 2=5 LED)

# --- Titreme onleme (hysteresis) ---
HOLD_FRAMES = 4         # Kaynak kaybolduktan kac kare sonra LED'ler acilsin
                         # Kucuk = hizli tepki, buyuk = daha stabil (daha az titreme)

# --- Debug ---
SHOW_DEBUG_WINDOW = True
