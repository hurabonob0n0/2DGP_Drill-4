from pico2d import *

open_canvas()

animation_data = [
    {
        'sheet': pico2d.load_image('Attack1L.png'),
        'frames': 14, 'w': 207, 'h': 237, 'total_h': 237
    },
    {
        'sheet': pico2d.load_image('Attack2L.png'),
        'frames': 18, 'w': 343, 'h': 287, 'total_h': 287
    },
    {
        'sheet': pico2d.load_image('Attack3L.png'),
        'frames': 15, 'w': 413, 'h': 364, 'total_h': 364
    },
    {
        'sheet': pico2d.load_image('Attack4L.png'),
        'frames': 11, 'w': 575, 'h': 445, 'total_h': 445
    }
]