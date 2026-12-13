label barbara_investigation:
    $ play_music("neutral_1")
    $ current_thought_block = "mind_read_barbara"
    if (branch == "a" and day == 1):
        jump barbara_a_1
    elif (branch == "a" and day == 2):
        jump barbara_a_2
    elif (branch == "a" and day == 3):
        jump barbara_a_3
    elif (branch == "a" and day == 4):
        jump barbara_a_4
    elif (branch == "b"):
        jump barbara_b_4
    elif (branch == "c" and day == 2):
        jump barbara_c_2
    elif (branch == "c" and day == 3):
        jump barbara_c_3
    elif (branch == "c" and day == 4):
        jump barbara_c_4
    elif (branch == "d" and day == 3):
        jump barbara_d_3
    elif (branch == "d" and day == 4):
        jump barbara_d_4
    elif (branch == "e"):
        jump barbara_e_4
    
    jump move_location

label barbara_a_1:
    $ scene_setup(0, "Tuesday", True, len(days["a"][0]) + 1, 4, True, True)
    scene black_bg with quick_dissolve
    #sfx of train noises
    lloyd_narrating neutral "The bar I’ve identified is called Icarus."
    lloyd_narrating neutral "The easiest way to get to it is by heading downwards below the streets, then taking a train across the city to a nearby station."
    lloyd_narrating neutral "From there, it’s just a short walk through a few streets, and then I’m at the door."
    lloyd_narrating neutral "I’m sure that any drunks appreciate the proximity to the station and how much easier that makes returning home at night."
    #sfx of creaking door
    lloyd_narrating thinking "I wasn’t expecting too much at this hour – maybe a contact number for the owner, something that I couldn’t find online – but to my surprise, the door gently creaks open when I knock on it."
    lloyd_narrating thinking "A forgetful owner?[wait_1] Or a sign of a break-in?"
    lloyd_narrating thinking "I slowly enter the building and make my way in, trying not to make too much noise."
    scene bar with slow_dissolve
    lloyd_narrating neutral "It’s rare for me to drink, but I can’t say that this would be a bad place to do it in."
    lloyd_narrating neutral "The atmosphere seems pleasant enough, and they look to have a good variety of drinks on the shelves."
    lloyd_narrating neutral "There are no immediate signs of a break-in, or anything else illegal having happened, so I let myself relax a little."
    lloyd_narrating neutral "Just as I do so, a door swings open."

label barbara_a_1_rewind:
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_01"
    $ rewind_point = "barbara_a_1_rewind"
    show screen psychic_powers
    bartender "Um...[wait_05]hello.[wait_1] Are you –[wait_05] can I help you?"
    lloyd_narrating neutral "She looks to be about my age.[wait_1] She’s holding a screwdriver in one hand, and despite her obvious surprise, is holding herself casually enough."
    lloyd_narrating neutral "I haven’t considered how I’d like to play this interaction, but I quickly decide to go with friendly and honest.[wait_1] She shouldn’t have any reason to be hostile."
    $ current_thought = "barbara_thought_02"
    lloyd friendly "Good day.[wait_1] The name’s Lloyd.[wait_1] Do you have the time to answer a few questions?"
    $ current_thought = "barbara_thought_03"
    bartender "Hey, I’m Barbara.[wait_1] I should have a bit of time, but can I ask what this is about?[wait_1] Are you a reporter?"
    lloyd neutral "What makes you think that?"
    barbara "Well, the camera’s a bit of a giveaway."
    $ current_thought = "barbara_thought_04"
    lloyd neutral "Ah, that.[wait_1] I’m...[wait_05]not a reporter, no."
    lloyd_thinking neutral "I’d better change the topic.[wait_1] There’s no easy way to describe what I’m doing."
    $ current_thought = "barbara_thought_05"
    lloyd neutral "I’m surprised that you’re open at this hour –[wait_05] I was under the impression that the drinks didn’t start flowing until the evening."
    $ current_thought = "barbara_thought_06"
    barbara "Oh, they don’t –[wait_05] but I’ve got a few things to deal with after an incident last night."
    $ current_thought = "barbara_thought_07"
    barbara "You probably came in because the door was unlocked, right?[wait_1] I’m heading in and out a bit at the moment; it’s easier to keep it that way rather than constantly fumbling for keys."
    lloyd_thinking thinking "An incident last night?[wait_1] That could be related to the man in black...[wait_05]I should investigate this further."
    menu:
        "What was the incident?":
            $ current_thought = "barbara_thought_08"
            lloyd neutral "Could I ask you to clarify what you mean by an incident last night?"
            $ swap_sprites("barbara_angry")
            barbara "It’s nothing that you need to concern yourself with.[wait_1] Just usual bar stuff."
            $ swap_sprites("barbara_smiling")
        "Ask about the door" (locked=not check_boolean("barbara_broken_door"), message="You have not read the related thought"):
            lloyd_thinking thinking "If there’s a broken door, that could be indicative of someone breaking in.[wait_1] I’d better handle this carefully."
            $ current_thought = "barbara_thought_09"
            lloyd friendly "An incident last night, huh?[wait_1] I hope that you’re alright now!"
            barbara "Oh, of course![wait_1] It’s nothing too serious - just that I got a report from a patron that the door to one of the bathroom stalls was a bit unstable, so I’m going to replace the hinges."
            lloyd_thinking neutral "Alright, it’s not related to the man in black then.[wait_1] At least I solved the mystery."
    $ current_thought = "barbara_thought_10"
    barbara "Anyway, you said something about wanting me to answer a few questions?[wait_1] What exactly do you need from me?"
    $ current_thought = "barbara_thought_11"
    lloyd neutral "I’m currently trying to find a certain person."
    lloyd neutral "I don’t know where they are at present, but they were in this area last night."
    lloyd neutral "I was hoping to find out whether you or any of your staff had heard or seen anything that could help me."
    $ swap_sprites("barbara_thinking")
    barbara "That depends.[wait_1] Do you know this person’s name?[wait_1] Do you have a photo of them?"
    $ current_thought = "barbara_thought_12"
    lloyd neutral "Not exactly."
    lloyd_narrating neutral "I describe the man to Barbara as best as I can."
    lloyd_narrating neutral "Even though it’s been hours since I had the vision, I can still picture the man in black perfectly."
    lloyd_narrating neutral "His features – and what little I could make out of the scene – have been burned into my mind with perfect clarity.[wait_1] I couldn’t forget a detail if I tried."
    lloyd_narrating neutral "Her response isn’t overly positive, however."
    barbara "Sorry...[wait_05]I don’t think that I’ve seen anybody that matches that description."
    barbara "I was in the bar for –[wait_05] most evenings I’m working here, so unless he dropped by, I wouldn’t have run into him."
    lloyd_thinking thinking "That’s not overly helpful, but it does give me a little to work with."
    lloyd_thinking thinking "The man in black isn’t a patron of this bar –[wait_05] it could mean that he’s not from the area."
    lloyd_thinking thinking "It would be good to get confirmation of that fact."
    lloyd neutral "Thanks anyway."
    $ current_thought = "barbara_thought_13"
    $ pause_for_mind_read()
    lloyd neutral "Do you know any of the other shop owners around here?[wait_1] Could you ask them if they remember him?"
    $ swap_sprites("barbara_angry")
    barbara "I know them, sure, but I can’t afford to just go around and pester them."
    barbara "I’ve got work to do, buddy![wait_1] If you want their information, then you can go ask them yourself!"

    if (len(days["a"][0]) >= 1):
        lloyd_thinking neutral "I might be able to tomorrow, but I definitely don’t have any more time today."
    else:
        lloyd_thinking neutral "I’ve got much more promising places on my list – I need to prioritise visiting them."
    
    lloyd_thinking neutral "It would be much more convenient if Barbara spoke to the other shopowners for me."

    menu:
        "I don't have the time to talk to them":
            $ current_thought = "barbara_thought_14"
            lloyd neutral "I don’t have the time to talk to them today.[wait_1] Are you certain that you can’t work something out?"
            $ swap_sprites("barbara_smiling")
            barbara "I...[wait_1]look, I might be able to do something."
            barbara "I’m not sure, it’ll depend upon how long my tasks today take.[wait_1] I {i}have{/i} to prioritise them."
            lloyd_thinking thinking "That’s not what I wanted to hear.[wait_1] But I don’t know what else I could say to convince her."
            lloyd neutral "If you do get the opportunity, please do.[wait_1] It would really be appreciated."
        "They might respond better to a member of the community" (locked=not check_boolean("barbara_family_community"), message="You have not read the related thought"):
            lloyd_thinking thinking "Barbara seemed fairly proud of her family’s history in the area."
            lloyd_thinking thinking "If I appeal to that, her pride might not let her ignore it."
            $ current_thought = "barbara_thought_15"
            lloyd friendly "Oh, sorry.[wait_1] I just thought that they would be a bit more willing to divulge information to someone who’s already a part of the community."
            $ swap_sprites("barbara_smiling")
            barbara "Well, if nothing else, it would sound better if somebody they knew asked them whether they’d seen this guy, yeah."
            $ current_thought = "barbara_thought_16"
            lloyd neutral "So they’d mostly help you out just because you know them, then?"
            $ swap_sprites("barbara_angry")
            barbara "Of course not![wait_1] I’ve been a –[wait_05] my family’s been in these parts for decades now!"
            barbara "They’d help me out because this community supports one another!"
            $ current_thought = "barbara_thought_17"
            lloyd neutral "Are you certain?"
            barbara "I’ll prove it –[wait_1] I’ll ask around right away, and see if anyone’s heard anything about this guy you’re looking for!"
            barbara "Whatever information people have, I’ll find it out!"
            $ add_boolean("barbara_convinced_investigate")
    
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_18"
    barbara "What’s so important about this guy, anyway?[wait_1] Does he owe you money or something?"
    lloyd_thinking thinking "Is there anything that I could tell her that would show her the importance of finding the man in black?"
    lloyd_thinking thinking "If I tell her that he’s going to commit a murder, she might get scared off."
    $ current_thought = "barbara_thought_19"
    lloyd neutral "It’s...[wait_05]important.[wait_1] I can’t go into details, sorry."
    $ swap_sprites("barbara_angry")
    barbara "Right."
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_20"
    barbara "Anyway, if you want to come over later tonight, I might have something for you by then."
    barbara "And if you can’t make it, feel free to come over any time during the next few days and ring the doorbell."
    $ current_thought = "barbara_thought_21"
    lloyd neutral "You’ll be here during the day then, too?"
    barbara "There’s always work to be done – marketing, restocking, paperwork...[wait_05]If I didn’t get it done during the day, I sure as heck wouldn’t have the time to do it in the evenings!"
    $ current_thought = "barbara_thought_22"
    lloyd friendly "Understood.[wait_1] Thank you for your assistance, Barbara – it’s appreciated."
    barbara "No prob![wait_1] Good luck finding this guy!"
    hide barbara_smiling with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I say my goodbyes and leave the bar."
    lloyd_narrating neutral "It wasn’t anything particularly concrete, but I know that the man in black was in this area last night."
    lloyd_narrating neutral "One of Barbara’s neighbours might have seen or heard something...[wait_05]but is returning here tonight the best use of my time?"
    
    $ visit_person("barbara", "a", 0)
    $ update_timeline_booleans("a", 1, len(days["a"][0]), ["barbara_convinced_investigate", "barbara_broken_door", "barbara_family_community"])
    jump move_location

label barbara_a_2:
    $ scene_setup(0, "Wednesday", True, len(days["a"][1]) + 1, 4, True, True)
    scene black_bg with quick_dissolve
    lloyd_narrating neutral "Last night I was in a bar."
    lloyd_narrating neutral "I had at least a few alcoholic drinks, to judge by the sensation I had, and had likely been there for a decent amount of time."
    lloyd_narrating neutral "I don’t know why I went there or what I got up to.[wait_1] The events leading up to my waking are a mystery to me."
    lloyd_narrating neutral "Returning to the bar should provide answers to some of the questions, but I’m all too aware that they won’t come as easily as I’d like."
    lloyd_narrating neutral "I make my way below the ground and to the nearest train station."
    lloyd_narrating neutral "The long-promised upgrades haven’t been started yet, preserving the station in a dated aesthetic."
    lloyd_narrating neutral "While I wait for my train to arrive I take several wide-angle shots with my camera, preserving the aesthetic further."
    lloyd_narrating neutral "One day this might all be gone, but my photos will serve as a reminder of what it once was."
    lloyd_narrating neutral "Eventually my train arrives.[wait_1] The journey is uneventful, the only notable thing being how long it takes to get to my destination."
    lloyd_narrating neutral "From there it’s a short walk to Icarus."
    if (person_visited("barbara", "a", 0)):
        lloyd_narrating neutral "The door is closed today, but I knock on it loudly.[wait_1] Barbara arrives before long and lets me in."
    else:
        lloyd_narrating neutral "The door is closed. I knock on it loudly, and to my surprise, the bartender from last night arrives and lets me in.[wait_1] I follow her inside."
    
    scene bar with slow_dissolve
    lloyd_narrating neutral "The bar is as I remember it from last night."
    lloyd_narrating neutral "The lights gleam off the surface of the tables, which look clean and presentable."
    lloyd_narrating neutral "The sound of air rushing through some vents explains the comfortable warmth in the room, enough to tempt me to take off my jacket."
    lloyd_narrating neutral "There’s just one difference: the strong smell of cleaning products."

