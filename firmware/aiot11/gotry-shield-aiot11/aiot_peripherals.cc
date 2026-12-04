#include "aiot_peripherals.h"
#include "hal/gpio_ll.h"
#include "soc/gpio_struct.h"

void IRAM_ATTR AiotPeripherals::DhtEdge(void* arg) {
    auto* self = static_cast<AiotPeripherals*>(arg);
    if (!self->dht_capture_)
        return;
    int n = self->edge_count_;
    if (n < 90) {
        self->edge_at_[n] = esp_timer_get_time();
        self->edge_count_ = n + 1;
    }
}
#if AIOT_HAS_ULTRASONIC
void IRAM_ATTR AiotPeripherals::EchoEdge(void* arg) {
    auto* self = static_cast<AiotPeripherals*>(arg);
    if (!self->echo_active_)
        return;
    self->echo_edges_ = self->echo_edges_ + 1;
    if (gpio_ll_get_level(&GPIO, AIOT_ECHO_GPIO))
        self->echo_start_ = esp_timer_get_time();
    else if (self->echo_start_ > 0) {
        self->echo_width_ = esp_timer_get_time() - self->echo_start_;
        self->echo_active_ = false;
        BaseType_t wake = pdFALSE;
        xSemaphoreGiveFromISR(self->echo_done_, &wake);
        if (wake)
            portYIELD_FROM_ISR();
    }
}
#endif
