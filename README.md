![Render](<Renders and Diagrams/ThumbnailRender.png>)

<br>

<a href="https://kicanvas.org/?repo=https%3A%2F%2Fgithub.com%2FPixelated-Pancake%2FPancake-34.6%2Fblob%2Fmain%2FKiCad%2520Project%2520Files%2FPancake-V1.kicad_pro" target="_blank" rel="noopener noreferrer">
  <img src="Pictures/PCBBadge.svg" alt="View PCB on KiCanvas">
</a>
<br>

## Project Information
- This is a 34.6% keyboard (yes, a bit unconventional ik) with 34 keys.
- It's controlled by a Raspberry Pi Pico (can be a Pico H or an Orpheus Pico too)
- This keyboard has a split spacebar layout for macro capabilities!
- Can be printed in any color(s) that you want! I went with a greyscale color scheme cuz I think it looks good
- Features an EC11 Rotary Encoder that also clicks :)
- Connects to a device with a Micro USB cable (that preferrably has the capability to transfer data)
- Find the BOM [here](<BOM.csv>)!

## Tech Stack
- KiCad 10.0 for the [Schematic](<Renders and Diagrams/Schematic.pdf>) and the [PCB](<Renders and Diagrams/PCB.pdf>) (PCB Shown is without the silkscreen)
- Blender 5.2 for the renders
- Links to websites that I used are in the [Journal.md](JOURNAL.md) file
- Used Canva for editing renders

## Fabrication and Assembly
- Head over to the [Fabrication Folder](Fabrication) and download the [Gerbers.zip](Fabrication/Gerbers.zip) file.
- Get the PCB manufactured at a website of your choosing - It costs roughly $20 (including delivery) from JLCPCB.
- Buy all the necessary components, refer to the [BOM](<BOM.csv>) for parts
- Solder on the diodes, MCU, and EC11. dont solder on the switches if you want this to be hot swappable.
- Print the case, and refer to the [Case Readme](<3D Models/Case/Case-README.md>) for more info about the case 
- Place the plate between the PCB and the switches!
- Once the keyboard is fully assembled, install the firmware of your choice using a micro USB data cable. When I get the keyboard and get it assembled, I'm gonna use QMK firmware, which will (hopefully) be accessible in the [Firmware folder](Firmware)
- Once that's done, simply plug the keyboard in, and you're golden! 
- For the letters on the keycaps, this is going to be a fully customiseable keyboard, so try to letter keycaps like [this](https://youtu.be/LfpXJm6gObY?si=taZv1V9SZtlAdp4x) - This is what I'm gonna do atleast. Soon, I'll make dual color 3D - Printable keycaps with letters, but that'll need you to manually switch colors mid print or use a multi filament system like an AMS
- For any questions or suggestions, message me on [Slack](https://hackclub.enterprise.slack.com/team/U0BQTTC3L73) or [Discord](https://discord.com/users/1336282411390074922)! I'd love to hear what you think :)

## Flashing Firmware
- Follow a guide like [this](https://youtu.be/i43lZPAkA2c?si=AZf0uVc0ssx_Q_3q) to flash firmware onto the Raspberry Pi Pico
- Check out the [Firmware folder](Firmware)! The firmware file is the [code.py](Firmware/code.py) file in the same folder.
- I also added a .uf2 CircuitPython file for the RPI Pico too :>

## BOM

| Part No. | Item | Price (USD) | Price (INR) | Notes |
|:---:|:---:|:---:|:---:|:---:|
| 1 | [PCB (JLCPCB)](https://jlcpcb.com/) | $19.69 | ₹1,827.9 | Shipping: E-POST (can't really link it) |
| 2 | [Raspberry Pi Pico](https://robu.in/product/raspberry-pi-pico-with-headers/) | $5.54 | ₹514 | This is the Pico H; both variants can be used |
| 3 | [Switches (35 pack)](https://amzn.in/d/04Ngn1Gr) | $4.94 | ₹459 | Random switches (anything works) |
| 4 | [EC11 Rotary Encoder](https://robocraze.com/products/ec11-15mm-rotary-encoder-module) | $0.66 | ₹61 | Delivery: $1 |
| 5 | 3D Printed Case | $19.37 | ₹1,798 | Two filament colors (not all 2kg used); [Color 1](https://amzn.in/d/0ePsNWM4), [Color 2](https://amzn.in/d/03GX4iH7) |
| 6 | [USB A - Micro USB cable](https://amzn.in/d/06dzPaVa) | $1.39 | ₹129 | Must be a data transfer cable |
| 7 | [Foam (Better Sound)](https://amzn.in/d/01CgCCvD) | $2.68 | ₹249 | Optional, but a cool add-on |
| 8 | [Stabilizers (2U)](https://www.genesispc.in/products/durock-plate-mount-stabilizers-6-25u-4x2u-black?variant=43389442293813) | $1.83 | ₹170 | 2 needed, but one 6u stab is included |
| 9 | [1N4148 Diodes](https://robocraze.com/products/1n4148-diode-pack-of-10?variant=40194274263193) | $1.51 | ₹140 | Buy 4 of these 10-packs |
| | **Total** | **$57.61** | **₹5,347.9** | Extra filament? Total = $41.61 |

## Schematic
![Schematic](<Renders and Diagrams/Schematic.png>)

## PCB
![PCB](<Renders and Diagrams/PCB-Render.png>)

## AI Disclosure
- AI was used to help me write the firmware as it was my first time. I commented along the way so it would be easier to refer back for future projects. 
- KMK seems much easier than other stuff liek KMK, and I could not find an easy guide for KMK online either (it didnt work with the RP2040, was only compatible with a few ATMEGA chips)
- Literally nothing else here was made with AI. The only thing I can think of is when I didnt know how to do stuff in Blender, (like change the lighting, etc) I asked ChatGPT (basic plan btw-)

