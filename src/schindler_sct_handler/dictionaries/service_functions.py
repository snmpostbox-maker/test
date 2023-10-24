S_FUNC_BY_ID = {
    0: ["UNKNOWN FUNC",
        (
            ('unknown', 'unknown', 0, 'unknown'),
        )
        ],
    1: ["LOCK_FLOOR_CALL_ALLOC_LIFT",
        (
            ('state', 'BOOLEAN', 1, 'cv'),
            ('side', 'SIDE_TYPE', 1, 'cv'),
            ('floor', 'CHAR', 1, 'cv')
        )
        ],
    2: ['AVAILABLE_FOR_GROUP',
        (
            ('source_id', 'CHAR_SOURCE', 1, 'cv'),
            ('available', 'BOOLEAN', 1, 'cv')
        )
        ],
    3: ['SIMULATED_CALL',
        (
            ('sim_type', 'SIM_TYPE', 1, 'cv'),
            ('side', 'SIDE_TYPE', 1, 'cv'),
            ('floor', 'CHAR', 1, 'cv'),
            ('side_mask', 'SIDE_MASK', 1, 'cv'),
            ('door_time', 'SHORT', 2, 'cv'),
            ('check_locked', 'BOOLEAN', 1, 'cv'),
        )
        ],
    4: ['CANCEL_CALLS',
        (
            ('call_type', 'CALL_TYPE', 1, 'cv'),
            ('side', 'SIDE_TYPE', 1, 'cv'),
            ('dir', 'DIR_TYPE', 1, 'cv'),
            ('floor', 'CHAR', 1, 'cv'),
        )
        ],
    5:
        ["CALL_LOCK_RANGE",
         (
             ('state', 'BOOLEAN', 1, 'cv'),
             ('call_type_1', 'CALL_TYPE_1', 1, 'cv'),
             ('source_id', 'CALL_LOCK_SOURCE', 1, 'cv'),
             ('start_floor', 'CHAR', 1, 'cv'),
             ('end_floor', 'CHAR', 1, 'cv'),
         )
         ],
    6: ['NEW_CALL_BHVR_MODE',
        (
            ('validate_mode', 'VALIDATE_MODE', 1, 'cv'),
            ('min_load_mode', 'MINIMAL_LOAD_MODE', 1, 'cv'),
            ('full_load_mode', 'FULL_LOAD_MODE', 1, 'cv'),
            ('floor_lock_mode', 'FLOOR_LOCK_OVERRIDE_MODE', 1, 'cv'),
            ('dummy', 'PARKING_MODE', 1, 'cv'),
            ('gong_mode', 'GONG_MODE', 1, 'cv'),
            ('floor_signal', 'FLOOR_SIG_MODE', 1, 'cv'),
            ('pos_disp_mode', 'POS_DISP_MODE', 1, 'cv'),
            ('pos_disp_type', 'POS_DISP_TYPE', 1, 'cv'),
        )
        ],
    7: ['NEW_CABIN_BHVR_MODE',
        (
            ('cabin_soll_id', 'VXT_T_SERV_MODE', 1, 'cv'),
        )
        ],
    8: ['CABIN_EVENT',
        (
            ('cabin_event', 'MESSAGE_TYPE', 1, 'cv'),
        )
        ],
    9: ['SET_OUTPUT_LIFT',
        (
            ('output_id', 'SHORT', 2, 'cv'),
            ('attr_1', 'CHAR', 1, 'cv'),
            ('attr_2', 'CHAR', 1, 'cv'),
            ('data_length', 'CHAR', 1, 'cv'),
            ('state', 'VXT_STATE', 1, 'cv'),
            ('pulsewidth', 'CHAR', 1, 'cv'),
            ('data_x', 'CHAR', 1, 'cv'),
        )
        ],
    10: ['SET_OUTPUT_GROUP',
        (
            ('output_id', 'SHORT', 2, 'cv'),
            ('attr_1', 'CHAR', 1, 'cv'),
            ('attr_2', 'CHAR', 1, 'cv'),
            ('data_length', 'CHAR', 1, 'cv'),
            ('state', 'VXT_STATE', 1, 'cv'),
            ('pulsewidth', 'CHAR', 1, 'cv'),
            ('data_x', 'CHAR', 1, 'cv'),
        )
        ],
    11: ['SET_TIMEOUT',
         (
             ('timeout_id', 'CHAR', 1, 'cv'),
             ('timeout_typ', 'CHAR', 1, 'cv'),
             ('service_id', 'VXT_T_SERV_MODE', 1, 'cv'),
             ('delay', 'SHORT', 2, 'cv'),
         )
         ],
    12: ['CLEAR_ALL_SERV_TIMER',
         (
             ('service_id', 'VXT_T_SERV_MODE', 1, 'cv'),
         )
         ],
    13: ['CLEAR_ONE_SERV_TIMER',
         (
             ('timeout_id', 'CHAR', 1, 'cv'),
         )
         ],
    14: ['SC_DELAY',
         (
             ('delay', 'SHORT', 2, 'cv'),
         )],
    15: ['SET_TRAVEL_DIR',
         (
             ('direction', 'DIR_TYPE', 1, 'cv'),
         )
         ],
    16: ['CHANGE_SERV_PRIO',
         (
             ('service_id', 'CHAR', 1, 'cv'),
             ('priority', 'VXT_T_SERV_MODE', 1, 'cv'),
         )
         ],
    17: ['SET_SERV_PHASE',
         (
             ('service_id', 'VXT_T_SERV_MODE', 1, 'cv'),
             ('next_phase', 'CHAR', 1, 'cv'),
         )
         ],
    18: ['SET_SERV_RECALL_PHASE',
         (
             ('service_id', 'VXT_T_SERV_MODE', 1, 'cv'),
             ('recall_phase', 'CHAR', 1, 'cv'),
         )
         ],
    19: ['SET_SERV_NON_VOLATILE',
         (
             ('service_id', 'VXT_T_SERV_MODE', 1, 'cv'),
             ('non_volatile', 'BOOLEAN', 1, 'cv'),
         )
         ],
    20: ['SET_RELAIS_RIB',
         (
             ('state', 'BOOLEAN', 1, 'cv'),
         )
         ],
    21: ['SET_RELAIS_RE_A',
         (
             ('state', 'BOOLEAN', 1, 'cv'),
         )
         ],
    22: ['SET_CABIN_BUZZER',
         (
             ('source_id', 'CHAR_SOURCE', 1, 'cv'),
             ('buzzer_type', 'CHAR_BUZZER', 1, 'cv'),
             ('side', 'SIDE_TYPE', 1, 'cv'),
             ('state', 'VXT_STATE', 1, 'cv'),
             ('pulsewidth', 'CHAR', 1, 'cv'),
         )
         ],
    23: ['SET_ASYNCH_FLAG',
         (
             ('flag_id', 'CHAR', 1, 'cv'),
             ('status', 'BOOLEAN', 1, 'cv'),
         )
         ],
    24: ['SET_INPUT_LIFT',
        (
            ('input_id', 'SHORT', 2, 'cv'),
            ('attr_1', 'CHAR', 1, 'cv'),
            ('attr_2', 'CHAR', 1, 'cv'),
            ('data_length', 'CHAR', 1, 'cv'),
            ('state', 'VXT_STATE', 1, 'cv'),
            ('data_x', 'CHAR', 1, 'cv'),
        )
        ],
    25: ['SET_INPUT_GROUP',
        (
            ('input_id', 'SHORT', 2, 'cv'),
            ('attr_1', 'CHAR', 1, 'cv'),
            ('attr_2', 'CHAR', 1, 'cv'),
            ('data_length', 'CHAR', 1, 'cv'),
            ('state', 'VXT_STATE', 1, 'cv'),
            ('data_x', 'CHAR', 1, 'cv'),
        )
        ],
    26: ['SET_SERVICE_FLAG',
         (
             ('flag_id', 'CHAR', 1, 'cv'),
             ('status', 'BOOLEAN', 1, 'cv'),
         )
         ],
    27: ['SET_SERVICE_VAR',
         (
             ('var_id', 'CHAR', 1, 'cv'),
             ('var_value', 'UN_SHORT', 2, 'cv'),
         )
         ],
    28: ['SEND_TELEGRAM',
        (
            ('tel_grp', 'VCOM_INFO_TYPE', 1, 'cv'),
            ('lift_id', 'VCOM_INFO_TYPE', 1, 'cv'),
            ('tel_id', 'VCOM_INFO_TYPE_SHORT', 2, 'cv'),
            ('attr_1', 'VCOM_INFO_TYPE', 1, 'cv'),
            ('attr_2', 'VCOM_INFO_TYPE', 1, 'cv'),
            ('data_length', 'VCOM_TEL_TYPE', 1, 'cv'),
            ('data_0', 'VCOM_TEL_TYPE', 1, 'cv'),
            ('data_1', 'VCOM_TEL_TYPE', 1, 'cv'),
            ('data_2', 'VCOM_TEL_TYPE', 1, 'cv'),
            ('data_3', 'VCOM_TEL_TYPE', 1, 'cv'),
            ('data_4', 'VCOM_TEL_TYPE', 1, 'cv'),
            ('data_5', 'VCOM_TEL_TYPE', 1, 'cv'),
            ('data_6', 'VCOM_TEL_TYPE', 1, 'cv'),
            ('data_7', 'VCOM_TEL_TYPE', 1, 'cv'),
            ('data_8', 'VCOM_TEL_TYPE', 1, 'cv'),
            ('data_9', 'VCOM_TEL_TYPE', 1, 'cv'),
        )
        ],
    29: ['OUT_CALL_ACK',
         (
             ('lamp_type', 'VXT_T_OUT_CALL_ACK', 2, 'cv'),
             ('side', 'VXT_T_SIDE', 1, 'cv'),
             ('dir', 'VXT_T_DIR', 1, 'cv'),
             ('floor', 'CHAR', 1, 'cv'),
             ('state', 'BOOLEAN', 1, 'cv'),
         )
         ],
    30: ['CAR_CALL_CONTROL',
         (
             ('state', 'BOOLEAN', 1, 'cv'),
         )
         ],
    31: ['UPDATE_CALL_LOCK',
         (
             ('start_floor', 'CHAR', 1, 'cv'),
             ('end_floor', 'CHAR', 1, 'cv'),
             ('side', 'VXT_T_SIDE', 1, 'cv'),
             ('lock', 'BOOLEAN', 1, 'cv'),
             ('call_type', 'CALL_TYPE', 1, 'cv'),
         )
         ],
    32: ['CANCEL_CALLS_RANGE',
         (
             ('call_type', 'CALL_TYPE', 1, 'cv'),
             ('side', 'VXT_T_SIDE', 1, 'cv'),
             ('dir', 'DIR_TYPE', 1, 'cv'),
             ('start_floor', 'CHAR', 1, 'cv'),
             ('end_floor', 'CHAR', 1, 'cv'),
         )
         ],
    33: ['SET_LAMP_LAB',
         (
             ('state', 'BOOLEAN', 1, 'cv'),
         )
         ],
    34: ['GET_TELEGRAM',
        (
            ('tel_grp', 'VCOM_INFO_TYPE', 1, 'cv'),
            ('lift_id', 'VCOM_INFO_TYPE', 1, 'cv'),
            ('tel_id', 'VCOM_INFO_TYPE_SHORT', 2, 'cv'),
            ('attr_1', 'VCOM_INFO_TYPE', 1, 'cv'),
            ('attr_2', 'VCOM_INFO_TYPE', 1, 'cv'),
        )
        ],
    35: ['SET_SERV_STATE',
         (
             ('service_id', 'CHAR', 1, 'cv'),
             ('state', 'BOOLEAN', 1, 'cv'),
         )
         ],
    36: ['INCR_SERVICE_VAR',
         (
             ('var_id', 'CHAR', 1, 'cv'),
             ('incr_val', 'SHORT', 2, 'cv'),
         )
         ],
    37: ['DECR_SERVICE_VAR',
         (
             ('decr_val', 'CHAR', 1, 'cv'),
             ('incr_val', 'SHORT', 2, 'cv'),
         )
         ],
    38: ['UN_REQUEST_TELEGRAM',
        (
            ('tel_grp', 'VCOM_INFO_TYPE', 1, 'cv'),
            ('lift_id', 'VCOM_INFO_TYPE', 1, 'cv'),
            ('tel_id', 'VCOM_INFO_TYPE_SHORT', 2, 'cv'),
            ('attr_1', 'VCOM_INFO_TYPE', 1, 'cv'),
            ('attr_2', 'VCOM_INFO_TYPE', 1, 'cv'),
            ('un_request', 'CHAR', 1, 'cv'),
        )
        ],
    39: ['SET_TRANS_MODE_CABIN_CALLS',
         (
             ('trans_mode', 'EDGE_TYPE', 1, 'cv'),
         )
         ],
    40: ['SEND_CABIN_CALL',
         (
             ('side', 'SIDE_TYPE', 1, 'cv'),
             ('floor', 'CHAR', 1, 'cv'),
             ('state', 'VXT_STATE', 1, 'cv'),
             ('lock_check', 'BOOLEAN', 1, 'cv'),
         )
         ],
    41: ['SET_INTERLOCK_MASK',
        (
            ('source_id', 'CHAR_SOURCE', 1, 'cv'),
            ('state', 'BOOLEAN', 1, 'cv')
        )
        ],
    42: ['IS_FLOOR_CALL_LOCKED',
         (
             ('floor', 'CHAR', 1, 'cv'),
             ('side', 'SIDE_TYPE', 1, 'cv'),
             ('dir', 'DIR_TYPE', 1, 'cv'),
             ('lift', 'CHAR', 1, 'cv'),
             ('return_flag_nr', 'SERV_FLAG', 1, 'c'),
         )
         ],
    43: ['IS_CABIN_CALL_LOCKED',
         (
             ('floor', 'CHAR', 1, 'cv'),
             ('side', 'SIDE_TYPE', 1, 'cv'),
             ('lift', 'CHAR', 1, 'cv'),
             ('return_flag_nr', 'SERV_FLAG', 1, 'c'),
         )
         ],
    44: ['CALL_LOCK_MASK',
         (
             ('state', 'BOOLEAN', 1, 'cv'),
             ('call_type_1', 'CALL_TYPE_1', 1, 'cv'),
             ('source_id', 'CALL_LOCK_SOURCE', 1, 'cv'),
             ('fl_mask_8_1', 'Floor_Mask8', 1, 'cv'),
             ('fl_mask_16_9', 'Floor_Mask16', 1, 'cv'),
             ('fl_mask_24_17', 'Floor_Mask24', 1, 'cv'),
             ('fl_mask_32_25', 'Floor_Mask32', 1, 'cv'),
             ('fl_mask_40_33', 'Floor_Mask40', 1, 'cv'),
             ('fl_mask_48_41', 'Floor_Mask48', 1, 'cv'),
             ('fl_mask_56_49', 'Floor_Mask56', 1, 'cv'),
             ('fl_mask_64_57', 'Floor_Mask64', 1, 'cv'),
             ('fl_mask_72_65', 'Floor_Mask72', 1, 'cv'),
             ('fl_mask_80_73', 'Floor_Mask80', 1, 'cv'),
             ('fl_mask_88_81', 'Floor_Mask88', 1, 'cv'),
             ('fl_mask_96_89', 'Floor_Mask96', 1, 'cv'),
         )
         ],
    45: ['SET_DOOR_OPEN_TIME',
         (
             ('time', 'CHAR', 2, 'cv'),
         )
         ],
    46: ['CALL_LOCK_MASK_OFFSET',
         (
             ('state', 'BOOLEAN', 1, 'cv'),
             ('call_type_1', 'CALL_TYPE_1', 1, 'cv'),
             ('source_id', 'CALL_LOCK_SOURCE', 1, 'cv'),
             ('mask_offset', 'CHAR', 1, 'cv'),
             ('fl_mask_8_1', 'Floor_Mask8', 1, 'cv'),
             ('fl_mask_16_9', 'Floor_Mask16', 1, 'cv'),
             ('fl_mask_24_17', 'Floor_Mask24', 1, 'cv'),
             ('fl_mask_32_25', 'Floor_Mask32', 1, 'cv'),
             ('fl_mask_40_33', 'Floor_Mask40', 1, 'cv'),
             ('fl_mask_48_41', 'Floor_Mask48', 1, 'cv'),
             ('fl_mask_56_49', 'Floor_Mask56', 1, 'cv'),
             ('fl_mask_64_57', 'Floor_Mask64', 1, 'cv'),
             ('fl_mask_72_65', 'Floor_Mask72', 1, 'cv'),
             ('fl_mask_80_73', 'Floor_Mask80', 1, 'cv'),
         )
         ],
    47: ['UNKNOWN SERVICE FUNCTION 47',
         (
             ('unknown parameter', 'SHORT', 1, 'cv'),
         )
         ],
    48: ['UNKNOWN SERVICE FUNCTION 48',
         (
            ('unknown parameter 1', 'SHORT', 1, 'cv'),
            ('unknown parameter 2', 'SHORT', 1, 'cv'),
            ('unknown parameter 3', 'SHORT', 1, 'cv'),
            ('unknown parameter 4', 'SHORT', 1, 'cv'),
            ('unknown parameter 5', 'SHORT', 1, 'cv'),
            ('unknown parameter 6', 'SHORT', 1, 'cv'),
            ('unknown parameter 7', 'SHORT', 1, 'cv'),
            ('unknown parameter 8', 'SHORT', 1, 'cv'),
         )
         ],
    52: ['UNKNOWN SERVICE FUNCTION 52',
         (
         )
         ],
    53: ['UNKNOWN SERVICE FUNCTION 53',
         (
             ('unknown parameter 1', 'SHORT', 2, 'cv'),
             ('unknown parameter 2', 'SHORT', 2, 'cv'),
             ('unknown parameter 3', 'SHORT', 2, 'cv'),
         )
         ],
}
