#include "aiot_peripherals.h"
#include "application.h"
#include "button.h"
#include "codecs/no_audio_codec.h"
#include "config.h"
#include "display/lcd_display.h"
#include "esp32_camera.h"
#include "led/led.h"
#include "mcp_server.h"
#include "system_reset.h"
#include "wifi_board.h"

#include <driver/i2c_master.h>
#if AIOT_HAS_SERVO
#include <driver/mcpwm_prelude.h>
#endif
#include <driver/spi_common.h>
#include <driver/uart.h>
#include <esp_app_desc.h>
#include <esp_lcd_panel_io.h>
#include <esp_lcd_panel_ops.h>
#include <esp_lcd_panel_vendor.h>
#include <esp_log.h>
#include <esp_random.h>
#include <esp_system.h>

#include <algorithm>
#include <atomic>
#include <cstdio>
#include <cstring>

#if defined(LCD_TYPE_ILI9341_SERIAL)
#include "esp_lcd_ili9341.h"
#endif

#if defined(LCD_TYPE_GC9A01_SERIAL)
#include "esp_lcd_gc9a01.h"
static const gc9a01_lcd_init_cmd_t gc9107_lcd_init_cmds[] = {
    //  {cmd, { data }, data_size, delay_ms}
    {0xfe, (uint8_t[]){0x00}, 0, 0},
    {0xef, (uint8_t[]){0x00}, 0, 0},
    {0xb0, (uint8_t[]){0xc0}, 1, 0},
    {0xb1, (uint8_t[]){0x80}, 1, 0},
    {0xb2, (uint8_t[]){0x27}, 1, 0},
    {0xb3, (uint8_t[]){0x13}, 1, 0},
    {0xb6, (uint8_t[]){0x19}, 1, 0},
    {0xb7, (uint8_t[]){0x05}, 1, 0},
    {0xac, (uint8_t[]){0xc8}, 1, 0},
    {0xab, (uint8_t[]){0x0f}, 1, 0},
    {0x3a, (uint8_t[]){0x05}, 1, 0},
    {0xb4, (uint8_t[]){0x04}, 1, 0},
    {0xa8, (uint8_t[]){0x08}, 1, 0},
    {0xb8, (uint8_t[]){0x08}, 1, 0},
    {0xea, (uint8_t[]){0x02}, 1, 0},
    {0xe8, (uint8_t[]){0x2A}, 1, 0},
    {0xe9, (uint8_t[]){0x47}, 1, 0},
    {0xe7, (uint8_t[]){0x5f}, 1, 0},
    {0xc6, (uint8_t[]){0x21}, 1, 0},
    {0xc7, (uint8_t[]){0x15}, 1, 0},
    {0xf0,
     (uint8_t[]){0x1D, 0x38, 0x09, 0x4D, 0x92, 0x2F, 0x35, 0x52, 0x1E, 0x0C, 0x04, 0x12, 0x14,
                 0x1f},
     14, 0},
    {0xf1,
     (uint8_t[]){0x16, 0x40, 0x1C, 0x54, 0xA9, 0x2D, 0x2E, 0x56, 0x10, 0x0D, 0x0C, 0x1A, 0x14,
                 0x1E},
     14, 0},
    {0xf4, (uint8_t[]){0x00, 0x00, 0xFF}, 3, 0},
    {0xba, (uint8_t[]){0xFF, 0xFF}, 2, 0},
};
#endif

#define TAG "GotryShieldAiot11"

