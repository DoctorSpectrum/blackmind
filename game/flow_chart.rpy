screen flow_chart():
    tag menu
    default zoom_level = 1.0
    default offset = (0 if day == 0 else (-420 if day == 1 else (-1420 if day == 2 else (-2420 if day == 3 else -3420))))
    default zooming_in = False
    default zooming_out = False
    default scrolling_up = False
    default scrolling_down = False
    default active_control = None
    default show_content = False
    default loaded_node = None

    timer 1.2:
        action SetScreenVariable("show_content", True)

    use game_menu("FLOW\n CHART", 88):

        if (zooming_in):
            timer (0.01):
                action SetScreenVariable("zoom_level", zoom_level + 0.01 if zoom_level < 1 else 1)
                repeat True
        
        if (zooming_out):
            timer (0.01):
                action SetScreenVariable("zoom_level", zoom_level - 0.01 if zoom_level > 0.25 else 0.25)
                repeat True

        if (scrolling_up):
            timer (0.01):
                action SetScreenVariable("offset", offset - 4 if offset > -3900 else -3900)
                repeat True
        
        if (scrolling_down):
            timer (0.01):
                action SetScreenVariable("offset", offset + 4 if offset < 450 else 450)
                repeat True
                    
        if (show_content):
            #text _(str(offset))
            frame:
                xfill True
                yfill True
                xalign 0.5
                yalign 0.0
                background None

                at trans_fade(0.0, 0.5)
                at transform:
                    yoffset offset
                    zoom zoom_level

                grid 15 55:
                    xalign 0.45
                    spacing 5

                    # Row #1
                    null
                    null
                    null
                    null
                    null
                    imagebutton:
                        auto "gui/icons/timeline_node_barbara_%s.png"
                        action SetScreenVariable("loaded_node", "prologue_1")
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #2
                    null
                    null
                    null
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #3
                    null
                    null
                    null
                    null
                    null
                    imagebutton:
                        auto ("gui/icons/timeline_node_music_venue_%s.png" if location == "music_venue" else "gui/icons/timeline_node_restaurant_%s.png")
                        action SetScreenVariable("loaded_node", "prologue_2")
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    
                    # Row #4
                    null
                    null
                    null
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #5
                    null
                    null
                    null
                    if (node_active("prologue_game_over_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_game_over_%s.png"
                            action SetScreenVariable("loaded_node", "prologue_game_over_1")
                    else:
                        null
                    frame:
                        style "timeline_line_horizontal"
                    imagebutton:
                        auto "gui/icons/timeline_node_lloyd_%s.png"
                        action SetScreenVariable("loaded_node", "prologue_3")
                    frame:
                        style "timeline_line_horizontal"
                    if (node_active("prologue_game_over_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_game_over_%s.png"
                            action SetScreenVariable("loaded_node", "prologue_game_over_2")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #6
                    null
                    null
                    null
                    null
                    null
                    if (node_active("a_1_0")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #7
                    null
                    null
                    null
                    null
                    null
                    if (node_active("a_1_0")):
                        imagebutton:
                            auto "gui/icons/timeline_node_morning_%s.png"
                            action SetScreenVariable("loaded_node", "a_1_0")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #8
                    null
                    null
                    null
                    null
                    null
                    if (node_active("a_1_1")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #9
                    null
                    null
                    null
                    null
                    null
                    if (node_active("a_1_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_0"][0] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_1_1")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #10
                    null
                    null
                    null
                    null
                    null

                    if (node_active("a_1_2")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #11
                    null
                    null
                    null
                    null
                    null
                    if (node_active("a_1_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_0"][1] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_1_2")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #12
                    null
                    null
                    null
                    null
                    null
                    if (node_active("a_1_3")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #13
                    null
                    null
                    null
                    null
                    null
                    if (node_active("a_1_3")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_0"][2] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_1_3")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #14
                    null
                    null
                    null
                    null
                    null
                    if (node_active("a_1_4_restaurant")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #15
                    null
                    null
                    if (node_active("a_1_4_restaurant")):
                        frame:
                            style "timeline_line_horizontal_half"
                        frame:
                            style "timeline_line_horizontal"
                        frame:
                            style "timeline_line_horizontal"
                        imagebutton:
                            auto "gui/icons/timeline_node_evening_%s.png"
                            action SetScreenVariable("loaded_node", "a_1_4_restaurant")
                        frame:
                            style "timeline_line_horizontal"
                        frame:
                            style "timeline_line_horizontal"
                        frame:
                            style "timeline_line_horizontal_half"
                    else:
                        null
                        null
                        null
                        null
                        null
                        null
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #16
                    null
                    null
                    if (node_active("a_1_4_restaurant")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("a_1_4_restaurant")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #17
                    null
                    null
                    if (node_active("a_1_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_0"][3] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_1_4")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("c_1_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_eddie_%s.png"
                            action SetScreenVariable("loaded_node", "c_1_4")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #18
                    null
                    null
                    if (node_active("a_2_0")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("c_2_0")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #19
                    null
                    null
                    if (node_active("a_2_0")):
                        imagebutton:
                            auto "gui/icons/timeline_node_morning_%s.png"
                            action SetScreenVariable("loaded_node", "a_2_0")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("c_2_0")):
                        imagebutton:
                            auto "gui/icons/timeline_node_morning_%s.png"
                            action SetScreenVariable("loaded_node", "c_2_0")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #20
                    null
                    null
                    if (node_active("a_2_1")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("c_2_1")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #21
                    null
                    null
                    if (node_active("a_2_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_1"][0] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_2_1")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("c_2_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_c_0"][0] + "_%s.png"
                            action SetScreenVariable("loaded_node", "c_2_1")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #22
                    null
                    null
                    if (node_active("a_2_2")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("c_2_2")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #23
                    null
                    null
                    if (node_active("a_2_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_1"][1] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_2_2")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("c_2_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_c_0"][1] + "_%s.png"
                            action SetScreenVariable("loaded_node", "c_2_2")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #24
                    null
                    null
                    if (node_active("a_2_3")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("c_2_3")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #25
                    null
                    null
                    if (node_active("a_2_3")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_1"][2] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_2_3")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("c_2_3")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_c_0"][2] + "_%s.png"
                            action SetScreenVariable("loaded_node", "c_2_3")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #26
                    null
                    null
                    if (node_active("a_2_4_restaurant")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("c_2_4_restaurant")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #27
                    null
                    if (node_active("a_2_4_restaurant")):
                        frame:
                            style "timeline_line_horizontal_half"
                        imagebutton:
                            auto "gui/icons/timeline_node_evening_%s.png"
                            action SetScreenVariable("loaded_node", "a_2_4_restaurant")
                        frame:
                            style "timeline_line_horizontal_half"
                    else:
                        null
                        null
                        null
                    null
                    null
                    if (node_active("c_2_4_restaurant")):
                        frame:
                            style "timeline_line_horizontal_half"
                        frame:
                            style "timeline_line_horizontal"
                        imagebutton:
                            auto "gui/icons/timeline_node_evening_%s.png"
                            action SetScreenVariable("loaded_node", "c_2_4_restaurant")
                        frame:
                            style "timeline_line_horizontal"
                        frame:
                            style "timeline_line_horizontal_half"
                    else:
                        null
                        null
                        null
                        null
                        null
                    null
                    null
                    null
                    null

                    # Row #28
                    null
                    if (node_active("a_2_4_restaurant")):
                        frame: 
                            style "timeline_line_vertical"
                        null
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                        null
                        null
                    null
                    null
                    if (node_active("c_2_4_restaurant")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("c_2_4_restaurant")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null

                    # Row #29
                    null
                    if (node_active("a_2_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_cat_%s.png"
                            action SetScreenVariable("loaded_node", "a_2_4")
                    else:
                        null
                    null
                    if (node_active("a_2_4_game_over")):
                        imagebutton:
                            auto "gui/icons/timeline_node_game_over_%s.png"
                            action SetScreenVariable("loaded_node", "a_2_4_game_over")
                    else:
                        null
                    null
                    null
                    if (node_active("c_2_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_c_0"][3] + "_%s.png"
                            action SetScreenVariable("loaded_node", "c_2_4")
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("d_2_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_barbara_%s.png"
                            action SetScreenVariable("loaded_node", "d_2_4")
                    else:
                        null
                    null
                    null
                    null
                    null

                    # Row #30
                    null
                    if (node_active("a_3_0")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    if (node_active("c_3_0")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("d_3_0")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null

                    # Row #31
                    null
                    if (node_active("a_3_0")):
                        imagebutton:
                            auto "gui/icons/timeline_node_morning_%s.png"
                            action SetScreenVariable("loaded_node", "a_3_0")
                    else:
                        null
                    null
                    null
                    null
                    null
                    if (node_active("c_3_0")):
                        imagebutton:
                            auto "gui/icons/timeline_node_morning_%s.png"
                            action SetScreenVariable("loaded_node", "c_3_0")
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("d_3_0")):
                        imagebutton:
                            auto "gui/icons/timeline_node_morning_%s.png"
                            action SetScreenVariable("loaded_node", "d_3_0")
                    else:
                        null
                    null
                    null
                    null
                    null

                    # Row #32
                    null
                    if (node_active("a_3_1")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    if (node_active("c_3_1")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("d_3_1")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null

                    # Row #33
                    null
                    if (node_active("a_3_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_2"][0] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_3_1")
                    else:
                        null
                    null
                    null
                    null
                    null
                    if (node_active("c_3_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_c_1"][0] + "_%s.png"
                            action SetScreenVariable("loaded_node", "c_3_1")
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("d_3_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_d_0"][0] + "_%s.png"
                            action SetScreenVariable("loaded_node", "d_3_1")
                    else:
                        null
                    null
                    null
                    null
                    null

                    # Row #34
                    null
                    if (node_active("a_3_2")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    if (node_active("c_3_2")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("d_3_2")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null

                    # Row #35
                    null
                    if (node_active("a_3_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_2"][1] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_3_2")
                    else:
                        null
                    null
                    null
                    null
                    null
                    if (node_active("c_3_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_c_1"][1] + "_%s.png"
                            action SetScreenVariable("loaded_node", "c_3_2")
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("d_3_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_d_0"][1] + "_%s.png"
                            action SetScreenVariable("loaded_node", "d_3_2")
                    else:
                        null
                    null
                    null
                    null
                    null

                    # Row #36
                    null
                    if (node_active("a_3_3")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    if (node_active("c_3_3")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("d_3_3")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null

                    # Row #37
                    null
                    if (node_active("a_3_3")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_2"][2] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_3_3")
                    else:
                        null
                    null
                    null
                    null
                    null
                    if (node_active("c_3_3")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_c_1"][2] + "_%s.png"
                            action SetScreenVariable("loaded_node", "c_3_3")
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("d_3_3")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_d_0"][2] + "_%s.png"
                            action SetScreenVariable("loaded_node", "d_3_3")
                    else:
                        null
                    null
                    null
                    null
                    null

                    # Row #38
                    null
                    if (node_active("a_3_4_restaurant")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    if (node_active("c_3_4_restaurant")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("d_3_4_restaurant")):
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null

                    # Row #39
                    if (node_active("a_3_4_restaurant")):
                        frame: 
                            style "timeline_line_horizontal_half"
                        imagebutton:
                            auto "gui/icons/timeline_node_evening_%s.png"
                            action SetScreenVariable("loaded_node", "a_3_4_restaurant")
                        frame: 
                            style "timeline_line_horizontal_half"
                    else:
                        null
                        null
                        null
                    null
                    null
                    if (node_active("c_3_4_restaurant")):
                        frame: 
                            style "timeline_line_horizontal_half"
                        imagebutton:
                            auto "gui/icons/timeline_node_evening_%s.png"
                            action SetScreenVariable("loaded_node", "c_3_4_restaurant")
                        frame: 
                            style "timeline_line_horizontal_half"
                    else:
                        null
                        null
                        null
                    if (node_active("d_3_4_restaurant")):
                        frame: 
                            style "timeline_line_horizontal_half"
                        frame: 
                            style "timeline_line_horizontal"
                        imagebutton:
                            auto "gui/icons/timeline_node_evening_%s.png"
                            action SetScreenVariable("loaded_node", "d_3_4_restaurant")
                        frame: 
                            style "timeline_line_horizontal"
                        frame: 
                            style "timeline_line_horizontal_half"
                    else:
                        null
                        null
                        null
                        null
                        null
                    null
                    null

                    # Row #40
                    if (node_active("a_3_4_restaurant")):
                        frame: 
                            style "timeline_line_vertical"            
                        frame: 
                            style "timeline_line_vertical"
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null 
                        null
                        null
                    null
                    null
                    if (node_active("c_3_4_restaurant")):
                        frame: 
                            style "timeline_line_vertical"
                        null
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                        null
                        null
                    if (node_active("d_3_4_restaurant")):
                        frame: 
                            style "timeline_line_vertical"
                        null
                        frame: 
                            style "timeline_line_vertical"
                        null
                        frame: 
                            style "timeline_line_vertical"
                    else:
                        null
                        null
                        null
                        null
                        null
                    null
                    null

                    # Row #41
                    if (node_active("a_3_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_graves_%s.png"
                            action SetScreenVariable("loaded_node", "a_3_4")
                    else:
                        null
                    if (node_active("a_3_4_game_over")):
                        imagebutton:
                            auto "gui/icons/timeline_node_game_over_%s.png"
                            action SetScreenVariable("loaded_node", "a_3_4_game_over")
                    else:
                        null
                    if (node_active("b_3_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_barbara_%s.png"
                            action SetScreenVariable("loaded_node", "b_3_4")
                    else:
                        null
                    null
                    null
                    if (node_active("c_3_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_cat_%s.png"
                            action SetScreenVariable("loaded_node", "c_3_4")
                    else:
                        null
                    null
                    if (node_active("c_3_4_game_over")):
                        imagebutton:
                            auto "gui/icons/timeline_node_game_over_%s.png"
                            action SetScreenVariable("loaded_node", "c_3_4_game_over")
                    else:
                        null
                    if (node_active("d_3_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_eddie_%s.png"
                            action SetScreenVariable("loaded_node", "d_3_4")
                    else:
                        null
                    null
                    if (node_active("d_3_4_game_over")):
                        imagebutton:
                            auto "gui/icons/timeline_node_game_over_%s.png"
                            action SetScreenVariable("loaded_node", "d_3_4_game_over")
                    else:
                        null
                    null
                    if (node_active("e_3_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_eddie_%s.png"
                            action SetScreenVariable("loaded_node", "e_3_4")
                    else:
                        null
                    null
                    null

                    # Row #42
                    if (node_active("a_4_0")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    if (node_active("b_4_0")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    if (node_active("c_4_0")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    if (node_active("d_4_0")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("e_4_0")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null

                    # Row #43
                    if (node_active("a_4_0")):
                        imagebutton:
                            auto "gui/icons/timeline_node_morning_%s.png"
                            action SetScreenVariable("loaded_node", "a_4_0")
                    else:
                        null
                    null
                    if (node_active("b_4_0")):
                        imagebutton:
                            auto "gui/icons/timeline_node_morning_%s.png"
                            action SetScreenVariable("loaded_node", "b_4_0")
                    else:
                        null
                    null
                    null
                    if (node_active("c_4_0")):
                        imagebutton:
                            auto "gui/icons/timeline_node_morning_%s.png"
                            action SetScreenVariable("loaded_node", "c_4_0")
                    else:
                        null
                    null
                    null
                    if (node_active("d_4_0")):
                        imagebutton:
                            auto "gui/icons/timeline_node_morning_%s.png"
                            action SetScreenVariable("loaded_node", "d_4_0")
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("e_4_0")):
                        imagebutton:
                            auto "gui/icons/timeline_node_morning_%s.png"
                            action SetScreenVariable("loaded_node", "e_4_0")
                    else:
                        null
                    null
                    null

                    # Row #44
                    if (node_active("a_4_1")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    if (node_active("b_4_1")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    if (node_active("c_4_1")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    if (node_active("d_4_1")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("e_4_1")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null

                    # Row #45
                    if (node_active("a_4_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_3"][0] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_4_1")
                    else:
                        null
                    null
                    if (node_active("b_4_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_b_0"][0] + "_%s.png"
                            action SetScreenVariable("loaded_node", "b_4_1")
                    else:
                        null
                    null
                    null
                    if (node_active("c_4_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_c_2"][0] + "_%s.png"
                            action SetScreenVariable("loaded_node", "c_4_1")
                    else:
                        null
                    null
                    null
                    if (node_active("d_4_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_d_1"][0] + "_%s.png"
                            action SetScreenVariable("loaded_node", "d_4_1")
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("e_4_1")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_e_0"][0] + "_%s.png"
                            action SetScreenVariable("loaded_node", "e_4_1")
                    else:
                        null
                    null
                    null

                    # Row #46
                    if (node_active("a_4_2")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    if (node_active("b_4_2")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    if (node_active("c_4_2")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    if (node_active("d_4_2")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("e_4_2")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null

                    # Row #47
                    if (node_active("a_4_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_3"][1] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_4_2")
                    else:
                        null
                    null
                    if (node_active("b_4_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_b_0"][1] + "_%s.png"
                            action SetScreenVariable("loaded_node", "b_4_2")
                    else:
                        null
                    null
                    null
                    if (node_active("c_4_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_c_2"][1] + "_%s.png"
                            action SetScreenVariable("loaded_node", "c_4_2")
                    else:
                        null
                    null
                    null
                    if (node_active("d_4_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_d_1"][1] + "_%s.png"
                            action SetScreenVariable("loaded_node", "d_4_2")
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("e_4_2")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_e_0"][1] + "_%s.png"
                            action SetScreenVariable("loaded_node", "e_4_2")
                    else:
                        null
                    null
                    null

                    # Row #48
                    if (node_active("a_4_3")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    if (node_active("b_4_3")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    if (node_active("c_4_3")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    if (node_active("d_4_3")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("e_4_3")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null

                    # Row #49
                    if (node_active("a_4_3")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_a_3"][2] + "_%s.png"
                            action SetScreenVariable("loaded_node", "a_4_3")
                    else:
                        null
                    null
                    if (node_active("b_4_3")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_b_0"][2] + "_%s.png"
                            action SetScreenVariable("loaded_node", "b_4_3")
                    else:
                        null
                    null
                    null
                    if (node_active("c_4_3")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_c_2"][2] + "_%s.png"
                            action SetScreenVariable("loaded_node", "c_4_3")
                    else:
                        null
                    null
                    null
                    if (node_active("d_4_3")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_d_1"][2] + "_%s.png"
                            action SetScreenVariable("loaded_node", "d_4_3")
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("e_4_3")):
                        imagebutton:
                            auto "gui/icons/timeline_node_" + timeline["day_e_0"][2] + "_%s.png"
                            action SetScreenVariable("loaded_node", "e_4_3")
                    else:
                        null
                    null
                    null

                    # Row #50
                    if (node_active("a_4_4")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    if (node_active("b_4_4")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    if (node_active("c_4_4")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    if (node_active("d_end")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    if (node_active("e_4_4_afternoon")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null

                    # Row #51
                    if (node_active("a_4_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_graves_%s.png"
                            action SetScreenVariable("loaded_node", "a_4_4")
                    else:
                        null
                    null
                    if (node_active("b_4_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_barbara_%s.png"
                            action SetScreenVariable("loaded_node", "b_4_4")
                    else:
                        null
                    null
                    null
                    if (node_active("c_4_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_cat_%s.png"
                            action SetScreenVariable("loaded_node", "c_4_4")
                    else:
                        null
                    null
                    null
                    if (node_active("d_end")):
                        imagebutton:
                            auto "gui/icons/timeline_node_d_%s.png"
                            action SetScreenVariable("loaded_node", "d_end")
                    else:
                        null
                    null
                    null
                    if (node_active("e_4_4_afternoon")):
                        frame:
                            style "timeline_line_horizontal_half"
                        imagebutton:
                            auto "gui/icons/timeline_node_evening_%s.png"
                            action SetScreenVariable("loaded_node", "e_4_4_afternoon")
                        frame:
                            style "timeline_line_horizontal_half"
                    else:
                        null
                        null
                        null
                    null

                    # Row #52
                    if (node_active("a_end")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    if (node_active("b_end")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    if (node_active("c_end")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("e_4_4_afternoon")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    if (node_active("e_4_4_afternoon")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null

                    # Row #53
                    if (node_active("a_end")):
                        imagebutton:
                            auto "gui/icons/timeline_node_a_%s.png"
                            action SetScreenVariable("loaded_node", "a_end")
                    else:
                        null
                    null
                    if (node_active("b_end")):
                        imagebutton:
                            auto "gui/icons/timeline_node_b_%s.png"
                            action SetScreenVariable("loaded_node", "b_end")
                    else:
                        null
                    null
                    null
                    if (node_active("c_end")):
                        imagebutton:
                            auto "gui/icons/timeline_node_c_%s.png"
                            action SetScreenVariable("loaded_node", "c_end")
                    else:
                        null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("e_4_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_evening_%s.png"
                            action SetScreenVariable("loaded_node", "e_4_4")
                    else:
                        null
                    null
                    if (node_active("f_4_4")):
                        imagebutton:
                            auto "gui/icons/timeline_node_lloyd_%s.png"
                            action SetScreenVariable("loaded_node", "f_4_4")
                    else:
                        null
                    null

                    # Row #54
                    null 
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("e_end")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    null
                    if (node_active("f_end")):
                        frame:
                            style "timeline_line_vertical"
                    else:
                        null
                    if (node_active("g_end")):
                        image "gui/icons/timeline_g_connecting.png"
                        #frame:
                        #    style "timeline_line_vertical"
                    else:
                        null

                    # Row #55
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    null
                    if (node_active("e_end")):
                        imagebutton:
                            auto "gui/icons/timeline_node_e_%s.png"
                            action SetScreenVariable("loaded_node", "e_end")
                    else:
                        null
                    null
                    if (node_active("f_end")):
                        imagebutton:
                            auto "gui/icons/timeline_node_f_%s.png"
                            action SetScreenVariable("loaded_node", "f_end")
                    else:
                        null
                    if (node_active("g_end")):
                        imagebutton:
                            auto "gui/icons/timeline_node_g_%s.png"
                            action SetScreenVariable("loaded_node", "g_end")
                    else:
                        null
                    
                text _("PROLOGUE"):
                    color "#000"
                    font "gui/chubhand.ttf"
                    size 96
                    xalign 0.0
                    ypos 0

                if (node_active("a_1_0")):
                    frame:
                        style "day_linebreak"
                        ypos 455

                    text _("DAY 1"):
                        style "day_title"
                        ypos 495

                if (node_active("a_2_0") or node_active("c_2_0")):
                    frame:
                        style "day_linebreak"
                        ypos 1465
                
                    text _("DAY 2"):
                        style "day_title"
                        ypos 1505

                if (node_active("a_3_0" or node_active("c_3_0") or node_active("d_3_0"))):
                    frame:
                        style "day_linebreak"
                        ypos 2475
                
                    text _("DAY 3"):
                        style "day_title"
                        ypos 2515

                if (node_active("a_4_0") or node_active("b_4_0") or node_active("c_4_0") or node_active("d_4_0") or node_active("e_4_0")):
                    frame:
                        style "day_linebreak"
                        ypos 3485
                
                    text _("DAY 4"):
                        style "day_title"
                        ypos 3525


                if (loaded_node is not None):
                    use node_selected_display(loaded_node)

            vbox:
                xalign 0.98
                yalign 0.62
                spacing 30

                vbox:
                    spacing 2
                    xalign 0.5

                    imagebutton:
                        auto "gui/arrow_up_%s.png"
                        #hover "gui/arrow_up_hover.png"
                        if (active_control == "down"):
                            keysym "mousedown_1"
                            alternate_keysym "mouseup_1"
                        action SetScreenVariable("scrolling_down", True)
                        alternate SetScreenVariable("scrolling_down", False)
                        hovered SetScreenVariable("active_control", "down")
                        unhovered SetScreenVariable("active_control", None)

                    imagebutton:
                        auto "gui/arrow_down_%s.png"
                        if (active_control == "up"):
                            keysym "mousedown_1"
                            alternate_keysym "mouseup_1"
                        action SetScreenVariable("scrolling_up", True)
                        alternate SetScreenVariable("scrolling_up", False)
                        hovered SetScreenVariable("active_control", "up")
                        unhovered SetScreenVariable("active_control", None)

                hbox:
                    spacing 5
                    xalign 0.5

                    imagebutton:
                        auto "gui/icons/zoom_out_%s.png"
                        if (active_control == "zoom_out"):
                            keysym "mousedown_1"
                            alternate_keysym "mouseup_1"
                        action SetScreenVariable("zooming_out", True)
                        alternate SetScreenVariable("zooming_out", False)
                        hovered SetScreenVariable("active_control", "zoom_out")
                        unhovered SetScreenVariable("active_control", None)
                    imagebutton:
                        auto "gui/icons/zoom_in_%s.png"
                        if (active_control == "zoom_in"):
                            keysym "mousedown_1"
                            alternate_keysym "mouseup_1"
                        action SetScreenVariable("zooming_in", True)
                        alternate SetScreenVariable("zooming_in", False)
                        hovered SetScreenVariable("active_control", "zoom_in")
                        unhovered SetScreenVariable("active_control", None)

        #Ensure that the timeline won't flow over the title by rendering a duplicate on top of it
        frame:
            style "bottom_left_frame"
            at menu_bottom_left_slide, trans_fade(1.5, 0.01)

        text _("FLOW\n CHART"):
            font "gui/Decade__.ttf"
            size 88
            color "#F2EE29"
            xalign 0.0125
            yalign 0.95
            at trans_fade(1.5, 0.01)

    key ["mousedown_4", "pad_y_neg", "repeat_pad_leftshoulder_press", "repeat_pad_lefttrigger_pos"]:
        action SetScreenVariable("offset", offset + 4 if offset < 450 else 450)

    key ["mousedown_5", "pad_y_pos", "repeat_pad_rightshoulder_press", "repeat_pad_righttrigger_pos"]:
        action SetScreenVariable("offset", offset - 4 if offset > -3900 else -3900)

style timeline_line_vertical:
    xalign 0.5
    yalign 0.5
    background Solid("#000")
    xsize 8
    ysize 70

style timeline_line_horizontal is timeline_line_vertical:
    xsize 70
    ysize 8

style timeline_line_horizontal_half is timeline_line_horizontal:
    xsize 35

style timeline_node_frame:
    background Solid("#000")
    xsize 50
    ysize 50
    padding (6, 6, 6, 6)

style day_linebreak:
    background Solid("#000")
    ysize 8
    xsize 1500
    xalign 0.0

style day_title:
    color "#000"
    font "gui/chubhand.ttf"
    size 96
    xalign 0.0

screen node_selected_display(loaded_node):
    zorder 100
    frame:
        #xsize 400
        ysize 200
        padding (10, 10, 10, 10)

        at transform:
            xsize 0
            ease 0.5:
                xsize 400

        if (loaded_node == "prologue_1"):
            xpos 850
            ypos 40

            text _("Jack went to a bar and was able to con multiple drinks out of the bartender before the alcohol caught up to him."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
                
        elif (loaded_node == "prologue_2"):
            xpos 850
            ypos 150

            text _("Jack chose to go to the " + ("restaurant" if location == "restaurant" else "music venue") + ". While there, he had a psychic vision of an attack that would be happening soon."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "prologue_3"):
            xpos 850
            ypos 320
            text _("Lloyd encountered a man with a white streak, who died before him. Afterwards, he awoke his psychic powers."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "prologue_game_over_1"):
            xpos 670
            ypos 320
            text _("Lloyd chose not to help the man with the white streak, and to instead focus on himself."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "prologue_game_over_2"):
            xpos 985
            ypos 320
            text _("Lloyd chose not to stop the killer, not realising the consequences of his actions."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_1_0"):
            xpos 850
            ypos 490
            text _("Lloyd thought about where to go today."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_1_1"):
            xpos 850
            ypos 660
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_1_2"):
            xpos 850
            ypos 830
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_1_3"):
            xpos 850
            ypos 1000
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_1_4_restaurant"):
            xpos 850
            ypos 1170
            text _("Lloyd thought about where to go next."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_1_4"):
            xpos 590
            ypos 1330
            text _("Lloyd visited a contact, but didn't learn anything about the man in black."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_2_0"):
            xpos 590
            ypos 1490
            text _("Lloyd thought about where to go today."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_2_1"):
            xpos 590
            ypos 1650
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_2_2"):
            xpos 590
            ypos 1810
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_2_3"):
            xpos 590
            ypos 1970
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_2_4_restaurant"):
            xpos 590
            ypos 2130
            text _("Lloyd thought about where to go next."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_2_4_game_over"):
            xpos 680
            ypos 2290
            text _("Lloyd failed to continue his mission."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_2_4"):
            xpos 500
            ypos 2290
            text _("Lloyd received information from Cat about the man in black's past victims."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_3_0"):
            xpos 500
            ypos 2450
            text _("Lloyd thought about where to go today."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_3_1"):
            xpos 500
            ypos 2610
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_3_2"):
            xpos 500
            ypos 2770
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_3_3"):
            xpos 500
            ypos 2930
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_3_4_restaurant"):
            xpos 500
            ypos 3090
            text _("Lloyd thought about where to go next."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_3_4_game_over"):
            xpos 500
            ypos 3320
            text _("Lloyd was mistakenly arrested. His investigation came to an end."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_3_4"):
            xpos 410
            ypos 3320
            text _("Lloyd visited Graves. He found out that he knew who the man with the white streak was - a man named Jack Usbourne."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_4_0"):
            xpos 410
            ypos 3480
            text _("Lloyd thought about where to go today."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_4_1"):
            xpos 410
            ypos 3640
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_4_2"):
            xpos 410
            ypos 3800
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_4_3"):
            xpos 410
            ypos 3960
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_4_4"):
            xpos 410
            ypos 4120
            text _("Lloyd visited Graves. Neither of them had discovered anything new about Jack but they vowed to work together."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "a_end"):
            xpos 410
            ypos 4280
            text _("Lloyd returned home, where he found the man in black. He was shot and killed."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "b_3_4"):
            xpos 590
            ypos 3320
            text _("Lloyd visited Barbara. He discovered that the man with the white streak had visited her and that he had psychic powers."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "b_4_0"):
            xpos 590
            ypos 3480
            text _("Lloyd thought about where to go today."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "b_4_1"):
            xpos 590
            ypos 3640
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "b_4_2"):
            xpos 590
            ypos 3800
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "b_4_3"):
            xpos 590
            ypos 3960
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "b_4_4"):
            xpos 590
            ypos 4120
            text _("Lloyd visited Barbara and told her everything. They agreed to work together to stop the man in black."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "b_end"):
            xpos 590
            ypos 4280
            text _("Lloyd returned home, where he found the man in black. He was shot and killed."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_1_4"):
            xpos 1130
            ypos 1330
            text _("Lloyd visited Eddie, and discovered that the man in black was called Allan Docherty. He was also dead."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_2_0"):
            xpos 1130
            ypos 1490
            text _("Lloyd thought about where to go today."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_2_1"):
            xpos 1130
            ypos 1650
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_2_2"):
            xpos 1130
            ypos 1810
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_2_3"):
            xpos 1130
            ypos 1970
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_2_4_restaurant"):
            xpos 1130
            ypos 2130
            text _("Lloyd thought about where to go next."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_2_4"):
            xpos 950
            ypos 2290
            text _("Lloyd found out about the man in the loud suit but was unable to reach the music venue in time."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_3_0"):
            xpos 950
            ypos 2450
            text _("Lloyd thought about where to go today."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_3_1"):
            xpos 950
            ypos 2610
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_3_2"):
            xpos 950
            ypos 2770
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_3_3"):
            xpos 950
            ypos 2930
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_3_4_restaurant"):
            xpos 950
            ypos 3090
            text _("Lloyd thought about where to go next."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_3_4_game_over"):
            xpos 1040
            ypos 3320
            text _("Lloyd tried visiting the venue where Sergei had been killed, but was caught and arrested."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_3_4"):
            xpos 860
            ypos 3320
            text _("Lloyd visited Cat. He received some notes from her about psychic abilities, but they'd been truncated."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_4_0"):
            xpos 860
            ypos 3480
            text _("Lloyd thought about where to go today."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_4_1"):
            xpos 860
            ypos 3640
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_4_2"):
            xpos 860
            ypos 3800
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_4_3"):
            xpos 860
            ypos 3960
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_4_4"):
            xpos 860
            ypos 4120
            text _("Lloyd visited Cat. She almost killed him but was convinced that he hadn't been behind Sergei's death."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "c_end"):
            xpos 860
            ypos 4280
            text _("Lloyd realised that the killer would target him for his psychic powers. He chose to flee rather than risk being killed."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_2_4"):
            xpos 1310
            ypos 2290
            text _("Lloyd found Sergei at the music venue. Docherty arrived and was able to kill him."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_3_0"):
            xpos 1310
            ypos 2450
            text _("Lloyd thought about where to go today."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_3_1"):
            xpos 1310
            ypos 2610
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_3_2"):
            xpos 1310
            ypos 2770
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_3_3"):
            xpos 1310
            ypos 2930
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_3_4_restaurant"):
            xpos 1310
            ypos 3090
            text _("Lloyd thought about where to go next."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_3_4_game_over"):
            xpos 1220
            ypos 3320
            text _("Lloyd returned home, but his apartment was broken into by Docherty. Docherty then killed him."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_3_4"):
            xpos 1130
            ypos 3320
            text _("Lloyd visited Eddie. They were attacked by Docherty, but Eddie killed him."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_4_0"):
            xpos 1130
            ypos 3480
            text _("Lloyd thought about where to go today."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_4_1"):
            xpos 1130
            ypos 3640
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_4_2"):
            xpos 1130
            ypos 3800
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_4_3"):
            xpos 1130
            ypos 3960
            text _("Lloyd visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "d_end"):
            xpos 1130
            ypos 4120
            text _("Lloyd visited Eddie, who revealed that he was behind Docherty. He then killed Lloyd."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "e_3_4"):
            xpos 1400
            ypos 3320
            text _("Lloyd visited Eddie. They were attacked by Docherty, who was killed by Eddie and revealed he was controlled by someone named Killian Morgensen."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "e_4_0"):
            xpos 1400
            ypos 3480
            text _("Jack thought about where to go today."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "e_4_1"):
            xpos 1400
            ypos 3640
            text _("Jack visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "e_4_2"):
            xpos 1400
            ypos 3800
            text _("Jack visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "e_4_3"):
            xpos 1400
            ypos 3960
            text _("Jack visited a contact."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "e_4_4_afternoon"):
            xpos 1400
            ypos 4120
            text _("Jack went to confront Killian Morgensen."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "e_4_4"):
            xpos 1310
            ypos 4280
            text _("Jack killed Killian Morgensen, his father."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "e_end"):
            xpos 1310
            ypos 4440
            text _("Jack made plans to continue living his life as Lloyd."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "f_4_4"):
            xpos 940
            ypos 4280
            text _("Lloyd confronted Killian Morgensen and wiped his memories so that he'd stop his plan."):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "f_end"):
            xpos 940
            ypos 4440
            text _("Lloyd thanked all of his friends, before making plans with Killian to improve the world"):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        elif (loaded_node == "g_end"):
            xpos 1030
            ypos 4440
            text _("Lloyd was treated to the best birthday party ever!"):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
        else:
            text _(loaded_node):
                style "node_active_text"
                at trans_fade(0.6, 0.5)
            
        hbox:
            yalign 0.9
            xsize 380
            at trans_fade(1.1, 0.5)
            textbutton _("Jump"):
                xalign 0.0
                style "yellow_button"
                text_font "gui/chubhand.ttf"
                text_yoffset 2
                action Function(node_jump, loaded_node)

            textbutton _("Back"):
                xalign 1.0
                style "yellow_button"
                text_font "gui/chubhand.ttf"
                text_yoffset 2
                action SetScreenVariable("loaded_node", None)

style node_active_text:
    color "#000"
    size 18
