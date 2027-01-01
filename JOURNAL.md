![Thumbnail](<Renders and Diagrams/ThumbnailRender.png>)

## Project Information
- **Total Time Tracked:**
    - ~~Ship 01: 19h18m. Click [here](https://github.com/Pixelated-Pancake/Pancake-34.6/commit/f1d783345209ee078972811feaf915ee107bbf01) for the last commit of this ship~~ **UNSHIPPED**
    - Ship 01: 23h59m Click [here](https://github.com/Pixelated-Pancake/Pancake-34.6/commit/d54619e6b49e2e7044c85005f84250bcdcc9d608) for the last commit of this ship.
    - Ship 02:
- **Cost:** $57.61 if you need to buy filament, or $41.61 if you have filament already
- **Difficulty:** Moderate
- **Version:** 1
- **Notes:** 
    - Date format is in DD / MM / YYYY
    - This is a 34.6% keyboard, next time I'll make something more conventional like a 75% one
    - In this repo, I, for some reason, use the terms 'USB-C' and 'Micro USB' interchangeably. This board relies entirely on Micro USB **ONLY**, unless you decide to use an external adapter. In the case that an external adapter is used, ensure it has the capability to transfer data too.
    - If you decide to use the Orpheus Pico for this, the connection used is a USB C cable and just take those terms as fit.

## Resources I used
- [Keeb](https://keeb.hackclub.com/)
- [Hackpad](https://hackpad.hackclub.com/)
- [Split Keyboard (Fabricate)](https://fabricate.hackclub.com/docs/guides-split-keyboard)
- [FCSTD to STEP converter](https://www.innerscene.com/tools/fcstd-to-step)
- [URL to QR Code converter](https://www.qrcode-monkey.com/) -- This has no watermark!
- [How to Design Mechanical Keyboard Plates and Cases by Joe Scotto](https://www.youtube.com/watch?v=7azQkSu0m_U)
- [Keyboard Layout Tool](https://www.keyboard-layout-editor.com/)
- [Plate Generator](https://kbplate.ai03.com/) -- Allows you to set tolerances!!
- [Firmware guide for the Rotary Encoder](https://www.youtube.com/watch?v=ILELVP0kFl8)

## 11 / 12 / 2026
- Started this!! Created the schematic
- Learnt how to organise the schematic and like draw boxes around everything lol.
- For now, I'm using the Raspberry Pi Pico as the microcontroller, and a 10x4 matrix with 35 keys <br><br>
<img src="Pictures/Schematic01.png" width="60%"> <br>

- My dumbass accidentally selected the RP2040 instead of the Pi Pico T_T changed it without too many problems
- Making schematics is kinda fun ngl. I'm thinking of making this project every few months / once a year (since I'll probably finish this nearing 2027) so I can see how much I've improved.
- I changed some stuff, and added a rotary encoder and an OLED screen. <br><br>
<img src="Pictures/Schematic02.png" width="60%">

- I'm not tooooo happy with the layout so prob gonna add some of the following stuff
    - Stabilizers
    - Mounting holes
    - Better layout cuz this isnt too good.


## 12 / 12 / 2026
- Added stabilizers and mounting holes <br><br>
<img src="Pictures/Schematic_Stabilizers&MountingHoles.png" width="40%">

- Updated the switch matrix - removed some keys to make existing ones bigger <br><br>
<img src="Pictures/SwitchMatrix.png" width="60%">

- The text is just the keys that are big and need a stabilizer.
- Assigned Footprints (had to reupload the OLED footprint)
- Probably gonna keep improving on the schematic, mainly the switch matrix cuz rn I'm just winging it
- PCB design gonna take a while cuz its super repetitive lol 
- Bottom row of keys on KiCad's PCB editor: (gotta finish adding the diodes)<br><br>
<img src="Pictures/BottomRowPCB.png"><br>

- This took me like 10 mins cuz I gotta find the appropriate uh switches so the routing is easy where I can just draw a straight-line trace

- First row DONE. Idk if there's a better way to do this but wow this is slow- only uh 4 more (bigger) rows to go :p<br><br>
<img src="Pictures/BottomRowPCBCompleted.png"><br>

- It's getting late so I'm not gonna finish the routing today, I'll finish it as soon as I can. Here's my progress tho! <br><br>
<img src="Pictures/HalfDoneRouting.png"><br>

- I'm enjoying hardware a lot, its super fun! Routing PCB's is a skill I need to master, cuz rn mine dont look the best, buuut its not too big of a problem so it should be fine. I also need to become more efficient with KiCad omg..
- I might have to ditch the OLED cuz I cant seem to fit it in without REALLY squeezing it in. Gotta reconsider that.

## 13 / 12 / 2026
- Finished routing the PCB + added a boundary! (edge cuts)<br><br>
<img src="Pictures/PCBCompleted.png"><br>

- Needa work on the routing maybe, but looks good. 
- Gonna start working on the cage soon
- Ran the DRC and there was one error, the ground fill didnt touch a pin on the pico so had to use a via to connect it to another pin
- i just realized my traces were too thin. So I'm gonna have to do it again UAGESBGXFLKSBN HELP
- Also gotta decide if I wanna put the diodes on the top of the PCB or on the bottom

## 14 / 12 / 2026
- Added 3D Models for the keys
- Thickened GND traces to 0.5mm (might have to go thicker buut I alr have a GND net so not too necessary)
- Tried adding silkscreen but I'm facing some issues so gotta fix that up net time
- PCB's almost done. Silkscreen then ready for rendering on Blender :> YIPPEEE
- Update: Silkscreen fixed - just some issues in the properties tab.
- I also added some cool silkscreen art: <br><br>
<img src="Pictures/SilkscreenartPCB.png"><br>

- Fun fact: See the flipped sticker (cuz it's on the back of the PCB)? It's this sticker here: <br><br>

<img src="Pictures/OrpheusStickerWebsite.png" width="50%"><br>


- Find stickers here: https://stickers.hackclub.com/catalog
- Got some really cool renders of the PCB! Gotta learn lighting in blender tho :p<br><br>
<img src="Pictures/PCBSilkscreenFRONT.png"><br><img src="Pictures/PCBSilkscreenBACK.png">


## 15 / 12 / 2026
- I had an idea-<BR><br>
<img src="Pictures/QRPCB.png"><br>

- So uh I added a QR code and a link on the back of my PCB, both direct you to this Github repository
- Fun fact I actually measured it to make sure the QR code was scannable, since it's only 10x10mm (Anything bigger and it got clipped by some pins)<br><br>
<img src="Pictures/QRMeasure.png"><br>

- So I used a plate generator to make a plate for the keys, but it did not turn out too well. There are'nt any tolerances so that's an issue <br><br>
<img src="Pictures/PlateonPCB.png"><br>

- I need a plate generator that either can account for tolerances, or I gotta space the keys on my PCB perfectly, which I did to the best of my extent, but ig I gotta redo it if I cant gen a plate with tolerances added.
- The plate generator also does not factor in the RPI Pico or the rotary encoder, so I'm going to have to edit the plate to add those sections myself, along with the case
- Fun fact, I waited 15 mins for the damn step file to load in to Onshape 


## 17 / 12 / 2026
- Fixed some errors on the PCB (A wire had a clearence issue) - Ran DRC successfully with no errors :>
- Got the fabrication files and uploaded them to compare prices.
- With shipping and customs, both Robu.in and JLCPCB have (expensive) prices of $35 for 5 boards- DANG THATS 7H OF WORK WOAH-

## 18 / 12 / 2026
- I couldnt do much for the past 4 days cuz I'm working on Advent, so I'll be free to work on this more after the 23rd.
- However, today, I tried to fix the plate issue by manually dimensioning the sketch generated by the plate generator. However, I failed-<br><br>
<img src="Pictures/DimensionSketch.png" width="40%"><br>

- Honestly, I have two options. Either I find a better plate gen that can account for tolerances, or I manually make the plate. Which WOULD be fine but I gotta manually sketch the stabilizers too so aaaaaaaaaaaaaaaaaaaaaaa
- Might work on this tomorrow since its a holiday. I was only able to get in 12 minutes today :(

## 19 / 12 / 2026
- Added the KiCad project files to Github (I did not use Github desktop for this project)
- I really need to figure out the plate generation thing...
- Added STEP files for the PCB too and also organised the file tree<br><br>
<img src="Pictures/FileTree3DM.png" width="50%">

- Fixed the plate gen!
- It's a new generator (the one on the Hackpad guide) and its SO MUCH BETTER OMG<br><br>
<img src="Pictures/FixedPlateGen.png">

- I thought I'd manually have to do it lol. It wasnt too bad as the ai03 plate generator let me allow for tolerances. It's currently set to allow 0.2mm of tolerance.
- However, this does invite a new problem-
- I need to edit the sketch to allow for the housing of the rotary encoder too and the sketch keeps magnifying / shrinking whenever I try to set dimensions, but its a huge step up so I'm excited to design the case soon.
- I also gotta get to work on the keycaps too!

- Had some free time so I modelled the plate. It's a WIP and I'm calling this version V1. Decided to go for a gasket mount, but Idk if I'll use screws. I have a slide in place mechanism planned and I'll illustrate that when I model the case itself.
- I only took measurements accurate to the nearest mm (for the size of the plate, not for the position between switches and switch hole size)
- It was a pain to sketch out. I've added some pictures below of the measurements and extrudes. 
- The plate, on the left, bottom, and top, has the same measure as the PCB. however, on the right, it's short by 30mm to provide room for the EC11 Rotary Encoder and the Pi Pico<br><br>
![Plate](Pictures/PlateV1Sketch.png)<br>
![Plate](Pictures/PlateV1.png)<br>
- Since it's gonna be a bit structurally weak on the left, and pressing keys like enter or backspace mught cause some issues, I decided to add a 1x3.5mm divider sort of thing that can rest on the PCB. No idea if itll work so gotta ask around. Here's a pic of what I mean:<br><br>
![Bend in Plate](Pictures/PlateV1Bend.png)<br>

- I should also start thinking about the color scheme. I cant go too crazy with the colors cuz the chosen color must be available as a roll of filament for relatively cheap. I might just go with black and white/cream. I'm getting an A1 Mini from Atlantis so I might use that, but since it cant print the case size of about 230x90mm, I might use the Printing Legion since most printers can print upto 256mm^3.

- **PCB Dimensions**
    - 222.5mm length
    - 83.5mm width
    - 1.5mm corner radius

- OMG ITS LIKE 10:30 AND I JUST FINISHED MAKING A PROTOTYPE OF THE CASE<br><br>
![alt text](Pictures/KeyboardPicOnshape.png)<br>

- I can't believe this is finally coming together after 10+ hours - The case is still far from finished, gotta make a hole for the EC11, and cover up the RPI Pico + Encoder section. But hey. It's something :>

- I made some minor edits to the case, filleted the edges, and chamfered the bottom.

- Today was a long day. I did 2h48m on this project. I'm gonna sleep. Goodnight!


## 20 / 12 / 2026

- I have decided that I'm gonna rename this from Pancake V1 to Pancake 34.6% (yes that's the layout size)

- I guess you could round it off to a 35% but who likes rounded numbers

## 21 / 12 / 2026
- Extended the case by 3mm cuz of tolerance
- There are still some issues, so gotta work on it
- Added a cutout for the USB C port!<br><br>
![alt text](Pictures/USBCCutout.png)

# 22 / 12 / 2026
- Redesigned the case, it now prints in two parts so it can even fit on an A1 mini (What I hope to get)
- I gotta adjust some tolerances soon. I messed up the onshape assembly with this one (again)
- Here's a cool pic of the case redesign so far, gotta change the colors of parts, obviously, but here it is <br><br>
![alt text](Pictures/CaseRedesign.png)


## 23 / 12 / 2026
- Made the keycaps and rotary encoder knob!! I used the hardware docs :p<br><br>
![alt text](Pictures/Keycaps.png)<br>

- It was fun! I used the linear pattern
- Stuff made:
    - 1u Keycaps (32x) -- 4 extra in case, prob gonna remove it soon
    - 2u Keycaps (6x)
    - Rotary Encoder Knob for EC11 (1x)

- I think I'm done! just gotta like update the files on Github, get awesome pics by rendering this on blender, choose a color scheme, anddd yeah I'm golden.
- Fixed KiCad project files (did a few modifications with silkscreen)
- Check out [The 3D Models for the keycaps](<3D Models/Keycaps & Switches>)>
- Need to change the colors lowkey- I kinda had them on the default color-
- Mated the keycaps to the switches!<br><br>
![Keyboard](Pictures/OnshapeRender.png)<br>

- Aaaa the rotary encoder knob is off center but idk if I can fix that, that needs an entire PCB redesign :(
- Soo that's something I'll have to work on in v2 maybe

## 24 / 12 / 2026
- Experimented with having an open case design to show off the RPI Pico / Orpheus Pico but decided against it cuz case sizing too weird for that
- RENDERSS (I gotta take pics with better lighting and I got tips from a pro)<br><br>
![Render](Pictures/Render1.png)<br>

- Added .STEP files for the case (Hopefully I dont have to redo these later)

## 25 / 12 / 2026
- GOT A REALLY COOL THUMBNAIL POSTER LOOK <br><br>
![alt text](<Renders and Diagrams/ThumbnailRender.png>)<br>

- This is gonna be at the top of the readme and journal :p
- Finished the README
- Added Fabricaiton files, Renders, and Diagrams.
- Added a blank firmware folder with a main.py file in it for firmware (when I get the parts to make this)
- I also got some renders which can be seen in the renders folder
- On a side note, I finished all 10 days of [Advent](https://advent.hackclub.com/app/) yesterday! That means I GET A PINECILL YIPPEEEEEEEEEE THANKS ALY AND ADVENT PPL <3

## 29 / 12 / 2026
- Break cuz I was OOO for a few days cuz I had to go to an event
- Added a BOM in a .csv format, deleted the old PDF version.
- Ran a DRC, no errors - only silkscreen clip warnings
- Re - uploaded gerbers and kicad project files cuz of some wonky ground plane generation :sob:
- Began to make the firmware, I'm following a youtube tutorial


## 30 / 12 / 2026
- Continued firmware building 
- Added a printables page for 3D models 
- Edited the PCB Render in the readme
- Completed firmware for keys, gotta work on the one for the r_enc as well.
- Started building a website for this lol!! I'm tryna make a cool thing where you reveal the pcb as you hover over the mouse. Check out the progress over at https://pancake-346-website-3lpj.vercel.app/

## 01 / 01 / 2027
- Finished writing the [firmware](Firmware/code.py) file. I didnt fully understand everything cuz it is my first time, but it honestly seemed fun ngl.
- Made tiny changes to the website and fixed some bugs in the repo like I forgot a link over at [this](Pictures/Pictures-README.md) file

---
## Shipped. Everything beyond this will be marked as an update and will be reshipped when I get the parts. Time tracked until this ship: 23h59m.


<hr>

# Notes for V2
- Make sure it's a better layout (preferrably 75%)
- Make keycaps have letters on it
- USB C connectivity or wireless
- OLED screen
- Knob should be centered
- Case design could be way better tbh - must be easier to assemble / take apart without being permanently attached
- Maybe wireless connectivity?
- Better PCB mounting 