#if AIOT_HAS_SERVO
class ServoController {
public:
    ServoController() {
        mcpwm_timer_config_t timer_config = {};
        timer_config.group_id = 0;
        timer_config.clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT;
        timer_config.resolution_hz = 1000000;
        timer_config.period_ticks = 20000;
        timer_config.count_mode = MCPWM_TIMER_COUNT_MODE_UP;
        ESP_ERROR_CHECK(mcpwm_new_timer(&timer_config, &timer_));

        mcpwm_operator_config_t operator_config = {};
        operator_config.group_id = 0;
        ESP_ERROR_CHECK(mcpwm_new_operator(&operator_config, &operator_));
        ESP_ERROR_CHECK(mcpwm_operator_connect_timer(operator_, timer_));

        mcpwm_comparator_config_t comparator_config = {};
        comparator_config.flags.update_cmp_on_tez = true;
        ESP_ERROR_CHECK(mcpwm_new_comparator(operator_, &comparator_config, &comparator_));

        mcpwm_generator_config_t generator_config = {};
        generator_config.gen_gpio_num = SERVO_GPIO;
        ESP_ERROR_CHECK(mcpwm_new_generator(operator_, &generator_config, &generator_));
        ESP_ERROR_CHECK(
            mcpwm_comparator_set_compare_value(comparator_, AngleToPulse(current_angle_)));
        ESP_ERROR_CHECK(mcpwm_generator_set_action_on_timer_event(
            generator_,
            MCPWM_GEN_TIMER_EVENT_ACTION(MCPWM_TIMER_DIRECTION_UP, MCPWM_TIMER_EVENT_EMPTY,
                                         MCPWM_GEN_ACTION_HIGH)));
        ESP_ERROR_CHECK(mcpwm_generator_set_action_on_compare_event(
            generator_, MCPWM_GEN_COMPARE_EVENT_ACTION(MCPWM_TIMER_DIRECTION_UP, comparator_,
                                                       MCPWM_GEN_ACTION_LOW)));
        ESP_ERROR_CHECK(mcpwm_timer_enable(timer_));
        ESP_ERROR_CHECK(mcpwm_timer_start_stop(timer_, MCPWM_TIMER_START_NO_STOP));
        ESP_LOGI(TAG, "SG90 initialized on GPIO%d at %d degrees", SERVO_GPIO, current_angle_);
    }

    void SetAngle(int angle) {
        current_angle_ = std::clamp(angle, 0, 180);
        ESP_ERROR_CHECK(
            mcpwm_comparator_set_compare_value(comparator_, AngleToPulse(current_angle_)));
        ESP_LOGI(TAG, "SG90 angle set to %d degrees", current_angle_);
    }

    int GetAngle() const { return current_angle_; }

private:
    static uint32_t AngleToPulse(int angle) {
        constexpr uint32_t kMinPulseUs = 500;
        constexpr uint32_t kMaxPulseUs = 2500;
        return kMinPulseUs + angle * (kMaxPulseUs - kMinPulseUs) / 180;
    }

    mcpwm_timer_handle_t timer_ = nullptr;
    mcpwm_oper_handle_t operator_ = nullptr;
    mcpwm_cmpr_handle_t comparator_ = nullptr;
    mcpwm_gen_handle_t generator_ = nullptr;
    int current_angle_ = 90;
};
#endif

class GotryShieldAiot11 : public WifiBoard {
private:
    Button boot_button_;
    LcdDisplay* display_;
    Esp32Camera* camera_ = nullptr;
#if AIOT_HAS_SERVO
    ServoController servo_;
#endif

    AiotPeripherals peripherals_;
    std::atomic<unsigned> boot_click_count_{0};

    void InitializeTools() {
#if AIOT_HAS_SERVO
        auto& mcp_server = McpServer::GetInstance();

        mcp_server.AddTool("self.servo.set_angle",
                           "Move the SG90 servo to an absolute angle from 0 to 180 degrees.",
                           PropertyList({Property("angle", kPropertyTypeInteger, 0, 180)}),
                           [this](const PropertyList& properties) -> ReturnValue {
                               int angle = properties["angle"].value<int>();
                               servo_.SetAngle(angle);
                               return std::string("Servo commanded to ") + std::to_string(angle) +
                                      " degrees; shaft position is not measured.";
                           });

        mcp_server.AddTool(
            "self.servo.get_angle", "Get the current commanded angle of the SG90 servo.",
            PropertyList(),
            [this](const PropertyList&) -> ReturnValue { return servo_.GetAngle(); });
#endif
    }

    void InitializeSpi() {
        spi_bus_config_t buscfg = {};
        buscfg.mosi_io_num = DISPLAY_MOSI_PIN;
        buscfg.miso_io_num = GPIO_NUM_NC;
        buscfg.sclk_io_num = DISPLAY_CLK_PIN;
        buscfg.quadwp_io_num = GPIO_NUM_NC;
        buscfg.quadhd_io_num = GPIO_NUM_NC;
        buscfg.max_transfer_sz = DISPLAY_WIDTH * DISPLAY_HEIGHT * sizeof(uint16_t);
        ESP_ERROR_CHECK(spi_bus_initialize(SPI3_HOST, &buscfg, SPI_DMA_CH_AUTO));
    }

