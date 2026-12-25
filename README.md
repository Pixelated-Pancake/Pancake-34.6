![Render](<Renders and Diagrams/ThumbnailRender.png>)

<br>

[![View PCB on KiCanvas](Pictures/PCBBadge.svg)](https://kicanvas.org/?repo=https%3A%2F%2Fgithub.com%2FPixelated-Pancake%2FPancake-34.6%2Fblob%2Fmain%2FKiCad%2520Project%2520Files%2FPancake-V1.kicad_pro)
<br>

## Project Information
- This is a 34.6% keyboard (yes, a bit unconventional ik) with 34 keys.
- It's controlled by a Raspberry Pi Pico (can be a Pico H or an Orpheus Pico too)
- This keyboard has a split spacebar layout for macro capabilities!
- Can be printed in any color(s) that you want! I went with a greyscale color scheme cuz I think it looks good
- Features an EC11 Rotary Encoder that also clicks :)
- Connects to a device with a Micro USB cable (that preferrably has the capability to transfer data)
- Find the BOM [here](<Bill Of Materials.pdf>)!

## Tech Stack
- KiCad 10.0 for the [Schematic](<Renders and Diagrams/Schematic.pdf>) and the [PCB](<Renders and Diagrams/PCB.pdf>) (PCB Shown is without the silkscreen)
- Blender 5.2 for the renders
- Links to websites that I used are in the [Journal.md](JOURNAL.md) file
- Used Canva for editing renders

## Fabrication and Assembly
- Head over to the [Fabrication Folder](Fabrication) and download the [Gerbers.zip](Fabrication/Gerbers.zip) file.
- Get the PCB manufactured at a website of your choosing - It costs roughly $20 (including delivery) from JLCPCB.
- Buy all the necessary components, refer to the [BOM](<Bill Of Materials.pdf>) for parts
- Solder on the diodes, MCU, and EC11. dont solder on the switches if you want this to be hot swappable.
- Print the case, and refer to the [Case Readme](<3D Models/Case/Case-README.md>) for more info about the case 
- Place the plate between the PCB and the switches!
- Once the keyboard is fully assembled, install the firmware of your choice using a micro USB data cable. When I get the keyboard and get it assembled, I'm gonna use QMK firmware, which will (hopefully) be accessible in the [Firmware folder](Firmware)
- Once that's done, simply plug the keyboard in, and you're golden! 
- For the letters on the keycaps, this is going to be a fully customiseable keyboard, so try to letter keycaps like [this](https://youtu.be/LfpXJm6gObY?si=taZv1V9SZtlAdp4x) - This is what I'm gonna do atleast. Soon, I'll make dual color 3D - Printable keycaps with letters, but that'll need you to manually switch colors mid print or use a multi filament system like an AMS
- For any questions or suggestions, message me on [Slack](https://hackclub.enterprise.slack.com/team/U0BQTTC3L73) or [Discord](https://discord.com/users/1336282411390074922)! I'd love to hear what you think :)

## Schematic
![Schematic](<Renders and Diagrams/Schematic.png>)

## PCB
![PCB](<Renders and Diagrams/PCB-Render.png>)

## AI Disclosure
- Literally nothing here was made with AI. The only thing I can think of is when I didnt know how to do stuff in Blender, (like change the lighting, etc) I asked ChatGPT (basic plan btw-)

