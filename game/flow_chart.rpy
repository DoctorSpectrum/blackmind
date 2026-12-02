screen flow_chart():
    tag menu
    default zoom_level = 1.0
    default offset = 10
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
                action SetScreenVariable("offset", offset - 4 if offset > -1350 else -1350)
                repeat True
        
        if (scrolling_down):
            timer (0.01):
                action SetScreenVariable("offset", offset + 4 if offset < 1350 else 1350)
                repeat True

        #Mouse wheel up/down should scroll it up/down
                    
        if (show_content):
            #text _(str(offset))
            frame:
                xfill True
                yfill True
                xalign 0.5
                yalign 0.5
                background None

                at trans_fade(0.0, 0.5)
                at transform:
                    yoffset offset
                    zoom zoom_level

                grid 15 47:
                    xalign 0.45
                    spacing 5

                    # Row #1
                    null
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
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
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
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
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "prologue_3")
                    null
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

                    # Row #7
                    null
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_1_0")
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

                    # Row #9
                    null
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_1_1")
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

                    # Row #11
                    null
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_1_2")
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

                    # Row #13
                    null
                    null
                    frame:
                        style "timeline_line_horizontal_half"
                    frame:
                        style "timeline_line_horizontal"
                    frame:
                        style "timeline_line_horizontal"
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_1_3")
                    frame:
                        style "timeline_line_horizontal"
                    frame:
                        style "timeline_line_horizontal"
                    frame:
                        style "timeline_line_horizontal_half"
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #14
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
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

                    # Row #15
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_1_4")
                    null
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_1_4")
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #16
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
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

                    # Row #17
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_2_0")
                    null
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_2_0")
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #18
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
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

                    # Row #19
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_2_1")
                    null
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_2_1")
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #20
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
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

                    # Row #21
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_2_2")
                    null
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_2_2")
                    null
                    null
                    null
                    null
                    null
                    null

                    # Row #22
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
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

                    # Row #23
                    null
                    frame:
                        style "timeline_line_horizontal_half"
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_2_3")
                    frame:
                        style "timeline_line_horizontal_half"
                    null
                    null
                    frame:
                        style "timeline_line_horizontal_half"
                    frame:
                        style "timeline_line_horizontal"
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_2_3")
                    frame:
                        style "timeline_line_horizontal"
                    frame:
                        style "timeline_line_horizontal_half"
                    null
                    null
                    null
                    null

                    # Row #24
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null

                    # Row #25
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_2_4")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_2_4_game_over")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_2_4")
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_2_4")
                    null
                    null
                    null
                    null

                    # Row #26
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null

                    # Row #27
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_3_0")
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_3_0")
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_3_0")
                    null
                    null
                    null
                    null

                    # Row #28
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null

                    # Row #29
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_3_1")
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_3_1")
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_3_1")
                    null
                    null
                    null
                    null

                    # Row #30
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null

                    # Row #31
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_3_2")
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_3_2")
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_3_2")
                    null
                    null
                    null
                    null

                    # Row #32
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null

                    # Row #33
                    frame: 
                        style "timeline_line_horizontal_half"
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_3_3")
                    frame: 
                        style "timeline_line_horizontal_half"
                    null
                    null
                    frame: 
                        style "timeline_line_horizontal_half"
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_3_3")
                    frame: 
                        style "timeline_line_horizontal_half"
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_3_3")
                    null
                    null
                    null
                    null

                    # Row #34
                    frame: 
                        style "timeline_line_vertical"
                    frame: 
                        style "timeline_line_vertical"
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    frame: 
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null

                    # Row #35
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_3_4")
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_3_4_game_over")
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "b_3_4")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_3_4")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_3_4_game_over")
                    frame: 
                        style "timeline_line_horizontal_half"
                    frame: 
                        style "timeline_line_horizontal"
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_3_4")
                    frame: 
                        style "timeline_line_horizontal"
                    frame: 
                        style "timeline_line_horizontal_half"
                    null
                    null

                    # Row #36
                    frame:
                        style "timeline_line_vertical"
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null

                    # Row #37
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_4_0")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "b_4_0")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_4_0")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_4_0")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_4_0_game_over")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "e_4_0")
                    null
                    null

                    # Row #38
                    frame:
                        style "timeline_line_vertical"
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null

                    # Row #39
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_4_1")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "b_4_1")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_4_1")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_4_1")
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "e_4_1")
                    null
                    null

                    # Row #40
                    frame:
                        style "timeline_line_vertical"
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null

                    # Row #41
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_4_2")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "b_4_2")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_4_2")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_4_2")
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "e_4_2")
                    null
                    null

                    # Row #42
                    frame:
                        style "timeline_line_vertical"
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null

                    # Row #43
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_4_3")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "b_4_3")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_4_3")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_4_3")
                    null
                    null
                    frame:
                        style "timeline_line_horizontal_half"
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "e_4_3")
                    frame:
                        style "timeline_line_horizontal_half"
                    null

                    # Row #44
                    frame:
                        style "timeline_line_vertical"
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    frame:
                        style "timeline_line_vertical"
                    null

                    # Row #45
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_4_4")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "b_4_4")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_4_4")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "d_end")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "e_4_4")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "f_4_4")
                    null

                    # Row #46
                    frame:
                        style "timeline_line_vertical"
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    null
                    null
                    null
                    null
                    frame:
                        style "timeline_line_vertical"
                    null
                    frame:
                        style "timeline_line_vertical"
                    frame:
                        style "timeline_line_vertical" #TODO: change this to be squiggly

                    # Row #47
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "a_end")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "b_end")
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "c_end")
                    null
                    null
                    null
                    null
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "e_end")
                    null
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "f_end")
                    frame: 
                        style_prefix "timeline_node"
                        at transform:
                            rotate -45

                        imagebutton:
                            idle Solid("#F2EE29")
                            hover Solid("#D1CE21")
                            action SetScreenVariable("loaded_node", "g_end")

                #vbox:
                #    hbox:
                #        xsize 960
                #        spacing 0

                #        frame:
                #            background None
                #            xalign 0.0
                #            xsize 0

                #            text _("PROLOGUE"):
                #                color "#000"
                #                font "gui/chubhand.ttf"
                #                size 96
                        
                #        vbox:
                #            xalign 1.0
                #            yoffset 60
                #            xsize 98
                #            spacing 10

                #            frame: 
                #                background Solid("#000")
                #                xsize 70
                #                ysize 70
                #                padding (6, 6, 6, 6)
                #                at transform:
                #                    rotate -45

                #                imagebutton:
                #                    idle Solid("#F2EE29")
                #                    hover Solid("#D1CE21")
                #                    action SetScreenVariable("loaded_node", "prologue_1")
                                        
                #            image Solid("#000"):
                #                xsize 5
                #                ysize 125
                #                xalign 0.5

                #            frame: 
                #                background Solid("#000")
                #                xsize 70
                #                ysize 70
                #                padding (6, 6, 6, 6)
                #                at transform:
                #                    rotate -45

                #                imagebutton:
                #                    idle Solid("#F2EE29")
                #                    hover Solid("#D1CE21")
                #                    action SetScreenVariable("loaded_node", "prologue_2")

                #            image Solid("#000"):
                #                xsize 5
                #                ysize 125
                #                xalign 0.5
                        
                #    image Solid("#000"):
                #        xsize 1700
                #        ysize 5
                    
                #    hbox:
                #        xsize 960
                #        ysize 600
                #        spacing 0

                #        frame:
                #            background None
                #            xalign 0.0
                #            xsize 400

                #            text _("DAY 1"):
                #                color "#000"
                #                font "gui/chubhand.ttf"
                #                size 96
                #                yoffset 10
                        
                #        vbox:
                #            xalign 1.0
                #            yoffset 60
                #            xsize 98
                #            spacing 10

                #            frame: 
                #                background Solid("#000")
                #                xsize 70
                #                ysize 70
                #                padding (6, 6, 6, 6)
                #                at transform:
                #                    rotate -45

                                #image Solid("#F2EE29")

                            #image Solid("#000"):
                            #    xsize 5
                            #    ysize 125
                            #    xalign 0.5

                            #frame: 
                            #    background Solid("#000")
                            #    xsize 70
                            #    ysize 70
                            #    padding (6, 6, 6, 6)
                            #    at transform:
                            #        rotate -45

                                #image Solid("#F2EE29")

                            #image Solid("#000"):
                            #    xsize 5
                            #    ysize 125
                            #    xalign 0.5
                            
                            #frame: 
                            #    background Solid("#000")
                            #    xsize 70
                            #    ysize 70
                            #    padding (6, 6, 6, 6)
                            #    at transform:
                            #        rotate -45

                                #image Solid("#F2EE29")
                                        
                            #image Solid("#000"):
                            #    xsize 5
                            #    ysize 125
                            #    xalign 0.5
                        
            #        image Solid("#000"):
            #            xsize 1700
            #            ysize 5


                    #textbutton _("End of Day #1" if renpy.can_load(str(game_id) + "_A_01_03") else "-"):
                    #    action (NullAction() if not renpy.can_load(str(game_id) + "_A_01_03") else [
                            #Function(renpy.log, days),
                    #        Function(renpy.load, str(game_id) + "_A_01_03")
                    #    ])
                    #textbutton _("End of Day #2" if renpy.can_load(str(game_id) + "_A_02_03") else "-"):
                    #    action (NullAction() if not renpy.can_load(str(game_id) + "_A_02_03") else [
                            #Function(renpy.log, days),
                    #        Function(renpy.load, str(game_id) + "_A_02_03")
                    #    ])
                    #textbutton _("End of Day #3" if renpy.can_load(str(game_id) + "_A_03_03") else "-"):
                    #    action (NullAction() if not renpy.can_load(str(game_id) + "_A_03_03") else [
                            #Function(renpy.log, days),
                    #        Function(renpy.load, str(game_id) + "_A_03_03")
                    #    ])
                    #textbutton _("End of Day #4" if renpy.can_load(str(game_id) + "_A_04_03") else "-"):
                    #    action (NullAction() if not renpy.can_load(str(game_id) + "_A_04_03") else [
                            #Function(renpy.log, days),
                    #        Function(renpy.load, str(game_id) + "_A_04_03")
                    #    ])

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

        text _(loaded_node):
            style "node_active_text"
            at trans_fade(0.6, 0.5)

        #if (loaded_node == "prologue_1"):
        #    xpos 980
        #    ypos 50

        #    text _("prologue_1 text"):
        #        style "node_active_text"
        #        at trans_fade(0.6, 0.5)
                
        #elif (loaded_node == "prologue_2"):
        #    xpos 980
        #    ypos 300

        #    text _("Jack chose to go to the Restaurant. While there, he had a psychic vision of an attack that would be happening soon."):
        #        style "node_active_text"
        #        at trans_fade(0.6, 0.5)
            
        hbox:
            yalign 0.9
            xsize 380
            at trans_fade(1.1, 0.5)
            textbutton _("Jump"):
                xalign 0.0
                style "yellow_button"
                text_font "gui/chubhand.ttf"
                text_yoffset 2
                action NullAction()

            textbutton _("Back"):
                xalign 1.0
                style "yellow_button"
                text_font "gui/chubhand.ttf"
                text_yoffset 2
                action SetScreenVariable("loaded_node", None)

style node_active_text:
    color "#000"
    size 18