    void InitializeLcdDisplay() {
        esp_lcd_panel_io_handle_t panel_io = nullptr;
        esp_lcd_panel_handle_t panel = nullptr;
        // 液晶屏控制IO初始化
        ESP_LOGD(TAG, "Install panel IO");
        esp_lcd_panel_io_spi_config_t io_config = {};
        io_config.cs_gpio_num = DISPLAY_CS_PIN;
        io_config.dc_gpio_num = DISPLAY_DC_PIN;
        io_config.spi_mode = DISPLAY_SPI_MODE;
        io_config.pclk_hz = 40 * 1000 * 1000;
        io_config.trans_queue_depth = 10;
        io_config.lcd_cmd_bits = 8;
        io_config.lcd_param_bits = 8;
        ESP_ERROR_CHECK(esp_lcd_new_panel_io_spi(SPI3_HOST, &io_config, &panel_io));

        // 初始化液晶屏驱动芯片
        ESP_LOGD(TAG, "Install LCD driver");
        esp_lcd_panel_dev_config_t panel_config = {};
        panel_config.reset_gpio_num = DISPLAY_RST_PIN;
        panel_config.rgb_ele_order = DISPLAY_RGB_ORDER;
        panel_config.bits_per_pixel = 16;
#if defined(LCD_TYPE_ILI9341_SERIAL)
        ESP_ERROR_CHECK(esp_lcd_new_panel_ili9341(panel_io, &panel_config, &panel));
#elif defined(LCD_TYPE_GC9A01_SERIAL)
        ESP_ERROR_CHECK(esp_lcd_new_panel_gc9a01(panel_io, &panel_config, &panel));
        gc9a01_vendor_config_t gc9107_vendor_config = {
            .init_cmds = gc9107_lcd_init_cmds,
            .init_cmds_size = sizeof(gc9107_lcd_init_cmds) / sizeof(gc9a01_lcd_init_cmd_t),
        };
#else
        ESP_ERROR_CHECK(esp_lcd_new_panel_st7789(panel_io, &panel_config, &panel));
#endif

        esp_lcd_panel_reset(panel);

        esp_lcd_panel_init(panel);
        esp_lcd_panel_invert_color(panel, DISPLAY_INVERT_COLOR);
        esp_lcd_panel_swap_xy(panel, DISPLAY_SWAP_XY);
        esp_lcd_panel_mirror(panel, DISPLAY_MIRROR_X, DISPLAY_MIRROR_Y);
#ifdef LCD_TYPE_GC9A01_SERIAL
        panel_config.vendor_config = &gc9107_vendor_config;
#endif
        auto display = new SpiLcdDisplay(panel_io, panel, DISPLAY_WIDTH, DISPLAY_HEIGHT,
                                         DISPLAY_OFFSET_X, DISPLAY_OFFSET_Y, DISPLAY_MIRROR_X,
                                         DISPLAY_MIRROR_Y, DISPLAY_SWAP_XY);
        display_ = display;
    }

    void InitializeCamera() {
        camera_config_t config = {};
        config.pin_d0 = CAMERA_PIN_D0;
        config.pin_d1 = CAMERA_PIN_D1;
        config.pin_d2 = CAMERA_PIN_D2;
        config.pin_d3 = CAMERA_PIN_D3;
        config.pin_d4 = CAMERA_PIN_D4;
        config.pin_d5 = CAMERA_PIN_D5;
        config.pin_d6 = CAMERA_PIN_D6;
        config.pin_d7 = CAMERA_PIN_D7;
        config.pin_xclk = CAMERA_PIN_XCLK;
        config.pin_pclk = CAMERA_PIN_PCLK;
        config.pin_vsync = CAMERA_PIN_VSYNC;
        config.pin_href = CAMERA_PIN_HREF;
        config.pin_sccb_sda = CAMERA_PIN_SIOD;
        config.pin_sccb_scl = CAMERA_PIN_SIOC;
        config.sccb_i2c_port = 0;
        config.pin_pwdn = CAMERA_PIN_PWDN;
        config.pin_reset = CAMERA_PIN_RESET;
        config.xclk_freq_hz = XCLK_FREQ_HZ;
        config.pixel_format = PIXFORMAT_RGB565;
        config.frame_size = FRAMESIZE_VGA;
        config.jpeg_quality = 12;
        config.fb_count = 1;
        config.fb_location = CAMERA_FB_IN_PSRAM;
        config.grab_mode = CAMERA_GRAB_WHEN_EMPTY;
        camera_ = new Esp32Camera(config);
    }

