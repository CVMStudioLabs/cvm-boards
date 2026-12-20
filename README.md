# CVM simulator board packages

Each directory combines a board target, guest project and any required replay data.

| Package | Built-in target | Expected behavior |
| --- | --- | --- |
| [Pico 2](pico2) | sim-pico2 | Fractional TMP102 readings, simulated sensor outage and OLED recovery |
| [Feather](feather) | sim-feather | EMC2101 and SSD1306 weather display |
| [STM32F446RE](f446re) | sim-f446re | Four timed LED transitions |

These packages exercise existing host simulations. They contain no firmware or USB loader. Physical board validation is pending.

## Try a package

Open its project.json in [CVM Studio](https://github.com/CVMStudioLabs/cvm/releases).
With the SDK package utility, use `cvmpack install DIRECTORY`, then
`cvmpack new ID DESTINATION` to create an independent editable copy.
Older SDKs can open a copy of the project folder directly.

Run `python3 check.py ../cvm/bin` on Linux after building the SDK.
CI executes every package against both the stable and development toolchains.
See [the SDK](https://github.com/CVMStudioLabs/cvm) for the original drivers,
model implementations and target definitions. The license is MIT.
