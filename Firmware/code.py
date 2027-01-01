import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.media_keys import MediaKeys
from kmk.modules.holdtap import HoldTap

keyboard = KMKKeyboard()

layers = Layers()
holdtap = HoldTap()
encoder_handler = EncoderHandler()

keyboard.modules = [layers, holdtap, encoder_handler]
keyboard.extensions.append(MediaKeys())

# 1. Pins, refer to the schematic. File path: Main/Renders and Diagrams/Schematic.png
keyboard.col_pins = (
    board.GP4, board.GP5, board.GP6, board.GP7, board.GP8,
    board.GP9, board.GP10, board.GP11, board.GP12
)
keyboard.row_pins = (
    board.GP0, board.GP1, board.GP2, board.GP3
)
keyboard.diode_direction = DiodeOrientation.COL2ROW

encoder_handler.pins = (
    (board.GP26, board.GP27, board.GP28),
)

# 2. Matrix Map - 34 keys, also refer the schematic! - File path: Main/Renders and Diagrams/Schematic.png
keyboard.coord_mapping = [
    0,  1,  2,  3,  4,  5,  6,  7,  8,
    9,  10, 11, 12, 13, 14, 15, 16,
    18, 19, 20, 21, 22, 23, 24, 25, 26,
    27, 28, 29, 30, 31, 32, 33, 34,
]



# 3. Key Function Variable things (idk exactly what this is called)
FN1 = KC.LT(1, KC.SPC)
FN2 = KC.MT(KC.SPC, KC.LALT)

# 4. Keyboard layout mapping - Change this if you wanna customize what each key does

keyboard.keymap = [
    # Layer 0: Base layer - Cant get an exact QWERTY layout buut yea
    [
        KC.Q,    KC.W,    KC.E,    KC.R,    KC.T,    KC.Y,    KC.U,    KC.I,    KC.BSPC,
        KC.CAPS,  KC.O,    KC.P,    KC.A,    KC.S,    KC.D,    KC.F,    KC.ENT,
        KC.LSFT, KC.G,    KC.H,    KC.J,    KC.K,    KC.L,    KC.Z,    KC.X,    KC.C,
        KC.LCTL, KC.V, KC.B, FN2,  FN1,     KC.N, KC.M, KC.LWIN,
    ],
    # Layer 1: Activatd by holding FN1 (right space) + preferred key and activates other stuff!!
    [
        KC.N1,   KC.N2,   KC.N3,   KC.N4,   KC.N5,   KC.N6,   KC.N7,   KC.N8,   KC.DEL,
        KC.ESC,  KC.N9,   KC.N0,   KC.MINS, KC.EQL,  KC.LBRC, KC.RBRC, KC.BSLS,
        KC.TRNS, KC.SCLN, KC.QUOT, KC.COMM, KC.DOT,  KC.SLSH, KC.GRV,  KC.TRNS, KC.PGUP,
        KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.HOME, KC.PGDN, KC.END,
    ]
]


# 5. Rotary Encoder - Changes volume

encoder_handler.map = [
    ((KC.VOLD, KC.VOLU, KC.MUTE),),  # Layer 0: Volume Down, Volume Up, Mute
    ((KC.VOLD, KC.VOLU, KC.MPLY),),  # Layer 1: Volume Down, Volume Up, Play/Pause
]


if __name__ == '__main__':
    keyboard.go()