    void InitializeButtons() {
        boot_button_.OnClick([this]() {
            ++boot_click_count_;
            auto& app = Application::GetInstance();
            if (app.GetDeviceState() == kDeviceStateStarting) {
                EnterWifiConfigMode();
                return;
            }
            app.ToggleChatState();
        });
    }

    // A physical UART test interface exercises the same sensor cache, servo and
    // strip methods as the MCP tools. It never assumes a command proves motion,
    // illumination or a particular supply voltage. Unprefixed input is ignored.
    uint32_t diagnostic_boot_id_ = esp_random();
    void DiagnosticReply(int id, const std::string& data) {
        printf("@OPENDOT {\"id\":%d,\"data\":%s}\n", id, data.c_str());
        fflush(stdout);
    }
    void DiagnosticCommand(const char* line) {
        int id = 0, a = 0, b = 0, c = 0, d = 0;
        char command[24] = {}, extra = 0;
        const int count = sscanf(line, "opendot:test %d %23s %d %d %d %d %c", &id, command, &a, &b,
                                 &c, &d, &extra);
        if (count < 2)
            return;
#if AIOT_HAS_STRIP
        const auto rgb = [](int value) { return value >= 0 && value <= 255; };
#endif
        if (!strcmp(command, "status") && count == 2) {
            char prefix[600];
            char pins[180];
            snprintf(pins, sizeof(pins),
                     "{\"rgb\":%s,\"servo\":%s,\"dht\":%s,\"trig\":%s,\"echo\":%s}",
                     AIOT_HAS_STRIP ? "48" : "null", AIOT_HAS_SERVO ? "14" : "null",
                     AIOT_HAS_DHT ? "3" : "null", AIOT_HAS_ULTRASONIC ? "48" : "null",
                     AIOT_HAS_ULTRASONIC ? "46" : "null");
            snprintf(prefix, sizeof(prefix),
                     "{\"version\":\"%s\",\"profile\":\"%s\",\"pins\":%s,\"boot_button_enabled\":"
                     "true,\"boot_clicks\":%u,\"state\":\"%s\",\"boot_id\":%u,\"uptime_ms\":%lld,"
                     "\"heap_free\":%u,\"reset_reason\":%d,\"display_ready\":%s,\"sensors\":",
                     esp_app_get_description()->version, AIOT_PROFILE_NAME, pins,
                     boot_click_count_.load(),
                     DeviceStateMachine::GetStateName(Application::GetInstance().GetDeviceState()),
                     static_cast<unsigned>(diagnostic_boot_id_), esp_timer_get_time() / 1000,
                     static_cast<unsigned>(esp_get_free_heap_size()), int(esp_reset_reason()),
                     display_->IsSetupUICalled() ? "true" : "false");
            DiagnosticReply(id, std::string(prefix) + peripherals_.DiagnosticSnapshot() + "}");
#if AIOT_HAS_SERVO
        } else if (!strcmp(command, "servo") && count == 3 && a >= 60 && a <= 120) {
            Application::GetInstance().Schedule([this, id, a]() {
                servo_.SetAngle(a);
                DiagnosticReply(id, "{\"commanded_angle\":" + std::to_string(servo_.GetAngle()) +
                                        ",\"motion_verified\":false}");
            });
#endif
#if AIOT_HAS_STRIP
        } else if (!strcmp(command, "strip") && count == 5 && rgb(a) && rgb(b) && rgb(c)) {
            peripherals_.SetStripColor(a, b, c);
            DiagnosticReply(id, "{\"write_ok\":true,\"physical_leds_verified\":false}");
        } else if (!strcmp(command, "pixel") && count == 6 && a >= 0 && a < 8 && rgb(b) && rgb(c) &&
                   rgb(d)) {
            peripherals_.SetStripPixel(a, b, c, d);
            DiagnosticReply(id, "{\"write_ok\":true,\"physical_leds_verified\":false}");
        } else if (!strcmp(command, "off") && count == 2) {
            peripherals_.StripOff();
            DiagnosticReply(id, "{\"write_ok\":true}");
#endif
#if AIOT_HAS_CAMERA
        } else if (!strcmp(command, "camera") && count == 2) {
            Application::GetInstance().Schedule([this, id]() {
                const bool ok = camera_ && camera_->Capture();
                DiagnosticReply(id, ok ? "{\"capture_ok\":true}" : "{\"capture_ok\":false}");
            });
#endif
        } else if (!strcmp(command, "lcd") && count == 2) {
            Application::GetInstance().Schedule([this, id]() {
                display_->ShowNotification(std::string("opendot ") + AIOT_PROFILE_NAME + " test",
                                           10000);
                DiagnosticReply(id,
                                "{\"draw_requested\":true,\"visual_confirmation_required\":true}");
            });
        } else if (!strcmp(command, "chat") && count == 2) {
            Application::GetInstance().Schedule([this, id]() {
                Application::GetInstance().ToggleChatState();
                DiagnosticReply(id, "{\"chat_toggle_requested\":true}");
            });
        } else if (!strcmp(command, "restart") && count == 2) {
            DiagnosticReply(id, "{\"software_restart_requested\":true}");
            vTaskDelay(pdMS_TO_TICKS(100));
            esp_restart();
        } else if (!strcmp(command, "wifi") && count == 2) {
            Application::GetInstance().Schedule([this, id]() {
                DiagnosticReply(id, "{\"wifi_config_requested\":true}");
                EnterWifiConfigMode();
            });
        } else {
            DiagnosticReply(id, "{\"error\":\"invalid_command_or_argument\"}");
        }
    }
    static void DiagnosticTask(void* arg) {
        auto* self = static_cast<GotryShieldAiot11*>(arg);
        char line[128];
        size_t used = 0;
        bool discard = false;
        for (;;) {
            uint8_t value = 0;
            if (uart_read_bytes(UART_NUM_0, &value, 1, pdMS_TO_TICKS(100)) != 1)
                continue;
            if (value == '\r')
                continue;
            if (value == '\n') {
                if (!discard) {
                    line[used] = 0;
                    self->DiagnosticCommand(line);
                }
                used = 0;
                discard = false;
            } else if (used < sizeof(line) - 1)
                line[used++] = char(value);
            else
                discard = true;
        }
    }
    void InitializeDiagnostics() {
        if (!uart_is_driver_installed(UART_NUM_0))
            ESP_ERROR_CHECK(uart_driver_install(UART_NUM_0, 2048, 0, 0, nullptr, 0));
        if (xTaskCreate(DiagnosticTask, "opendot-diag", 8192, this, 1, nullptr) != pdPASS)
            abort();
    }

public:
    GotryShieldAiot11() : boot_button_(BOOT_BUTTON_GPIO) {
        InitializeSpi();
        InitializeLcdDisplay();
        InitializeButtons();
#if AIOT_HAS_CAMERA
        InitializeCamera();
#endif
        InitializeTools();
        peripherals_.Initialize();
        if (DISPLAY_BACKLIGHT_PIN != GPIO_NUM_NC) {
            GetBacklight()->RestoreBrightness();
        }
        InitializeDiagnostics();
    }

