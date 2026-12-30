import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers

keyboard = KMKKeyboard()
keyboard.modules.append(Layers())

# 1. EXACT PINS FROM YOUR SCHEMATIC
keyboard.col_pins = (
    board.GP4, board.GP5, board.GP6, board.GP7, board.GP8,
    board.GP9, board.GP10, board.GP11, board.GP12
)
keyboard.row_pins = (
    board.GP0, board.GP1, board.GP2, board.GP3
)
keyboard.diode_direction = DiodeOrientation.COL2ROW

# 2. MATRIX COORDINATE MAPPING (34 Keys)
keyboard.coord_mapping = [
    0,  1,  2,  3,  4,  5,  6,  7,  8,
    9,  10, 11, 12, 13, 14, 15, 16,
    18, 19, 20, 21, 22, 23, 24, 25, 26,
    27, 28, 29, 30, 31, 32, 33, 34,
]

# 3. KEYMAP (34 Keys per layer)
FN1 = KC.LT(1, KC.SPC)
FN2 = KC.MT(KC.SPC, KC.LALT)

keyboard.keymap = [
    # Layer 0: Base QWERTY
    [
        KC.Q,    KC.W,    KC.E,    KC.R,    KC.T,    KC.Y,    KC.U,    KC.I,    KC.BSPC,
        KC.CAPS,  KC.O,    KC.P,    KC.A,    KC.S,    KC.D,    KC.F,    KC.ENT,
        KC.LSFT, KC.G,    KC.H,    KC.J,    KC.K,    KC.L,    KC.Z,    KC.X,    KC.C,
        KC.LCTL, KC.V, KC.B, FN2,  FN1,     KC.N, KC.M, KC.LWIN,
    ],
    # Layer 1: Numbers & Symbols (Hold FN1)
    [
        KC.N1,   KC.N2,   KC.N3,   KC.N4,   KC.N5,   KC.N6,   KC.N7,   KC.N8,   KC.DEL,
        KC.ESC,  KC.N9,   KC.N0,   KC.MINS, KC.EQL,  KC.LBRC, KC.RBRC, KC.BSLS,
        KC.TRNS, KC.SCLN, KC.QUOT, KC.COMM, KC.DOT,  KC.SLSH, KC.GRV,  KC.TRNS, KC.PGUP,
        KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.HOME, KC.PGDN, KC.END,
    ]
]

if __name__ == '__main__':
    keyboard.go()