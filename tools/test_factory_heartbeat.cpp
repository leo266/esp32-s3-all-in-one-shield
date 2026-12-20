#include "../firmware/factory-status/factory_heartbeat.h"
#include <cassert>
constexpr bool CheckTwoLevelFactoryStatus() {
  for (int mask = 0; mask < 16; ++mask) {
    const bool app = mask & 1, network = mask & 2, camera = mask & 4,
               manual = mask & 8;
    for (int64_t t = 0; t < 6000000; t += 100000) {
      const auto c = opendot::FactoryHeartbeat(app, network, camera, manual, t);
      const bool on = app && network && !manual && ((t / 1000000) % 2 == 0);
      if (c.green != 0 || c.blue != (on ? 128 : 0) ||
          c.red != (on && camera ? 128 : 0))
        return false;
    }
  }
  return true;
}
static_assert(CheckTwoLevelFactoryStatus());
int main() {
  assert(CheckTwoLevelFactoryStatus());
  const auto invalid = opendot::FactoryHeartbeat(true, true, true, false, -1);
  assert(invalid.red == 0 && invalid.blue == 0);
}