label barbara_a_2_rewind:
    $ swap_sprites("barbara_angry")
    $ current_thought = "barbara_thought_40"
    $ rewind_point = "barbara_a_2_rewind"
    show screen psychic_powers
    if (person_visited("barbara", "a", 0)):
        lloyd_narrating neutral "Barbara hasn’t said anything since she let me into the building.[wait_1] She’s simply returned to scrubbing the tables."
        lloyd_narrating neutral "They’re clean enough that it seems unnecessary to me, but then I suppose that I don’t work in a bar."
        $ current_thought = "barbara_thought_41"
        lloyd neutral "Hi, Barbara."
        lloyd neutral "I’m...[wait_1]thank you for letting me in."
        barbara "It’s fine.[wait_1] I said that you could come in during the day, and I stick to my word."
    else:
        lloyd_narrating neutral "The bartender hasn’t said anything since she let me into the building.[wait_1] She’s simply resumed scrubbing the tables."
        lloyd_narrating neutral "They’re clean enough that it seems unnecessary to me, but then I suppose that I don’t work in a bar."
        $ current_thought = "barbara_thought_42"
        lloyd neutral "Thank you for letting me in.[wait_1] I’m Lloyd."
        bartender "I’m Barbara."
        lloyd_narrating neutral "She’s focusing far more on her work than me.[wait_1] It occurs to me how disruptive I’m being."
        $ current_thought = "barbara_thought_43"
        lloyd neutral "Are you particularly busy today?"
        barbara "After I’m done with the cleaning, there’s just paperwork, restocking products, marketing...[wait_05]there’s always more things to do."
        barbara "It comes with running a business."
        lloyd_thinking thinking "It sounds like I can visit during the daytime on other days."
    $ current_thought = "barbara_thought_44"
    lloyd neutral "I’ll try not to take up too much of your time, Barbara."
    lloyd neutral "I have a few questions to ask you, but before I do I owe you an apology.[wait_1] Last night I –[wait_05] I obviously had more alcohol than I should have."
    barbara "You can say that again!"
    $ current_thought = "barbara_thought_45"
    lloyd neutral "I can’t really explain why I had so many, but I –[wait_05] it won’t happen again.[wait_1] I promise you."
    lloyd_narrating neutral "Barbara sighs deeply.[wait_1] I’m prepared for her to tell me that she doesn’t care, that actions speak louder than words, or something along those lines."
    $ swap_sprites("barbara_smiling")
    barbara "Well...[wait_05]I’d be lying if I said that I wasn’t angry, but truth be told, I’ve dealt with a lot worse in a lot more heated situations."
    barbara "And you taking the time to come here and apologise does help a lot."
    barbara "So...[wait_05]thank you, Lloyd, for that."
    $ swap_sprites("barbara_angry")
    $ current_thought = "barbara_thought_46"
    barbara "You lie to me, though, and you will regret it."
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_47"
    barbara "Now, you said that you had some questions for me?"
    lloyd neutral "I do.[wait_1] They might sound like questions that I could answer on my own, but I wouldn’t be asking them if I already knew the answers."
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_48"
    barbara "Alright...[wait_05]go ahead, then."
    $ current_thought = "barbara_thought_49"
    lloyd neutral "When I was here last night, did I say anything about why I’d visited?"
    barbara "I don’t think so.[wait_1] You seemed fairly happy to just order drinks, having them on your own in the corner."
    barbara "I assumed that you just wanted to have an evening to yourself."
    lloyd_thinking neutral "Drinking by myself...[wait_05]so I wasn’t meeting anybody here."
    lloyd_thinking neutral "Or was I waiting for somebody to show up?[wait_1] And if so, was it an arranged meeting, or was I ambushing them?"
    $ current_thought = "barbara_thought_50"
    lloyd thinking "How was I acting?[wait_1] Did I seem impatient, or to be looking around for anybody?"
    barbara "Honestly?[wait_1] I couldn’t tell you."
    barbara "Unless it’s a particularly quiet night, I’ve usually got enough to handle up at the bar to pay that much attention to individual patrons."
    barbara "Most of the time I can spare some attention to see whether anybody needs more drinks, or their glasses taken away, but otherwise I’ve got plenty of other things keeping me busy."
    $ current_thought = "barbara_thought_51"
    lloyd neutral "And when I was at the bar?"
    barbara "I guess...[wait_05]I think you were fairly boisterous?"
    barbara "You seemed pretty pleased with yourself.[wait_1] I do remember asking you what had put you in a good mood, and you said that it was too complicated to explain."
    lloyd_thinking thinking "Was my good mood to do with my psychic powers, then?[wait_1] They would be something that I wouldn’t want to explain."
    lloyd_thinking thinking "But what could they have done, or could I have learned through them?"
    $ current_thought = "barbara_thought_52"
    lloyd neutral "There was nothing else to the evening beyond that?[wait_1] I came in and ordered drinks, and kept to myself the entire night?"
    barbara "Pretty much, yeah."
    barbara "I was kind of surprised that you were so confused when you came up to the bar, to be honest – you hadn’t had that many drinks, and I’d like to think that I would have noticed if they’d affected you significantly earlier in the night."
    $ swap_sprites("barbara_angry")
    $ current_thought = "barbara_thought_53"
    barbara "You didn’t smuggle in your own alcohol, right?[wait_1] You weren’t spiking your own drinks?"
    lloyd neutral "Of course not."
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_54"
    barbara "Sorry.[wait_1] Had to check."
    lloyd_thinking thinking "All that I did was have some drinks and keep to myself...[wait_05]but why was I here?"
    lloyd_thinking thinking "It doesn’t sound like I was meeting somebody, and I wasn’t waiting for somebody to arrive."
    lloyd_thinking thinking "I just...[wait_05]wanted to drink some alcohol in a social environment."
    $ current_thought = "barbara_thought_55"
    lloyd_narrating thinking "It sounds benign on the surface."
    lloyd_narrating thinking "But it requires willing ignorance of several facts –[wait_05] that I’d gone to bed already.[wait_1] That I rarely drink alcohol.[wait_1] And that all of my memories were missing."
    lloyd_narrating thinking "Even if the latter could be explained away by an aspect of my psychic powers, the first two didn’t have adequate explanations."
    lloyd_thinking thinking "I won’t find the answers here.[wait_1] Barbara’s already told me all that she knows."
    $ current_thought = "barbara_thought_56"
    lloyd friendly "I believe that answers all of my questions, Barbara.[wait_1] Thank you."
    lloyd friendly "If there’s ever anything that I can do to repay you, I –"
    barbara "Well, since you brought it up...[wait_05]there actually is something that you could help me with."
    lloyd friendly "Of course."
    hide barbara_smiling with quick_dissolve
    hide screen psychic_powers
    scene black_bg with quick_dissolve
    lloyd_narrating neutral "Barbara directs me to the bathroom."
    barbara "I doubt that you’re the one responsible for all of this, but...[wait_05]well, you did offer to help..."
    lloyd_thinking neutral "The smell...[wait_05]the texture...[wait_05]dear god..."
    lloyd_thinking scared "N-no problem, Barbara."
    barbara "Thanks, Lloyd![wait_1] You’re a real champion!"
    lloyd_narrating neutral "I spend the next thirty minutes cleaning up vomit."
    lloyd_narrating neutral "I spend the next thirty minutes after that wishing that I could lose some of my memories again."

    $ visit_person("barbara", "a", 1)
    jump move_location

