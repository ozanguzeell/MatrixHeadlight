// Matrix Headlight - Faz 2 firmware
// 12 kanal LEDC PWM + binary serial protokol + watchdog
//
// Protokol (16 byte):
//   [0xAA][0x55][b0][b1]...[b11][CRC8]
//   - 2 byte sync header
//   - 12 byte parlaklik (0..255)
//   - 1 byte CRC8 (poly 0x07, init 0x00)
//
// Watchdog: WATCHDOG_MS suresince gecerli paket gelmezse tum LED'ler
// %100'e doner. Yazilim cokse veya USB cikarsa yolu kararsiz birakmaz.

#include <Arduino.h>

constexpr uint8_t  NUM_LEDS = 12;
constexpr uint8_t  LED_PINS[NUM_LEDS] = {
    19, 32, 21, 18, 33, 13, 17, 25, 23, 16, 26, 27
};

constexpr uint32_t PWM_FREQ_HZ  = 5000;
constexpr uint8_t  PWM_RES_BITS = 8;
constexpr uint16_t PWM_MAX_DUTY = (1u << PWM_RES_BITS) - 1u;

constexpr uint32_t SERIAL_BAUD  = 115200;
constexpr uint32_t WATCHDOG_MS  = 200;

constexpr uint8_t  HEADER_BYTE_1 = 0xAA;
constexpr uint8_t  HEADER_BYTE_2 = 0x55;

inline uint8_t ledChannel(uint8_t i) { return i; }

static uint32_t lastPacketMs = 0;

static uint8_t crc8(const uint8_t* data, size_t len) {
    uint8_t crc = 0x00;
    for (size_t i = 0; i < len; ++i) {
        crc ^= data[i];
        for (uint8_t b = 0; b < 8; ++b) {
            crc = (crc & 0x80) ? (uint8_t)((crc << 1) ^ 0x07)
                               : (uint8_t)(crc << 1);
        }
    }
    return crc;
}

static void writeAll(uint16_t duty) {
    for (uint8_t i = 0; i < NUM_LEDS; ++i) ledcWrite(ledChannel(i), duty);
}

static void writeBuffer(const uint8_t* values) {
    for (uint8_t i = 0; i < NUM_LEDS; ++i) {
        ledcWrite(ledChannel(i), values[i]);
    }
}

// Boot teshisi: kullanici 12 LED'in fiziksel olarak surulebildigini gorur
static void knightRiderBoot() {
    for (int8_t i = 0; i < NUM_LEDS; ++i) {
        writeAll(0);
        ledcWrite(ledChannel(i), PWM_MAX_DUTY);
        delay(50);
    }
    for (int8_t i = NUM_LEDS - 2; i > 0; --i) {
        writeAll(0);
        ledcWrite(ledChannel(i), PWM_MAX_DUTY);
        delay(50);
    }
    writeAll(0);
}

// Basit durum makineli paket parser. Tek paket okuyunca true doner.
// values: 12 byte hedef tampon
static bool readPacket(uint8_t* values) {
    static enum : uint8_t {
        WAIT_HEADER1, WAIT_HEADER2, READ_DATA, READ_CRC
    } state = WAIT_HEADER1;
    static uint8_t buf[NUM_LEDS];
    static uint8_t idx = 0;

    while (Serial.available() > 0) {
        uint8_t b = (uint8_t)Serial.read();
        switch (state) {
            case WAIT_HEADER1:
                if (b == HEADER_BYTE_1) state = WAIT_HEADER2;
                break;
            case WAIT_HEADER2:
                state = (b == HEADER_BYTE_2) ? READ_DATA : WAIT_HEADER1;
                idx = 0;
                break;
            case READ_DATA:
                buf[idx++] = b;
                if (idx >= NUM_LEDS) state = READ_CRC;
                break;
            case READ_CRC: {
                state = WAIT_HEADER1;
                if (crc8(buf, NUM_LEDS) == b) {
                    memcpy(values, buf, NUM_LEDS);
                    return true;
                }
                // CRC hatali; paketi at, header'a don
                break;
            }
        }
    }
    return false;
}

void setup() {
    Serial.begin(SERIAL_BAUD);
    delay(50);
    Serial.println();
    Serial.print("Matrix Headlight FW ");
    Serial.println(MATRIX_FW_VERSION);

    for (uint8_t i = 0; i < NUM_LEDS; ++i) {
        ledcSetup(ledChannel(i), PWM_FREQ_HZ, PWM_RES_BITS);
        ledcAttachPin(LED_PINS[i], ledChannel(i));
        ledcWrite(ledChannel(i), 0);
    }

    knightRiderBoot();

    // Boot sonrasi: paket gelene kadar guvenli durum (hepsi acik)
    writeAll(PWM_MAX_DUTY);
    lastPacketMs = millis();
}

void loop() {
    uint8_t values[NUM_LEDS];
    if (readPacket(values)) {
        writeBuffer(values);
        lastPacketMs = millis();
    }

    // Watchdog: paket akisi kesilirse guvenli moda don (hepsi tam parlak)
    if ((uint32_t)(millis() - lastPacketMs) > WATCHDOG_MS) {
        writeAll(PWM_MAX_DUTY);
    }
}