    virtual Led* GetLed() override {
        static NoLed led;
        return &led;
    }

    virtual AudioCodec* GetAudioCodec() override {
#ifdef AUDIO_I2S_METHOD_SIMPLEX
        static NoAudioCodecSimplex audio_codec(AUDIO_INPUT_SAMPLE_RATE, AUDIO_OUTPUT_SAMPLE_RATE,
                                               AUDIO_I2S_SPK_GPIO_BCLK, AUDIO_I2S_SPK_GPIO_LRCK,
                                               AUDIO_I2S_SPK_GPIO_DOUT, AUDIO_I2S_MIC_GPIO_SCK,
                                               AUDIO_I2S_MIC_GPIO_WS, AUDIO_I2S_MIC_GPIO_DIN);
#else
        static NoAudioCodecDuplex audio_codec(AUDIO_INPUT_SAMPLE_RATE, AUDIO_OUTPUT_SAMPLE_RATE,
                                              AUDIO_I2S_GPIO_BCLK, AUDIO_I2S_GPIO_WS,
                                              AUDIO_I2S_GPIO_DOUT, AUDIO_I2S_GPIO_DIN);
#endif
        return &audio_codec;
    }

    virtual Display* GetDisplay() override { return display_; }

    virtual Backlight* GetBacklight() override {
        if (DISPLAY_BACKLIGHT_PIN != GPIO_NUM_NC) {
            static PwmBacklight backlight(DISPLAY_BACKLIGHT_PIN, DISPLAY_BACKLIGHT_OUTPUT_INVERT);
            return &backlight;
        }
        return nullptr;
    }

    virtual Camera* GetCamera() override { return camera_; }
};

DECLARE_BOARD(GotryShieldAiot11);