label barbara_a_3:
    $ scene_setup(0, "Thursday", True, len(days["a"][2]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I’m trying to discover why the man with the white streak was killed by the man in black."
    lloyd_narrating neutral "There must be something that he has in common with the man in black’s other victims; something that painted targets on their backs."
    lloyd_narrating neutral "Finding that commonality will make it easier to identify the man in black’s next target, and I might finally be able to do some good with my psychic powers."
    lloyd_narrating neutral "I encountered the man with the white streak a few streets away from Icarus."
    lloyd_narrating neutral "I’m not going to get my hopes up but it’s possible that he’s a regular at the bar, or in the area."
    lloyd_narrating neutral "If he is then I may finally learn something about him.[wait_1] If not then at least I’ve eliminated one of the more likely leads."
    lloyd_narrating neutral "I walk to the nearest train station, moving at a casual pace."
    lloyd_narrating neutral "The next train won’t be arriving for nearly ten minutes, and I can afford to spare the time."
    lloyd_narrating neutral "The temperature in the station is a strong contrast to the air above the ground; it’s chilly enough for me to zip my jacket up part of the way."
    lloyd_narrating neutral "Once the train finally arrives I enter it and take it to my destination."
    if (person_visited("barbara", "a", 0) or person_visited("barbara", "a", 1)):
        lloyd_narrating neutral "I knock on the door of Icarus.[wait_1] I don’t have long to wait before Barbara arrives and lets me in, leading me further inside."
    else:
        lloyd_narrating neutral "I’m not surprised to find that the bar is closed, but I knock on the door regardless, hoping that somebody may be inside."
        lloyd_narrating neutral "My hunch is correct, and the owner comes to the door."
        lloyd_narrating neutral "I tell her that I’ve got some questions to ask and she leads me inside."
    
    scene bar with slow_dissolve
    lloyd_narrating neutral "To my surprise I find that the bar feels warm and welcoming, even though it hasn’t been fully set up for when it opens tonight."
    lloyd_narrating neutral "The temperature feels comfortable in spite of my jacket, smooth jazz is playing from some hidden speakers, and the smell of alcohol is being blocked by some type of air freshener."
    lloyd_narrating neutral "It almost makes me wish that I was more of a drinker so that I could order something and drink it in alongside the atmosphere."

label barbara_a_3_rewind:
    $ swap_sprites("barbara_smiling")
    $ rewind_point = "barbara_a_3_rewind"
    show screen psychic_powers

    if (person_visited("barbara", "a", 1)):
        $ current_thought = "barbara_thought_59"
        lloyd_narrating neutral "Barbara seems to be in a good mood.[wait_1] It likely helps that –[wait_05] as far as I know –[wait_05] she didn’t have to deal with any drunkards last night."
        barbara "So, you decided to pay me another visit, did you?"
        $ current_thought = "barbara_thought_60"
        lloyd neutral "Is there somewhere else that you’d rather I be?[wait_1] Am I interrupting anything?"
        barbara "Oh, nothing that I can’t put off for a little bit."
        barbara "As a matter of fact, it’s nice to have an excuse to take a break."
        barbara "You know when you look at a word for so long that it loses all meaning?[wait_1] That’s how I feel right now, except instead of a word it’s numbers."
        $ current_thought = "barbara_thought_47"
        lloyd neutral "I hope that I don’t add more mental fatigue to your head, then:[wait_05] I have some questions to ask you."
        barbara "And here I was hoping you were finally interested in ordering a drink."
        barbara "But sure, I’ll bite: how can my bar and I help you, Lloyd?"
    else:
        if (not person_visited("barbara", "a", 0) and not person_visited("barbara", "a", 1)):
            $ current_thought = "barbara_thought_42"
            lloyd_narrating neutral "I’m unsure whether the bartender recognises me from two nights ago."
            lloyd_narrating neutral "If she does then she seems willing to put the incident behind her."
        elif (person_visited("barbara", "a", 0)):
            $ current_thought = "barbara_thought_41"
            lloyd_narrating neutral "Barbara seems to be in a good mood.[wait_1] I wonder whether she’s forgotten about my visit here on Tuesday evening."
        $ swap_sprites("barbara_angry")
        bartender "So, you decided to return to the scene of the crime, did you?"
        lloyd_narrating neutral "Or not."
        if (not person_visited("barbara", "a", 0) and not person_visited("barbara", "a", 1)):
            lloyd neutral "I apologise for the other night, miss...?"
            bartender "Just Barbara is fine.[wait_1] I don’t need to feel any older than I already am."
            $ current_thought = "barbara_thought_44"
            lloyd neutral "I apologise for the other night, Barbara.[wait_1] As much as I’d like to provide you with an explanation, the truth is that simply that I lost track of how much I’d been drinking."
        elif (person_visited("barbara", "a", 0)):
            lloyd neutral "I’m sorry for how I was the other night, Barbara."
            lloyd neutral "As much as I’d like to provide you with an explanation, the truth is that simply that I lost track of how much I’d been drinking."
        lloyd_narrating neutral "It’s far from the truth.[wait_1] But it’s easier than telling her that my psychic powers wiped most of my memories of that night."
        $ current_thought = "barbara_thought_57"
        barbara "That’s all that you have to say for yourself?[wait_1] That you lost track of your drinks?"
        lloyd neutral "Yes."
        $ swap_sprites("barbara_smiling")
        $ current_thought = "barbara_thought_58"
        barbara "Eh, I’ve heard worse excuses, and seen worse cases."
        lloyd neutral "You’re willing to forgive me, just like that?"
        barbara "Life’s too short to hold grudges, and if I held one against everybody who came in here and drank more than they should, I probably wouldn’t have many returning customers."
        barbara "Just to be clear –[wait_05] that’s a joke, but the principle still applies."
        lloyd neutral "Right."
        $ current_thought = "barbara_thought_47"
        if (not person_visited("barbara", "a", 0) and not person_visited("barbara", "a", 1)):
            barbara "Anyway, you said that you had a few questions for me.[wait_1] How can I help you, mister...?"
            lloyd neutral "Just Lloyd is fine.[wait_1] I don’t think we need to make this any more formal than is necessary."
            barbara "Sounds good to me![wait_1] So, tell me: how can my bar and I help you?"
        elif (person_visited("barbara", "a", 0)):
            barbara "Anyway, you said that you had a few questions for me."
            barbara "How can my bar and I help you, Lloyd?"
    $ current_thought = "barbara_thought_61"
    lloyd neutral "This may sound odd, but I’m currently trying to find out a bit of information about somebody."
    lloyd neutral "I know that they were in the area several nights ago, and it’s possible that they might have visited your bar."
    $ swap_sprites("barbara_thinking")
    barbara "When you say several nights ago, when exactly are you talking about?"
    $ current_thought = "barbara_thought_62"
    lloyd neutral "Three nights ago.[wait_1] Monday."
    barbara "Mondays tend to be my worst night for customers, sorry."
    barbara "Keep going, just –[wait_05] don’t get your hopes up too much."
    lloyd_thinking thinking "That’s disappointing, but not too surprising."
    $ current_thought = "barbara_thought_63"
    lloyd neutral "The person that I’m looking into is a white male."
    lloyd neutral "He looks a little younger than me, and has a soul patch, and a gap in-between his teeth."
    lloyd neutral "His most distinguishing feature, however, is a white streak through his hair, which is otherwise brown."
    lloyd_narrating neutral "I’m not expecting much from her."
    lloyd_narrating neutral "But as I describe the man with the white streak, Barbara nods thoughtfully several times."
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_64"
    barbara "Yep, I’ve seen him.[wait_1] Only the once, but he was in here on Monday, as you said."
    lloyd neutral "Really?"
    barbara "Yeah.[wait_1] He wasn’t in here for long –[wait_05] I actually threw him out after talking to him for a bit; I realised that he was pretty drunk and wasn’t in a state where he should have more alcohol."
    barbara "What did you want to know about him?"
    lloyd_narrating neutral "My excitement fades.[wait_1] It sounds as though the man with the white streak is as much a stranger to Barbara as he is to me."
    lloyd_narrating neutral "Visiting the bar doesn’t mean that Barbara knows that much about him."
    lloyd_thinking thinking "I may as well find out what she does know about him."
    $ current_thought = "barbara_thought_65"
    lloyd neutral "Do you know what his name is?[wait_1] Or what he does for a living?"
    $ swap_sprites("barbara_angry")
    barbara "Tch.[wait_1] I can tell you what he doesn’t do –[wait_05] he’s not a reviewer, and he definitely doesn’t deserve any free drinks."
    lloyd neutral "What do you mean?"
    $ current_thought = "barbara_thought_66"
    $ pause_for_mind_read()
    barbara "Oh, just that he claimed that he could give me a good review if I gave him a drink for free."
    barbara "I almost fell for it, but then I noticed his body language, and the tone of his voice, and it was obvious that he was just an addict looking for a free handout."
    lloyd_narrating neutral "The mention of the man with the white streak’s body language gives me an idea."
    $ current_thought = "barbara_thought_67"
    lloyd neutral "Do you have any security footage of your interaction?"
    lloyd_thinking thinking "I’m not expecting to hear their conversation.[wait_1] But if I review the footage of him I might discover some clues that I’ve missed."
    $ swap_sprites("barbara_thinking")
    barbara "Um...[wait_05]no offence, but I don’t think that I should –[wait_05] I don’t really want to share the footage with you."
    barbara "Not that there’s anything on there that you shouldn’t see, but I –[wait_05] it is footage of {i}my{/i} bar, if that makes sense?"

    menu:
        "Offer a bribe" (locked=not check_boolean("barbara_offer_bribe"), message="You have not read the related thought"):
            lloyd_thinking thinking "Barbara was thinking earlier about how her profits need to be higher."
            lloyd_thinking thinking "Let’s see how she responds to a monetary offer."
            $ current_thought = "barbara_thought_68"
            lloyd neutral "I’ll give you two hundred dollars if you let me see the footage."
            barbara "Two hundred dollars?!"
            barbara "...[wait_05]That’s hard to say no to."
            barbara "I can’t show you the footage right now –[wait_05] I’ll need to dig through the archives a bit, and I’ve got other things to prioritise."
            barbara "Can you swing by later tonight?"
            $ current_thought = "barbara_thought_69"
            lloyd neutral "I might be able to."
            $ swap_sprites("barbara_smiling")
            barbara "Great...![wait_1] If I see you later, then I’ll show you what I’ve got."
            $ add_boolean("barbara_retrieves_footage")
        "Insist on it":
            $ current_thought = "barbara_thought_70"
            lloyd neutral "You’re being selfish, Barbara.[wait_1] I need to see that footage."
            lloyd neutral "Can you just show me?"
            $ swap_sprites("barbara_angry")
            barbara "Hey, I’m allowed to do what I want with my own footage."
            barbara "If you think that being forceful is going to have me folding immediately, then you’ve got another thing coming."
            lloyd_thinking thinking "She’s right...[wait_05]I was too blunt."
            lloyd_thinking thinking "I think I’ve soured her opinion on me too much.[wait_1] What could I have said to convince her?"
        "Politely accept":
            $ current_thought = "barbara_thought_71"
            lloyd friendly "Of course.[wait_1] It was selfish of me to ask for it."
            $ swap_sprites("barbara_smiling")
            barbara "Thanks for understanding, Lloyd."
            lloyd_thinking thinking "I was hoping that acquiescing to her request would change her mind, but it seems I was wrong."
            lloyd_thinking thinking "What could have convinced her that I need the footage?"
    $ current_thought = "barbara_thought_72"
    barbara "The footage aside, is there anything else that I can help you with?"
    $ current_thought = "barbara_thought_73"
    lloyd neutral "You’ve said that you know that the man with the white streak isn’t a reviewer."
    lloyd neutral "Is there anything else that you can tell me about him?[wait_1] You didn’t learn his name, did you?"
    $ swap_sprites("barbara_thinking")
    barbara "No...[wait_05]he mostly asked me some questions about the bar and if we had any deals."
    barbara "If he’d actually stayed and asked some questions I could have given him something, but –[wait_05] no, I don’t know anything about the guy."
    if (check_boolean("barbara_retrieves_footage")):
        lloyd_thinking thinking "The only information I’ll learn from here will be from the security footage."
        lloyd_thinking thinking "I don’t think that there’s any reason to stay here for any longer."
    else:
        lloyd_thinking thinking "Despite a promising start I don’t think that I’ll learn anything from here."
        lloyd_thinking thinking "There’s no reason to stay here for any longer."
    $ current_thought = "barbara_thought_74"
    lloyd neutral "Thank you for what information you did give me.[wait_1] I’d best go then."
    $ swap_sprites("barbara_smiling")
    barbara "Sure you don’t want something to wet your whistle before you go?[wait_1] We’re technically closed right now, but I won’t tell anyone if you don’t!"
    lloyd neutral "Thank you, but I have other things to do."
    barbara "Alright.[wait_1] Well, see you, Lloyd!"
    lloyd neutral "Farewell, Barbara."
    hide barbara_smiling with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I exit the bar, the door locking itself behind me."
    lloyd_narrating neutral "For now I should head elsewhere."

    $ visit_person("barbara", "a", 2)
    $ update_timeline_booleans("a", 3, len(days["a"][2]), ["barbara_offer_bribe", "barbara_retrieves_footage"])
    jump move_location

label barbara_a_4:
    $ scene_setup(0, "Friday", True, len(days["a"][3]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Jack Usbourne’s name may now be known to me, but his past and connection to the victims of the man in black are still complete unknowns."
    lloyd_narrating neutral "I still can’t identify why he was killed or what traits a future victim might have.[wait_1] I need to."
    if (person_visited("barbara", "a", 2)):
        lloyd_narrating neutral "Yesterday Barbara said that Jack had visited Icarus on Monday, and that she had security footage of him."
        lloyd_narrating neutral "I wasn’t able to view it, but I may be able to if I return to the bar now."
        lloyd_narrating neutral "I may be barking up the wrong tree, but it’s possible that there will be a clue in the footage of him at the bar."
    else:
        lloyd_narrating neutral "Jack died only a few streets away from Icarus."
        lloyd_narrating neutral "It’s possible that he was a regular at the bar and that I can find out something of his past by asking around."
        lloyd_narrating neutral "Even if I don’t learn specifically about his past, it’s not impossible that I could be pointed to somebody in the area who did know him."
    lloyd_narrating neutral "I take some steps down below the ground and make my way to the nearest train station."
    lloyd_narrating neutral "The angle of the staircase is steep and I wonder how often people slip on them and injure themselves when they’re sufficiently wet."
    lloyd_narrating neutral "I wouldn’t be surprised to hear that several people die each year from such a cause."
    lloyd_narrating neutral "At the station platform, I wait for what feels like eternity before my train arrives and takes me to my destination."
    lloyd_narrating neutral "It’s easy enough to get to the bar from there that I don’t need to use an app."
    if (person_visited("barbara", "a", 0) or person_visited("barbara", "a", 1) or person_visited("barbara", "a", 2)):
        lloyd_narrating neutral "When Barbara answers the door and sees who it is she stifles a giggle, as though we’re children meeting at a secret clubhouse."
        lloyd_narrating neutral "I can’t help but smile myself."
        lloyd_narrating neutral "There is a certain degree of fun, of exclusivity, to being let into the establishment and seeing what it’s like after hours."
    else:
        lloyd_narrating neutral "The door to the bar is locked, something that I hadn’t considered."
        lloyd_narrating neutral "I choose to knock on it rather than give up immediately, and I’m surprised when it’s opened."
        lloyd_narrating neutral "When I tell the bartender that I have some questions for her she’s accommodating, offering to let me into the bar."
    scene bar with slow_dissolve
    lloyd_narrating neutral "I seat myself at a barstool, wishing that I had an option with better back support but not wanting to openly critique."
    lloyd_narrating neutral "Once I’ve confirmed that the bar isn’t wet I take off my camera and place it away from the edge."
    lloyd_narrating neutral "Its weight is familiar enough for me to forget about it at times, and I don’t want to lean forwards without thinking and crack the lens."

label barbara_a_4_rewind:
    $ swap_sprites("barbara_smiling")
    $ rewind_point = "barbara_a_4_rewind"
    show screen psychic_powers
    if (person_visited("barbara", "a", 0) or person_visited("barbara", "a", 1) or person_visited("barbara", "a", 2)):
        $ current_thought = "barbara_thought_75"
        lloyd_narrating neutral "Barbara is looking to be in a good mood.[wait_1] A slight odour of perfume is wafting around her, and I wonder why she’s wearing some during what should be an ordinary work day."
        lloyd_narrating neutral "Am I interrupting some plans of hers?"
        $ current_thought = "barbara_thought_76"
        lloyd neutral "Hi, Barbara.[wait_1] Thanks once again for letting me in."
        barbara "No worries, Lloyd –[wait_05] I’m always happy to see you."
        barbara "What can I help you with today?[wait_1] You’re not looking for a drink, are you?"
        $ current_thought = "barbara_thought_77"
        lloyd neutral "Sorry, Barbara –[wait_05] I’m here once again to ask you some questions."
        barbara "Can’t say that’s a surprise.[wait_1] Shoot."
    else:
        $ current_thought = "barbara_thought_78"
        lloyd_narrating neutral "The bartender looks to be in a much better mood than when I saw her the other night."
        lloyd_narrating neutral "I’m hoping that she’ll stay that way and listen to what I have to say."
        lloyd neutral "Thank you for letting me in.[wait_1] The name’s Lloyd."
        bartender "Hey Lloyd –[wait_05] nice to meet you.[wait_1] I’m Barbara."
        barbara "Not to sound like a clichè, but have we met before?[wait_1] Your face is familiar."
        lloyd_thinking thinking "Here we go."
        $ current_thought = "barbara_thought_79"
        lloyd neutral "We have met before.[wait_1] I was here a few nights ago, drinking."
        $ swap_sprites("barbara_angry")
        barbara "Oh.[wait_1] You."
        $ current_thought = "barbara_thought_80"
        lloyd neutral "I know that I should have done this earlier in the week, but I –[wait_05] I’d like to apologise to you for my actions that night."
        lloyd neutral "I’d like to say that I had a good reason, but the truth is quite simply that I didn’t even know that I had drunk as much as I had."
        lloyd_thinking thinking "I’m not lying to her.[wait_1] She’s just misinterpreting my words."
        barbara "Mmm.[wait_1] You’re not here because you’re looking for a second round, are you?"
        barbara "We don’t open until the evening."
        $ current_thought = "barbara_thought_81"
        lloyd neutral "It couldn’t be further from my mind.[wait_1] I’d just like to apologise, ask you some questions, and then I’ll be on my way."
        $ swap_sprites("barbara_smiling")
        $ current_thought = "barbara_thought_82"
        barbara "Hey –[wait_05] no need to be so penitent."
        barbara "Thank you for the apology –[wait_05] you’re far from the worst person that’s stepped through these doors."
        lloyd_thinking thinking "That was surprisingly easy."
        barbara "So tell me –[wait_05] what are these questions that you have for me?"
    if (person_visited("barbara", "a", 2)):
        $ current_thought = "barbara_thought_83"
        lloyd neutral "Yesterday I was asking you about the man with the white streak."
        lloyd neutral "I managed to find out a little bit about him from somebody else who had dealt with him in the past."
        lloyd neutral "If I told you that his name is Jack Usbourne, does that ring any bells for you?[wait_1] Have you ever heard of anything involving someone with that name?"
        $ swap_sprites("barbara_thinking")
        barbara "Jack Usbourne...[wait_1]no, not that I can think of."
        barbara "Since I don’t recognise the name I can say that he probably doesn’t live around here, but otherwise –[wait_05] no."
        lloyd_thinking thinking "Nothing new from yesterday.[wait_1] I was hoping that the name would be useful."
        if (check_boolean("barbara_retrieves_footage")):
            $ swap_sprites("barbara_angry")
            $ current_thought = "barbara_thought_84"
            barbara "But hey, now that I’ve answered your question, I’ve got one of my own:[wait_05] why didn’t you come by in the evening?"
            barbara "I had the footage ready and everything."
            lloyd neutral "Sorry.[wait_1] I wanted to, but couldn’t be in two places at once."
            barbara "Well, whatever your other appointment was, I doubt it was as useful or important as what I found when I reviewed the footage."
        else:
            $ current_thought = "barbara_thought_85"
            barbara "But hey, speaking of this guy –[wait_05] I was reviewing some security footage yesterday and ended up watching his interaction in the bar again."
            barbara "What I saw there was pretty weird."
    else:
        $ current_thought = "barbara_thought_86"
        lloyd neutral "Have you ever heard the name Jack Usbourne?"
        $ swap_sprites("barbara_thinking")
        barbara "Can’t say that I have, or if I have it was just in passing."
        barbara "You don’t have a picture, do you?"
        $ current_thought = "barbara_thought_87"
        lloyd neutral "I can give you a description."
        lloyd_narrating neutral "I describe all of Jack’s features, emphasising the gap in his teeth and white streak in his hair.[wait_1] The image is familiar to her."
        $ swap_sprites("barbara_smiling")
        $ current_thought = "barbara_thought_88"
        barbara "No way![wait_1] He was here just a few nights ago!"
        lloyd_thinking thinking "My guess was right.[wait_1] He did visit this bar before dying."
        barbara "I’d almost forgotten about him, because he was only in for a few minutes."
        barbara "At least, that’s what I initially thought."
        $ current_thought = "barbara_thought_89"
        lloyd neutral "What do you mean?"
        $ swap_sprites("barbara_thinking")
        barbara "I was reviewing some security footage last night and I ended up re-watching his interaction in the bar."
        barbara "It was...[wait_05]pretty weird."
    lloyd neutral "How so?"
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_90"
    barbara "Long story short:[wait_05] the footage doesn’t match up with what I thought happened that night."
    barbara "He stole a whole heap of drinks –[wait_05] and therefore money –[wait_05] from me."
    lloyd_thinking thinking "Could this be why the man in black killed Jack?[wait_1] He was some sort of vigilante who thought that the world was better off without a thief like Jack?"
    $ swap_sprites("barbara_angry")
    $ current_thought = "barbara_thought_91"
    barbara "For his sake he’d better not come back here again!"
    barbara "I don’t care what sort of story he tries spinning next time –[wait_05] his ass is going right back out onto the street, and I’ll make him wish he was dead!"
    $ current_thought = "barbara_thought_92"
    lloyd neutral "Somebody’s beaten you to it.[wait_1] Jack is already dead."
    $ swap_sprites("barbara_sad")
    barbara "He’s...[wait_05]what?"
    lloyd_narrating neutral "I’ve said it without thinking."
    if (max_rewinds() == None or minds_rewound < max_rewinds()):
        lloyd_narrating neutral "For a moment I’m tempted to rewind her mind and make her forget about what I’ve said."
        lloyd_narrating neutral "But is it really worth it?"
    else:
        lloyd_narrating neutral "If I wasn’t so drained I’d be tempted to rewind her mind and make her forget about what I’ve said."
        lloyd_narrating neutral "But I doubt that it would be worth it."
    lloyd_narrating neutral "She was getting fairly worked up about Jack."
    lloyd_narrating neutral "It’s probably better to let her know the truth so that she can let go of her anger."
    $ current_thought = "barbara_thought_93"
    lloyd neutral "I don’t know what time he came to your bar, but it was likely shortly after that."
    lloyd neutral "He was –[wait_05] I found him dead several streets away from here.[wait_1] A gunshot wound."
    $ current_thought = "barbara_thought_94"
    barbara "I...[wait_05]oh my god."
    barbara "I –[wait_05] I didn’t like him, but I –[wait_05] I didn’t want him to die.[wait_1] I –[wait_05] I’m not that selfish."
    lloyd neutral "I know, Barbara.[wait_1] I wouldn’t have thought that you did."
    $ current_thought = "barbara_thought_95"
    barbara "Is the –[wait_05] do you know when the funeral is?"
    lloyd_narrating neutral "I haven’t even considered it.[wait_1] I’ve been trying to find Jack’s killer but I never gave a thought to Jack himself."
    lloyd neutral "I’m unsure.[wait_1] I can’t imagine that it’s already occurred, though."
    $ current_thought = "barbara_thought_96"
    barbara "Yeah, not if he was just alive the other day."
    barbara "I –[wait_05] I don’t know the guy –[wait_05] and I thought he was an asshole, but even so I –[wait_05] do you think that I should go to his funeral?"
    barbara "I –[wait_05] I was probably one of the last people to see him alive."
    lloyd_narrating neutral "Before I can give a response, she’s already resumed talking."
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_97"
    barbara "Then again, it’s not like I really knew him."
    barbara "He’s –[wait_05] there’ll probably be a lot of his friends and family there, and I –[wait_05] what would I say to them?"
    barbara "“Hi, I’m Barbara.[wait_1] Jack tried to trick me into giving him free alcohol before he died, and I said no because I thought he was a drunkard.[wait_1] Beyond that, I didn’t know him.”"
    barbara "It doesn’t –[wait_05] it’s not really something that you want to hear about when you’re remembering someone, is it?"
    lloyd_narrating neutral "I think that Barbara’s mistaken in her belief."
    lloyd_narrating neutral "Graves told me that Jack had never met his father, and there was no mention of any siblings.[wait_1] I doubt that many family members will attend the funeral."
    lloyd_narrating neutral "Graves also mentioned that Jack had been to court and had committed petty crimes.[wait_1] I can’t be certain, but I wouldn’t be surprised if a lifestyle like that creates few friendships."
    lloyd_narrating neutral "His funeral will likely be fairly desolate."
    $ current_thought = "barbara_thought_98"
    lloyd neutral "You make a valid point, Barbara.[wait_1] Attending Jack’s funeral likely would be uncomfortable and a bit of an intrusion."
    $ swap_sprites("barbara_smiling")
    barbara "Right?[wait_1] The guy’s died –[wait_05] whoever’s there will probably be emotional enough."
    barbara "I don’t need to make things worse."
    lloyd_narrating neutral "I might be doing the wrong thing by lying to her.[wait_1] It feels disrespectful to Jack."
    lloyd_narrating neutral "But it’s clear that not attending the funeral will make Barbara more comfortable, and I don’t see why she should feel obliged to attend it."
    $ current_thouhgt = "barbara_thought_99"
    lloyd neutral "Best to just focus on your business and yourself.[wait_1] I’m sure that you have enough to worry about without adding a funeral into the mix."
    $ current_thought = "barbara_thought_100"
    barbara "You make a good point, Lloyd.[wait_1] But hey, maybe you could attend in my stead."
    barbara "You said that you wanted to know more about Jack, right?[wait_1] I’m sure that some of the others there can give you some information about him."
    lloyd_narrating neutral "I hadn’t considered that.[wait_1] It’s a good point that she makes."
    lloyd_narrating neutral "If even one person who knew Jack attends, I can ask them about him."
    lloyd neutral "That’s a good idea, Barbara.[wait_1] Thank you for the suggestion."
    $ current_thought = "barbara_thought_101"
    barbara "You’re welcome![wait_1] What else can I help you with?"
    lloyd_narrating neutral "There probably isn’t much more reason to stay here."
    if (len(days["a"][3]) < 2):
        lloyd_narrating neutral "Even with the funeral as a source of information, I should continue investigating Jack’s background."
        lloyd_narrating neutral "The more that I can find out about him the better."
    else:
        lloyd_narrating neutral "I’m meeting with Graves soon, and don’t want to be late."
    $ current_thought = "barbara_thought_102"
    lloyd neutral "Nothing at present, Barbara.[wait_1] I’ll be sure to visit as soon as I can, though."
    barbara "Okay![wait_1] In that case, I’ll catch you whenever that is, Lloyd!"
    lloyd neutral "See you."
    hide barbara_smiling with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I return to the train station and wait for a train.[wait_1] I still have things to do today."

    $ visit_person("barbara", "a", 3)
    jump move_location

label barbara_b_4:
    $ scene_setup(0, "Friday", True, 4, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "It’s the end of the day.[wait_1] I haven’t learned of any other psychic in the city.[wait_1] I’ve gained nothing from the day’s investigations."
    lloyd_narrating neutral "All that I can do is trust in Barbara to have security footage as useful as she shared with me yesterday."
    lloyd_thinking thinking "But first, a meal."
    scene restaurant_night with slow_dissolve
    lloyd_narrating neutral "I make my way to my favourite restaurant and order a meal."
    lloyd_narrating neutral "I don’t take the time to consider ordering any other dishes tonight -[wait_05] it’s Friday evening, and I’ve earned myself a serving of crossing-the-bridge noodles."
    lloyd_narrating neutral "The warmth of the soup is a welcome relief after the trials of the day, and the earthy taste of the noodles is exactly what I need to restore my stamina."
    lloyd_narrating neutral "I can admit that I’ve gotten slack over the past few days and fallen into the habit of eating here by default rather than cooking something at home."
    lloyd_narrating neutral "In my defence it’s been an exhausting week.[wait_1] Tracking down a serial killer is tiring work."
    lloyd_narrating neutral "Once I’ve finished the soup I head towards the train station and make my way towards Icarus."
    scene bar with slow_dissolve
    lloyd_narrating neutral "Icarus is even busier tonight than it was the previous night."
    lloyd_narrating neutral "I find Barbara working the bar, but she tells me that I’ll have to wait until another one of her employees shows up before she can talk to me."
    lloyd_narrating neutral "I sit down at the only free seat I can find and wait.[wait_1] It’s over an hour before Barbara is finally available."

label barbara_b_4_rewind:
    $ swap_sprites("barbara_smiling")
    $ rewind_point = "barbara_b_4_rewind"
    $ current_thought = "barbara_thought_124"
    show screen psychic_powers
    barbara "Heya, Lloyd!" 
    barbara "Sorry about the delay –[wait_05] I should have told you to come by earlier; I ended up having an hour or so free before we opened."
    lloyd neutral "Better late than never, as they say."
    lloyd neutral "How did it go?[wait_1] Were you able to discover any more strange footage?"
    lloyd_narrating neutral "It’s the only lead I have at the moment for finding other psychics."
    lloyd_narrating neutral "If she doesn’t have anything then I’ve hit a dead end."
    $ swap_sprites("barbara_sad")
    $ current_thought = "barbara_thought_125"
    barbara "No such luck, Lloyd.[wait_1] Whoever this group of people that you’re building a case against are, none of the others have been here."
    lloyd neutral "Are you sure of that?"
    $ current_thought = "barbara_thought_126"
    barbara "There’s only enough space on the drive for about two weeks or so of footage at a time."
    barbara "I went through everything that I had and didn’t see anyone else suspicious."
    lloyd_narrating neutral "It’s the worst-case scenario.[wait_1] I have no idea how to find any other psychics."
    lloyd_narrating neutral "How can I find the man in black’s next target now?"
    $ current_thought = "barbara_thought_127"
    lloyd neutral "Oh.[wait_1] That’s a pity."
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_128"
    barbara "...Tell me, Lloyd:[wait_05] if I had found footage of somebody else stealing drinks, what would you have done with it?"
    lloyd neutral "I would have tried to track down the person in the footage.[wait_1] I’d have questions for them."
    barbara "And would you be asking those questions because you want to help me out?[wait_1] Or would they be to help yourself?"
    lloyd_narrating neutral "It’s obvious what to say here.[wait_1] I should tell her that I’m trying to help her out."
    lloyd_narrating neutral "The more that she believes I’m doing this for her sake, the more willing she’ll be to assist me."
    $ current_thought = "barbara_thought_129"
    lloyd neutral "I...[wait_05]I was doing it for my own sake."
    lloyd neutral "There’s some information that I want from this group, and it –[wait_05] it doesn’t have anything to do with them conning you."
    $ swap_sprites("barbara_sad")
    barbara "Yeah.[wait_1] That’s what I thought."
    barbara "You’ve been using me, haven’t you?"
    $ current_thought = "barbara_thought_130"
    lloyd neutral "How did you work it out?"
    $ swap_sprites("barbara_smiling")
    barbara "Well, you weren’t exactly subtle about it."
    if (person_visited("barbara", "a", 0) or person_visited("barbara", "a", 1)):
        barbara "Whenever you come in here, you end up asking me to do something for you."
        barbara "The more I thought about it, the more I realised how odd it was that you were being so...[wait_05]altruistic."
    else:
        barbara "You went from asking me all these –[wait_05] asking all of these questions to suddenly talking about how you could help me and get me some compensation."
    barbara "I probably should have realised your motivations earlier, but I...[wait_05]I liked helping you."
    barbara "And I thought that you were being genuine...[wait_05]I guess I was pretty blind to what sort of person you are."
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_131"
    barbara "One thing that I would like to know, however...[wait_05]what exactly is your job?"
    barbara "I don’t know what you would have gotten out of it if I had found somebody stealing from me."
    $ current_thought = "barbara_thought_132"
    lloyd neutral "I’m between jobs at present."
    lloyd neutral "I should have one –[wait_05] I moved here, to this city, because I received an offer –[wait_05] but it didn’t pan out."
    lloyd neutral "I’m living off my savings at the moment."
    $ swap_sprites("barbara_sad")
    barbara "Oof, that’s no good.[wait_1] What exactly happened?"
    lloyd neutral "I’m normally a photographer."
    lloyd neutral "A magazine headhunted me –[wait_05] they said that they liked my existing work –[wait_05] but when I went through the interview process they said that they’d be using AI to touch up my work before it went to print."
    lloyd neutral "I didn’t like that."
    $ current_thought = "barbara_thought_133"
    barbara "Yeah, it’s ruining a lot of jobs now, huh?"
    barbara "I barely have to deal with it –[wait_05] I get some prompts in some of my bookkeeping software telling me to use the AI features –[wait_05] but even that’s too much."
    barbara "I can’t imagine how bad being in a creative industry that’s pushing for it must be."
    $ current_thought = "barbara_thought_134"
    barbara "Anyway, I guess that if you’re a photographer, there was never really a chance of you helping me with my problems, was there?"
    lloyd neutral "You mean catching the person who stole those drinks from you?"
    $ current_thought = "barbara_thought_135"
    barbara "That’s part of it, yeah.[wait_1] But just –[wait_05] can I tell you something, Lloyd?"
    barbara "I’m the third generation of my family to run this bar."
    barbara "The building was bought by Grandma decades ago, and she was determined to make it work."
    barbara "Everybody around her said that she didn’t know what she was doing, that she couldn’t compete with the other bars in the area."
    barbara "She didn’t care.[wait_1] She had an idea and wanted to stick with it."
    barbara "That’s why it’s called Icarus –[wait_05] she said that she’d rather fly close to the sun and fall than stay on the ground and never try."
    barbara "Anyway, I don’t know if you’ve noticed this, but there aren’t a lot of other bars in the immediate area."
    barbara "They all shut down over the years for one reason or another, but Icarus kept flying high."
    barbara " Because Grandma knew what people wanted from their locals.[wait_1] Because she listened to people, and because she had good business sense."
    barbara "She made the bar work, when everybody else said that it was going to fail."
    $ current_thought = "barbara_thought_136"
    barbara "Sorry, I’m rambling, aren’t I?[wait_1] I’ll –[wait_05] bear with me, I’m getting to the point."
    barbara "When it was time for her to retire Grandma passed the bar down to Mum, who took it over and ran it for decades."
    barbara "A few months ago, Mum decided that she was getting old enough to retire herself, and asked if I wanted to take over."
    barbara "I said yes, of course.[wait_1] I’d decided a long time ago that I wanted to take over, and put my own mark on the family legacy."
    barbara "Only...[wait_05]here’s the thing.[wait_1] It’s been losing money since I took over."
    barbara "The bar is still profitable, and it’s not like I’m going to run out of money in the next week or anything, but I can’t run it indefinitely at this rate."
    barbara "I’ve –[wait_05] I thought that I had prepared myself for this."
    barbara "I helped out here as soon as I was able to, I went to business school, but I –[wait_05] none of it prepares you for the reality."
    barbara "I don’t even know why the numbers are down."
    barbara "Is it the economy, and I’m just getting screwed over by things out of my control?"
    barbara "Am I reaching less people online, and the profitability of my business is entirely affected by the search algorithms?"
    barbara "Or am I just doing something wrong?"
    $ current_thought = "barbara_thought_137"
    barbara "So...[wait_05]getting to the point, when I found the footage of that guy getting all of those drinks for free, I thought, “Great![wait_1] This is it![wait_1] This is why I’m not making as much profit!”"
    barbara "“People are stealing from me, and I’m ordering more often than I realised![wait_1] Once Lloyd catches them, the numbers will go up again!”"
    barbara "Before that, I’d been seriously wondering how I could turn things around."
    barbara "I’d been thinking I might need to raise prices, or start cutting employees’ shifts."
    barbara "I didn’t want to do any of it, but I needed to think in the long term."
    barbara "So now that I know that you aren’t able to help me, that guys like this aren’t to blame for falling profits, I have to consider what’s best for the business."
    barbara "I just want to run a place that supports the community and is properly affordable, but I don’t think that it’s viable."
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_138"
    barbara "Anyway, sorry for dumping all of that on you.[wait_1] I didn’t realise that would get so long-winded, I just..."
    $ swap_sprites("barbara_sad")
    barbara "I’ve got a lot of emotions around this place, and what the future of it looks like."
    $ current_thought = "barbara_thought_139"
    lloyd neutral "Barbara...[wait_05]there’s a reason that I lied to you."
    lloyd neutral "It wasn’t something that I was doing for fun.[wait_1] I was doing it because I thought that the ends justified the means."
    lloyd neutral "I thought that if you got me what I wanted then that would make the lie worth it."
    lloyd neutral "With that in mind, I think that you should keep running the bar the way you currently are."
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_140"
    barbara "Sorry?"
    lloyd neutral "If you raise prices, or drop your employees’ shifts, you’ll tell yourself that it’s alright for now.[wait_1] You’ll say that it’s because you need to look at the long-term picture."
    lloyd neutral "But if you embrace a small justification now you’ll find it easier to adopt the next change, and the one after that."
    lloyd neutral "You’ll find it easier to be selfish, and to think of what your business needs, rather than what your customers need."
    lloyd neutral "It will sound like a reasonable argument in your mind, but it won’t be."
    $ current_thought = "barbara_thought_141"
    barbara "...I’m not entirely sure what the right thing to do is, then."
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_142"
    barbara "But I do see your point, Lloyd."
    barbara "Thanks.[wait_1] And I’m sorry if I was a bit harsh towards you."
    lloyd neutral "Don’t be.[wait_1] You were right to criticise my actions."
    lloyd neutral "I lied to you and used you; that was selfish of me."
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_143"
    barbara "Why were you so set on lying to me, anyway?"
    barbara "You said that photography’s your thing –[wait_05] so why are you trying to find the guy with the white streak, and his friends, anyway?"
    lloyd_narrating neutral "My instinct is to lie to her once again.[wait_1] To make up some plausible excuse."
    lloyd_narrating neutral "But I’ve lied enough to Barbara.[wait_1] She’s opened up to me; the least that I can do is be honest with her."
    $ current_thought = "barbara_thought_144"
    lloyd neutral "This may sound crazy, but the man with the white streak –[wait_05] I believe he has psychic powers."
    lloyd neutral "I think that there are others like him, and that a serial killer is picking them off.[wait_1] I’d like to warn them."
    $ swap_sprites("barbara_smiling")
    barbara "Psychic powers?[wait_1] Like –[wait_05] reading minds, telekinesis, that sort of thing?"
    lloyd neutral "Yes."
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_145"
    barbara "Huh.[wait_1] You know, somehow I believe you."
    $ swap_sprites("barbara_smiling")
    barbara "I don’t suppose you’re influencing me with your own psychic powers, are you?"
    lloyd neutral "Of course not."
    lloyd_thinking thinking "There’s no need to tell her about the powers that I do have.[wait_1] I don’t know how she would react."
    $ current_thought = "barbara_thought_146"
    barbara "Good, because I’m going to need control of all my mental faculties if we’re going to stop this killer!"
    lloyd neutral "“We’re” going to stop this killer?"
    barbara "What, you think I’m not good enough to help?"
    barbara "I’ve already found things out for you –[wait_05] we might as well make it official!"
    $ current_thought = "barbara_thought_147"
    lloyd neutral "Well...[wait_05]only if you agree to let me help with Icarus."
    lloyd neutral "I can take much better publicity photos than the ones you currently have."
    barbara "No complaints from me, Lloyd."
    barbara "You know, I think this is the start of a beautiful relationship."
    lloyd neutral "I can’t disagree with that."
    hide barbara_smiling with quick_dissolve
    hide screen psychic_powers
    lloyd_narrating neutral "Barbara soon realises that the bar requires her attention and excuses herself."
    lloyd_narrating neutral "I’m glad to see her go –[wait_05] I don’t want her prioritising my needs over her own."
    lloyd_narrating neutral "For the first time since I began this investigation, I have an ally on my side who understands the scope of what I’m undertaking, and who is willing to help."
    lloyd_narrating neutral "I make my way to the bar, telling Barbara that we should meet up again tomorrow, when things are less chaotic here."
    lloyd_narrating neutral "She agrees with me, and I prepare to leave."
    lloyd_narrating friendly "But not before purchasing a pint of pilsner." 
    lloyd_narrating friendly "After all, it’s good to support your local."

    #$ visit_person("barbara", "b", 0)
    $ add_boolean("b_4_4_complete")
    jump branch_a_b_4_4

label barbara_c_2:
    $ scene_setup(0, "Wednesday", True, len(days["c"][0]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Allan Docherty is dead."
    lloyd_narrating neutral "The man whom I saw performing a killing –[wait_05] who was responsible for the death of the man with the white streak –[wait_05] is himself deceased."
    lloyd_narrating neutral "And yet I had my vision." 
    lloyd_narrating neutral "Until I can confirm how my powers work and what I saw, I need to find his target and warn him about what’s coming."
    lloyd_narrating neutral "It’s possible that whoever the killer is, they live around the bar.[wait_1] It would explain why the man with the white streak was found there."
    lloyd_narrating neutral "It’s also possible that the man in the loud suit lives in the area, and that’s why he’s the next target."
    lloyd_narrating neutral "It might be a stretch, but I’m going to travel to the bar and ask around regardless.[wait_1] Any information that I can learn will be helpful."
    lloyd_narrating neutral "I walk down some stairs to the train platform which will take me to the bar.[wait_1] It’s cool here, with a slight breeze coming from the tunnels."
    lloyd_narrating neutral "Whenever a train comes out of the tunnels and speeds past, the wind blows my hair around chaotically, temporarily blinding me as it flies into and out of my eyes."
    lloyd_narrating neutral "Eventually a train slows down and I board it to my destination."
    if (person_visited("barbara", "a", 0)):
        scene bar with slow_dissolve
        lloyd_narrating neutral "I knock on the door of Icarus and Barbara lets me in once again."
        lloyd_narrating neutral "As I follow her in I feel something sticky below my feet."
        lloyd_thinking thinking "Should I tell her about it?[wait_1] Or should I just ignore it?"
        $ swap_sprites("barbara_smiling")
        $ current_thought = "barbara_thought_148"
        show screen psychic_powers
        lloyd_narrating neutral "Barbara has already returned to the job she must have been doing when I knocked, wiping the tables clean."
    else:
        lloyd_narrating neutral "The bar is only a few streets away from the station I depart the train at."
        lloyd_narrating neutral "I could easily take a detour to the place where I found the man with the white streak."
        lloyd_narrating neutral "Thinking about the events of that night have me shudder slightly.[wait_1] I’m more than happy to keep moving along."
        lloyd_narrating neutral "I’m only slightly surprised to see that the bar –[wait_05] called Icarus, according to the sign –[wait_05] is closed when I reach it, but I knock on the door anyway."
        lloyd_narrating neutral "More surprising is that I receive a response, and the bartender leads me inside."
        scene bar with slow_dissolve
    $ rewind_point = "barbara_c_2_rewind"

label barbara_c_2_rewind:
    $ swap_sprites("barbara_smiling")
    if (person_visited("barbara", "a", 0)):
        $ current_thought = "barbara_thought_148"
        barbara "So tell me, Lloyd:[wait_05] how can I and my bar help you today?"
    else:
        $ current_thought = "barbara_thought_149"
        show screen psychic_powers
        bartender "Heya![wait_1] I normally wouldn’t let somebody in this early, but you looked so despondent out there that I felt like I couldn’t ignore you."
        bartender "The name’s Barbara.[wait_1] What can I help you with?"
        lloyd neutral "Thank you, Barbara, I’m Lloyd."
        lloyd neutral "I’m surprised that somebody was even working at this hour."
        $ current_thought = "barbara_thought_150"
        barbara "Oh, I’m always working.[wait_1] There’s always something or other to do around here –[wait_05] if I wasn’t using it to store some old appliances, I’d sleep in the attic and cut down on my travel times."
        lloyd_thinking thinking "It sounds as though I’ll be able to visit during the day in the future, provided she lets me in."
        $ current_thought = "barbara_thought_151"
        barbara "So, about my question –[wait_05] what can I help you with?"
    if (person_visited("barbara", "a", 0)):
        $ current_thought = "barbara_thought_152"
        barbara "I didn’t hear anything about that guy you described, sorry –[wait_05] the one who wears all black."
        barbara "If you’re hoping for an update on him then you might be better off looking somewhere else."
        lloyd_thinking thinking "Given that Docherty is dead that isn’t surprising."
        lloyd_thinking thinking "But who killed the man with the white streak, then?"
        lloyd_narrating neutral "I’m not going to find the answer simply by musing on it.[wait_1] Besides, I’ve come here for a different reason."
        lloyd neutral "That’s fine, Barbara.[wait_1] Thank you for doing that, but I’d like to talk to you about something else."
        $ current_thought = "barbara_thought_151"
    lloyd neutral "There’s somebody that I’m looking for, and I’d like your assistance."
    if (person_visited("barbara", "a", 0)):
        $ swap_sprites("barbara_thinking")
        $ current_thought = "barbara_thought_153"
        barbara "Um, I know, Lloyd.[wait_1] You already asked me about it, remember?"
        $ swap_sprites("barbara_smiling")
        barbara "Are you feeling alright?[wait_1] You didn’t hit your head or anything, did you?"
        lloyd neutral "No, this is somebody different."
        $ current_thought = "barbara_thought_154"
        barbara "Oh, right![wait_1] Sorry, please continue."
    lloyd neutral "This person is –[wait_05] it’s a white male."
    lloyd neutral "He’s got a slightly thicker build compared to me, and is a little taller.[wait_1] His hair is jet black and slicked back, and he has facial hair."
    lloyd neutral "That is, he has a moustache."
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_155"
    barbara "What type of moustache?"
    lloyd neutral "I –[wait_05] I don’t know.[wait_1] It’s thin and in two halves."
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_156"
    barbara "Got it.[wait_1] Continue."
    $ current_thought = "barbara_thought_157"
    lloyd neutral "The most notable feature about him, however, is the suit that he wears.[wait_1] It’s got a very loud pattern of black and white stripes."
    $ swap_sprites("barbara_thinking")
    barbara "And what about when he takes it off?[wait_1] Any other distinguishing features?"
    lloyd neutral "Sorry?"
    barbara "He wears clothes other than this suit, right?[wait_1] He doesn’t just walk around in it all day, never changing to anything else?"
    lloyd neutral "...He probably does.[wait_1] But I don’t know what his other clothes are like."
    $ swap_sprites("barbara_smiling")
    barbara "Right.[wait_1] Sorry."
    $ current_thought = "barbara_thought_158"
    lloyd neutral "So, have you seen this person, or heard of him before?[wait_1] The man in the loud suit?"
    $ swap_sprites("barbara_thinking")
    barbara "A man in a loud suit, with a Dali moustache...[wait_05]you know, I..."
    lloyd neutral "Yes?"
    barbara "...No, I can’t say that I ever have."
    $ swap_sprites("barbara_smiling")
    barbara "He sounds kind of eccentric.[wait_1] I’d probably remember if I’d heard of him before."
    lloyd_narrating neutral "It’s disappointing to hear, but I’m not entirely surprised.[wait_1] The odds of her having heard of him were low."
    $ current_thought = "barbara_thought_159"
    lloyd neutral "In that case, could I ask you to do some investigating for me today?[wait_1] Ask around, and see whether any of your neighbours have heard of him?"
    $ swap_sprites("barbara_angry")
    barbara "You think that I have time to do that?[wait_1] Do you have any idea how much I have on today?"
    lloyd neutral "No, but –"
    $ current_thought = "barbara_thought_160"
    barbara "That was a rhetorical question, Lloyd!"
    lloyd_narrating neutral "She begins counting on her fingers."
    $ current_thought = "barbara_thought_161"
    $ pause_for_mind_read()
    barbara "Firstly, I need to finish cleaning this place up."
    barbara "It might look pretty good right now, but this is the hospitality industry –[wait_05] if you don’t mop the floors, scrub the tables, and dust the tops of the fridges, you get mice.[wait_1] Or better yet, a visit from the health department."
    barbara "Even if I didn’t have to worry about them, I can tell you right now that somebody probably spilled some of their drink last night, and there’ll be a sticky patch on the floor {i}somewhere{/i}."
    barbara "A new customer encountering that could have them turning around and marching their ass right out the door."
    $ current_thought = "barbara_thought_162"
    barbara "Secondly, I have paperwork to finish."
    barbara "There’s a liquor license that I need to finish renewing, several orders to place, and some forms for the government to fill out."
    barbara "All of that makes for a fairly quiet day by my standards –[wait_05] tomorrow I’ll have to do the payroll, and that’s always a chore."
    $ current_thought = "barbara_thought_163"
    barbara "Once I’ve finished that I get to do the restocking; refilling all of the fridges and kegs."
    barbara "Think that sounds simple?[wait_1] It’s a lot of carrying and moving things around, and after fifteen minutes your muscles will be sorer than you expect."
    barbara "I had a trolley to make things easier, but fate decided that that wasn’t any fair and one of the wheels fell off the other day."
    $ current_thought = "barbara_thought_164"
    barbara "Finally...[wait_05]once I get through all of that, my reward is marketing."
    barbara "I’ve got to go onto the computer and spend a good, long, while –[wait_05] probably at least an hour –[wait_05] scheduling posts to promote the business and let people know why they should visit my business."
    barbara "I’d much rather word of mouth spread and people would just take a punt on the bar, but these days you need to work with the damn algorithms to just break even."
    $ current_thought = "barbara_thought_165"
    barbara "So:[wait_05] no, Lloyd. I can’t go around and ask my neighbours whether they’ve seen this moustachio’d zebra man."
    lloyd_thinking thinking "When she puts it that way, it doesn’t sound like she can afford to spare the time."
    lloyd_thinking thinking "But I think that I have an idea."
    menu:
        "I’ll help clean for you" (locked=not check_boolean("barbara_cleaning_offer"), message="You have not read the related thought"):
            $ current_thought = "barbara_thought_166"
            lloyd neutral "I’ll do the cleaning for you, Barbara."
            $ swap_sprites("barbara_thinking")
            barbara "Sorry?"
            lloyd neutral "You’re correct that you have a lot on.[wait_1] If I’m asking you to help me then it’s only fair that I help you in turn."
            lloyd neutral "Do you want me to help clean the bar for you?"
            barbara "Well...[wait_05]it’s kind of unorthodox..."
            $ swap_sprites("barbara_smiling")
            barbara "...but why not?[wait_1] I’ll show you what needs to be done, then I’ll get a head-start on the paperwork."
            hide barbara_smiling with quick_dissolve
            hide screen psychic_powers
            scene black_bg with slow_dissolve
            lloyd_narrating neutral "Barbara shows me the areas to be cleaned and what she wants done, and then leaves me alone."
            lloyd_narrating neutral "I spend a good amount of time doing as she’s said, then go and find her in her office."
            scene bar with slow_dissolve
            $ swap_sprites("barbara_smiling")
            $ current_thought = "barbara_thought_167"
            show screen psychic_powers
            barbara "All done?"
            lloyd neutral "As clean as it can be."
            barbara "Thanks, Lloyd –[wait_05] that was a big help!"
            barbara "I’ve still got a bit to do here, but I should have a bit of extra time at the end of the day.[wait_1] I’ll ask around and see what I can find out for you."
            lloyd_narrating neutral "There’s no reason for me to stay any longer."
            $ current_thought = "barbara_thought_168"
            lloyd neutral "Thank you, Barbara.[wait_1] Good luck with the rest of your work."
            barbara "Thanks, Lloyd – good luck with your search!"
            hide barbara_smiling with quick_dissolve
            $ add_boolean("barbara_investigates_sergei")
        "I’ll do your paperwork for you" (locked=not check_boolean("barbara_paperwork_offer"), message="You have not read the related thought"):
            $ current_thought = "barbara_thought_169"
            lloyd neutral "I’ll do your paperwork for you, Barbara."
            $ swap_sprites("barbara_thinking")
            barbara "Sorry?"
            lloyd neutral "From the sounds of it you have a lot of paperwork to do.[wait_1] I can fill it out for you and clear up some of your day."
            barbara "Um...[wait_05]thanks for the offer, Lloyd, and no offence –[wait_05] but you wouldn’t begin to know how to sort it all out."
            barbara "At best you’d get something wrong, at worst it would take even longer because I’d be guiding you through it and showing you how it all works."
            lloyd neutral "But I can –"
            $ swap_sprites("barbara_angry")
            $ current_thought = "barbara_thought_170"
            barbara "I think that it’d be best if you left me alone to continue the work, Lloyd."
            lloyd_thinking thinking "There’s no reason for me to stay any longer."
            $ current_thought = "barbara_thought_171"
            lloyd neutral "Best of luck with your work, Barbara."
            barbara "Thanks."
            hide barbara_angry with quick_dissolve
            $ add_boolean("lloyd_offers_paperwork")
        "It’s a matter of life and death":
            $ current_thought = "barbara_thought_172"
            lloyd neutral "It’s a matter of life and death, Barbara.[wait_1] If you help me out then you’ll be saving somebody’s life."
            $ swap_sprites("barbara_thinking")
            barbara "Wait, are you being serious?"
            lloyd neutral "Deadly.[wait_1] I need to find this man so that I can warn him about somebody trying to kill him."
            $ current_thought = "barbara_thought_173"
            barbara "How do you know about that?"
            lloyd_thinking thinking "I can’t tell her about my precognitive vision."
            $ current_thought = "barbara_thought_174"
            lloyd neutral "Well, I...[wait_05]um..."
            $ swap_sprites("barbara_angry")
            barbara "Yeah, if you’re going to lie to me, Lloyd, at least try and think through the entirety of the lie first." 
            barbara "I think you should leave."
            lloyd_thinking thinking "There’s no reason for me to stay any longer."
            $ current_thought = "barbara_thought_171"
            lloyd neutral "Best of luck with your work, Barbara."
            barbara "Uh-huh."
            hide barbara_angry with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I leave Icarus behind me and think about my next destination."

    $ visit_person("barbara", "c", 0)
    $ update_timeline_booleans("c", 2, len(days["c"][0]), ["barbara_cleaning_offer", "barbara_investigates_sergei", "barbara_paperwork_offer", "lloyd_offers_paperwork"])
    jump move_location

label barbara_c_3:
    $ scene_setup(0, "Thursday", True, len(days["c"][1]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I failed.[wait_1] Sergei Maskelyne died last night and it’s all my fault."
    lloyd_narrating neutral "Despite having the knowledge that it would happen –[wait_05] despite knowing that he was in danger –[wait_05] I wasn’t able to save him."
    lloyd_narrating neutral "Sergei was killed by an unknown assailant and I wasn’t good enough to warn him."
    lloyd_narrating neutral "Next time will be different.[wait_1] Whoever the killer’s next target is, I’ll find and save them."
    lloyd_narrating neutral "Sergei may be dead, but in death he can provide me with clues as to why the killer targeted him.[wait_1] From there I’ll find the killer’s next target and redeem myself."
    lloyd_narrating neutral "In order to find out who exactly Sergei was, I’ll need to ask around and find somebody who knows his history."
    lloyd_narrating neutral "He was performing at a venue near this bar –[wait_05] it’s not impossible that he was a regular patron there, and that there’ll be something that I can discover there."
    lloyd_narrating neutral "I walk to the nearest train station, taking the stairs underground and into the bowels of the earth."
    lloyd_narrating neutral "It’s a warm and sunny day outside, but you wouldn’t guess it from the temperature below the ground."
    lloyd_narrating neutral "None of the sun’s rays penetrate through the stone and concrete, and it feels like I’m in a completely different world."
    lloyd_narrating neutral "Eventually a train arrives and I take it to the station nearest the bar."
    if (not person_visited("barbara", "a", 0) and not person_visited("barbara", "c", 0)):
        lloyd_narrating neutral "From the station it’s a short walk through the streets to the bar."
        lloyd_narrating neutral "The sign above it confirms that it’s the same place I found online –[wait_05] Icarus."
        lloyd_narrating neutral "A woman is visible inside it, so I knock on the door.[wait_1] She graciously lets me inside."
        scene bar with slow_dissolve
        lloyd_narrating neutral "Although the bar looks to be closed it’s surprisingly comfortable."
        lloyd_narrating neutral "I would have expected there to be a stronger smell of alcohol and sticky patches on the floor.[wait_1] Instead I’m greeted by a floral scent of some kind and some light jazz."
    elif (person_visited("barbara", "c", 0)):
        scene bar with slow_dissolve
        lloyd_narrating neutral "The bar is in a much nicer state today than it was yesterday."
        lloyd_narrating neutral "Soothing music plays from a speaker hidden somewhere, and Barbara looks to have done the cleaning for the day already."
    elif (person_visited("barbara", "a", 0)):
        scene bar with slow_dissolve
        lloyd_narrating neutral "The bar provides a welcome refuge from the heat outside."
        lloyd_narrating neutral "The air conditioning has been turned on, and Barbara offers me a glass of water as I enter which I gracefully accept."
        lloyd_narrating neutral "I initially think that it’s too cold before realising how much I need it."    
    $ rewind_point = "barbara_c_3_rewind"

label barbara_c_3_rewind:
    $ swap_sprites("barbara_smiling")
    if (not person_visited("barbara", "a", 0) and not person_visited("barbara", "c", 0)):
        $ current_thought = "barbara_thought_175"
        show screen psychic_powers
        lloyd neutral "Thank you for letting me in.[wait_1] You’ve built a nice atmosphere here."
        bartender "Hey, no worries![wait_1] You’re here about fixing the bathroom door, right?"
        $ current_thought = "barbara_thought_176"
        lloyd neutral "No, sorry –[wait_05] I think that you’ve mistaken me for somebody else.[wait_1] I’m here to ask you some questions."
        $ swap_sprites("barbara_thinking")
        bartender "Now that you mention it, I think that he wasn’t supposed to come in until tomorrow."
        lloyd_thinking thinking "She’ll presumably be in during the day tomorrow as well.[wait_1] I can likely visit then if I need to."
        $ swap_sprites("barbara_smiling")
        $ current_thought = "barbara_thought_177"
        bartender "Well, you’re in now –[wait_05] I guess that I can answer your questions, if they’re quick."
        bartender "I’m Barbara, by the way."
        lloyd neutral "Lloyd."
        barbara "So, what did you want to know, Lloyd?"
    elif (person_visited("barbara", "c", 0)):
        if (check_boolean("barbara_investigates_sergei") or check_boolean("lloyd_offers_paperwork")):
            $ current_thought = "barbara_thought_178"
        else:
            $ current_thought = "barbara_thought_179"
        show screen psychic_powers
        barbara "Heya Lloyd![wait_1] How’s it going?"
        lloyd neutral "I’m alright, Barbara.[wait_1] Thank you for letting me in."
        barbara "No problem at all."
        if (check_boolean("barbara_investigates_sergei")):
            $ current_thought = "barbara_thought_180"
            barbara "Did you want to know about the guy you were asking about yesterday?[wait_1] I asked around and I think that I found out about him."
            lloyd_thinking thinking "I wonder when Barbara heard about Sergei.[wait_1] Should I have visited Icarus last night after dinner?"
            $ current_thought = "barbara_thought_181"
            lloyd neutral "No, it’s alright.[wait_1] I found him through other sources, but I was too late."
        else:
            $ current_thought = "barbara_thought_182"
            barbara "Did you have any luck finding out about that guy you wanted to find?[wait_1] The one with the Dali?"
            $ current_thought = "barbara_thought_181"
            lloyd neutral "I did, but not as swiftly as I hoped for.[wait_1] It was too late by the time I reached him."
        $ swap_sprites("barbara_thinking")
        barbara "Too late? What do you mean?"
    elif (person_visited("barbara", "a", 0)):
        $ current_thought = "barbara_thought_183"
        show screen psychic_powers
        barbara "So, what brings you here today, Lloyd?"
        barbara "I’m sorry to tell you that I haven’t found out anything about the guy you described.[wait_1] The one who only wears black."
        lloyd_thinking thinking "I wouldn’t expect her to discover anything about a dead man."
        lloyd_thinking thinking "If only I knew something of what the actual killer looks like...[wait_05]then I could ask her to investigate him."
        $ current_thought = "barbara_thought_184"
        lloyd neutral "That’s fine.[wait_1] I don’t need you to find him any more, but I would like to talk to you about something –[wait_05] someone –[wait_05] related."
        barbara "Oh yeah?[wait_1] Do tell."
    $ current_thought = "barbara_thought_185"
    lloyd neutral "I’m unsure whether you’re aware of it or not, but there’s a music venue a few blocks away from here."
    lloyd neutral "They may actually be competitors of yours, now that I think about it."
    $ swap_sprites("barbara_smiling")
    barbara "There’s one or two in the area, but I think I know the one that you’re talking about."
    $ current_thought = "barbara_thought_186"
    if (person_visited("barbara", "c", 0) and check_boolean("barbara_investigates_sergei")):
        barbara "The one where the guy with the suit was performing, yeah?"
        lloyd neutral "That’s correct.[wait_1] Said man’s name was Sergei Maskelyne."
    elif (person_visited("barbara", "c", 0)):
        lloyd neutral "The man with the loud suit –[wait_05] the one that I was asking about yesterday –[wait_05] he was performing there.[wait_1] A magic act of some kind, if my information is correct."
        lloyd neutral "His name was Sergei Maskelyne."
    else:
        lloyd neutral "Last night at this venue, there was somebody performing.[wait_1] Stage magic, I believe."
        lloyd neutral "His name was Sergei Maskelyne."
    lloyd neutral "Have you ever heard the name?[wait_1] Or better yet, did you ever speak to him?"
    if (person_visited("barbara", "c", 0) and check_boolean("barbara_investigates_sergei")):
        barbara "Well, I did find out his name from a flyer."
        barbara "But before then, I –[wait_05] no, I hadn’t ever heard of him.[wait_1] Or spoken to him, for that matter."
    else:
        barbara "Sergei Maskelyne?[wait_1] No, I don’t think that I have, or if I have then I don’t remember it."
    $ current_thought = "barbara_thought_187"
    barbara "Why?[wait_1] He’s important to you in some way, I take it?"
    $ current_thought = "barbara_thought_188"
    lloyd neutral "You could say that.[wait_1] He died last night at the venue."
    $ swap_sprites("barbara_sad")
    barbara "What?"
    $ current_thought = "barbara_thought_189"
    lloyd neutral "I’m trying to find out more about him.[wait_1] If I can find out what his background is then I may be able to discover the reason why the killer targeted him."
    lloyd neutral "If there’s anything at all that you know, then it could be a big help."
    if (person_visited("barbara", "c", 0) and check_boolean("barbara_investigates_sergei")):
        barbara "No...[wait_05]like I said, I hadn’t heard of him before yesterday."
    else:
        barbara "No...[wait_05]I had no idea that he even existed.[wait_1] I’ve never heard of him."
    $ current_thought = "barbara_thought_190"
    barbara "What exactly happened?[wait_1] How did he die?"
    lloyd_thinking thinking "I barely know any details.[wait_1] All that Cat said was that there was a noise that could have been a gunshot."
    lloyd_thinking thinking "That would match up with the vision that I had if Docherty was still alive, but it can’t have been exactly as I saw it."
    lloyd_narrating neutral "Was the vision that I had symbolic in some way?[wait_1] Could it have been that the killer was getting revenge on Sergei for Docherty’s sake?"
    lloyd_narrating neutral "I muse on it for a moment before dismissing the thought.[wait_1] Concepts like that are irrelevant until I find out more about Sergei."
    $ current_thought = "barbara_thought_191"
    lloyd neutral "All that I know is that he was shot during the intermission of his show.[wait_1] From my understanding nobody saw the killer."
    barbara "God...[wait_05]I’ll bet he wasn’t expecting that to happen when he made plans for the show."
    $ current_thought = "barbara_thought_192"
    barbara "What the hell is wrong with people, anyway, that they’d just go and kill somebody they don’t like?"
    barbara "And how is –[wait_05] how can anybody feel safe, knowing that there are psychos out there who’ll resort to such extreme violence in response to minor issues and qualms?"
    $ current_thought = "barbara_thought_193"
    lloyd neutral "I suppose it’s as simple as trusting your luck to not run out."
    barbara "So that’s all that we have that really protects us?[wait_1] Luck?"
    barbara "If somebody gets injured or killed by gun violence, we should all just shrug and agree that the dice came up bad for them?"
    $ current_thought = "barbara_thought_194"
    lloyd neutral "Of course not.[wait_1] We should work to create a society where there’s no need for guns."
    barbara "Thank you![wait_1] You get it!"
    barbara "All the bloody –[wait_05] all the damn pro-gun people will make up all sorts of excuses for why they should be allowed to have the stupid things, but do any of those arguments justify the deaths?[wait_1] The injuries?"
    barbara "Are any of them willing to put themselves on the line when some madman’s running around with a gun?"
    $ swap_sprites("barbara_sad")
    barbara "...Sorry."
    barbara "I just –[wait_05] this sort of thing really gets to me, and I –[wait_05] have you ever searched “mass shootings this year”?"
    lloyd neutral "I’ve never had the need to."
    barbara "Try it some time.[wait_1] The statistics are pretty sobering."
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_195"
    barbara "Anyway...[wait_05]I know the owner of the venue where this happened."
    barbara "I’d recommend going there and asking him about Sergei.[wait_1] He’s generally pretty amiable with his entertainers, and would probably know at least a little bit about Sergei."
    barbara "If nothing else you should be able to get Sergei’s contact details from him, and –[wait_05] well, it’s not like he’s going to respond to you, but you might be able to contact his friends or family from them."
    $ current_thought = "barbara_thought_196"
    lloyd neutral "Thank you.[wait_1] Do you know whether the venue’s open at the moment?"
    $ swap_sprites("barbara_smiling")
    barbara "Nah.[wait_1] Freddy doesn’t open up his place up until 8 at the earliest, since they’re focused more on gigs."
    barbara "If you show up an hour or two earlier you might catch some of his staff getting things prepped for the night, but he usually doesn’t swing by until they’re actually running things." 
    barbara "You’d be wasting your time if you went by now."
    lloyd_thinking thinking "It sounds like visiting the venue may be an option for the evening."
    $ current_thought = "barbara_thought_197"
    lloyd neutral "You’ve been a big help, Barbara.[wait_1] Thank you."
    barbara "Hey, no worries.[wait_1] Whatever the reason you’re looking into this stuff, I hope that you find what you’re looking for."
    lloyd neutral "Have a good day."
    hide barbara_smiling with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "There’s still plenty of time until I can visit the venue."
    lloyd_narrating neutral "I make my way back to the train station and begin thinking about my next destination."
    $ visit_person("barbara", "c", 1)
    jump move_location

label barbara_c_4:
    $ scene_setup(0, "Friday", True, len(days["c"][2]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "It’s all coming together.[wait_1] I’m nearly at the point where I can understand my visions, control them, and then use them to stop the killer."
    lloyd_narrating neutral "All that I need is to retrieve the remainder of Sergei’s notes from Cat, read them, and then I’ll be able to master my abilities."
    lloyd_narrating neutral "Until then, though, I need to prepare.[wait_1] I need to learn more about the killer’s previous victims and who exactly they were."
    lloyd_narrating neutral "For that I’m going to visit the bar and see whether I can learn anything about them there."
    lloyd_narrating neutral "I walk down some stairs and into the train station, below the surface of the city."
    lloyd_narrating neutral "The tracks spread all throughout the city like some sort of mechanical artery system.[wait_1] Although many people shun it in favour of travelling by car, I’ve found that its conveniences far outweigh its flaws."
    lloyd_narrating neutral "After waiting for several minutes a train pulls up to the station, screeching its brakes loudly as it slows down. I step onto the train, ready to go to my destination."
    if (person_visited("barbara", "c", 1)):
        scene bar with slow_dissolve
        lloyd_narrating neutral "Barbara lets me in without issue and I seat myself at the bar."
        lloyd_narrating neutral "The stool that I’m sitting on creaks whenever I shift my weight, and I quickly resolve not to move more than necessary."
        $ swap_sprites("barbara_smiling")
    elif (person_visited("barbara", "c", 0)):
        scene bar with slow_dissolve
        lloyd_narrating neutral "I’m let in by Barbara as I was the other day."
        lloyd_narrating neutral "I surprise myself with how pleased I am to be back in Icarus.[wait_1] It has a pleasant atmosphere and I feel comfortable."
        lloyd_narrating neutral "(Putting aside the fact that my stool isn’t adjustable, of course.)"
    elif (person_visited("barbara", "a", 0)):
        scene bar with slow_dissolve
        lloyd_narrating neutral "As Barbara said when I previously visited, she’s present in the bar during the day, and is able to let me in."
        lloyd_narrating neutral "I wonder why I haven’t returned here since Tuesday –[wait_05] the bar has a pleasant atmosphere, and Barbara has an even more pleasant attitude."
        lloyd_narrating neutral "The only qualm I have is with the stool that I’m sitting on, which is pressing into my thigh uncomfortably."
    else:
        lloyd_narrating neutral "The train takes me to a station to the north of the city.[wait_1] From there I only have to walk a few streets to the bar that I want to visit.[wait_1] Icarus."
        lloyd_narrating neutral "I wonder why the owner would name their bar after a character famous for hubris."
        lloyd_narrating neutral "Were they acknowledging their own hubris in some way?[wait_1] Or were they unaware of the connotations of the myth, and simply liked the imagery of somebody flying towards the sun?"
        lloyd_narrating neutral "As I’m staring at the bar’s sign, the door opens and a woman steps out."
        lloyd_narrating neutral "After a brief discussion I discover that she’s the owner of the bar, doing some work while the bar is closed.[wait_1] She invites me inside to ask my questions as she works."
        scene bar with slow_dissolve
        lloyd_narrating neutral "Despite the owner’s apologies for the state of the bar, I find that it’s well-kept and in tidy condition."
        lloyd_narrating neutral "While I’m not often one for alcohol, I admire the layout of the place and how easy it is to understand."
        lloyd_narrating neutral "The stool that I’m sitting on is surprisingly comfortable, despite its lack of back support and occasional squeaking."
    $ rewind_point = "barbara_c_4_rewind"

label barbara_c_4_rewind:
    $ swap_sprites("barbara_smiling")
    if (person_visited("barbara", "c", 1)):
        $ current_thought = "barbara_thought_198"
        show screen psychic_powers
        barbara "Hiya Lloyd."
        barbara "Sitting at the bar today, are we?[wait_1] Does that mean that you’re finally here for a drink?"
        lloyd neutral "Should you even be serving alcohol before you’ve set up for the day?"
        barbara "Eh, if it’s you I’ll make an exception.[wait_1] How about it?"
        $ current_thought = "barbara_thought_199"
        lloyd neutral "Sorry, Barbara, but I’m not here for alcohol."
        $ current_thought = "barbara_thought_200"
        barbara "Right, right –[wait_05] probably something to do with the Sergei case.[wait_1] Did you find out anything from Freddy?"
        lloyd neutral "I did make progress, but through a different source to the music venue.[wait_1] As a result, I was hoping to ask you some questions."
        barbara "Well, I’ve still got a bit of tidying up to do, and you’re better company than the podcast I had on, so go ahead![wait_1] Ask me whatever you want, Lloyd."
    elif (person_visited("barbara", "c", 0)):
        $ current_thought = "barbara_thought_201"
        show screen psychic_powers
        barbara "Hi, Lloyd –[wait_05] it’s been a little while![wait_1] Should that camera of yours be so close to the bar?"
        lloyd_narrating neutral "She’s got a good point.[wait_1] There’s no water or other fluids spilled on the bar that I can see, but that doesn’t necessarily mean that it’s safe."
        lloyd_narrating neutral "I move my camera well out of the way from both of us."
        lloyd neutral "Good thinking, Barbara."
        $ current_thought = "barbara_thought_202"
        barbara "Now, let me guess –[wait_05] you want to ask me about that guy in the suit, and whether I found him?"
        if (check_boolean("barbara_investigates_sergei")):
            barbara "Because as a matter of fact, I did manage to find him!"
            lloyd neutral "Thank you, Barbara, but unfortunately it’s unnecessary.[wait_1] I don’t need to find him any more."
            lloyd_thinking thinking "If I’d visited Barbara that night, would I have been directed to the venue in time to save Sergei?"
        else:
            barbara "Because I’m going to tell you right now –[wait_05] I didn’t ask around about him.[wait_1] I’ve been too busy."
            lloyd neutral "That’s alright, Barbara.[wait_1] It’s unnecessary now; I don’t need to find him any longer."
        $ current_thought = "barbara_thought_203"
        lloyd neutral "I’d like to ask you something else, however."
        barbara "Can’t say that I’m surprised.[wait_1] Shoot."
    elif (person_visited("barbara", "a", 0)):
        $ current_thought = "barbara_thought_204"
        show screen psychic_powers
        barbara "Hi, Lloyd –[wait_05] long time no see![wait_1] What do you think of the music?"
        lloyd_narrating neutral "I spend a few seconds to focus my attention and take in the music playing from some concealed speakers."
        lloyd_narrating neutral "I’m not a particularly big fan of jazz, but it’s inoffensive enough."
        $ current_thought = "barbara_thought_205"
        lloyd neutral "Good choice."
        barbara "Isn’t it?[wait_1] I finally got around to going through a playlist my dad sent me the other day, and it’s really been a treat to discover!"
        $ current_thought = "barbara_thought_206"
        barbara "Now, I’m guessing that you want to talk to me about the guy who wears black that you were looking for?"
        $ swap_sprites("barbara_thinking")
        barbara "It’s bad news, I’m afraid –[wait_05] I haven’t managed to discover anything about who he might be."
        $ current_thought = "barbara_thought_207"
        lloyd neutral "Don’t worry about it, Barbara."
        lloyd_thinking thinking "A dead man can’t be the one committing murder."
        $ current_thought = "barbara_thought_203"
        lloyd neutral "I have something else that I would like to ask you about, though."
        $ swap_sprites("barbara_smiling")
        barbara "Sure, I’m all ears.[wait_1] Whenever you’re ready."
    else:
        $ current_thought = "barbara_thought_208"
        show screen psychic_powers
        bartender "So, what’s brought you to my bar, mister...?"
        lloyd neutral "Lloyd.[wait_1] And you are?"
        bartender "Barbara Gotthard.[wait_1] Nice to meet you, Lloyd."
        $ current_thought = "barbara_thought_209"
        lloyd neutral "The feeling’s mutual, Barbara."
        lloyd neutral "I was hoping to ask you a few questions.[wait_1] I don’t believe they’ll take up too much of your time."
        barbara "Sure, I can probably spare a few minutes.[wait_1] Can I get you a drink while we talk?"
        lloyd neutral "No, thank you.[wait_1] I’d just like to ask my questions."
    $ current_thought = "barbara_thought_210"
    lloyd neutral "Tell me, Barbara –[wait_05] have you ever heard of, or met, a man named Charles Eisenhardt?"
    $ swap_sprites("barbara_thinking")
    barbara "The name doesn’t ring a bell...[wait_05]what’s he look like?[wait_1] I might have met him, just need to jog my memory a bit."
    lloyd neutral "I’m not sure, actually."
    if (person_visited("barbara", "a", 0) or person_visited("barbara", "c", 0)):
        $ current_thought = "barbara_thought_211"
        barbara "Really?[wait_1] Only giving physical descriptions of people you’re looking for is kind of your thing."
        barbara "Come to think of it, it’s a bit weird that you know his name."
        lloyd_thinking thinking "...Is that really what she thinks of me?"
    $ current_thought = "barbara_thought_212"
    if (person_visited("graves", "c", 2)):
        lloyd neutral "What I can tell you about him is that he’s a special needs aide.[wait_1] A teacher, who focuses on helping out kids who need assistance and additional care with their education."
        lloyd neutral "Before that he was a professor at a university, I believe."
        $ swap_sprites("barbara_smiling")
        barbara "Well, he sounds like a pretty nice guy, but I’m fairly confident I’ve never met him.[wait_1] What’s your interest in him?"
        lloyd_thinking thinking "No knowledge of him.[wait_1] Disappointing, but not unexpected."
    lloyd neutral "I’m trying to find out more information about him for a story.[wait_1] I know a few details about him, but the more that I learn, the more that I have to work with."
    $ current_thought = "barbara_thought_213"
    barbara "A story, huh?[wait_1] Like for a newspaper?[wait_1] Or a book?"
    lloyd neutral "A newspaper."
    lloyd_thinking thinking "...If I have my way."
    barbara "Well, sorry that I can’t help you out.[wait_1] You understand, right?"
    barbara "I can’t exactly give you anything if I’ve never met the guy!"
    $ current_thought = "barbara_thought_214"
    lloyd neutral "Of course.[wait_1] I realised that this was a long shot, but I thought that your bar might be a good place to gather information."
    $ current_thought = "barbara_thought_215"
    barbara "I try and keep an ear out to what’s happening in the neighbourhood and the local community, but that’s about as far as my reach extends."
    barbara "So whoever this Charles Eisenhardt guy is, I can tell you that he’s not local."
    lloyd neutral "That’s understandable.[wait_1] There is another person that I’d like to ask about, though."
    barbara "Sure, why not?[wait_1] You never know; maybe this one’s from around here."
    $ current_thought = "barbara_thought_216"
    lloyd neutral "Mortimer Telemachus.[wait_1] Does the name mean anything to you?"
    lloyd neutral "Once again I can’t give you a physical description, but I can tell you that he’s a –"
    barbara "You mean old Morty, right?[wait_1] Yeah, I do actually know him!"
    lloyd neutral "You do?[wait_1] How?"
    $ current_thought = "barbara_thought_217"
    barbara "Believe it or not, he’s a cutlery salesman."
    barbara "He works for some big manufacturer –[wait_05] they mostly specialise in selling massive quantities to hotels and the like, but they’ve also got some smaller sets for businesses like mine."
    barbara "He gave me a great deal when I first started running this place."
    $ current_thought = "barbara_thought_218"
    lloyd neutral "What does your bar need cutlery for?"
    $ swap_sprites("barbara_angry")
    barbara "You’ve been in here how long and you haven’t even looked at the menu?"
    lloyd_narrating neutral "Under Barbara’s furrowed brow I pick up a nearby menu."
    lloyd_narrating neutral "It’s laminated.[wait_1] A good thing, too, as it looks to have had several drinks spilled on it."
    lloyd_thinking thinking "Does Barbara wash the menus when she goes through her cleaning routine?"
    lloyd_narrating neutral "Scanning the menu, I initially only see a dazzling array of drinks."
    lloyd_narrating neutral "There are multiple types of craft beers, spirits, wines, liqueurs, cocktails, nonalcoholic drinks and more.[wait_1] I’m still unsure where cutlery comes into it until I flip the menu over and see a very short list of food."
    $ current_thought = "barbara_thought_219"
    lloyd neutral "Jaffles...[wait_05]and toasted sandwiches.[wait_1] Not a particularly large range."
    barbara "Hey, it was my idea to add them to the menu![wait_1] And it’s small because I don’t want to overcomplicate things!"
    barbara "This is a bar, not a restaurant!"
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_220"
    barbara "Anyway, you can see why I needed to order cutlery, right?"
    $ current_thought = "barbara_thought_221"
    lloyd neutral "Of course.[wait_1] So tell me:[wait_05] what do you know about Morty?"
    barbara "He’s a fairly nice guy.[wait_1] I haven’t seen him for a while, but he still emails me whenever his company has sales or new products in stock."
    barbara "From what he’s said it sounds like he’s pretty close to his family –[wait_05] he’s got a few siblings, as well as some nieces and nephews, I think."
    $ current_thought = "barbara_thought_222"
    lloyd neutral "Can you think of a reason why somebody would want him dead?"
    lloyd_narrating neutral "I already know the reason:[wait_1] he had psychic abilities.[wait_1] But I’d like to have a more mundane motivation on hand when the killer is caught."
    lloyd_narrating neutral "Neither Morty nor Charles seem to have revealed their powers to the public, and I see no reason for that to change."
    $ swap_sprites("barbara_sad")
    barbara "Why are you asking?[wait_1] Is he in danger?"
    $ current_thought = "barbara_thought_223"
    lloyd neutral "Not exactly.[wait_1] He was killed fairly recently."
    $ swap_sprites("barbara_angry")
    barbara "What?![wait_1] You –[wait_05] is it the same for that other guy you were asking about, Charles whatever-his-name-was?"
    lloyd neutral "Yes.[wait_1] I’m currently –"
    barbara "Lloyd, you can’t just drop that on somebody without warning them![wait_1] You –[wait_05] you have to be a bit more graceful than that!"
    $ current_thought = "barbara_thought_224"
    lloyd neutral "Sorry, Barbara.[wait_1] I wasn’t thinking."
    barbara "I’ll say!"
    $ current_thought = "barbara_thought_225"
    lloyd neutral "...So, can you think of a reason why somebody would want him dead?"
    barbara "Maybe it’s because he kept nagging someone with insensitive questions when they were still in shock!"
    lloyd "Barbara, I –"
    lloyd_thinking thinking "She’s right.[wait_1] I didn’t think this through properly at all."
    lloyd neutral "Sorry.[wait_1] Would you like some space?"
    $ swap_sprites("barbara_sad")
    $ current_thought = "barbara_thought_226"
    barbara "Yes...[wait_05]that would be nice."
    $ current_thought = "barbara_thought_227"
    lloyd neutral "My apologies once again."
    hide barbara_sad with slow_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I learned a little about Morty Telemachus, but it’s barely anything more than I already had."
    lloyd_narrating neutral "I leave the bar and begin thinking about my next destination as I return to the station."

    $ visit_person("barbara", "c", 2)
    jump move_location

label barbara_d_3:
    $ scene_setup(0, "Thursday", True, len(days["d"][0]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "In spite of my efforts to deliver a warning to him, Sergei is dead."
    lloyd_narrating neutral "I wasn’t able to warn him in time, and I don’t know whether I ever had the opportunity to."
    lloyd_narrating neutral "The events of last night keep playing in my head.[wait_1] Should I have told Sergei something when I was on stage?"
    lloyd_narrating neutral "Should I have followed him backstage during the intermission?[wait_1] Should I have brought a weapon with me in anticipation of an encounter with Docherty?"
    lloyd_narrating neutral "I don’t know what the right answer is."
    lloyd_narrating neutral "I can’t focus on the negatives.[wait_1] I have to keep moving forward."
    lloyd_narrating neutral "Sergei might be dead, but before he perished he mentioned somebody called Jack.[wait_1] If I can find this person –[wait_05] a colleague of his? –[wait_05] then we can work together to stop Docherty."
    lloyd_thinking thinking "Docherty’s another problem.[wait_1] How is he still alive?"
    lloyd_thinking thinking "Was what I saw a mental trick performed by another psychic?[wait_1] A corpse puppeted by a power I don’t know?"
    lloyd_thinking thinking "Was it..."
    lloyd_narrating neutral "I shake my head and stop thinking about it."
    lloyd_narrating neutral "What I saw is irrelevant.[wait_1] What happened is not."
    lloyd_narrating neutral "I need to find this Jack person, and for that I’m going to make my way to Icarus again."
    lloyd_narrating neutral "Barbara was able to give me information about Sergei last night, and it’s possible that she learned a little about his colleagues."
    lloyd_narrating neutral "Standing on the train platform, down below street level, it’s dark."
    lloyd_narrating neutral "There are multiple lights set up, of course, but they’re insufficient to fill the inky blackness of the train tunnels."
    lloyd_narrating neutral "In comparison to their darkness, the lights are like candles straining to illuminate an entire stadium by themselves."
    lloyd_narrating neutral "I’m not very fond of the darkness.[wait_1] I don’t always have the right type of flash on me, making it difficult to take the pictures up to my usual standard."
    lloyd_narrating neutral "Eventually a train arrives, which I step onto."
    scene bar with slow_dissolve
    lloyd_narrating neutral "Icarus is already feeling like a comfortable and familiar place."
    lloyd_narrating neutral "I can easily see why it would be a local’s venue of choice to drink at; it has a pleasing aesthetic, what looks like a reasonably priced drinks list, and a friendly owner."
    $ rewind_point = "barbara_d_3_rewind"

label barbara_d_3_rewind:
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_240"
    show screen psychic_powers
    barbara "Hi, Lloyd![wait_1] How’s your day going so far?[wait_1] I went down to the market for breakfast today –[wait_05] bought the most amazing loaf of bread from Bruno’s![wait_1] So good!"
    $ current_thought = "barbara_thought_241"
    lloyd neutral "I’m sorry, I’m not familiar with Bruno’s."
    barbara "Oh, you might not know the name, but you’d definitely know it by sight."
    barbara "You know the stall with the big white banner?[wait_1] The one that has the picture of the –[wait_05] it’s a sort of cartoon baker?[wait_1] That’s Bruno’s."
    $ current_thought = "barbara_thought_242"
    lloyd neutral "This is at the market that you mentioned?"
    $ swap_sprites("barbara_thinking")
    barbara "Yeah...[wait_05]unless you haven’t been there?"
    lloyd neutral "I don’t believe I have."
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_243"
    barbara "Ah, shoot –[wait_05] I take it you’re not a local then?"
    $ current_thought = "barbara_thought_244"
    lloyd neutral "That depends upon your definition of local.[wait_1] My usual train station is seven stops away from here."
    barbara "That far?[wait_1] Damn, that’s got to be, what –[wait_05] at least half an hour of travel to come by?"
    barbara "For a guy that hasn’t ordered any drinks yet, you must be a pretty big fan."
    lloyd_thinking thinking "I was originally only in the area in search of some good shots."
    lloyd_thinking thinking "If I hadn’t been there that night, I wouldn’t have encountered the man with the white streak.[wait_1] In turn I doubt that I would have considered coming here for further information."
    $ current_thought = "barbara_thought_245"
    lloyd neutral "You’re the best in the city, Barbara."
    barbara "Aww, thanks, Lloyd!"
    $ current_thought = "barbara_thought_246"
    barbara "Now, don’t think I missed that you didn’t answer my question –[wait_05] how’s your day going so far?"
    $ current_thought = "barbara_thought_247"
    lloyd neutral "Not as productive as I’d like."
    $ swap_sprites("barbara_thinking")
    barbara "Are you still looking into that Sergei guy from last night?[wait_1] Were you able to attend his act?"
    lloyd neutral "Yes, but..."
    lloyd_thinking thinking "Should I tell Barbara about what happened?[wait_1] Hearing about his death may upset her."
    $ current_thought = "barbara_thought_248"
    lloyd neutral "...there was an incident.[wait_1] Sergei...[wait_05]he was killed."
    $ swap_sprites("barbara_sad")
    barbara "What...?"
    lloyd_narrating neutral "Barbara has been placing glasses into a dishwasher, but upon hearing my words drops the current one."
    lloyd_narrating neutral "It falls into the dishwasher alongside its siblings, causing a clatter but failing to break."
    $ current_thought = "barbara_thought_249"
    barbara "Were you in danger?"
    lloyd neutral "No, I –[wait_05] it happened when he was backstage."
    lloyd neutral "I doubt that the killer even got anywhere near the audience."
    lloyd_thinking thinking "Then again, I did encounter Docherty while I was trying to reach Sergei.[wait_1] Would seeing him fleeing the scene of the crime be enough to put me on his hit-list?"
    $ current_thought = "barbara_thought_250"
    barbara "Do you know what the killer wanted?[wait_1] Or –[wait_05] do you know why Sergei was targeted?"
    barbara "Was it just –[wait_05] do you think that it was random?"
    lloyd neutral "I couldn’t say at this point."
    lloyd_thinking thinking "Maybe if my precognition kicked in and showed me Docherty’s next target..."
    $ current_thought = "barbara_thought_251"
    lloyd neutral "But I possibly heard something that’s relevant.[wait_1] I was able to encounter Sergei before he...[wait_05]before it was all over."
    barbara "Did he identify his killer?"
    if (person_visited("barbara", "a", 0)):
        $ current_thought = "barbara_thought_252"
        lloyd neutral "No, but I know who it was.[wait_1] The man in black."
        lloyd neutral "The same one that I asked you to look into the other day."
        $ swap_sprites("barbara_thinking")
        barbara "Lloyd...[wait_05]did you know that he was going to commit a murder?[wait_1] Is that why you asked me about him?"
        lloyd neutral "I...[wait_05]suspected it."
        lloyd neutral "But I then found out that he –[wait_05] I received information that he couldn’t do it, and I wasn’t sure what would happen.[wait_1] Hence my looking for Sergei."
        $ swap_sprites("barbara_sad")
        $ current_thought = "barbara_thought_253"
        barbara "Lloyd...[wait_05]please be careful."
        lloyd neutral "I will be, Barbara."
    else:
        lloyd neutral "No, he didn’t."
        lloyd_thinking thinking "Should I tell Barbara about Docherty?[wait_1] That I not only know who the killer is, but that I knew who it was before it happened?"
        lloyd_thinking thinking "...No."
        lloyd_thinking thinking "I don’t know what her reaction will be, and I don’t want to involve her in this more than necessary.[wait_1] I’ve confirmed that Docherty is alive and willing to kill; it’s too risky."
    $ current_thought = "barbara_thought_254"
    barbara "What were Sergei’s last words, then?[wait_1] You said that they might be relevant."
    lloyd neutral "He was quite weak.[wait_1] He mistook me for somebody else entirely."
    lloyd neutral "Whoever that person is, I think that they might know what’s going on."
    $ swap_sprites("barbara_thinking")
    barbara "And who was that person?"
    lloyd neutral "“Jack.”"
    barbara "“Jack.”[wait_1] Just that?[wait_1] No surname?"
    lloyd neutral "Just Jack."
    lloyd neutral "His exact words –[wait_05] I won’t forget them in a hurry –[wait_05] were, “Jack, he’s trying to kill all of us.[wait_1] You need to...”"
    barbara "Definitely sounds like this Jack person is the next link in the chain."
    $ current_thought = "barbara_thought_255"
    lloyd neutral "Yes.[wait_1] Do you have any idea who he might be?"
    barbara "What?[wait_1] Me?!"
    lloyd neutral "You were able to find where Sergei was yesterday.[wait_1] I was wondering whether you might have found out about some of his associates in the process."
    barbara "Sorry, Lloyd –[wait_05] it was more luck than anything that had me finding Sergei’s location."
    $ current_thought = "barbara_thought_256"
    barbara "If I’d known this was coming I might have asked about it, but –[wait_05] well, it’s not exactly like any of us can see the future, is it?"
    lloyd neutral "No, of course not."
    $ current_thought = "barbara_thought_257"
    barbara "Jack...[wait_05]Jack...[wait_05]man, that’s one hell of a generic name."
    barbara "I can ask around for you, but you shouldn’t hold your breath waiting."
    lloyd neutral "Understood.[wait_1] Thank you regardless, Barbara."
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_258"
    barbara "No worries.[wait_1] Just make sure that you keep some time free in the future."
    lloyd neutral "Why’s that?"
    barbara "Because you’re going to need to do a hell of a lot of cleaning to pay me back!"
    $ current_thought = "barbara_thought_259"
    lloyd neutral "I suppose that’s only fair.[wait_1] I’ll be leaving now, Barbara."
    barbara "Yeah, I saw that coming.[wait_1] See you, Lloyd."
    lloyd neutral "Farewell, Barbara."
    hide barbara_smiling with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I leave Icarus and confirm that the door is locked behind me."
    lloyd_narrating neutral "It’s time to make my way to the next destination."

    $ visit_person("barbara", "d", 0)
    jump move_location

label barbara_d_4:
    $ scene_setup(0, "Friday", True, len(days["d"][1]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Even though it’s a long distance to travel, there’s enough time in the day for me to travel to Icarus and talk to Barbara."
    lloyd_narrating neutral "Now that Docherty has been stopped I’d like to thank Barbara for her assistance and for giving me support."
    lloyd_narrating neutral "I can also inform her that I don’t need her help any further, something that she’ll surely be relieved to hear."
    lloyd_narrating neutral "Although I’m waiting for the train for a while, and the journey itself will take some time, I’m not feeling upset or impatient."
    lloyd_narrating neutral "The train ride is enjoyable in its own way, helped by the knowledge that I’ll be seeing Barbara at the other end."
    lloyd_thinking thinking "Should I maintain a friendship with Barbara in the future?[wait_1] Continue visiting her bar, and get to know her better?"
    lloyd_narrating neutral "It’s something to think about at another date.[wait_1] For now I’m only thinking about the present."
    scene bar with slow_dissolve
    lloyd_narrating neutral "The bar is probably as comfortable as ever today.[wait_1] The atmosphere feels comfortable, it’s not noticeably unclean, and the temperature is moderate."
    lloyd_narrating neutral "I barely notice any of it, though, as my attention is taken up by Barbara."
    $ rewind_point = "barbara_d_4_rewind"

label barbara_d_4_rewind:
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_260"
    show screen psychic_powers
    lloyd_narrating neutral "There’s a subtle scent in the area, separate to the scent of the bar, which I deduce is perfume that she’s wearing."
    lloyd_narrating neutral "She’s applied a little more makeup than usual today, thankfully in subtle enough quantities that it’s not overwhelming."
    lloyd_narrating neutral "I’m unsure why she’s put in extra effort today, but it does complement her well."
    barbara "Hey, Lloyd![wait_1] How are you doing today?"
    lloyd neutral "Hello, Barbara.[wait_1] I’m doing very well."
    $ current_thought = "barbara_thought_261"
    barbara "Oh yeah?[wait_1] You manage to make a bit of a breakthrough in your investigation stuff?[wait_1] Or you’re just confident that I can give you one?"
    lloyd neutral "The former.[wait_1] As a matter of fact, the case is essentially finished."
    lloyd neutral "I’m meeting with a colleague tonight to discuss how we want to wrap things up and create a story about it."
    barbara "Wow, really?[wait_1] Congratulations, that’s great to hear!"
    if (person_visited("barbara", "d", 0)):
        $ current_thought = "barbara_thought_262"
        barbara "I guess you found out what you needed to about that Jack guy?"
        lloyd neutral "Not exactly, but the core of the case has resolved itself."
    else:
        lloyd neutral "Thank you."
    $ current_thought = "barbara_thought_263"
    lloyd neutral "I trust you understand what this all means?"
    $ swap_sprites("barbara_thinking")
    barbara "Um, not exactly."
    $ current_thought = "barbara_thought_264"
    lloyd neutral "It’s good news for you: from here I won’t need your assistance any further.[wait_1] You can work your duties at the bar on your own time, without having it drained by my requests."
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_265"
    barbara "Aww, c’mon, Lloyd![wait_1] It wasn’t that bad –[wait_05] I’ve been happy to help you out!"
    barbara "And even if you’re not going to be asking me for stuff any more, you’re still going to come by in the future, right?"
    barbara "What are your plans from here?[wait_1] What’s up next?"
    $ current_thought = "barbara_thought_266"
    lloyd neutral "I’m not entirely sure, to be honest.[wait_1] I suppose that working my plans out is the next step."
    lloyd_thinking thinking "A lot of it will depend upon what happens with Eddie.[wait_1] I should be able to talk to him tonight and find out what his intentions are."
    lloyd_thinking thinking "Ideally I’d like to work with him to write a story about Docherty.[wait_1] Between what I know about the investigation and his journalistic contacts, that should be enough leverage to get me some work."
    lloyd_thinking thinking "We will need to dig deeper into the story.[wait_1] We don’t know what Docherty’s motivations were, or why he was reported killed in prison."
    lloyd_thinking thinking "Those answers will come later, though."
    $ current_thought = "barbara_thought_267"
    barbara "Well, if you want to nurse a drink while you do work it out, feel free to let me know, Lloyd![wait_1] I’m more than happy to help you out in that area."
    $ current_thought = "barbara_thought_268"
    lloyd neutral "Why not?[wait_1] What would you recommend, Barbara?"
    barbara "Wait, what?[wait_1] Did I hear you right?[wait_1] You’re actually ordering a drink?"
    $ current_thought = "barbara_thought_269"
    lloyd neutral "I am in a bar, aren’t I?"
    barbara "Not just {i}a{/i} bar –[wait_05] the best damn bar in the entire city!"
    barbara "You just didn’t seem that interested previously, so I thought you were a lost cause."
    $ current_thought = "barbara_thought_270"
    lloyd neutral "I’m not a heavy drinker, but that doesn’t mean I never partake."
    barbara "Would have been nice to know that earlier in the week!" 
    barbara "Anyway, you wanted a recommendation, you said?[wait_1] What are you in the mood for –[wait_05] a craft beer?[wait_1] A spirit?[wait_1] A cocktail?"
    lloyd neutral "I wouldn’t disagree with a cocktail.[wait_1] I’m technically celebrating completing my investigation."
    $ current_thought = "barbara_thought_271"
    barbara "Oh, really?[wait_1] I would have guessed you were more a drinker of spirits."
    barbara "You know, raising that camera of yours and taking some sort of moody, shadowy shot, then pausing to have a swig of something dark and bitter."
    barbara "“Maybe I lie from time to time, but my camera never does.[wait_1] Together, we solve the cases that no one else will touch.”"
    $ current_thought = "barbara_thought_272"
    lloyd neutral "What makes you think that I lie?"
    barbara "Oh, nothing –[wait_05] I was just saying it for the line.[wait_1] It feels fitting with the spirit."
    lloyd neutral "I think that you’ve been reading too many crime novels." 
    $ current_thought = "barbara_thought_273"
    lloyd neutral "But no, I’m not a fan of spirits.[wait_1] I’ve found that either the mixer overwhelms them, or they’re absurdly strong to combat the mixer."
    barbara "That’s not the case when I make ‘em, but there’s no need to justify yourself."
    barbara "That reminds me, actually –[wait_05] I had the weirdest thing happen the other night."
    $ current_thought = "barbara_thought_274"
    lloyd neutral "Relating to spirits?"
    $ swap_sprites("barbara_thinking")
    barbara "Yeah.[wait_1] This guy came in, chatted to me for a little bit, then asked if he could have a free drink since he was a reviewer."
    barbara "He wanted a whiskey."
    lloyd neutral "What’s so strange about that?"
    barbara "It was only when he claimed that he was a reviewer that I realised –[wait_05] he was drunk off his ass!"
    barbara "He could barely stand straight, and all of his words were slurred.[wait_1] I’m a little ashamed of myself for not picking it up earlier, to be honest."
    lloyd_thinking thinking "Something about this story...why do I get a sense of {i}déjà vu{/i}?"
    $ current_thought = "barbara_thought_275"
    lloyd neutral "At least you realised before you poured him a drink."
    $ swap_sprites("barbara_smiling")
    barbara "Yeah, that’s true."
    $ current_thought = "barbara_thought_276"
    barbara "Anyway, sorry –[wait_05] I’m supposed to be making you a cocktail, aren’t I?[wait_1] Give me a few."
    lloyd neutral "You’re not going to ask what flavour I want?"
    lloyd_narrating neutral "She winks at me."
    barbara "Trust me."
    lloyd_narrating neutral "Barbara presses a few buttons on a nearby machine, creating a horrible grinding noise."
    lloyd_narrating neutral "She then picks up a bottle of dark liquid and pours some into a shaker, followed by a clear liquid."
    lloyd_narrating neutral "By the time she’s finished there, the machine is dispensing another dark liquid, which she puts into the shaker."
    # SFX - cocktail shaking
    lloyd_narrating neutral "Once she’s finished shaking it, she pours it into a martini glass."
    lloyd_narrating neutral "The cocktail is a heavy dark brown, but topped with a light foam."
    $ current_thought = "barbara_thought_277"
    barbara "Alright, let me know what you think of that."
    lloyd_narrating neutral "I have a sip."
    $ current_thought = "barbara_thought_278"
    lloyd neutral "This is good, Barbara.[wait_1] I didn’t realise that cocktails could have a coffee flavour."
    barbara "Never heard of an espresso martini?[wait_1] Wow, you really don’t drink a lot."
    $ current_thought = "barbara_thought_279"
    barbara "This was my go-to drink in high school.[wait_1] Bit difficult to take to parties, granted, but I made do with a bottle of premix."
    lloyd_narrating neutral "I drink some more of the cocktail, licking the foam off my lips once I’m done."
    lloyd_narrating neutral "The bitterness of the coffee is offset by the sweetness of one of its other ingredients."
    lloyd neutral "I suppose you were drinking before most of your friends?"
    barbara "Well...[wait_05]yeah.[wait_1] It kind of comes with the territory."
    barbara "Mum said that she was fine with me drinking alcohol once I was a teenager –[wait_05] she knew it was bound to happen regardless –[wait_05] so long as I didn’t get drunk."
    barbara "I did, of course –[wait_05] I was a petty teenager who thought that she was too cool to obey her parents –[wait_05] but I learned to be responsible much sooner than pretty much everybody I knew."
    lloyd_narrating neutral "The one problem with the cocktail is that the glass it’s served in isn’t particularly big.[wait_1] I’ve already finished most of what Barbara’s served me."
    $ current_thought = "barbara_thought_280"
    barbara "It also helps that I developed a pretty strong stomach for alcohol pretty quickly."
    barbara "It doesn’t really come up these days, but if I need to, I can drink pretty much anyone under the table.[wait_1] I’ve also got a nice party trick where I down a pint in twelve seconds."
    lloyd neutral "I’d normally be wondering why you want to drink something that fast, but after this cocktail, I can somewhat see the appeal.[wait_1] That was delicious, Barbara."
    $ current_thought = "barbara_thought_281"
    lloyd_narrating neutral "I take out my card to pay her and she shakes her head."
    barbara "It’s on the house."
    $ current_thought = "barbara_thought_282"
    lloyd neutral "After your assistance?[wait_1] I insist."
    lloyd_narrating neutral "Barbara hesitates for a few seconds before retrieving the machine for payment.[wait_1] I tap my card and pay for the drink."
    lloyd_narrating neutral "The price seems too low by my understanding, but I trust Barbara to know what she’s doing."
    $ current_thought = "barbara_thought_283"
    lloyd neutral "I’m going to head off now, Barbara.[wait_1] Thank you once again for the drink, and for your help."
    barbara "Yeah.[wait_1] Um, Lloyd..."
    lloyd neutral "Yes?"
    barbara "Not that it’d be as good as what I make, but if you enjoyed that espresso martini...[wait_05]would you want to go out for a drink some time?"
    barbara "Just you and me, together."
    $ current_thought = "barbara_thought_284"
    lloyd neutral "Certainly.[wait_1] That sounds good."
    lloyd_narrating neutral "Barbara giggles a little, then stifles it.[wait_1] She looks a little embarrassed."
    barbara "Alright, well...[wait_05]here’s my number.[wait_1] Let me know when works for you and I’ll clear up my schedule here."
    lloyd neutral "Sounds like a plan, Barbara.[wait_1] I’ll talk to you soon."
    barbara "Great.[wait_1] See you!"
    lloyd neutral "Goodbye."
    hide barbara_smiling with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I didn’t expect that to be the outcome when I came to Icarus today, but I’m not complaining about it."
    lloyd_narrating neutral "I exit the bar and make my way to my next destination."

    $ visit_person("barbara", "d", 1)
    jump move_location

label barbara_e_4:
    $ scene_setup(0, "Friday", True, len(days["e"][0]) + 1, 4, True, True)
    scene bar with slow_dissolve
    jack_possessing_thinking angry "Man...[wait_05]it took me absolutely forever to get here.[wait_1] Why does Lloyd have to live so far away from this bar?"
    jack_possessing_thinking angry "Dunno if I’ll want to keep coming here all that often once I’m properly living his life.[wait_1] The only reason I was willing to make the trip today is ‘cos I know I can get a shittonne of drinks for free."
    $ rewind_point = "barbara_e_4_rewind"
    
label barbara_e_4_rewind:
    $ swap_sprites("barbara_smiling")
    $ current_thought = "barbara_thought_285"
    show screen psychic_powers
    bartender "Hey, Lloyd![wait_1] Glad to see you again today!"
    jack_possessing_thinking smug "She’s so damn gullible.[wait_1] This won’t be any trouble at all."
    $ current_thought = "barbara_thought_286"
    jack_possessing worried "Hey, uh...[wait_05]you.[wait_1] How’s it going?"
    bartender "Not too bad![wait_1] Had a pretty good turnout last night, but since we’ve come to the end of the week tonight should be even better."
    bartender "What’s new with you?[wait_1] I see you’ve dyed that streak into your hair."
    jack_possessing_thinking worried "It’s not dye.[wait_1] The lock just turned completely white, just like back when I first got my powers."
    jack_possessing_thinking smug "Dunno what it means, but it’s prolly a sign of how much more psychic power I have than Lloyd."
    $ current_thought = "barbara_thought_287"
    jack_possessing smug "Yeah, you know, I just thought that it was time I changed up my look a bit.[wait_1] Gotta make the image match the man, y’know?"
    bartender "What are you talking about, Lloyd?[wait_1] You already looked great!"
    $ current_thought = "barbara_thought_288"
    $ pause_for_mind_read()
    jack_possessing smug "Well, yeah, I know that.[wait_1] But I wanna up my game a bit and really feel more like myself."
    $ current_thought = "barbara_thought_289"
    jack_possessing smug "Don’t be surprised if you see a whole new side of me in the next few days, uh...[wait_05]bartender."
    $ swap_sprites("barbara_thinking")
    bartender "Did you hit your head or something?[wait_1] You can call me by my name, Lloyd."
    $ current_thought = "barbara_thought_290"
    jack_possessing smug "Yeah, obviously I know that![wait_1] But I, uh –[wait_05] just wanted to show the proper respect and stuff.[wait_1] You’re in a noble profession."
    $ swap_sprites("barbara_smiling")
    bartender "Well, it’s nice to see somebody realising how vital my duties are![wait_1] Speaking of –[wait_05] what can I help you with today?"
    if (person_visited("barbara", "d", 0)):
        $ current_thought = "barbara_thought_291"
        bartender "I wasn’t able to find out about that Jack guy you were asking about, but –"
        $ current_thought = "barbara_thought_292"
        jack_possessing smug "Nah, don’t worry about looking into him.[wait_1] I mean, he’s probably someone that’s really busy, or really smart, or something like that."
    else:
        $ current_thought = "barbara_thought_293"
        bartender "You were able to find Sergei Maskelyne without issue, yeah?"
        jack_possessing smug "Yeah, yeah, of course![wait_1] Everything went fine, it was good to catch up with him."
        jack_possessing_thinking worried "Who the fuck is Sergei Maskaline?"
    $ current_thought = "barbara_thought_294"
    jack_possessing smug "What I really want your help with is kinda different, but it oughta be perfect for you.[wait_1] What I want is a drink."
    $ swap_sprites("barbara_thinking")
    bartender "Really?[wait_1] You don’t need any information from me?"
    bartender "I thought you still were doing a bit of an investigation."
    jack_possessing smug "Oh, that silly thing?[wait_1] Nah, all sorted, no big deal."
    jack_possessing_thinking worried "I’ll deal with Killian later.[wait_1] But why shouldn’t I be allowed to have a nice cold drink beforehand?"
    jack_possessing smug "I don’t have anything else I need to do for it –[wait_05] but I do need a drink."
    $ current_thought = "barbara_thought_295"
    $ swap_sprites("barbara_smiling")
    bartender "Well, glad to hear that you’ve dealt with it; the impression I got from you was certainly that it was important."
    bartender "Can you tell me more about it?"
    jack_possessing_thinking angry "Why isn’t she getting me a damn drink?"
    jack_possessing smug "Yeah, of course.[wait_1] It wasn’t anything big, though –[wait_05] just some stuff to do with all my photographing."
    $ current_thought = "barbara_thought_296"
    bartender "Don’t you mean photography?"
    jack_possessing smug "Hey, I don’t tell you how to pour drinks, do I?[wait_1] Speaking of..."
    $ current_thought = "barbara_thought_297"
    bartender "Oh, sorry –[wait_05] I got a bit distracted, didn’t I?[wait_1] What are you in the mood for, Lloyd?"
    bartender "A craft beer?[wait_1] A spirit?[wait_1] A cocktail?"
    $ current_thought = "barbara_thought_298"
    jack_possessing smug "A whiskey’d be perfect."
    bartender "Sure, give me half a minute."
    jack_possessing_thinking smug "I’ll drink this one after she’s done pouring, then wipe her memory of it.[wait_1] Rinse and repeat, baby."
    $ current_thought = "barbara_thought_299"
    $ rewind_point = "barbara_e_4_block_rewind"
    bartender "Here you go.[wait_1] Tell me what you think of it."
    $ current_thought = "barbara_thought_300"
    jack_possessing angry "I’ll tell you right now –[wait_05] I saw how much whiskey you put into it.[wait_1] Would it have killed you to put in a bit more than that?"
    $ swap_sprites("barbara_angry")
    barbara "What was that about not telling me how to pour drinks?"
    jack_possessing smug "Hey, just tryin’ to help.[wait_1] I’m sure it tastes fine."
    jack_possessing_thinking angry "Just like the other night.[wait_1] Definitely watered down."
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_301"
    bartender "You know, I had the weirdest thing happen the other night with some whiskey."
    jack_possessing smug "Yeah?"
    jack_possessing_thinking angry "Like I give a shit.[wait_1] Why are you telling me this?"
    bartender "It was a pretty quiet night –[wait_05] Mondays usually are –[wait_05] when this guy came in."
    jack_possessing_thinking smug "Oh, right.[wait_1] Heh, she’ll never guess the reason behind this."
    bartender "He chatted to me for a little bit, then asked if he could have a free drink since he was a reviewer.[wait_1] He wanted a whiskey, same as you’re drinking now."
    $ current_thought = "barbara_thought_302"
    jack_possessing smug "You ask me, that sounds like a pretty good deal you’d be getting.[wait_1] A reviewer like that’d really be able to put this place on the map."
    bartender "That’s what I thought, too."
    bartender "But the weird thing is that –[wait_05] I was going to pour him a drink and see what he thought of it.[wait_1] I had no qualms with it."
    bartender "But then I realised –[wait_05] he was completely drunk off his ass![wait_1] I’m amazed that I hadn’t realised it earlier, actually."
    jack_possessing smug "You say that now, but you probably misread the situation.[wait_1] I bet if you’d just given him the drink it would have been fine."
    jack_possessing smug "What’s the worst that could have happened, anyway?"
    $ swap_sprites("barbara_angry")
    bartender "For a start, he’d be getting alcohol that he hadn’t earned."
    $ current_thought = "barbara_thought_303"
    jack_possessing angry "Oh, what?[wait_1] He’s drunk, so that means he can’t be a reviewer?"
    jack_possessing angry "You’re just being prejudiced."
    bartender "I think I’m pretty happy with my decision, Lloyd.[wait_1] If he does write reviews, he’s pretty damn unprofessional, and I wouldn’t want him writing about my bar."
    bartender "Believe me, if you’d seen this guy you also wouldn’t have wanted me to serve him."
    jack_possessing_thinking angry "I wasn’t even that drunk.[wait_1] It’s pretty much impossible to have booze affect you when it’s this watered down."
    $ swap_sprites("barbara_thinking")
    $ current_thought = "barbara_thought_304"
    bartender "Come to think of it...[wait_05]I could always show you the footage of that night.[wait_1] Then you’d understand."
    jack_possessing worried "Show me the what?!"
    bartender "The security footage.[wait_1] I usually review it towards the end of the week, but I guess I forgot to do it last night."
    jack_possessing_thinking worried "I was caught on camera?[wait_1] ...Shit, this isn’t any good."
    jack_possessing_thinking worried "I’d better finish this drink then get out of here."
    jack_possessing_thinking worried "My powers still aren’t as powerful as when they were in my body –[wait_05] I don’t know if I could trick her into wiping the footage, either."
    $ current_thought = "barbara_thought_305"
    bartender "Come to think of it...[wait_05]the guy that night had a white streak in his hair, too.[wait_1] Just like yours..."
    $ current_thought = "barbara_thought_306"
    jack_possessing worried "Funny coincidence, huh?[wait_1] Anyway, I’d better get going –[wait_05] I’ve got places to be and those photos won’t take themselves."
    bartender "Well...[wait_05]if you insist, but you still haven’t paid for the drink.[wait_1] Could you –"
    $ current_thought = "barbara_thought_307"
    jack_possessing worried "Put it on my tab.[wait_1] Bye!"
    hide barbara_thinking with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    jack_possessing_thinking worried "Just got out of there in time.[wait_1] I’ll have to go back later when my powers are strong enough and see what she thinks...[wait_05]might be able to sort it all out."
    jack_possessing_thinking smug "But for now I’ve got elsewhere to be."

    $ visit_person("barbara", "e", 0)
    $ update_timeline_booleans("e", 4, len(days["e"][0]), ["barbara_sympathetic"])
    jump move_location

label barbara_e_4_block_rewind:
    jack_possessing_thinking "Better not do that yet...[wait_05]I haven't finished the drink yet."
    show screen psychic_powers
    return