B_FUNC_BY_ID = {
    2: ['MASK_ALL_DOOR_DEVICES',
        (
            ('Rev_device_1', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_2', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_3', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_4', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_5', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_6', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_7', 'MASK_DOOR', 1, 'c'),
            ('Fin_tim_flag_AND_Door_tim_red_mo', 'DOOR_MOD', 1, 'c')
        )
        ],
    4: ['MASK_DOOR_FINAL_TIMER',
        (
            ('Rev_device_1', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_2', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_3', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_4', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_5', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_6', 'MASK_DOOR', 1, 'c'),
            ('Rev_device_7', 'MASK_DOOR', 1, 'c')
        )
        ],
    5: ['BLOCK_DRIVE',
        (
        )
        ],
    6: ['CLOSE_DOOR',
        (
        )
        ],
    7: ['CLOSE_DOOR_IMMEDIATE',
        (
        )
        ],
    8: ['OPEN_DOOR',
        (
        )
        ],
    9: ['RELEASE_DRIVE',
        (
        )
        ],
    10: ['SET_DIR_CHANGE_MODE',
        (
            ('dir_mode', 'BOOLEAN', 1, 'c'),
        )
        ],
    11: ['SET_TRIP_TYPE',
        (
            ('source_id', 'CHAR_SOURCE', 1, 'cv'),
            ('available', 'BOOLEAN', 1, 'cv')
        )
        ],
    12: ['TRAVEL_TO_DEST',
        (
        )
        ],
    13: ['KEEP_DOOR_OPEN',
         (
             ('delay', 'SHORT', 2, 'c'),
         )
         ],
    14: ['WAIT',
         (
         )
         ],
    15: ['CHANGE_CAB_LIGHT_MODE',
         (
             ('state', 'CHAR_MODE', 1, 'c'),
         )
         ],
    16: ['CHANGE_VENTILATOR_MODE',
         (
             ('state', 'CHAR_MODE', 1, 'c'),
         )
         ],
    17: ['SET_DOOR_SPEED',
         (
             ('speed', 'DOOR_SPEED_TYPE', 1, 'c'),
         )
         ],
    18: ['DOOR_OPEN_WITH_ADT',
         (
             ('Time_reduction_mode', 'DOOR_MODE', 1, 'c'),
         )
         ],
    19: ['SET_MAGNETIC_BRAKE_MODE',
         (
             ('brake_mode', 'BOOLEAN', 1, 'c'),
         )
         ],
    20: ['SET_DRIVE_SPEED_MODE',
         (
             ('speed', 'DRIVE_SPEED_TYPE', 1, 'c'),
             ('value', 'SHORT', 2, 'c'),
         )
         ],
    21: ['SET_EARLY_DOOR_OPENING',
         (
             ('state', 'BOOLEAN', 1, 'c'),
         )
         ],
    22: ['SET_DRIVE_ACCEL',
         (
             ('Accel', 'DRIVE_SPEED_TYPE', 1, 'c'),
         )
         ],
    23: ['SET_CALL_LOCK_MODE',
         (
             ('check_lock', 'BOOLEAN', 1, 'c'),
         )
         ],
    24: ['FORCE_DOOR_OPEN',
         (
             ('open_time', 'SHORT', 2, 'c'),
             ('side_mask', 'SIDE_MASK', 1, 'c')
         )
         ],
    25: ['BLOCK_DOOR',
         (
         )
         ],
    26: ['SET_AUTO_DOOR_OPENING_MODE',
         (
             ('door_opening_mode', 'BOOLEAN', 1, 'c'),
         )
         ],
    27: ['MANIPULATE_DOORS',
         (
             ('Door_1_Command', 'CHAR_COMMAND', 1, 'c'),
             ('Door_1_Param', 'CHAR_PARAMETER', 1, 'c'),
             ('Door_20_Command', 'CHAR_COMMAND', 1, 'c'),
             ('Door_20_Param', 'CHAR_PARAMETER', 1, 'c'),
             ('Door_30_Command', 'CHAR_COMMAND', 1, 'c'),
             ('Door_30_Param', 'CHAR_PARAMETER', 1, 'c')
         )
         ],
    29: ['RELEASE_DOOR',
         (
         )
         ],
    30: ['SET_AUTO_DOOR_MOTION_MODE',
         (
             ('Door_motion_mode', 'BOOLEAN', 1, 'c'),
         )
         ],
    32: ['MASK_ALL_DOOR_DEVICES_S1',
         (
             ('Rev_device_1', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_2', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_3', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_4', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_5', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_6', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_7', 'MASK_DOOR', 1, 'c'),
             ('Fin_tim_flag_AND_Door_tim_red_mo', 'DOOR_MOD', 1, 'c')
         )
         ],
    33: ['MASK_ALL_DOOR_DEVICES_S2',
         (
             ('Rev_device_1', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_2', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_3', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_4', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_5', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_6', 'MASK_DOOR', 1, 'c'),
             ('Rev_device_7', 'MASK_DOOR', 1, 'c'),
             ('Fin_tim_flag_AND_Door_tim_red_mo', 'DOOR_MOD', 1, 'c')
         )
         ],
    34: ['STOP_DOOR',
         (
             ('side_mask', 'SIDE_MASK', 1, 'c'),
         )
         ],
    35: ['MASK_DOOR_DEVICE_S1',
         (
             ('Rev_device_1', 'MASK_DOOR', 1, 'c'),
         )
         ],
    36: ['MASK_DOOR_DEVICE_S2',
         (
             ('Rev_device_1', 'MASK_DOOR', 1, 'c'),
         )
         ],
    37: ['UNKNOWN BASIC FUNCTION 37',
         (
             ('Rev_device_1', 'MASK_DOOR', 1, 'c'),
         )
         ],
    3: ['UNKNOWN BASIC FUNCTION 3',
         (
             ('unknown parameter', 'BOOLEAN', 1, 'c'),
         )
         ],

}
