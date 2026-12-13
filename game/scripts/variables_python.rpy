init python:
    _game_menu_screen = "pause_menu"

    def save_timeline_data(data):
        data["day"] = day

    config.fade_music = 1.0
    config.autosave_on_choice = False
    config.pass_joystick_events = True
    config.overlay_screens.append("input_checker")
    config.save_json_callbacks.append(save_timeline_data)

    import datetime, random, math

    #Functions
    def pause_for_mind_read():
        if (config.developer):
            renpy.stop_skipping()

    def swap_sprites(new_sprite, transition = None, position = center):
        visible = False
        for sprite in renpy.list_images():
            if ((sprite[0:7] == "barbara" or sprite[0:6] == "graves" or sprite[0:5] == "eddie" or sprite[0:3] == "cat" or sprite[0:6] == "sergei" or sprite[0:7] == "killian") and sprite[0:13] != "killian_house"):
                if (renpy.showing(sprite)):
                    visible = True
                renpy.hide(sprite)
        renpy.show(new_sprite, [position])
        if visible == False:
            renpy.with_statement(quick_dissolve)

    def play_music(song_title):
        if(song_title == "neutral_1"):
            renpy.music.play("audio/music/bourbon_mood.mp3", loop=True)
        elif (song_title == "tense_1"):
            renpy.music.play("audio/music/blundering_mistake.mp3", loop=True)
        elif (song_title == "ambient_1"):
            renpy.music.play("audio/music/before_midnight.mp3", loop=True)
        elif (song_title == "neutral_2"):
            renpy.music.play("audio/music/bitter_memories.mp3", loop=True)
        elif (song_title == "tense_2"):
            renpy.music.play("audio/music/beware_murderer.mp3", loop=True)

        #placeholders
        elif (song_title == "cat"):
            renpy.music.play("audio/music/cat_placeholder.mp3", loop=True)
        elif (song_title == "eddie"):
            renpy.music.play("audio/music/eddie_placeholder.mp3", loop=True)
        elif (song_title == "graves"):
            renpy.music.play("audio/music/graves_placeholder.mp3", loop=True)
        elif (song_title == "sergei"):
            renpy.music.play("audio/music/sergei_placeholder.mp3", loop=True)
        elif (song_title == "killian"):
            renpy.music.play("audio/music/killian_placeholder.mp3", loop=True)
        elif (song_title == "lloyd"):
            renpy.music.play("audio/music/lloyd_placeholder.mp3", loop=True)
        elif (song_title == "g_end"):
            renpy.music.play("audio/music/g_end.mp3", loop=True)

        unlock_music(song_title)

    def play_sound(effect_name, loop=False, volume=1.0, from_time="", pause=None, transition=None):
        if (renpy.is_skipping() == False):
            renpy.sound.play(from_time + "audio/sfx/" + effect_name, loop=loop, relative_volume=volume)
        if (transition is not None):
            renpy.with_statement(transition)
        if (pause is not None and not preferences.get_mute("sfx") and preferences.get_mixer("sfx") > 0 and not renpy.is_skipping()):
            renpy.pause(pause, hard=True)

    def jack_partial(line):
        voice("audio/voice/partials/jack/jack_" + line + ".ogg")

    def barbara_partial(line):
        voice("audio/voice/partials/barbara/barbara_" + line + ".ogg")

    def docherty_partial(line):
        voice("audio/voice/partials/docherty/docherty_" + line + ".ogg")

    def mind_read_line():
        character = "jack" if branch == None or (branch == "e" and day == 4) else "lloyd"
        
        line = random.choice([
            "audio/voice/partials/jack/jack_mind_read_01.ogg",
            "audio/voice/partials/jack/jack_mind_read_02.ogg"
        ] if character == "jack" else [
            "audio/voice/partials/jack/jack_mind_read_01.ogg",  # TODO: Updoot with actual lines
            "audio/voice/partials/jack/jack_mind_read_02.ogg"
        ])

        if (character == "jack"):
            voice(line)     #TODO: Remove this from the block once we have the lines
            if (preferences.get_mute("voice") or preferences.get_mixer("voice") < 0.1):
                return {
                    "time": 2.0,
                    "line": "TELL ME\nWHAT YOU'RE \nTHINKING!"
                }
            elif (line == "audio/voice/partials/jack/jack_mind_read_01.ogg"):
                return {
                    "time": 2.2,
                    "line": "TELL ME\nWHAT YOU'RE \nTHINKING!"
                }
            elif (line == "audio/voice/partials/jack/jack_mind_read_02.ogg"):
                return {
                    "time": 3.2,
                    "line": "YOU CAN'T\nHIDE YOUR\nSECRETS\nFROM ME!"
                }
        else:
            if (preferences.get_mute("voice") or preferences.get_mixer("voice") < 0.1):
                return {
                    "time": 2.0,
                    "line": "WHAT'S ON\n YOUR MIND...?"
                }
            elif (line == "audio/voice/partials/jack/jack_mind_read_01.ogg"):
                return {
                    "time": 2.2,
                    "line": "WHAT'S ON\n YOUR MIND...?"
                }
            elif (line == "audio/voice/partials/jack/jack_mind_read_02.ogg"):
                return {
                    "time": 3.2,
                    "line": "YOUR\n SECRETS\n ARE MINE..."
                }

    def mind_rewind_line():
        character = "jack" if branch == None or (branch == "e" and day == 4) else "lloyd"
        
        line = random.choice([
            "audio/voice/partials/jack/jack_mind_wipe_01.ogg",
            "audio/voice/partials/jack/jack_mind_wipe_02.ogg"
        ] if character == "jack" else [
            "audio/voice/partials/jack/jack_mind_wipe_01.ogg",  # TODO: Updoot with actual lines
            "audio/voice/partials/jack/jack_mind_wipe_02.ogg"
        ])

        if (character == "jack"):
            voice(line)                 #TODO: Remove from this block once we have actual lines
            if (preferences.get_mute("voice") or preferences.get_mixer("voice") < 0.1):
                return {
                    "time": 2.0,
                    "line": "FORGET ALL\nOF THIS!"
                }
            elif (line == "audio/voice/partials/jack/jack_mind_wipe_01.ogg"):
                return {
                    "time": 2.2,
                    "line": "FORGET ALL\nOF THIS!"
                }
            elif (line == "audio/voice/partials/jack/jack_mind_wipe_02.ogg"):
                return {
                    "time": 2.8,
                    "line": "YOU WILL NOT\nREMEMBER..."
                }
        else:
            if (preferences.get_mute("voice") or preferences.get_mixer("voice") < 0.1):
                return {
                    "time": 2.0,
                    "line": "EMPTY\n YOUR MIND!"
                }
            elif (line == "audio/voice/partials/jack/jack_mind_wipe_01.ogg"):
                return {
                    "time": 2.2,
                    "line": "EMPTY\n YOUR MIND!"
                }
            elif (line == "audio/voice/partials/jack/jack_mind_wipe_02.ogg"):
                return {
                    "time": 2.8,
                    "line": "YOUR\n MIND\n GROWS\n HAZY..."
                }

    def show_psychic_effect():
        return (not renpy.showing("cg1_0") 
            and not renpy.showing("cg1_1") 
            and not renpy.showing("cg1_2") 
            and not renpy.showing("cg2_0") 
            and not renpy.showing("cg2_1") 
            and not renpy.showing("cg3_0") 
            and not renpy.showing("cg3_1") 
            and not renpy.showing("cg4_0") 
            and not renpy.showing("cg5_0")
            and not renpy.showing("cg6_0")
            and not renpy.showing("cg7_0")
            and not renpy.showing("cg8_0")
            and not renpy.showing("cg8_1")
            and not renpy.showing("cg9_0")
            and not renpy.showing("cg10_0")
            and not renpy.showing("cg10_1")
            and not renpy.showing("cg11_0")
            and not renpy.showing("cg12_0")
            and not renpy.showing("cg13_0")
            and not renpy.showing("cg14_0")
            and not renpy.showing("cg15_0")
            and not renpy.showing("cg16_0"))

    def unlock_music(handle):
        tracks = list(filter(lambda x: x["handle"] == handle, persistent.music_tracks))
        if (len(tracks) > 0):
            tracks[0]["unlocked"] = True

    def lock_music(handle):
        tracks = list(filter(lambda x: x["handle"] == handle, persistent.music_tracks))
        if (len(tracks) > 0):
            tracks[0]["unlocked"] = False

    def jump_sound(value):
        currently_playing = renpy.get_screen_variable("currently_playing", "sound_room")
        renpy.music.play("<from " + (str(value)) + ">audio/music/" + currently_playing["file"], loop=False)
        renpy.set_screen_variable("pause_bar", True, screen="sound_room")

    def convert_to_time(value):
        if (value == None):
            return ""
        return '{0:02.0f}:{1:02.0f}'.format(*divmod(value, 60))

    def queue_sound(effect_name, loop=False):
        if (renpy.is_skipping() == False):
            renpy.sound.queue("audio/sfx/" + effect_name, loop=loop)

    def disable_rollback():
        config.rollback_enabled = False

    def enable_rollback():
        renpy.block_rollback()
        config.rollback_enabled = True

    def clear_rollback():
        disable_rollback()
        enable_rollback()

    def check_boolean(value):
        return value in booleans

    def add_boolean(value):
        if (not check_boolean(value)):
            booleans.append(value)

    def remove_boolean(value):
        if (check_boolean(value)):
            booleans.remove(value)

    def cg_index_unlocked(index):
        return list(filter(lambda x: x["locked"] == False, persistent.cgs[index]["images"]))

    def total_cgs_unlocked():
        total = 0
        for i in range(16):
            total += len(cg_index_unlocked(i))

        return total

    def unlock_cg(cg_index, file_index):
        persistent.cgs[cg_index]["images"][file_index]["locked"] = False

    def lock_cg(cg_index, file_index):
        persistent.cgs[cg_index]["images"][file_index]["locked"] = True

    # Menus
    def close_menu():
        if (renpy.get_screen("saves_list")):
            renpy.hide_screen("saves_list")
        elif (renpy.get_screen("preferences")):
            renpy.hide_screen("preferences")
        elif (renpy.get_screen("about")):
            renpy.hide_screen("about")

        renpy.transition(quick_dissolve)
        
        if (not main_menu and not renpy.get_screen("map_navigation")):
            renpy.show_screen("pause_menu")
    
    def clickable_button():
        if (not renpy.get_screen("saves_list") and not renpy.get_screen("preferences") and not renpy.get_screen("about")):
            return True

        return False

    # Screens
    def hide_history():
        global history_expanded
        history_expanded = (renpy.get_screen_variable("expanded", "conversation_history") if renpy.get_screen("conversation_history") else history_expanded)
        renpy.hide_screen("conversation_history")

    def show_history():
        global history_expanded
        renpy.show_screen("conversation_history", history_expanded, True, history_expanded)

    # Save/load
    def add_date_suffix(date):
        date = int(date)
        date_suffix = ["th", "st", "nd", "rd"]

        if date % 10 in [1, 2, 3] and date not in [11, 12, 13]:
            return str(date) + date_suffix[date % 10] + " "
        else:
            return str(date) + date_suffix[0] + " "

    def default_save_name():
        return "Save " + (find_next_save().replace("1-", ""))

    def find_next_save():
        for i in range(15):
            if (not renpy.can_load("1-" + str(i + 1))):
                return "1-" + str(i + 1)

        return "0"

    # General gameplay
    def scene_setup(scene_length = 0, calendar_day="Monday", calendar=True, calendar_section=1, calendar_sections=4, convo_scene=True, history=True):
        global progress_convo, convo_progress, convo_length, minds_read, minds_rewound, thoughts_read, _history_list

        progress_convo = convo_scene
        convo_progress = 0
        convo_length = scene_length
        minds_read = 0
        minds_rewound = 0
        thoughts_read.clear()
        _history_list.clear()
        
        remove_boolean("psychic_splash_read")
        remove_boolean("psychic_splash_rewind")
        
        renpy.stop_skipping()

        if (calendar):
            renpy.show_screen("calendar", day=calendar_day, section=calendar_section, sections=calendar_sections)
        if (history):
            show_history()

    def set_convo_length(length, progress=0):
        global convo_progress, convo_length
        convo_progress = progress
        convo_length = length

    def extend_convo_length(extension):
        global convo_progress, convo_length
        set_convo_length(convo_length + extension, convo_progress)

    def ignore_thoughts_length(subtract=1):
        global convo_progress, progress_convo, reading_mind
        if (progress_convo):        #We only need to subtract it if it's been added to the length
            convo_progress -= subtract
        progress_convo = True
        reading_mind = False
        renpy.show_screen("psychic_powers")

    def visit_person(person, branch, day):
        renpy.retain_after_load()
        days[branch][day].append(person)
        update_timeline_node(person, branch, day, len(days[branch][day]) - 1)

    def update_timeline_node(person, branch, day, index):
        key = "day_" + branch + "_" + str(day)
        if (person in timeline[key] and timeline[key].index(person) != index and index < 3):
            person_index = timeline[key].index(person)
            timeline[key][person_index] = timeline[key][index]
            timeline["booleans"][branch + "_" + str(day + 1) + "_" + str(person_index + 1)] = timeline["booleans"][branch + "_" + str(day + 1) + "_" + str(index + 1)].copy()
        
        if (day == 0 and branch in ["a", "c"] and len(timeline[key]) > 3 and timeline[key][3] not in days[branch][day]):
            if (branch == "a"):
                if ("barbara" in days[branch][day]):
                    timeline[key][3] = "barbara"
                else:
                    timeline[key][3] = "graves"
            elif (branch == "c"):
                if ("cat" in days[branch][day]):
                    timeline[key][3] = "cat"
                else:
                    timeline[key][3] = "graves"

        if (len(timeline[key]) > index):
            timeline[key][index] = person
        else:
            timeline[key].append(person)

    def update_timeline_booleans(branch, day, index, booleans):
        key = "_errors"
        if (branch == None):
            key = "prologue_1"
        else:
            key = branch + "_" + str(day) + "_" + str(index)

        timeline["booleans"][key].clear()

        for boolean in booleans:
            if check_boolean(boolean):
                timeline["booleans"][key].append(boolean)

    def node_jump(node):
        renpy.log(node)
        global progress_convo, reading_mind, rewound_mind, minds_rewound, minds_read, thoughts_read, branch, day, days, timeline, c_2_4_visited, booleans

        progress_convo = True
        reading_mind = False
        rewound_mind = False
        minds_rewound = 0
        minds_read = 0
        thoughts_read.clear()

        renpy.hide_screen("calendar")
        renpy.hide_screen("psychic_powers")
        remove_boolean("call_future_sight")

        branch = None
        day = 0

        if (node == "prologue_1"):
            clear_future_nodes(generate_day_names(["a", "b", "c", "d", "e"]), generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3", "a_4", "c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            add_boolean("call_future_sight")
            renpy.jump_out_of_context("prologue_01")
        elif (node == "prologue_2"):
            refresh_past_nodes([], ["prologue_1"])
            clear_future_nodes(generate_day_names(["a", "b", "c", "d", "e"]), generate_boolean_names(["a_1", "a_2", "a_3", "a_4", "c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            renpy.jump_out_of_context("prologue_13")
        elif (node == "prologue_3"):
            refresh_past_nodes([], ["prologue_1"])
            clear_future_nodes(generate_day_names(["a", "b", "c", "d", "e"]), generate_boolean_names(["a_1", "a_2", "a_3", "a_4", "c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            renpy.jump_out_of_context("prologue_15")
        elif (node == "prologue_game_over_1"):
            refresh_past_nodes([], ["prologue_1"])
            clear_future_nodes(generate_day_names(["a", "b", "c", "d", "e"]), generate_boolean_names(["a_1", "a_2", "a_3", "a_4", "c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            renpy.jump_out_of_context("prologue_leave_jack")
        elif (node == "prologue_game_over_2"):
            refresh_past_nodes([], ["prologue_1"])
            clear_future_nodes(generate_day_names(["a", "b", "c", "d", "e"]), generate_boolean_names(["a_1", "a_2", "a_3", "a_4", "c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            renpy.jump_out_of_context("prologue_quit_early")

        branch = node[0]
        if (node in ["a_end", "b_end", "c_end", "d_end", "e_end", "f_end", "g_end"]):
            day = 4
        else:
            day = int(node[2])
            day_index = day

            if (branch == "a"):
                day_index = day - 1
            elif (branch == "c"):
                day_index = day - 2
            elif (branch == "d"):
                day_index = day -3
            elif (branch in ["b", "e"]):
                day_index = day -4

            if (node[4] in ["0", "1"]):
                days[branch][day_index].clear()
            elif (node[4] in ["2", "3"]):
                days[branch][day_index] = timeline["day_" + branch + "_" + str(day_index)][0:int(node[4]) - 1].copy()  

        destination_label = "error_handling"

        if (node == "a_1_0"):
            refresh_past_nodes([], ["prologue_1"])
            clear_future_nodes(generate_day_names(["a", "b", "c", "d", "e"]), generate_boolean_names(["a_1", "a_2", "a_3", "a_4", "c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "branch_a_1_0"
        elif (node == "a_1_1"):
            refresh_past_nodes([], ["prologue_1"])
            clear_future_nodes(generate_day_names(["a", "b", "c", "d", "e"]), generate_boolean_names(["a_1", "a_2", "a_3", "a_4", "c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "move_location"
        elif (node == "a_1_2"):
            refresh_past_nodes([], ["prologue_1", "a_1_1"])
            clear_future_nodes(generate_day_names(["a_1", "a_2", "a_3", "b", "c", "d", "e"]), generate_boolean_names(["a_1_2", "a_1_3", "a_2", "a_3", "a_4", "c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "move_location"
        elif (node == "a_1_3"):
            refresh_past_nodes([], ["prologue_1", "a_1_1", "a_1_2"])
            clear_future_nodes(generate_day_names(["a_1", "a_2", "a_3", "b", "c", "d", "e"]), generate_boolean_names(["a_1_3", "a_2", "a_3", "a_4", "c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "move_location"
        elif (node == "a_1_4_restaurant"):
            refresh_past_nodes(["a_0"], generate_boolean_names(["prologue_1", "a_1"]))
            clear_future_nodes(generate_day_names(["a_1", "a_2", "a_3", "b", "c", "d", "e"]), generate_boolean_names(["a_2", "a_3", "a_4", "c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "branch_a_1_4"
        elif (node == "a_1_4"):
            refresh_past_nodes(["a_0"], generate_boolean_names(["prologue_1", "a_1"]))
            clear_future_nodes(generate_day_names(["a_1", "a_2", "a_3", "b"]), generate_boolean_names(["a_2", "a_3", "a_4"]))
            if (timeline["day_a_3"] == "barbara"):
                destination_label = "branch_a_1_4_barbara"
            elif (timeline["day_a_3"] == "cat"):
                destination_label = "branch_a_1_4_cat"
            elif (timeline["day_a_3"] == "graves"):
                destination_label = "branch_a_1_4_graves"
        elif (node == "a_2_0"):
            refresh_past_nodes(["a_0"], generate_boolean_names(["prologue_1", "a_1"]))
            clear_future_nodes(generate_day_names(["a_1", "a_2", "a_3", "b"]), generate_boolean_names(["a_2", "a_3", "a_4"]))
            destination_label = "branch_a_2_0"
        elif (node == "a_2_1"):
            refresh_past_nodes(["a_0"], generate_boolean_names(["prologue_1", "a_1"]))
            clear_future_nodes(generate_day_names(["a_1", "a_2", "a_3", "b"]), generate_boolean_names(["a_2", "a_3", "a_4"]))
            destination_label = "move_location"
        elif (node == "a_2_2"):
            refresh_past_nodes(["a_0"], generate_boolean_names(["prologue_1", "a_1", "a_2_1"]))
            clear_future_nodes(generate_day_names(["a_2", "a_3", "b"]), generate_boolean_names(["a_2_2", "a_2_3", "a_3", "a_4"]))
            destination_label = "move_location"
        elif (node == "a_2_3"):
            refresh_past_nodes(["a_0"], generate_boolean_names(["prologue_1", "a_1", "a_2_1", "a_2_2"]))
            clear_future_nodes(generate_day_names(["a_2", "a_3", "b"]), generate_boolean_names(["a_2_3", "a_3", "a_4"]))
            destination_label = "move_location"
        elif (node == "a_2_4_restaurant"):
            refresh_past_nodes(["a_0", "a_1"], generate_boolean_names(["prologue_1", "a_1", "a_2"]))
            clear_future_nodes(generate_day_names(["a_2", "a_3", "b"]), generate_boolean_names(["a_3", "a_4"]))
            destination_label = "branch_a_2_4"
        elif (node == "a_2_4_game_over"):
            refresh_past_nodes(["a_0", "a_1"], generate_boolean_names(["prologue_1", "a_1", "a_2"]))
            clear_future_nodes([], [])
            destination_label = "branch_a_2_4_game_over"
        elif (node == "a_2_4"):
            refresh_past_nodes(["a_0", "a_1"], generate_boolean_names(["prologue_1", "a_1", "a_2"]))
            clear_future_nodes(generate_day_names(["a_2", "a_3", "b"]), generate_boolean_names(["a_3", "a_4"]))
            destination_label = "branch_a_2_4_cat_phone"
        elif (node == "a_3_0"):
            refresh_past_nodes(["a_0", "a_1"], generate_boolean_names(["prologue_1", "a_1", "a_2"]))
            clear_future_nodes(generate_day_names(["a_2", "a_3", "b"]), generate_boolean_names(["a_3", "a_4"]))
            destination_label = "branch_a_3_0"
        elif (node == "a_3_1"):
            refresh_past_nodes(["a_0", "a_1"], generate_boolean_names(["prologue_1", "a_1", "a_2"]))
            clear_future_nodes(generate_day_names(["a_2", "a_3", "b"]), generate_boolean_names(["a_3", "a_4"]))
            destination_label = "move_location"
        elif (node == "a_3_2"):
            refresh_past_nodes(["a_0", "a_1"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3_1"]))
            clear_future_nodes(generate_day_names(["a_3", "b"]), generate_boolean_names(["a_3_2", "a_3_3", "a_4"]))
            destination_label = "move_location"
        elif (node == "a_3_3"):
            refresh_past_nodes(["a_0", "a_1"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3_1", "a_3_2"]))
            clear_future_nodes(generate_day_names(["a_3", "b"]), generate_boolean_names(["a_3_3", "a_4"]))
            destination_label = "move_location"
        elif (node == "a_3_4_restaurant"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3"]))
            clear_future_nodes(generate_day_names(["a_3", "b"]), generate_boolean_names(["a_4"]))
            destination_label = "branch_a_3_4"
        elif (node == "a_3_4_game_over"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3"]))
            clear_future_nodes([], [])
            destination_label = "branch_a_3_4_game_over"
        elif (node == "a_3_4"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3"]))
            clear_future_nodes(generate_day_names(["a_3"]), generate_boolean_names(["a_4"]))
            destination_label = "branch_a_3_4_graves"
        elif (node == "a_4_0"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3"]))
            clear_future_nodes(generate_day_names(["a_3"]), generate_boolean_names(["a_4"]))
            destination_label = "branch_a_4_0"
        elif (node == "a_4_1"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3"]))
            clear_future_nodes(generate_day_names(["a_3"]), generate_boolean_names(["a_4"]))
            destination_label = "move_location"
        elif (node == "a_4_2"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3", "a_4_1"]))
            clear_future_nodes([], generate_boolean_names(["a_4_2", "a_4_3"]))
            destination_label = "move_location"
        elif (node == "a_4_3"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3", "a_4_1", "a_4_2"]))
            clear_future_nodes([], generate_boolean_names(["a_4_3"]))
            destination_label = "move_location"
        elif (node == "a_4_4"):
            refresh_past_nodes(["a_0", "a_1", "a_2", "a_3"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3", "a_4"]))
            clear_future_nodes([], [])
            destination_label = "graves_investigation"
        elif (node == "a_end"):
            refresh_past_nodes(["a_0", "a_1", "a_2", "a_3"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3", "a_4"]))
            clear_future_nodes([], [])
            destination_label = "branch_a_b_4_4"
        elif (node == "b_3_4"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3"]))
            clear_future_nodes(generate_day_names(["b"]), [])
            destination_label = "branch_b_3_4"
        elif (node == "b_4_0"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3"]))
            clear_future_nodes(generate_day_names(["b"]), [])
            destination_label = "branch_b_4_0"
        elif (node == "b_4_1"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3"]))
            clear_future_nodes(generate_day_names(["b"]), [])
            destination_label = "move_location"
        elif (node in ["b_4_2", "b_4_3"]):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3"]))
            clear_future_nodes([], [])
            destination_label = "move_location"
        elif (node == "b_4_4"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3"]))
            clear_future_nodes([], [])
            destination_label = "barbara_investigation"
        elif (node == "b_end"):
            refresh_past_nodes(["a_0", "a_1", "a_2"], generate_boolean_names(["prologue_1", "a_1", "a_2", "a_3"]))
            clear_future_nodes([], [])
            destination_label = "branch_a_b_4_4"
        elif (node == "c_1_4"):
            refresh_past_nodes(["a_0"], generate_boolean_names(["prologue_1", "a_1"]))
            clear_future_nodes(generate_day_names(["c", "d", "e"]), generate_boolean_names(["c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "branch_c_1_4"
        elif (node == "c_2_0"):
            refresh_past_nodes(["a_0"], generate_boolean_names(["prologue_1", "a_1"]))
            clear_future_nodes(generate_day_names(["c", "d", "e"]), generate_boolean_names(["c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "branch_c_2_0"
        elif (node == "c_2_1"):
            refresh_past_nodes(["a_0"], generate_boolean_names(["prologue_1", "a_1"]))
            clear_future_nodes(generate_day_names(["c", "d", "e"]), generate_boolean_names(["c_2", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "move_location"
        elif (node == "c_2_2"):
            refresh_past_nodes(["a_0"], generate_boolean_names(["prologue_1", "a_1", "c_2_1"]))
            clear_future_nodes(generate_day_names(["c_1", "c_2", "d", "e"]), generate_boolean_names(["c_2_2", "c_2_3", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "move_location"
        elif (node == "c_2_3"):
            refresh_past_nodes(["a_0"], generate_boolean_names(["prologue_1", "a_1", "c_2_1", "c_2_2"]))
            clear_future_nodes(generate_day_names(["c_1", "c_2", "d", "e"]), generate_boolean_names(["c_2_3", "c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "move_location"
        elif (node == "c_2_4_restaurant"):
            refresh_past_nodes(["a_0", "c_0"], generate_boolean_names(["prologue_1", "a_1", "c_2"]))
            clear_future_nodes(generate_day_names(["c_1", "c_2", "d", "e"]), generate_boolean_names(["c_3", "c_4_4", "d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "branch_c_2_4"
        elif (node == "c_2_4"):
            refresh_past_nodes(["a_0", "c_0"], generate_boolean_names(["prologue_1", "a_1", "c_2"]))
            clear_future_nodes(generate_day_names(["c_1", "c_2"]), generate_boolean_names(["c_3", "c_4_4"]))
            destination_label = "branch_c_2_4_pre_venue"
            if (timeline["day_c_0"][3] == "cat"):
                c_2_4_visited = "cat"
            elif (timeline["day_c_0"][3] == "eddie"):
                c_2_4_visited = "eddie"
            elif (timeline["day_c_0"][3] == "graves"):
                c_2_4_visited = "graves"
        elif (node == "c_3_0"):
            refresh_past_nodes(["a_0", "c_0"], generate_boolean_names(["prologue_1", "a_1", "c_2"]))
            clear_future_nodes(generate_day_names(["c_1", "c_2"]), generate_boolean_names(["c_3", "c_4_4"]))
            destination_label = "branch_c_3_0"
        elif (node == "c_3_1"):
            refresh_past_nodes(["a_0", "c_0"], generate_boolean_names(["prologue_1", "a_1", "c_2"]))
            clear_future_nodes(generate_day_names(["c_1", "c_2"]), generate_boolean_names(["c_3", "c_4_4"]))
            destination_label = "move_location"
        elif (node == "c_3_2"):
            refresh_past_nodes(["a_0", "c_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "c_3_1"]))
            clear_future_nodes(generate_day_names(["c_2"]), ["c_3_2", "c_3_3", "c_3_4", "c_4_4"])
            destination_label = "move_location"
        elif (node == "c_3_3"):
            refresh_past_nodes(["a_0", "c_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "c_3_1", "c_3_2"]))
            clear_future_nodes(generate_day_names(["c_2"]), ["c_3_3", "c_3_4", "c_4_4"])
            destination_label = "move_location"
        elif (node == "c_3_4_restaurant"):
            refresh_past_nodes(["a_0", "c_0", "c_1"], generate_boolean_names(["prologue_1", "a_1", "c_2", "c_3"]))
            clear_future_nodes(generate_day_names(["c_2"]), ["c_3_4", "c_4_4"])
            destination_label = "branch_c_3_4"
        elif (node == "c_3_4_game_over"):
            refresh_past_nodes(["a_0", "c_0", "c_1"], generate_boolean_names(["prologue_1", "a_1", "c_2", "c_3"]))
            clear_future_nodes([], [])
            destination_label = "branch_c_3_4_game_over"
        elif (node == "c_3_4"):
            refresh_past_nodes(["a_0", "c_0", "c_1"], generate_boolean_names(["prologue_1", "a_1", "c_2", "c_3"]))
            clear_future_nodes(generate_day_names(["c_2"]), ["c_3_4", "c_4_4"])
            destination_label = "branch_c_3_4_cat"
        elif (node == "c_4_0"):
            refresh_past_nodes(["a_0", "c_0", "c_1"], generate_boolean_names(["prologue_1", "a_1", "c_2", "c_3"]))
            clear_future_nodes(generate_day_names(["c_2"]), ["c_4_4"])
            destination_label = "branch_c_4_0"
        elif (node == "c_4_1"):
            refresh_past_nodes(["a_0", "c_0", "c_1"], generate_boolean_names(["prologue_1", "a_1", "c_2", "c_3"]))
            clear_future_nodes(generate_day_names(["c_2"]), ["c_4_4"])
            destination_label = "move_location"
        elif (node in ["c_4_2", "c_4_3"]):
            refresh_past_nodes(["a_0", "c_0", "c_1"], generate_boolean_names(["prologue_1", "a_1", "c_2", "c_3"]))
            clear_future_nodes([], ["c_4_4"])
            destination_label = "move_location"
        elif (node == "c_4_4"):
            refresh_past_nodes(["a_0", "c_0", "c_1", "c_2"], generate_boolean_names(["prologue_1", "a_1", "c_2", "c_3"]))
            clear_future_nodes([], ["c_4_4"])
            destination_label = "cat_investigation"
        elif (node == "c_end"):
            refresh_past_nodes(["a_0", "c_0", "c_1", "c_2"], generate_boolean_names(["prologue_1", "a_1", "c_2", "c_3"]))
            clear_future_nodes([], ["c_4_4"])
            destination_label = "branch_c_4_4"
        elif (node == "d_2_4"):
            refresh_past_nodes(["a_0", "c_0"], generate_boolean_names(["prologue_1", "a_1", "c_2"]))
            clear_future_nodes(generate_day_names(["d", "e"]), generate_boolean_names(["d_2_4", "d_3", "d_4", "e_4"]))
            destination_label = "branch_d_2_4"
        elif (node == "d_3_0"):
            refresh_past_nodes(["a_0", "c_0"], generate_boolean_names(["prologue_1", "a_1", "c_2"]))
            clear_future_nodes(generate_day_names(["d", "e"]), generate_boolean_names(["d_3", "d_4", "e_4"]))
            destination_label = "branch_d_3_0"
        elif (node == "d_3_1"):
            refresh_past_nodes(["a_0", "c_0"], generate_boolean_names(["prologue_1", "a_1", "c_2"]))
            clear_future_nodes(generate_day_names(["d", "e"]), generate_boolean_names(["d_3", "d_4", "e_4"]))
            destination_label = "move_location"
        elif (node == "d_3_2"):
            refresh_past_nodes(["a_0", "c_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3_1"]))
            clear_future_nodes(generate_day_names(["d_1", "e"]), generate_boolean_names(["d_3_2", "d_3_3", "d_4", "e_4"]))
            destination_label = "move_location"
        elif (node == "d_3_3"):
            refresh_past_nodes(["a_0", "c_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3_1", "d_3_2"]))
            clear_future_nodes(generate_day_names(["d_1", "e"]), generate_boolean_names(["d_3_3", "d_4", "e_4"]))
            destination_label = "move_location"
        elif (node == "d_3_4_restaurant"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3"]))
            clear_future_nodes(generate_day_names(["d_1", "e"]), generate_boolean_names(["d_4", "e_4"]))
            destination_label = "branch_d_3_4"
        elif (node == "d_3_4_game_over"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3"]))
            clear_future_nodes([], [])
            destination_label = "branch_d_3_4_game_over"
        elif (node == "d_3_4"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3"]))
            clear_future_nodes(generate_day_names(["d_1"]), generate_boolean_names(["d_4"]))
            destination_label = "branch_d_3_4_eddie"
        elif (node == "d_4_0"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3"]))
            clear_future_nodes(generate_day_names(["d_1"]), generate_boolean_names(["d_4"]))
            destination_label = "branch_d_4_0"
        elif (node == "d_4_1"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3"]))
            clear_future_nodes(generate_day_names(["d_1"]), generate_boolean_names(["d_4"]))
            destination_label = "move_location"
        elif (node == "d_4_2"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3", "d_4_1"]))
            clear_future_nodes([], generate_boolean_names(["d_4_2", "d_4_3"]))
            destination_label = "move_location"
        elif (node == "d_4_3"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3", "d_4_1", "d_4_2"]))
            clear_future_nodes([], generate_boolean_names(["d_4_3"]))
            destination_label = "move_location"
        elif (node == "d_end"):
            refresh_past_nodes(["a_0", "c_0", "d_0", "d_1"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3", "d_4"]))
            clear_future_nodes([], [])
            destination_label = "branch_d_4_4"
        elif (node == "e_3_4"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3"]))
            clear_future_nodes(generate_day_names(["e"]), generate_boolean_names(["e_4"]))
            destination_label = "branch_e_3_4"
        elif (node == "e_4_0"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3"]))
            clear_future_nodes(["e_0"], generate_boolean_names(["e_4"]))
            destination_label = "branch_e_4_0"
        elif (node == "e_4_1"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3"]))
            clear_future_nodes(["e_0"], generate_boolean_names(["e_4"]))
            destination_label = "move_location"
        elif (node == "e_4_2"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3", "e_4_1"]))
            clear_future_nodes([], generate_boolean_names(["e_4_2", "e_4_3"]))
            destination_label = "move_location"
        elif (node == "e_4_3"):
            refresh_past_nodes(["a_0", "c_0", "d_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3", "e_4_1", "e_4_2"]))
            clear_future_nodes([], generate_boolean_names(["e_4_3"]))
            destination_label = "move_location"
        elif (node == "e_4_4_afternoon"):
            refresh_past_nodes(["a_0", "c_0", "d_0", "e_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3", "e_4"]))
            clear_future_nodes([], [])
            destination_label = "branch_e_4_4"
        elif (node == "e_4_4"):
            refresh_past_nodes(["a_0", "c_0", "d_0", "e_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3", "e_4"]))
            clear_future_nodes([], [])
            destination_label = "branch_e_4_4_killian"
        elif (node == "e_end"):
            refresh_past_nodes(["a_0", "c_0", "d_0", "e_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3", "e_4"]))
            clear_future_nodes([], [])
            destination_label = "branch_e_4_4_end"
        elif (node == "f_4_4"):
            refresh_past_nodes(["a_0", "c_0", "d_0", "e_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3", "e_4"]))
            clear_future_nodes([], [])
            destination_label = "branch_f_4_4"
        elif (node == "f_end"):
            refresh_past_nodes(["a_0", "c_0", "d_0", "e_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3", "e_4"]))
            clear_future_nodes([], [])
            destination_label = "branch_f_ending"
        elif (node == "g_end"):
            refresh_past_nodes(["a_0", "c_0", "d_0", "e_0"], generate_boolean_names(["prologue_1", "a_1", "c_2", "d_3", "e_4"]))
            clear_future_nodes([], [])
            destination_label = "branch_g_4_4"
        else:
            renpy.log("error: no data found for " + node)

        renpy.jump_out_of_context(destination_label)

    def generate_day_names(day_names):
        new_days = []
        for day_name in day_names:
            if (day_name == "a"):
                new_days.append("a_0")
                new_days.append("a_1")
                new_days.append("a_2")
                new_days.append("a_3")
            elif (day_name == "b"):
                new_days.append("b_0")
            elif (day_name == "c"):
                new_days.append("c_0")
                new_days.append("c_1")
                new_days.append("c_2")
            elif (day_name == "d"):
                new_days.append("d_0")
                new_days.append("d_1")
            elif (day_name == "e"):
                new_days.append("e_0")
            else:
                new_days.append(day_name)

        return new_days

    def generate_boolean_names(boolean_names):
        new_booleans = []
        for boolean_name in boolean_names:
            if (boolean_name == "a_1"):
                new_booleans.append("a_1_1")
                new_booleans.append("a_1_2")
                new_booleans.append("a_1_3")
            elif (boolean_name == "a_2"):
                new_booleans.append("a_2_1")
                new_booleans.append("a_2_2")
                new_booleans.append("a_2_3")
            elif (boolean_name == "a_3"):
                new_booleans.append("a_3_1")
                new_booleans.append("a_3_2")
                new_booleans.append("a_3_3")
            elif (boolean_name == "a_4"):
                new_booleans.append("a_4_1")
                new_booleans.append("a_4_2")
                new_booleans.append("a_4_3")
            elif (boolean_name == "c_2"):
                new_booleans.append("c_2_1")
                new_booleans.append("c_2_2")
                new_booleans.append("c_2_3")
            elif (boolean_name == "c_3"):
                new_booleans.append("c_3_1")
                new_booleans.append("c_3_2")
                new_booleans.append("c_3_3")
                new_booleans.append("c_3_4")
            elif (boolean_name == "d_3"):
                new_booleans.append("d_3_1")
                new_booleans.append("d_3_2")
                new_booleans.append("d_3_3")
            elif (boolean_name == "d_4"):
                new_booleans.append("d_4_1")
                new_booleans.append("d_4_2")
                new_booleans.append("d_4_3")
            elif (boolean_name == "e_4"):
                new_booleans.append("e_4_1")
                new_booleans.append("e_4_2")
                new_booleans.append("e_4_3")
            else:
                new_booleans.append(boolean_name)

        return new_booleans

    def refresh_past_nodes(day_names=[], boolean_nodes=[]):
        global days, timeline

        for day in day_names:
            branch_name = day[0]
            branch_day = day[2]
            #days[branch_name][int(branch_day)] = timeline["day_" + branch_name + "_" + branch_day]
            days[branch_name][int(branch_day)].extend(timeline["day_" + branch_name + "_" + branch_day])

        for boolean_node in boolean_nodes:
            for boolean in timeline["booleans"][boolean_node]:
                if not check_boolean(boolean):
                    add_boolean(boolean)

    def clear_future_nodes(day_names=[], boolean_nodes=[]):
        global days, timeline

        for day in day_names:
            branch_name = day[0]
            branch_day = day[2]
            days[branch_name][int(branch_day)].clear()

        for boolean_node in boolean_nodes:
            for boolean in timeline["booleans"][boolean_node]:
                remove_boolean(boolean)

    def person_visited(person, branch, day):
        return person in days[branch][day]

    # Upgrades bisso

    def clear_upgrades(day):
        remove_boolean("upgrade_mind_read_" + branch + "_" + str(day))
        remove_boolean("upgrade_mind_rewind_" + branch + "_" + str(day))
        remove_boolean("upgrade_future_sight_" + branch + "_" + str(day))

    def max_mind_reads():
        if (branch == None):
            return None
        elif (day == 4):
            return 4
        elif (branch in ["a", "b"] and day >= 2):
            if (check_boolean("upgrade_mind_read_a_2")):
                return 4
            elif (check_boolean("upgrade_mind_read_a_3")):
                return 4 if day >= 3 else 3
        elif (branch == "c" and day >= 2):
            if (check_boolean("upgrade_mind_read_c_2")):
                return 4
            elif (check_boolean("upgrade_mind_read_c_3")):
                return 4 if day >= 3 else 3
        elif (branch == "d" and day >= 3):
            if (check_boolean("upgrade_mind_read_c_2")):
                return 4
            elif (check_boolean("upgrade_mind_read_d_3")):
                return 4
        elif (branch in ["e", "f", "g"]):
            if (check_boolean("upgrade_mind_read_c_2")):
                return 4

        return 3

    def max_rewinds():
        if (branch == None):
            return None
        elif (day == 4):
            return 2
        elif (branch in ["a", "b"] and day >= 2):
            if (check_boolean("upgrade_mind_rewind_a_2")):
                return 2
            elif (check_boolean("upgrade_mind_rewind_a_3")):
                return 2 if day >= 3 else 1
        elif (branch == "c" and day >= 2):
            if (check_boolean("upgrade_mind_rewind_c_2")):
                return 2
            elif (check_boolean("upgrade_mind_rewind_c_3")):
                return 2 if day >= 3 else 1
        elif (branch == "d" and day >= 3):
            if (check_boolean("upgrade_mind_rewind_c_2")):
                return 2
            elif (check_boolean("upgrade_mind_rewind_d_3")):
                return 2
        elif (branch in ["e", "f", "g"]):
            if (check_boolean("upgrade_mind_rewind_c_2")):
                return 2

        return 1

    def general_future_available():
        if (branch == None):
            return True
        elif (day == 4):
            return True
        elif (branch in ["a", "b"] and day >= 2):
            if (check_boolean("upgrade_future_sight_a_2")):
                return True
            elif (check_boolean("upgrade_future_sight_a_3")):
                return True if day >= 3 else False
        elif (branch == "c" and day >= 2):
            if (check_boolean("upgrade_future_sight_c_2")):
                return True
            elif (check_boolean("upgrade_future_sight_c_3")):
                return True if day >= 3 else False
        elif (branch == "d" and day >= 3):
            if (check_boolean("upgrade_future_sight_c_2")):
                return True
            elif (check_boolean("upgrade_future_sight_d_3")):
                return True
        elif (branch in ["e", "f", "g"]):
            if (check_boolean("upgrade_future_sight_c_2")):
                return True

        return False

    #Classes
    class InputChecker(renpy.Displayable):
        def __init__(self, **kwargs):
            super(InputChecker, self).__init__(**kwargs)

        def render(self, width, height, st, at):
            return renpy.Render(0, 0)

        def event(self, ev, x, y, st):
            import pygame
            if ev.type in (pygame.KEYDOWN, pygame.KEYUP, pygame.MOUSEBUTTONUP, pygame.MOUSEBUTTONDOWN):
                store.current_input = "KB"
            elif ev.type in (pygame.JOYBUTTONUP, pygame.JOYBUTTONDOWN, pygame.JOYAXISMOTION, pygame.JOYBALLMOTION, pygame.JOYHATMOTION):
                store.current_input = "GP"
            return None

    class OnScrollChange(Action):
        """
        Class so that we can trigger stuff on scroll
        """

        def __init__(self, extended=False):
            self.extended = extended

        def __call__(self, value):
            renpy.set_screen_variable("scrolled", value)
            renpy.restart_interaction()

            if (not self.extended):
                if (value > 8100 and not check_boolean("lloyd_pdf_interjection_1")):
                    renpy.call("lloyd_pdf_interjection_1", from_current=True)
                elif (value == 0 and check_boolean("lloyd_pdf_interjection_1") and not check_boolean("lloyd_pdf_interjection_2")):
                    renpy.call("lloyd_pdf_interjection_2", from_current=True)
                elif (value == 10100 and check_boolean("lloyd_pdf_interjection_2") and not check_boolean("lloyd_pdf_interjection_3")):
                    renpy.jump("lloyd_pdf_interjection_3")
            else:
                if (value > 20000 and not check_boolean("lloyd_pdf_interjection_4")):
                    renpy.call("lloyd_pdf_interjection_4", from_current=True)
                elif (value > 21300 and not check_boolean("lloyd_pdf_interjection_5")):
                    renpy.jump("lloyd_pdf_interjection_5")