label eddie_investigation:
    $ play_music("eddie")
    $ current_thought_block = "mind_read_eddie"
    if (branch == "a" and day == 1):
        jump eddie_a_1
    elif (branch == "a" and day == 2):
        jump eddie_a_2
    elif (branch == "a" and day == 3):
        jump eddie_a_3
    elif (branch == "a" and day == 4):
        jump eddie_a_b_4
    elif (branch == "b"):
        jump eddie_a_b_4
    elif (branch == "c" and day == 2):
        jump eddie_c_2
    elif (branch == "c" and day == 3):
        jump eddie_c_3
    elif (branch == "c" and day == 4):
        jump eddie_c_4
    elif (branch == "d" and day == 3):
        jump eddie_d_3
    elif (branch == "d" and day == 4):
        jump branch_d_4_4
    elif (branch == "e"):
        jump eddie_e_4
    
    jump move_location

label eddie_a_1:
    $ scene_setup(0, "Tuesday", True, len(days["a"][0]) + 1, 4, True, True)
    scene black_bg with quick_dissolve
    lloyd_narrating neutral "I travel eastwards for a quarter of an hour with mixed feelings in my stomach throughout the duration of the journey."
    lloyd_narrating neutral "Of all the places to visit today this is both the one I’m most excited for, but also looking forward to the least."
    lloyd_narrating neutral "It’s been several weeks since I was inside the office of a newspaper, and it’s sure to stir up some bittersweet emotions within me."
    # SFX: Camera shutter
    lloyd_narrating neutral "I take a photo of the building once I’m standing outside it."
    lloyd_narrating neutral "It’s nothing particularly impressive – a skyscraper similar to those in the blocks surrounding it, the large sign out front the only thing that indicates anything special about it – but it feels like an appropriate homage to pay before entering."
    lloyd_narrating neutral "I enter one of the revolving doors and already feel like I’m home."
    lloyd_narrating neutral "I’ve already called ahead and arranged to speak with somebody about a story I’ve got."
    lloyd_narrating neutral "The meeting will be a balancing act on razor’s edge."
    lloyd_narrating neutral "Too much information about the man in black and his future plans will get me directed to the police, or dismissed as a crackpot trying to get his name in the news."
    lloyd_narrating neutral "Too little information, and the story won’t have enough juice to entice the reporter."
    scene office_interview_room with slow_dissolve
    lloyd_narrating neutral "The receptionist directs me to one of the many rooms for conducting interviews, telling me that I shouldn’t have to wait long."
    lloyd_narrating neutral "Several minutes pass before the door opens."
    $ rewind_point = "eddie_a_1_rewind"

label eddie_a_1_rewind:
    $ swap_sprites("eddie_smiling")
    $ current_thought = "eddie_thought_01"
    show screen psychic_powers
    employee "Sorry for the wait –[wait_05] I had to edit some –"
    $ swap_sprites("eddie_angry")
    $ current_thought = "eddie_thought_02"
    employee "Wait...[wait_05]Lloyd fucking Chen?![wait_1] You?!"
    if (check_boolean("eddie_name_learned")):
        menu:
            "I don't believe we've met":
                jump eddie_unrecognised
            "You're Eddie Thompson":
                jump eddie_recognised
    else:
        jump eddie_unrecognised

    jump move_location

label eddie_unrecognised:
    lloyd_narrating neutral "The recognition is a surprise."
    lloyd_narrating neutral "This man’s face is a complete mystery to me.[wait_1] If we’ve crossed paths before, I don’t recall when."
    $ current_thought = "eddie_thought_03"
    lloyd friendly "I don’t believe we’ve met.[wait_1] Can I ask how you know me?"
    lloyd_narrating neutral "The man has a camera on him – it’s possible that he’s familiar with my work."
    lloyd_narrating neutral "I didn’t realise that I had enough of a reputation in the industry, though."
    employee "...You’re fucking joking, right?"
    $ current_thought = "eddie_thought_04"
    lloyd friendly "I didn’t realise that my reputation preceded me.[wait_1] May I get your name?"
    employee "Take a guess."
    lloyd_thinking neutral "Is he also someone that I’m supposed to know by reputation?"
    $ current_thought = "eddie_thought_05"
    lloyd friendly "I honestly couldn’t say."
    $ current_thought = "eddie_thought_06"
    employee "You really don’t fucking remember?"
    employee "Multiple years, repeatedly screwing me over, and I’m just a footnote to you."
    employee "The surprising thing is that I can be surprised by the way you act."
    lloyd_thinking neutral "Screwing him over?[wait_1] That can’t be right."
    lloyd_thinking neutral "But I’m not here to settle an old debt.[wait_1] I need to try and calm him down a bit and focus on my goal."
    $ current_thought = "eddie_thought_07"
    lloyd friendly "I don’t recall what you’re talking about, but I’ve come here for a reason.[wait_1] I –"
    $ current_thought = "eddie_thought_08"
    employee "Yeah, good point – why don’t you tell me why you’ve organised this little meeting with me?"
    $ current_thought = "eddie_thought_09"
    lloyd_narrating neutral "I do as he asks, describing the man in black and that he’s a dangerous individual."
    lloyd_narrating neutral "As far as this man knows I’ve heard all of this from a reliable source who’s too afraid to identify themselves."
    lloyd_narrating neutral "Eventually I finish explaining what I can.[wait_1] I’ve provided the bait, now he just has to bite."
    $ current_thought = "eddie_thought_10"
    employee "Cool story.[wait_1] I don’t care."
    $ current_thought = "eddie_thought_11"
    lloyd neutral "What?[wait_1] But surely you –"
    employee "Look, I know that for someone in your position, this must seem like big news, but for someone like me, with an actual job?"
    employee "I’ve got real stories to follow.[wait_1] And I have actual deadlines so –[wait_05] see ya."
    lloyd_narrating neutral "The man stands up and begins leaving.[wait_1] I’m trying to work out what to say that will make him stay when he clears his throat."
    $ current_thought = "eddie_thought_12"
    employee "Oh, and by the way, Chen:[wait_05] I know you won’t bother to look it up, or try to remember, so out of the kindness of my heart –[wait_05] Eddie Thompson."
    $ add_boolean("eddie_name_learned")
    eddie "I also worked at {i}The Brief{/i}.[wait_1] Dick."
    lloyd_narrating neutral "With that connection made, I vaguely recall a coworker who looked like him."
    lloyd_narrating neutral "I can’t think of what our relationship was like or even what his personality was."
    lloyd_narrating neutral "But now’s not the time for that.[wait_1] Eddie is leaving the room and if I want to act, now’s the time."
    menu:
        "Please reconsider":
            $ current_thought = "eddie_thought_13"
            lloyd neutral "Eddie, I’m sorry if I hurt you in the past, but please reconsider."
            lloyd neutral "I’d really like your help with this."
            eddie "Yeah, well I really wanted someone who didn’t fuck me over all the time in the past, so consider this to be me repaying the favour."
        "What are your intentions?" (locked=not check_boolean("eddie_pretend_indifference"), message="You have not read the related thought"):
            lloyd_thinking neutral "Eddie thought to himself that he’s only pretending not to care about the story."
            lloyd_thinking neutral "So what’s he actually going to do with the information I gave him?"
            $ current_thought = "eddie_thought_14"
            lloyd neutral "What are your intentions, Eddie?[wait_1] Are you planning to follow the story?"
            eddie "None of your business, Chen."
    hide screen psychic_powers
    hide eddie_angry with quick_dissolve
    lloyd_narrating neutral "Eddie leaves the room and closes the door behind him."
    lloyd_narrating neutral "I want to go after him but the moment has passed.[wait_1] For now I’ll have to leave."
    lloyd_thinking neutral "If I come back another day, he might be in a better mood.[wait_1] For now I’d better keep moving."
    
    $ visit_person("eddie", "a", 0)
    $ update_timeline_booleans("a", 1, len(days["a"][0]), ["eddie_pretend_indifference", "eddie_name_learned", "eddie_investigates_docherty"])
    jump move_location

label eddie_recognised:
    lloyd_thinking neutral "I know who he is this time.[wait_1] If I act friendly to him I can gain his trust and make him believe me."
    $ current_thought = "eddie_thought_15"
    lloyd friendly "Eddie?[wait_1] Eddie Thompson?![wait_1] From back at {i}The Brief{/i}?!"
    $ current_thought = "eddie_thought_16"
    eddie "You don’t have to act like you’ve ever considered me a friend, Chen.[wait_1] In fact, I’d rather you just act like your natural self."
    lloyd_thinking neutral "That didn’t work as well as I hoped it would.[wait_1] But I have to stick with it."
    $ current_thought = "eddie_thought_17"
    lloyd friendly "Hey, now, Eddie – that’s not fair.[wait_1] We had plenty of great times at {i}The Brief{/i}, didn’t we?"
    eddie "Oh, sure, there were plenty of great times."
    eddie "At least, for you there might have been.[wait_1] But for me?"
    eddie "There’s a reason that I left for greener pastures – for somewhere that I wouldn’t be repeatedly screwed over."
    $ current_thought = "eddie_thought_18"
    lloyd friendly "Well, that’s –"
    $ swap_sprites("eddie_arrogant")
    $ current_thought = "eddie_thought_19"
    eddie "But enough about my kick-ass job –[wait_05] how about you?[wait_1] What are you up to now?"
    eddie "Oh, that’s right –[wait_05] didn’t I hear something about you getting fired?"
    eddie "Something about how you haven’t gotten any work in months?"
    lloyd neutral "..."
    eddie "Word travels, Chen.[wait_1] And now that the tables have turned, you’ve come crawling to me."
    eddie "Isn’t that right?"
    $ current_thought = "eddie_thought_20"
    lloyd neutral "I didn’t know that you were here, Eddie.[wait_1] Or that you would be assigned to talk to me."
    lloyd_thinking neutral "Or who you were."
    $ current_thought = "eddie_thought_21"
    $ swap_sprites("eddie_angry")
    eddie "...Fine.[wait_1] What have you got?"
    $ current_thought = "eddie_thought_22"
    lloyd_narrating neutral "I tell him that I’ve got a source who believes there’s a killer in the city.[wait_1] I tell him that they’ve already killed at least once."
    lloyd_narrating neutral "I tell him that it’s the sort of story the public love – bloody murders, a compelling mystery, a deadly villain."
    lloyd_narrating neutral "I explain all about the man in black and how if he can be found before he kills again, not only will lives have been saved, but the story will be an exclusive scoop."
    $ current_thought = "eddie_thought_23"
    eddie "...I dunno."
    eddie "Can I talk to your source on this?[wait_1] It’s pretty vague at this point – I need something with a few less unknowns."
    $ current_thought = "eddie_thought_24"
    lloyd neutral "My source is...[wait_05]they’re uncomfortable meeting with anyone.[wait_1] They’re worried that their life is in danger."
    $ current_thought = "eddie_thought_25"
    eddie "And yet they met with you."
    $ current_thought = "eddie_thought_26"
    lloyd neutral "They had to tell someone.[wait_1] Will you look into the story or not?"
    lloyd_narrating neutral "Eddie thinks over it for a few moments.[wait_1] Despite my best efforts he hasn’t fully swallowed the bait."
    lloyd_narrating neutral "I’m starting to think that this might be going nowhere when he nods slowly."
    $ current_thought = "eddie_thought_27"
    eddie "Alright, I can do a little bit of research into this – trying to find out any details of this guy wearing black."
    eddie "Can you come back later tonight?"
    $ current_thought = "eddie_thought_28"
    lloyd neutral "Maybe.[wait_1] My schedule is erratic at the moment."
    $ current_thought = "eddie_thought_29"
    eddie "I guess when you don’t have a job, you can afford to just laze around and do whatever you want, whenever you want."
    lloyd_narrating neutral "Eddie checks the notes that he’s been taking and stands up from the table."
    lloyd_narrating neutral "He doesn’t look any more cheerful than when he first recognised me, but at least he’s on my side."
    $ current_thought = "eddie_thought_30"
    eddie "If you can’t make it, come by tomorrow, or another day.[wait_1] I’ll let you know what I’ve got."
    lloyd neutral "Understood.[wait_1] Thank you, Eddie."
    $ current_thought = "eddie_thought_18"
    eddie "Oh, and Lloyd?"
    lloyd neutral "Yes?"
    eddie "This story had better be fuckin’ worth my time."
    hide eddie_angry with quick_dissolve
    hide screen psychic_powers
    lloyd_narrating neutral "With those words of wisdom he leaves the room."
    lloyd_narrating neutral "I have no more reason to stay in this building and exit it."
    scene black_bg with slow_dissolve
    lloyd_thinking neutral "Eddie’s contacts will hopefully be far-reaching, and able to find out information on the man in black."
    lloyd_thinking neutral "But he made it clear that he’s not happy to work with me."
    lloyd_thinking neutral "I can return here later, but will he tell me anything that I couldn’t discover on my own?"

    $ add_boolean("eddie_investigates_docherty")
    $ visit_person("eddie", "a", 0)
    $ update_timeline_booleans("a", 1, len(days["a"][0]), ["eddie_pretend_indifference", "eddie_name_learned", "eddie_investigates_docherty"])
    jump move_location

label eddie_a_2:
    $ scene_setup(0, "Wednesday", True, len(days["a"][1]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Everything from last night is a blank."
    lloyd_narrating neutral "I have no memory of waking up from my sleep."
    lloyd_narrating neutral "I have no memory of deciding to visit the bar, Icarus, nor of travelling there."
    lloyd_narrating neutral "I have no memory of how my powers backfired or malfunctioned, leaving me with a giant blank spot in my evening."
    lloyd_narrating neutral "But I may be able to fix it.[wait_1] If there was any notable news which would have inspired me to travel to the bar, I would trust a newspaper to know it."
    lloyd_narrating neutral "Was something supposed to happen there later in the night and I left too early?"
    lloyd_narrating neutral "Was the man in black caught and I decided to visit a bar and celebrate?"
    lloyd_narrating neutral "Whatever the reason, I’ll trust them to discern it."
    lloyd_narrating neutral "I head eastwards, the direction of the newspaper."
    lloyd_narrating neutral "It’s overcast and windy today, and I find myself repeatedly looking up at the sky to see whether it’s started raining."
    lloyd_narrating neutral "I can put my camera in a waterproof bag if I need, but I’d feel more comfortable if it didn’t rain at all."
    lloyd_narrating neutral "The weather seems stable for now but that doesn’t mean that I trust it."
    lloyd_narrating neutral "I make it into the skyscraper which hosts the newspaper office without my camera suffering any damage."
    if (person_visited("eddie", "a", 0)):
        lloyd_narrating neutral "I speak to a receptionist on the ground floor about why I’m here."
        lloyd_narrating neutral "I lie today, saying that I’ve got a follow-up interview with Eddie."
        lloyd_narrating neutral "I’m trusting that he’ll be angry enough to see what’s going on, giving me the opportunity to talk to him."
    else:
        lloyd_narrating neutral "I speak to a receptionist on the ground floor, keeping things simple by saying that I’d like to speak to a reporter about a story that I have."
        lloyd_narrating neutral "It takes some cajoling but I’m eventually directed to an interview room and told to wait."
    
    scene office_interview_room with slow_dissolve
    lloyd_narrating neutral "The sight of the office through the glass doors is welcoming.[wait_1] Nothing looks overly restrictive or alien to me."
    lloyd_narrating neutral "I can see somebody browsing a gallery of photos from where I am, and a stab of jealousy runs through me."
    lloyd_narrating neutral "I would be quite comfortable if I were hired by this newspaper."
    lloyd_narrating neutral "I haven’t been in the room for very long before the door opens."
    $ rewind_point = "eddie_a_2_rewind"

label eddie_a_2_rewind:
    if (person_visited("eddie", "a", 0)):
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_31"
        show screen psychic_powers
        lloyd_narrating neutral "Eddie’s the person who steps through it, of course.[wait_1] He looks exactly as I anticipated: angry."
        if (check_boolean("eddie_investigates_docherty")):
            eddie "You’ve got ten seconds to explain why you didn’t show up last night, apologise for wasting my time, and then fuck off outta here, Chen."
            eddie "I mean it."
            $ current_thought = "eddie_thought_32"
            lloyd neutral "I would have come if I could have, Eddie.[wait_1] But there were other matters which took priority."
            eddie "“Other matters”?"
            $ current_thought = "eddie_thought_33"
            lloyd neutral "I had some other promising leads, and I needed to follow them up."
            lloyd_narrating neutral "Eddie slams a fist onto the table.[wait_1] I’m certain that he’s imagining it hitting my face."
            eddie "You had other leads?[wait_1] You got me running errands for you, then decided that somebody else was more important?"
            eddie "Why did I even bother?"
            $ current_thought = "eddie_thought_34"
            lloyd neutral "Does this mean that you were able to find anything about the man in black?"
            eddie "After the shitty description you gave me?[wait_1] Of course not."
            eddie "But we’re not here to talk about why you sent me on a wild goose chase yesterday."
            $ current_thought = "eddie_thought_35"
        eddie "Why the hell did you say you had an interview with me?[wait_1] I’ve got enough real work to do without wasting my time with you."
    else:
        $ swap_sprites("eddie_smiling")
        $ current_thought = "eddie_thought_36"
        show screen psychic_powers
        lloyd_narrating neutral "A man wearing a cheap suit enters the room.[wait_1] I try to discern what the brand of camera he’s using is."
        lloyd_narrating neutral "Once I recognise it I have to hold back a judgemental click of the tongue."
        lloyd_narrating neutral "COEUS may make affordable cameras, but the features they offer are inferior to most of their competitors."
        $ current_thought = "eddie_thought_37"
        lloyd_narrating neutral "The man’s smile falls as he takes me in."
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_38"
        employee "Lloyd Chen?![wait_1] What the hell are you doing here?"
        lloyd neutral "I’m sorry, you must have me mistaken for somebody else.[wait_1] I don’t believe that we’ve met."
        $ current_thought = "eddie_thought_39"
        lloyd_narrating neutral "A vein throbs in his temple.[wait_1] I hear a knuckle crack as he clenches his fist tighter."
        employee "Are you fucking kidding me?[wait_1] You don’t remember me?"
        employee "Fuck, I knew that you didn’t give a shit about anybody but yourself, but I thought you at least deigned to remember the names of people around you."
        employee "But I guess you’re just too damn good for the rest of us, huh?"
        lloyd_narrating neutral "My mind races, trying to recall when I’ve seen this man before.[wait_1] I take a stab in the dark."
        $ current_thought = "eddie_thought_40"
        lloyd neutral "I do remember you.[wait_1] We both worked at {i}The Brief{/i}."
        employee "And my name is?"
        lloyd thinking "It’s...[wait_1]"
        $ current_thought = "eddie_thought_41"
        employee "Eddie Thompson.[wait_1] I’d tell you to remember it this time, but I already know that you won’t."
        lloyd_narrating neutral "He sighs and takes a seat."
        eddie "I’m already here, so you might as well get talking."
        eddie "What’s this important story that you have for me?"
    $ current_thought = "eddie_thought_42"
    lloyd neutral "I’m hoping that you can give me some ideas about what I was up to last night."
    $ swap_sprites("eddie_unimpressed")
    eddie "The hell do you mean by that?[wait_1] If you can’t keep track of how you spend your evenings, that’s your problem."
    $ current_thought = "eddie_thought_43"
    lloyd neutral "Let me explain.[wait_1] I went to bed last night shortly after I returned home."
    lloyd neutral "I had been out for the entirety of the day and was fairly tired, so I fell asleep quickly."
    lloyd_narrating neutral "Eddie looks unimpressed.[wait_1] I hasten up the story."
    $ current_thought = "eddie_thought_44"
    lloyd neutral "An unknown amount of time later I woke up.[wait_1] You’d think that I would find myself still in bed.[wait_1] But I was at a bar."
    lloyd neutral "I have no memory of how I got there or what I had been doing there.[wait_1] And so –"
    eddie "And so, what?"
    eddie "You think there’s a story in how you got so wasted that you couldn’t remember your evening?"
    eddie "You want me to write up an article about how you can’t hold your drinks?"
    eddie "Or do you want me to stop the presses, tell everybody about my exclusive news:[wait_05] “Local Man Wastes My Time.”"
    $ current_thought = "eddie_thought_45"
    lloyd neutral "I’d like to know what your thoughts are on what happened."
    lloyd neutral "Was there some notable event at that bar that inspired me to travel there?"
    if (person_visited("eddie", "a", 0)):
        lloyd neutral "Did I send you a message explaining why I was going there?"
    lloyd neutral "Did any news come in that would have made me want to celebrate?"
    $ swap_sprites("eddie_angry")
    $ current_thought = "eddie_thought_46"
    eddie "This is a fucking joke, right?"
    eddie "You think that this is –[wait_05] I’m not a mind-reader, Chen."
    eddie "I don’t know what the fuck goes on in your head, like why you’d decide to get up and go to a bar in the middle of the night."
    eddie "I can tell you why you don’t remember any of it, though –[wait_05] it’s called drinking too much."
    eddie "Try slowing down and having some water next time, you idiot."
    lloyd_thinking thinking "He’s wrong about that.[wait_1] I lost my memories because of my psychic abilities."
    lloyd_thinking thinking "But I can’t tell him that."
    $ current_thought = "eddie_thought_47"
    lloyd neutral "Even so, don’t you find it odd that I would go to that particular bar?[wait_1] It was a long distance from my apartment."
    lloyd neutral "It’s not the sort of thing you’d go to on a whim."
    $ swap_sprites("eddie_unimpressed")
    eddie "What’s the name of this bar?[wait_1] And how far away is it?"
    lloyd neutral "It’s called Icarus.[wait_1] It’s far away enough that I travelled to it by train; it would take at least an hour or more to reach it on foot."
    $ swap_sprites("eddie_smiling")
    eddie "Great![wait_1] You know where it is, and how to get to it!"
    eddie "So that means that you can go back to it, and bother whoever the fuck is working the day shift with your problems!"
    eddie "Tell them all about this shit, and we’ll see whether them telling you to drink less will actually sink in."
    $ current_thought = "eddie_thought_48"
    lloyd neutral "Are you certain that you haven’t heard of it before, Eddie?"
    lloyd neutral "You’ve never heard of the name Icarus, or a reason for me to go there?"
    $ swap_sprites("eddie_angry")
    eddie "How many times do I need to tell you?![wait_1] No!"
    eddie "I don’t know the bar, and I don’t care about it!"
    eddie "You know what your problem is, Chen?"
    lloyd_thinking thinking "I shouldn’t respond to this."
    $ current_thought = "eddie_thought_49"
    lloyd neutral "What?"
    eddie "You’re just way too fucking selfish.[wait_1] All you care about is yourself."
    eddie "Because you know what?[wait_1] I actually get it."
    eddie "From what you’ve said, it must have been pretty creepy to wake up somewhere and have no idea how you got there."
    eddie "I get why you’d want to know what happened and to get some help in finding it out.[wait_1] I get it."
    eddie "But what I don’t get is why you’ve decided to crash my day and derail my work."
    eddie "I don’t get why you think that I –[wait_05] and probably every other person in your life –[wait_05] should just drop everything that they’re doing to help you out."
    eddie "It’s just –[wait_05] what is wrong with you?"
    hide eddie_angry with quick_dissolve
    hide screen psychic_powers
    lloyd_narrating neutral "Before I can respond, he stands up and leaves the room."
    lloyd_narrating neutral "I know that he won’t be coming back."
    lloyd_thinking neutral "...Maybe he does have a bit of a point."
    lloyd_thinking neutral "Coming here to ask Eddie for assistance with this was a waste of time."
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "With Eddie gone I’m not particularly hopeful that I’ll be able to discover the information I need at the newspaper."
    lloyd_narrating neutral "I leave the building and start thinking about my next destination."

    $ visit_person("eddie", "a", 1)
    jump move_location

label eddie_a_3:
    $ scene_setup(0, "Thursday", True, len(days["a"][2]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Cat was able to find out information about the man in black’s first two victims for me, but I couldn’t find a connection between them."
    lloyd_narrating neutral "There’s no reason that I can see for why he chose to kill the two of them."
    lloyd_narrating neutral "If I can find out more about his third victim –[wait_05] the man with the white streak –[wait_05] then I should be able to discover the commonalities between them."
    lloyd_narrating neutral "With that I’ll be able to narrow down who his next target will be."
    lloyd_narrating neutral "Newspapers are excellent sources of information."
    lloyd_narrating neutral "It’s possible that there’s already a story about the man with the white streak being written by a reporter at present."
    lloyd_narrating neutral "Seeing the article in progress might give me all that I need to solve this puzzle and make more progress towards stopping the man in black."
    lloyd_narrating neutral "The weather is warm and sunny today as I make my way eastwards towards the newspaper."
    lloyd_narrating neutral "The jackhammer of a construction crew assaults my ears as I wait at an intersection."
    lloyd_narrating neutral "I briefly scan the workers but nothing about them stands out as being worthy of a photo."
    lloyd_narrating neutral "Eventually the light turns green and I continue onwards."
    if (not person_visited("eddie", "a", 0) and not person_visited("eddie", "a", 1)):
        lloyd_narrating neutral "I’ve already called ahead and made an appointment with the newspaper, saying that I’ve got a story to share with a reporter."
        lloyd_narrating neutral "On reaching the skyscraper which holds their offices a receptionist directs me to a small room for interviews."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "It wasn’t too long ago that I was in a room similar to this at a different newspaper.[wait_1] Things didn’t work out so well then."
        lloyd_narrating neutral "I’m hoping that this will go better."
    elif (person_visited("eddie", "a", 1)):
        lloyd_narrating neutral "Once I reach the newspaper I’m directed to the same room which I spoke to Eddie in yesterday."
        lloyd_narrating neutral "I’m a little surprised that I’m still granted access; I half-expected Eddie to tell the receptionist not to let me in."
        lloyd_narrating neutral "Either he hasn’t thought to do so or he doesn’t have enough pull around here to do so."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "I hear furious stomping approaching the interview room from what feels like a kilometre away."
        lloyd_narrating neutral "It’s safe to say that Eddie has been asked to talk to me again."
    elif (person_visited("eddie", "a", 0)):
        lloyd_narrating neutral "Just like the other day, I’ve called ahead of time and made an appointment."
        lloyd_narrating neutral "The receptionist at the newspaper directs me to the same room as last time and asks me politely to wait."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "I haven’t been in the room for very long before the door opens and a familiar face steps through."

    $ rewind_point = "eddie_a_3_rewind"

label eddie_a_3_rewind:
    if (not person_visited("eddie", "a", 0) and not person_visited("eddie", "a", 1)):
        $ swap_sprites("eddie_smiling")
        $ current_thought = "eddie_thought_36"
        show screen psychic_powers
        employee "Sorry for the wait –[wait_05] the reporters are all –"
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_37"
        employee "Chen?![wait_1] What the hell are you doing here?!"
        lloyd_thinking thinking "Have I met this man before?[wait_1] I don’t think so."
        lloyd_thinking "I’d definitely remember if I knew somebody who owned a camera with that many flaws."
        $ current_thought = "eddie_thought_39"
        lloyd neutral "My apologies, I think that you’ve mistaken me for somebody else."
        employee "As if I could ever forget you, Chen. Not after what you did to me."
        lloyd neutral "I’m sorry, but I have no idea what you’re talking about."
        employee "Of course not.[wait_1] You’d never deign to think about anybody other than yourself, would you?"
        employee "Does the name Eddie Thompson help clarify things for you?"
        $ current_thought = "eddie_thought_50"
        lloyd neutral "...Is that who you are?"
        eddie "Of course it is![wait_1] God, you’re the fucking worst!"
        lloyd_narrating neutral "Despite his issues with me he pulls out a seat and sits down."
        $ current_thought = "eddie_thought_41"
        eddie "What are you even here for, Chen?"
    elif (person_visited("eddie", "a", 1)):
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_51"
        show screen psychic_powers
        eddie "I’m going to save us both some time, Chen.[wait_1] Get the hell out of here, now."
        eddie "You can ask somebody else to help find your toothbrush, or tie your shoelaces, or whatever fucking mundane task you need assistance with."
        eddie "I’m not helping you."
        lloyd neutral "Hi, Eddie.[wait_1] I think that you’ll be much more interested in why I’m here today."
        $ swap_sprites("eddie_unimpressed")
        eddie "Nope.[wait_1] Don’t care."
        eddie "You had your chance to impress me yesterday and you wasted it."
        $ current_thought = "eddie_thought_52"
        $ pause_for_mind_read()
        eddie "I don’t care if you’ve found a cache of gold and you want to donate it to me; I’m not listening.[wait_1] And you’re leaving.[wait_1] Now."
        menu:
            "I’ll pay you to listen" (locked=not check_boolean("eddie_bribeable"), message="You have not read the related thought"):
                $ current_thought = "eddie_thought_53"
                lloyd neutral "I’ll pay you to listen to me."
                eddie "What?"
                lloyd_narrating neutral "I take a note out from my wallet and place it on the table."
                $ current_thought = "eddie_thought_54"
                lloyd neutral "This could be yours, Eddie.[wait_1] All that you have to do is listen to me and decide whether it’s worth your time or not."
                eddie "...Fine."
                eddie "Tell me what you’re here for, Chen."
            "This assignment will impress people":
                $ current_thought = "eddie_thought_55"
                lloyd neutral "This will be worth your while, Eddie.[wait_1] It will really impress your co-workers."
                eddie "Just like yesterday’s meeting was really impressive?[wait_1] I’m not falling for this."
                eddie "Get out of here now, or I’m calling security."
                $ current_thought = "eddie_thought_56"
                lloyd neutral "There have been several dead –"
                $ swap_sprites("eddie_angry")
                eddie "Nope.[wait_1] Don’t care.[wait_1] Out with you."
                hide eddie_angry with quick_dissolve
                hide screen psychic_powers
                scene black_bg with slow_dissolve
                lloyd_narrating neutral "Eddie does everything short of physically assaulting me to get me out of my seat and subsequently out of the office."
                lloyd_narrating neutral "I take the hint and leave the building."
                lloyd_thinking thinking "That didn’t go so well.[wait_1] It might not be worth returning here tomorrow if this is how he’s feeling about me."
                $ visit_person("eddie", "a", 2)
                $ add_boolean("eddie_ejects_lloyd")
                $ update_timeline_booleans("a", 3, len(days["a"][2]), ["eddie_bribeable", "eddie_ejects_lloyd"])
                jump move_location
    elif (person_visited("eddie", "a", 0)):
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_31"
        show screen psychic_powers
        eddie "Chen."
        lloyd neutral "Hello, Eddie.[wait_1] How are you doing?"
        eddie "Not good, Chen.[wait_1] Not very fucking good."
        eddie "Do you want to take a guess why?"
        $ current_thouhgt = "eddie_thought_57"
        lloyd neutral "You’ve realised that you should have purchased a more reliable camera brand?"
        if (check_boolean("eddie_investigates_docherty")):
            eddie "Nice guess."
            $ current_thought = "eddie_thought_58"
            eddie "No, I’m not doing well because I just got told that the guy I went out of my way to help has shown up."
            eddie "The same guy who asked me to do research that was supposedly important, but not so important that he could be bothered to check in on me and see what I’d uncovered."
            eddie "Sound like somebody you know, Chen?"
            $ current_thought = "eddie_thought_32"
            lloyd neutral "I’m sorry, Eddie.[wait_1] There were other priorities that evening, and I –"
            eddie "Great.[wait_1] Fucking great!"
            eddie "I’m so glad to hear that there were other priorities!"
            eddie "Obviously one of them wasn’t letting me know not to hang around here for so long, but as long as you got to deal with your priorities."
            eddie "That’s the important thing, right?"
            $ current_thought = "eddie_thought_59"
            lloyd neutral "How long were you waiting for, Eddie?"
            lloyd_narrating neutral "He snorts."
            eddie "Oh, you know, just until 9 PM or so."
            eddie "I’d been thinking since around 7 that you might not show up, but I thought, “You know what? He really emphasised that this is important.”"
            eddie "“I should trust him.[wait_1] If it’s so important, he wouldn’t just leave me out to dry!”"
            lloyd neutral "Were you waiting because you did have something to tell me?[wait_1] Did you discover anything about the man in black?"
            lloyd_narrating neutral "This time Eddie scoffs before responding."
            $ current_thought = "eddie_thought_60"
            eddie "Of fucking course not."
            eddie "You think that I could find out information that quickly when all that you’ve given me is a vague description?"
            eddie "I was waiting for you so I could tell you that you needed to get more from your source."
            $ current_thought = "eddie_thought_61"
            lloyd neutral "I have good news for you then, Eddie."
            lloyd neutral "My source has given me more information."
            eddie "...Alright, let’s hear it then.[wait_1] Tell me about it."
        else:
            eddie "Very funny.[wait_1] No, I’m not doing well because I have to deal with you."
            eddie "I suppose you want to ask me to look into your weirdo in black?"
            lloyd neutral "The one who’s killed several people, yes."
    if (not person_visited("eddie", "a", 0)):
        $ current_thought = "eddie_thought_62"
        lloyd neutral "I’ve been looking into an important story recently."
        lloyd neutral "A killer, loose in the city."
        lloyd neutral "I’ve got a source who has given me some information about them, and I want to stop them."
        $ swap_sprites("eddie_unimpressed")
        eddie "You?[wait_1] Looking into a story?"
        eddie "Last I heard you were unemployed, Chen."
        eddie "Is this how you think you get back into the big leagues?[wait_1] You buy your way in with some exaggerated story about a killer?"
        eddie "Don’t let yourself react to that, Lloyd."
        $ current_thought = "eddie_thought_63"
        lloyd neutral "Are you saying that you can accept a killer on the loose, Eddie?"
        eddie "No, but it’s not my job to stop them.[wait_1] My job is taking the best photos possible for the paper."
        $ current_thought = "eddie_thought_64"
        lloyd neutral "So you’d be fine with me getting photos for this story?"
        eddie "...Go on."
    $ current_thought = "eddie_thought_65"
    lloyd neutral "My source has dug up some information on the killer’s prior victims.[wait_1] Their deaths were reported in some news articles."
    lloyd neutral "But there’s a problem:[wait_05] we don’t know why they were targeted.[wait_1] They don’t seem to have anything in common."
    eddie "So the killer’s a nutjob who’s killing for the fun of it."
    eddie "A wanna-be Jack the Ripper.[wait_1] Duh."
    $ current_thought = "eddie_thought_66"
    lloyd neutral "Maybe.[wait_1] But would you want to bet the life of their next victim on that idea?"
    lloyd neutral "Or would you rather assume that the connection between the victims is hidden?"
    eddie "...I guess that it could be something to look into, yeah."
    $ current_thought = "eddie_thought_67"
    lloyd_narrating neutral "I take out my phone and pass it to him.[wait_1] The first of the articles Cat sent me is on it."
    $ current_thought = "eddie_thought_68"
    lloyd neutral "This is the story about the first victim.[wait_1] There aren’t many –"
    eddie "You’re reading stories by {i}The DB!{/i}?[wait_1] You should know that they’re a shitty news source."
    lloyd neutral "Maybe so, but at least they’ve got a story on this."
    eddie "It’s not much.[wait_1] Might as well not have a story at all."
    $ current_thought = "eddie_thought_69"
    lloyd neutral "Exactly.[wait_1] If you could look into these victims and find out more about them than {i}The DB!{/i}..."
    eddie "...then you reckon I can find out the connection."
    eddie "Hmm.[wait_1] Not bad, Chen."
    $ current_thought = "eddie_thought_70"
    lloyd neutral "There’s something else.[wait_1] The man in black has killed another person beyond these two."
    eddie "Any articles on that victim?"
    lloyd_thinking thinking "Should I have asked Cat to look up the man with the white streak last night?"
    lloyd neutral "Not to my knowledge.[wait_1] But I know who it was."
    eddie "You do?[wait_1] What was their name?"
    $ current_thought = "eddie_thought_71"
    lloyd neutral "I don’t know."
    eddie "Jesus Christ, Chen."
    eddie "One of your fuckin’ friends gets killed and you don’t even care about them enough to remember their name?"
    eddie "Bad enough that you forgot my name, but this is another fuckin’ level.[wait_1] You’re unbelievable."
    $ current_thought = "eddie_thought_72"
    lloyd neutral "It’s not like that.[wait_1] I ran into the victim as he was bleeding out."
    lloyd neutral "It’s how I was drawn into this."
    eddie "That still doesn’t help us.[wait_1] If he’s dead, he’s dead."
    lloyd neutral "But you can research who he was, can’t you?"
    eddie "Not if you don’t know who he was."
    lloyd neutral "I may not know who he was, but I can give you a physical description of him."
    eddie "Hmm.[wait_1] Not much that I can do with that."
    eddie "But sure, give it to me anyway."
    lloyd_narrating neutral "I describe the man with the white streak in detail to Eddie."
    lloyd_narrating neutral "I describe his soul patch, the gap in his teeth, and of course the streak in his hair."
    lloyd_narrating neutral "I make sure to describe his clothes and build as well."
    lloyd_narrating neutral "(I don’t bother adding in that he’s Caucasian.[wait_1] Eddie will automatically assume that he is.)"
    lloyd_narrating neutral "When I’m done, Eddie doesn’t look any happier."
    $ current_thought = "eddie_thought_73"
    eddie "Yeah, there’s not much that I can do with that."
    eddie "Still, I’ll see what I can find out about these other victims.[wait_1] Something might come up once I do a bit of digging."
    $ current_thought = "eddie_thought_74"
    lloyd neutral "Thank you, Eddie.[wait_1] Should I return this evening?"
    if (check_boolean("eddie_investigates_docherty")):
        eddie "What, like you were going to return the other day?[wait_1] No, I’m not falling for that again."
    else:
        eddie "What, you think I can get all of this information that quickly?[wait_1] Like I need that pressure."
    lloyd neutral "Very well.[wait_1] I’ll return when I can, then."
    $ current_thought = "eddie_thought_75"
    $ swap_sprites("eddie_unimpressed")
    eddie "Wait, Chen.[wait_1] Before you go..."
    lloyd neutral "Yes?"
    if (person_visited("eddie", "a", 1)):
        lloyd_narrating neutral "Eddie’s hand reaches out and takes the note on the table."
        eddie "Don’t forget to bring more of these next time."
    elif (check_boolean("eddie_investigates_docherty")):
        eddie "My camera’s plenty reliable.[wait_1] Don’t go dismissing it just because you can’t work out all the settings."
    else:
        eddie "This story had better be worth my damn time."
    hide eddie_unimpressed with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Eddie’s been given his assignment.[wait_1] There’s nothing else for me to do here."
    lloyd_narrating neutral "I leave the building and think about what to do next."

    $ visit_person("eddie", "a", 2)
    $ update_timeline_booleans("a", 3, len(days["a"][2]), ["eddie_bribeable", "eddie_ejects_lloyd"])
    jump move_location

label eddie_a_b_4:
    if (branch == "a"):
        $ scene_setup(0, "Friday", True, len(days["a"][3]) + 1, 4, True, True)
    else:
        $ scene_setup(0, "Friday", True, len(days["b"][0]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "It’s the fourth day of my investigation and I haven’t found any information to stop the killer."
    lloyd_narrating neutral "I don’t know who his next victim will be.[wait_1] I don’t know what his name is or where he is."
    if (branch == "a"):
        lloyd_narrating neutral "I barely know anything about his previous victims, and I don’t know why he killed them."
        lloyd_narrating neutral "What I do know is the man with the white streak’s name."
        lloyd_narrating neutral "I don’t know enough about who he was as a person, but with a bit of research I can learn what sort of person he was, and then possibly why he was targeted by the man in black."
        lloyd_narrating neutral "To do that I’m going to head to the newspaper and find whatever information I can."
    elif (branch == "b"):
        lloyd_narrating neutral "I barely know anything about his previous victims."
        lloyd_narrating neutral "What I do know is why he targeted them.[wait_1] The man in black is killing people with psychic abilities."
        lloyd_narrating neutral "I need to find others with my powers, and to do that I’m going to head to the newspaper and discover what I can."
    lloyd_narrating neutral "I head eastwards towards the skyscraper that the newspaper’s offices are located in."
    lloyd_narrating neutral "It’s tall enough to be seen from multiple blocks away, looming over them like a dragon before a terrified village."
    lloyd_narrating neutral "The skyscraper was erected more than seventy years ago, and the newspaper has held offices within it for more than sixty of those years.[wait_1] In that time over a million stories have been written and published within its walls."
    lloyd_narrating neutral "Will I find the story that I’m looking for today?"
    if (not person_visited("eddie", "a", 0) and not person_visited("eddie", "a", 1) and not person_visited("eddie", "a", 2)):
        lloyd_narrating neutral "I enter the newspapers’ lobby and marvel at how modern it is."
        lloyd_narrating neutral "I’ve been thinking of seeking information here for several days but have always found other places to prioritise."
        lloyd_narrating neutral "I have a slight sense of regret at that now; it’s a nice building."
        lloyd_narrating neutral "I’ve already called ahead and said that I’d like to speak to somebody about a story.[wait_1] The receptionist directs me to a small room used for interviews, and asks me to wait patiently."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "I don’t have to wait long before the interviewer arrives."
    elif (person_visited("eddie", "a", 0) and not person_visited("eddie", "a", 1) and not person_visited("eddie", "a", 2)):
        lloyd_narrating neutral "I enter the building’s lobby and speak to the receptionist."
        lloyd_narrating neutral "I tell her that I’d like to speak to Eddie Thompson about something important, and I’m directed to the same room that I was in the other day."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "I don’t hear Eddie approaching the room.[wait_1] That tells me that he hasn’t realised that I’m the person who’s arranged the meeting yet."
    elif (person_visited("eddie", "a", 1) and not person_visited("eddie", "a", 2)):
        lloyd_narrating neutral "I enter the building’s lobby."
        lloyd_narrating neutral "I’ve already called ahead and asked whether I can speak to Eddie, and the receptionist has agreed to arrange something.[wait_1] I’m directed to the same room that I was in last time."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "Eddie looks furious as he approaches the room."
        lloyd_narrating neutral "I think for a moment that he’ll walk past the glass doors once he recognises me through them, ignoring me completely."
        lloyd_narrating neutral "To my surprise he opens them, albeit more forcefully than he should."
    elif (person_visited("eddie", "a", 2)):
        lloyd_narrating neutral "I enter the building’s lobby, confident that I can convince the receptionist to let me in to see Eddie once again."
        if (check_boolean("eddie_ejects_lloyd")):
            lloyd_narrating neutral "I’m subsequently surprised when I’m told that I’m not allowed in to see Eddie, or any other employees, unless I’ve been invited."
            lloyd_thinking thinking "I pushed Eddie to his limit more than I realised.[wait_1] I should have seen this coming."
            lloyd_narrating neutral "There’s nothing else for me to do here."
            lloyd_narrating neutral "I leave the building and start thinking about what to do next."
            $ visit_person("eddie", "a", 3)
            jump move_location
        else:
            lloyd_narrating neutral "I’m directed to the same room that I was in yesterday, and once again told to be patient."
            lloyd_narrating neutral "To my surprise, Eddie is already in the room when I arrive."
            scene office_interview_room with slow_dissolve

    $ rewind_point = "eddie_a_b_4_rewind"

label eddie_a_b_4_rewind:
    if (not person_visited("eddie", "a", 0) and not person_visited("eddie", "a", 1) and not person_visited("eddie", "a", 2)):
        $ swap_sprites("eddie_smiling")
        $ current_thought = "eddie_thought_36"
        show screen psychic_powers
        employee "Hi.[wait_1] I hear you’ve got a story?" 
        employee "I’m not a reporter, but I –"
        $ current_thought = "eddie_thought_37"
        lloyd_narrating neutral "His smile disappears as he takes me in, replaced with a look of rage."
        $ swap_sprites("eddie_angry")
        employee "Chen?![wait_1] You’re the person I have to talk to?"
        lloyd_thinking thinking "How does he know my name?[wait_1] I’ve never seen this man before in my life."
        $ current_thought = "eddie_thought_39"
        lloyd neutral "Yes, that’s correct.[wait_1] And you are?"
        lloyd_narrating neutral "I hold my hand out but he ignores it."
        employee "You don’t remember me?[wait_1] You’re fucking...[wait_05]no, of course you’re not kidding."
        employee "You’re serious, aren’t you?[wait_1] You seriously don’t remember me."
        lloyd_thinking thinking "Bad camera, cheap suit...[wait_05]where would I know him from?"
        $ current_thought = "eddie_thought_76"
        lloyd neutral "Sorry...[wait_05]were you the photographer at a wedding I attended?[wait_1] I don’t –"
        employee "I’m working at a newspaper and you think that you know me from a fucking wedding?"
        employee "You can’t comprehend anybody being even close to the pedestal you’ve placed yourself on, can you, Chen?"
        lloyd neutral "Where did we meet, then?"
        employee "Think back to your days at {i}The Brief{/i}.[wait_1] Does the name Eddie Thompson ring a bell?"
        lloyd_narrating neutral "The name is vaguely familiar.[wait_1] The face isn’t."
        $ current_thought = "eddie_thought_77"
        lloyd friendly "Of course![wait_1] Sorry, Eddie –[wait_05] it’s been so long![wait_1] I’m so sorry!"
        lloyd_narrating neutral "He grunts and sits down at the table."
        eddie "So, what do you have for me?"
    elif (person_visited("eddie", "a", 0) and not person_visited("eddie", "a", 1) and not person_visited("eddie", "a", 2)):
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_78"
        show screen psychic_powers
        eddie "Chen.[wait_1] Why am I not surprised that it’s you here?"
        lloyd_narrating neutral "Hello, Eddie.[wait_1] I apologise if I’m interrupting anything."
        if (check_boolean("eddie_investigates_docherty")):
            eddie "“If” you’re interrupting anything?[wait_1] Do you think that I spend all my time just lounging around, waiting for you to visit me?"
            eddie "Some of us have actual work to do, you know.[wait_1] We don’t sit around idling, only doing stuff when it suits us."
            eddie "We take other peoples’ schedules into account."
            lloyd neutral "Are you referring to something specific?"
            $ current_thought = "eddie_thought_59"
            eddie "Oh, you reckon, smart guy?[wait_1] Could it maybe have something to do with the other day, when I waited here for you all night?"
            lloyd neutral "I’m sorry, Eddie.[wait_1] I didn’t realise that you waited here that late."
            eddie "What did you think would happen?[wait_1] That I’d just get bored and leave at 5:30?"
            eddie "Of course I didn’t –[wait_05] I stayed here, because I’m not you."
            $ current_thought = "eddie_thought_32"
            lloyd neutral "There were other priorities that –"
            eddie "Oh, other priorities my ass."
            eddie "You just couldn’t be bothered thinking of anybody else.[wait_1] Again."
            lloyd neutral "If I’d come past would you have had information for me?[wait_1] On the man in black?"
            $ swap_sprites("eddie_unimpressed")
            $ current_thought = "eddie_thought_60"
            eddie "No, but that’s besides the point, isn’t it?[wait_1] You hung me out to dry, Chen."
            $ current_thought = "eddie_thought_79"
            lloyd neutral "Are you willing to look past that and help me out today?"
            lloyd_narrating neutral "Eddie thinks about it for several moments, then pulls out a chair and sits down."
            eddie "God knows I fucking shouldn’t.[wait_1] But I’m too damn nice."
            eddie "Tell me what you want, Chen."
        else:
            eddie "Well, the apology makes it all better then, doesn’t it?[wait_1] Justifies me putting my other work on hold and dropping everything for you."
            lloyd neutral "If you’re busy then I –"
            eddie "Oh, shut it, Chen.[wait_1] Stop pretending that you actually care; it’s a worse look on you than when you transparently use people."
            lloyd_narrating neutral "He pulls out a chair and sits down."
            eddie "Just make it fast, and let’s get through it quickly.[wait_1] You’re just lucky that my editor’s in a shitty mood with me right now."
            lloyd_thinking thinking "If his editor is responsible for this then it’s all the better for me."
            lloyd_thinking thinking "I don’t know what I would have done if he had said he was too busy and left."
        lloyd neutral "I’ve already told you that I was looking into a killer.[wait_1] But there’s something else that I haven’t told you."
    elif (person_visited("eddie", "a", 1) and not person_visited("eddie", "a", 2)):
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_51"
        show screen psychic_powers
        eddie "Hey, Chen.[wait_1] You want to tell me why you’re interrupting my work day today?"
        eddie "Need a hand finding a coin that rolled under your couch?[wait_1] Or do you need me to open a jar for you?"
        lloyd neutral "I’m sorry, Eddie.[wait_1] I don’t think that this will take too long."
        eddie "Finally, something we can agree on![wait_1] I’ll give you ten seconds to leave before I call security."
        eddie "You can’t just trick people into organising meetings and expect there to be no consequences."
        lloyd neutral "What if this meeting could be beneficial to you, Eddie?"
        $ current_thought = "eddie_thought_80"
        $ pause_for_mind_read()
        eddie "You think I’m going to fall for that, Chen?[wait_1] I don’t care what you’re selling –[wait_05] I’m not buying it." 
        eddie "Ten."
        $ current_thought = "eddie_thought_81"
        lloyd neutral "I have a story that I need your help with, Eddie."
        eddie "Nine.[wait_1] Eight."
        $ current_thought = "eddie_thought_82"
        lloyd neutral "It could be big.[wait_1] But I’ve hit a wall."
        eddie "Seven.[wait_1] Six."
        lloyd_thinking thinking "He’s not going to listen.[wait_1] What can I say to convince him?"
        menu:
            "Have some money" (locked=not check_boolean("eddie_bribeable_2"), message="You have not read the related thought"):
                $ current_thought = "eddie_thought_83"
                lloyd neutral "I’ll pay you to listen to me.[wait_1] How does that sound?"
                lloyd_narrating neutral "Eddie pauses in his countdown, but doesn’t say anything else.[wait_1] I take a note out of my wallet and place it on the table."
                $ current_thought = "eddie_thought_84"
                lloyd neutral "How about it?"
                $ swap_sprites("eddie_unimpressed")
                eddie "...Fine.[wait_1] Tell me what you want, Chen."
            "I’ll let you take credit":
                $ current_thought = "eddie_thought_85"
                lloyd neutral "I’ll let you take credit for the story, Eddie."
                eddie "Five.[wait_1] Four."
                lloyd neutral "You can present the whole thing as yours.[wait_1] I won’t even be around when you do."
                eddie "Three.[wait_1] Two."
                lloyd_thinking thinking "He’s not listening.[wait_1] Is he actually going to call security?"
                $ current_thought = "eddie_thought_86"
                eddie "One.[wait_1] Alright, Chen, that’s –"
                lloyd scared "Wait![wait_1] I –[wait_05] alright, Eddie, you win." 
                lloyd scared "I’ll leave."
                $ swap_sprites("eddie_smiling")
                $ current_thought = "eddie_thought_87"
                eddie "Good.[wait_1] And don’t come back, Chen."
                hide eddie_smiling with quick_dissolve
                hide screen psychic_powers
                scene black_bg with slow_dissolve
                lloyd_narrating neutral "I leave the building before Eddie thinks that I’m going to try anything tricky."
                lloyd_narrating neutral "My visit here was a complete waste of time."
                $ visit_person("eddie", "a", 3)
                jump move_location
    elif (person_visited("eddie", "a", 2)):
        $ swap_sprites("eddie_unimpressed")
        $ current_thought = "eddie_thought_88"
        show screen psychic_powers
        eddie "Took you long enough, Chen."
        lloyd neutral "Eddie.[wait_1] How did you know that I was coming at this time?"
        eddie "Call it a hunch, Chen.[wait_1] Or maybe you’re just predictable."
        eddie "You want to do this thing or not?"
        lloyd neutral "Of course."
        lloyd_narrating neutral "I pull out a chair and sit down.[wait_1] I notice as I do that Eddie has a manilla folder in front of him."
        $ current_thought = "eddie_thought_89"
        lloyd neutral "I take it that the information you’ve discovered is in there?"
        lloyd_narrating neutral "Eddie scoffs."
        eddie "I’ve got some stuff, but I doubt it’s anything you really care about."
        eddie "A combination of the information the cops released to the press, with a bit extra on top that I was able to find out from a mate of mine who knows a guy."
        lloyd neutral "Anything you have could be important."
        eddie "You sure?[wait_1] Because most of this is just the gory details –[wait_05] the exact injuries your two victims suffered, some stuff the coroner found."
        eddie "Before you ask –[wait_05] no, they didn’t find anything unusual during the autopsy.[wait_1] The injuries and states of the bodies were exactly what you’d expect for gunshot victims."
        lloyd_thinking thinking "It doesn’t sound as though much of that is relevant."
        lloyd neutral "How about the other person I asked about?[wait_1] The man with the white streak."
        lloyd_narrating neutral "Eddie sighs and puts the folder away."
        $ current_thought = "eddie_thought_90"
        eddie "Yeah, him.[wait_1] I couldn’t find shit on him."
        eddie "I’m gonna need more than that if you want me to start digging into him."
        lloyd neutral "I was able to find out a little more yesterday."
        eddie "You were?![wait_1] Fucking hell, Chen, don’t just sit on it." 
        eddie "What have you got?"
    if (not person_visited("eddie", "a", 0) and not person_visited("eddie", "a", 2)):
        $ current_thought = "eddie_thought_62"
        lloyd neutral "There’s something that I’ve been looking into.[wait_1] Several people have been murdered recently by an unknown killer."
        eddie "And, what, you think you can be the one to find the killer?[wait_1] You’ll be the one to write up the big story about it?"
        lloyd neutral "Call it a hunch that I can identify the killer."
        $ current_thought = "eddie_thought_63"
        eddie "Sure you fucking can.[wait_1] In your eyes you’re able to solve crimes that should be left to the cops."
        eddie "You probably think that you can take on serial killers and not only stop them, but get all of the evidence needed to put them away for good."
        eddie "Because nothing you ever do is wrong, is it, Chen?"
        lloyd neutral "I’m not infallible.[wait_1] But I do have a lead that nobody else does."
        $ current_thought = "eddie_thought_91"
        eddie "And you reckon that you can find the killer using it?"
        lloyd neutral "Maybe.[wait_1] But I’ll need your assistance."
        eddie "Hmm.[wait_1] I’d rather not give it."
        eddie "But tell me what you need."
    if (not person_visited("eddie", "a", 2)):
        $ current_thought = "eddie_thought_92"
        if (branch == "a"):
            lloyd neutral "I encountered the killer’s most recent victim before he died.[wait_1] I also recently discovered what his name is."
            eddie "So?"
            lloyd neutral "I know very little about him beyond his name and physical appearance.[wait_1] If I can find out more about him then I might be able to deduce why he was targeted."
            lloyd neutral "Therefore, the potential next target of the killer will be narrowed down."
            lloyd_narrating neutral "Eddie lets out a short, sharp bark."
            $ current_thought = "eddie_thought_93"
            eddie "What, you have some sort of magical database that’s just filled with information about all sorts of people in the city?"
            eddie "And you can just input whatever fuckin’ info you get and get a list of potential targets from that?"
            eddie "Get fuckin’ real, Chen."
            $ current_thought = "eddie_thought_94"
            lloyd neutral "The information I discover about him could make the targets more obvious.[wait_1] It’s better than nothing."
            eddie "I kinda fucking doubt that.[wait_1] I think nothing would be better in this case."
            eddie "I know you think that you can’t do any wrong, Chen, but if you don’t listen to me and stop looking into this you’ll damn well regret it."
            lloyd neutral "Even so, I’d rather do something than nothing."
            $ current_thought = "eddie_thought_95"
            lloyd_narrating neutral "Eddie closes his eyes and sighs deeply."
            eddie "Fine.[wait_1] Tell me what you want me to do."
        else:
            lloyd neutral "I encountered the killer’s most recent victim before he died."
            lloyd neutral "With the information that I’ve discovered I believe that I know what the killer’s motivation is."
            lloyd neutral "I believe I know who he’s targeting."
            eddie "You do? Tell me, then."

    if (branch == "a"):
        lloyd neutral "I have the name of the killer’s most recent victim.[wait_1] Jack Usbourne."
        lloyd neutral "Is a name sufficient for you to find information about him?"
        $ current_thought = "eddie_thought_96"
        eddie "It’s a start.[wait_1] It’s not enough to get you his entire fuckin’ family tree, or his job history, or anything like that right now."
        eddie "But give me a few minutes and I can at least look it up in the archives.[wait_1] How do you spell the surname?"
        lloyd neutral "I have no idea."
        eddie "{size=-8}Unbe-fucking-lievable...{/size}"
        hide eddie_unimpressed with quick_dissolve
        hide eddie_angry with quick_dissolve
        hide screen psychic_powers
        scene black_bg with quick_dissolve
        lloyd_narrating neutral "I don’t have to wait too long for Eddie to return."
        lloyd_narrating neutral "He’s holding several pieces of paper when he does."
        scene office_interview_room with slow_dissolve
        $ swap_sprites("eddie_unimpressed")
        show screen psychic_powers
        $ current_thought = "eddie_thought_97"
        eddie "Here you go, Chen."
        eddie "Seems this Usbourne guy got into trouble a few times and wound up in court.[wait_1] Nothing too serious –[wait_05] just some pickpocketing and simple con jobs by the look of it."
        lloyd_narrating neutral "I skim the papers Eddie hands me."
        lloyd_narrating neutral "I wouldn’t rule out one of these cases motivating the killer, but I can’t immediately see anything that would relate to the other victims that Cat found."
        $ current_thought = "eddie_thought_98"
        lloyd neutral "I already knew most of this, Eddie.[wait_1] Would you be able to –"
        $ swap_sprites("eddie_angry")
        eddie "To what, Lloyd?[wait_1] To go and put another search in for Usbourne?"
        eddie "To bend over backwards and find more information that you apparently already know?[wait_1] To research your damn story for you?"
        eddie "This is so fucking typical of you, Chen."
        lloyd_narrating neutral "Eddie’s been perpetually angry at me.[wait_1] I’ve brushed it off and tried to turn the other cheek but it’s wearing me down."
        $ current_thought = "eddie_thought_99"
        lloyd neutral "Why are you so angry at me, Eddie?[wait_1] What did I do that made you hold this grudge against me?"
        eddie "Why the hell wouldn’t I hold a grudge against you, Chen?[wait_1] You only ever think of yourself."
        eddie "You think that your shit is the most important shit in the world, and that everybody else should cater to your fuckin’ whims.[wait_1] It was exactly the same when we were both working at {i}The Brief{/i}."
        eddie "You’d always get the good assignments, and rather than asking if I wanted to work with you, or suggesting to the boss that I could do some of them, you’d just walk right out of the room and go do the assignment."
        eddie "No friendly banter, no apology, nothing.[wait_1] All that mattered was your work, and me not getting any of it meant that I never got noticed."
        lloyd_thinking thinking "Is that really how he saw it?"
        lloyd_thinking thinking "...Is that really how I acted?"
        lloyd neutral "Eddie, I –"
        $ current_thought = "eddie_thought_100"
        eddie "Oh, no you fucking don’t.[wait_1] You don’t just get to give me a fake apology and tell me that you never meant it."
        eddie "You know why?[wait_1] Because I know that seconds after giving it, you’ll just go back to asking me to do more shit for you."
        eddie "You only ever think of yourself, Chen."
        eddie "And if you want to prove me wrong, you’ll thank me, take those papers I’ve given you, and come see me again at a later date, when I’ve had the time and space to find out more information about this Usbourne guy."
        lloyd_thinking thinking "..."
        lloyd neutral "Thank you, Eddie.[wait_1] I apologise if I’ve treated you poorly."
        lloyd neutral "I’ll leave now."
        $ current_thought = "eddie_thought_101"
        eddie "Good.[wait_1] Some of us have actual work to do here."
        hide eddie_angry with quick_dissolve
        hide screen psychic_powers
        scene black_bg with slow_dissolve
        lloyd_thinking thinking "Is what Eddie said really true?[wait_1] Do I only care about myself?"
        lloyd_thinking thinking "It is true that I didn’t remember who he was..."
        lloyd_narrating neutral "I decide not to dwell on it for now.[wait_1] I still have things to do."
        lloyd_narrating neutral "Beating myself up won’t stop the man in black."
        $ visit_person("eddie", "a", 3)
        $ update_timeline_booleans("a", 4, len(days["a"][3]), ["eddie_bribeable_2"])
    else:
        $ current_thought = "eddie_thought_102"
        lloyd neutral "How likely is it that you can find people who are...[wait_05]special?"
        $ swap_sprites("eddie_unimpressed")
        eddie "You’re going to have to be more specific, Chen."
        eddie "Special how?[wait_1] People with mental issues?[wait_1] People who break athletic records without even trying?"
        eddie "Freaks that can solve Rubiks Cubes?"
        lloyd neutral "Nothing like that.[wait_1] I’m thinking more of people who...[wait_05]know things."
        eddie "Stop beating around the fucking bush, Chen."
        eddie "Just say what you fucking mean and cut with the bullshit spy talk."
        $ current_thought = "eddie_thought_103"
        lloyd neutral "Have you ever heard about people with extrasensory perception?"
        eddie "What?"
        lloyd neutral "Psychic abilities.[wait_1] Reading minds.[wait_1] Seeing the future."
        lloyd_thinking thinking "Not to mention making people lose memories."
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_104"
        eddie "What does this have to do with the guy you encountered?[wait_1] The last known victim of the killer?"
        $ current_thought = "eddie_thought_105"
        lloyd neutral "There’s a good chance that the killer targeted him because he thought that he was psychic.[wait_1] It’s likely the same for his other victims, too."
        eddie "How do you figure that?"
        lloyd neutral "It’s complicated to explain."
        eddie "And I wouldn’t get it, right?[wait_1] Because I’m too dumb?"
        lloyd neutral "No.[wait_1] You just don’t have all of the information that I do."
        $ current_thought = "eddie_thought_106"
        eddie "And you’re not going to share that with me because...?"
        lloyd_thinking thinking "I can’t tell him that I’m psychic, or that I found reliable evidence that the man with the white streak was."
        lloyd_thinking thinking "I doubt that he would believe me even if I did tell him."
        lloyd neutral "I can’t share it with you.[wait_1] But trust that my reasoning is sound."
        lloyd_narrating neutral "Eddie is silent for several moments.[wait_1] The furrow in his brow deepens."
        $ current_thought = "eddie_thought_107"
        eddie "So you want me to help you with this shit, but you don’t trust me enough to share anything with you?"
        lloyd neutral "Well, I –"
        eddie "This is so fucking like you."
        eddie "Only you’re allowed to know about the information, because you don’t want anybody else to get the credit for it, right?[wait_1] Or is it that you don’t think highly enough of anybody else?"
        lloyd neutral "I’d tell you if I could, Eddie."
        eddie "Like hell you would.[wait_1] You’re arrogant, Chen."
        eddie "You only think about yourself, and you just treat everybody else like they’re your little tools."
        eddie "And if you think that ordering me around to do your busywork is the way to get my assistance, you’re wrong.[wait_1] I’m not helping you."
        lloyd_thinking thinking "I’m losing him.[wait_1] I need his help."
        $ current_thought = "eddie_thoughts_108"
        lloyd neutral "I lied."
        eddie "What?"
        lloyd neutral "I lied about why the killer targeted his victims."
        lloyd neutral "He knew that they were psychic.[wait_1] They had extrasensory abilities."
        lloyd neutral "I don’t know how he found out, but he did.[wait_1] That’s the information that I was keeping from you."
        lloyd_narrating neutral "Eddie is silent for several moments before answering."
        eddie "You really think that, Chen?"
        eddie "Or do you think that I’m that gullible?[wait_1] That I’ll believe a bullshit story like that?"
        $ current_thought = "eddie_thoughts_109"
        lloyd neutral "It’s the truth.[wait_1] I know that they had psychic abilities because...[wait_05]I saw it.[wait_1] In some security footage."
        lloyd_thinking thinking "Better not tell him that I’ve got powers myself just yet."
        lloyd_narrating neutral "Once again Eddie is silent."
        lloyd_narrating neutral "He studies my expression, trying to determine what I’m playing at."
        lloyd_narrating neutral "I’m trying to project earnestness.[wait_1] To look honest.[wait_1] Because I really need help to find other psychics."
        $ swap_sprites("eddie_unimpressed")
        $ current_thought = "eddie_thoughts_110"
        eddie "You’re telling the truth, aren’t you?[wait_1] These people really were psychic."
        lloyd neutral "Yes.[wait_1] The killer will eliminate more with their abilities, unless we can find them and warn them."
        eddie "I agree.[wait_1] But I’m not going to help you."
        lloyd neutral "What?"
        $ current_thought = "eddie_thoughts_111"
        eddie "If there are people out there that can read my mind –[wait_05] my private thoughts, which aren’t supposed to for anybody else –[wait_05] then why shouldn’t they be killed?"
        eddie "How can I trust them to not dig around in my head and find whatever they want?"
        lloyd neutral "We’re talking about innocent people."
        eddie "Freaks like that?[wait_1] They’re not innocent."
        eddie "If I knew about anyone with abilities like theirs, I wouldn’t hesitate to blow their heads off myself."
        eddie "I can do it, you know –[wait_05] I’ve got the means."
        lloyd_thinking thinking "I’ve lost him.[wait_1] There’s no way that he’ll help me now."
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_112"
        eddie "You don’t know where any of these people are, do you, Chen?"
        lloyd neutral "If I did, would I have come here?"
        eddie "No, I guess not."
        lloyd_thinking thinking "I’m not getting anything from him."
        $ current_thought = "eddie_thought_113"
        lloyd neutral "I think I’ll be leaving now, Eddie."
        eddie "Off to protect your invasive little friends, are you?"
        eddie "Just don’t forget that they’ll be scraping every corner of your mind like the monsters they are."
        hide eddie_angry with quick_dissolve
        hide screen psychic_powers
        scene black_bg with slow_dissolve
        lloyd_thinking thinking "That was a disaster.[wait_1] I never would have thought that Eddie would react like that."
        lloyd_thinking thinking "What does he have in his head that he’s so determined to keep private?"
        lloyd_narrating neutral "There’s no way to know.[wait_1] I leave the building and start thinking about my next destination."

        $ visit_person("eddie", "b", 0)
    jump move_location

label eddie_c_2:
    $ scene_setup(0, "Wednesday", True, len(days["c"][0]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I’ve taken one step forward but two steps back."
    lloyd_narrating neutral "I know the identity of the man in black that I saw in my vision, Allan Docherty."
    lloyd_narrating neutral "I know some of his history and what sort of person he is."
    lloyd_narrating neutral "But I’ve also discovered that he’s dead.[wait_1] A dead man can’t commit murder."
    lloyd_narrating neutral "Whoever it is that killed the man with the white streak, it can’t have been Docherty, and it can’t be him that I saw in my vision."
    lloyd_narrating neutral "Whatever the case may be I’m going to keep moving forward and work with the information that I have."
    lloyd_narrating neutral "I don’t know who the killer is or why I saw a dead man in my vision.[wait_1] But I do know who his next target is."
    lloyd_narrating neutral "If I can find that person –[wait_05] the man in the loud suit –[wait_05] then I can warn him about what’s coming and save his life." 
    lloyd_narrating neutral "The newspaper might have some information on who he is, and be able to help me if not."
    lloyd_narrating neutral "I make my way eastwards, towards the newspaper."
    lloyd_narrating neutral "The migraine I suffered when taxing my powers had mostly receded by morning, but as I walk through the streets I feel it building up again as a dull ache."
    lloyd_narrating neutral "Is it simply time that’s caused it to return, like the aftershocks of an earthquake?[wait_1] The noise of the crowds around me?"
    lloyd_narrating neutral "Or is there some unknown aspect to the power –[wait_05] a proximity to one of the people in it, or the location I saw –[wait_05] which is causing it to return?" 
    lloyd_narrating neutral "I don’t know enough about it to say either way."
    lloyd_narrating neutral "I walk into the newspaper’s building and ask to see Eddie once again."
    lloyd_narrating neutral "The receptionist places a quick call and asks me to wait for a few minutes.[wait_1] By the time she’s done I’ve been granted access to the same room I was in yesterday."
    scene office_interview_room with slow_dissolve
    $ rewind_point = "eddie_c_2_rewind"

label eddie_c_2_rewind:
    $ swap_sprites("eddie_angry")
    $ current_thought = "eddie_thought_132"
    show screen psychic_powers
    lloyd_narrating neutral "I don’t have to wait long before Eddie arrives."
    eddie "Chen."
    lloyd neutral "Hi, Eddie."
    $ current_thought = "eddie_thought_133"
    eddie "I don’t care what it is that you have for me today.[wait_1] I busted my ass yesterday for you, did a tonne of research, and for what?"
    eddie "A dead end of a story that’s going nowhere."
    eddie "The only reason that I’m even deigning to talk to you today is that I wanted you to know that I was serious last night –[wait_05] I’m not doing you a favour.[wait_1] Do you get it?"
    $ current_thought = "eddie_thought_134"
    lloyd neutral "I hear you.[wait_1] But I think that you’ll change your mind when you hear what I have to say today."
    $ current_thought = "eddie_thought_135"
    lloyd neutral "There’s somebody that I’d like you to find for me."
    eddie "What, again?"
    eddie "Do you have more than a verbal description of this person?[wait_1] A photo, or anything?"
    lloyd_thinking thinking "If only.[wait_1] That would make this much easier."
    $ current_thought = "eddie_thought_136"
    lloyd neutral "A description is still all that I can give you."
    lloyd neutral "It’s important to take note of it all, though –[wait_05] I believe that the killer I spoke to you about is after this person.[wait_1] I’d like to warn him."
    lloyd neutral "The most notable thing about this person is the suit he wears.[wait_1] It’s decorated with black and white stripes which create a fairly loud effect."
    eddie "So if he isn’t wearing the suit, you have no idea how to find him?"
    lloyd neutral "Not entirely.[wait_1] Beneath the suit he’s fairly bulky, and is possibly a little taller than me.[wait_1] His hair is jet black, and slicked back with some kind of product."
    lloyd neutral "The other notable thing about his face is that he has a moustache."
    $ current_thought = "eddie_thought_137"
    eddie "What type of moustache are we talking about?[wait_1] Something thick like a horseshoe, or more like a toothbrush style?"
    lloyd_thinking thinking "I have no idea what he’s talking about."
    lloyd neutral "It’s...[wait_05]thin, and has a gap between the two halves."
    eddie "So like, parted pencil?"
    $ current_thought = "eddie_thought_138"
    lloyd neutral "I suppose.[wait_1] Do you think that you could find this person?"
    eddie "Fuck off."
    lloyd neutral "Why not?"
    $ current_thought = "eddie_thought_139"
    eddie "The person you thought was the killer is dead, Chen."
    eddie "Whatever you think this story is, it’s not gonna pan out.[wait_1] Why should I chase down info that isn’t going to come to anything?"
    $ current_thought = "eddie_thought_140"
    $ pause_for_mind_read()
    eddie "Even if it was something, I’ve got a job here, at the newspaper.[wait_1] I’ve got other obligations, and I can’t just drop everything and go running because you want me to."
    lloyd_thinking thinking "Is Eddie right?[wait_1] If I look into the man with the loud suit, will it amount to anything?"
    lloyd_narrating neutral "The only source of information that I have is my precognitive visions, and I already know that they’re inaccurate."
    lloyd_narrating neutral "If they were showing me the future then I shouldn’t have seen a dead man."
    lloyd_narrating neutral "I can speculate all that I want to about why I saw what I did, but the truth of the matter is simply that I don’t understand how my psychic abilities work."
    lloyd_narrating neutral "Should I focus on learning more about my powers rather than trying to work them out as I go?"
    $ current_thought = "eddie_thought_141"
    lloyd_thinking thinking "No.[wait_1] It may be a long shot, but I don’t want to risk the man in the loud suit’s life."
    lloyd_thinking thinking "I might have been able to save the man with the white streak if I had acted faster.[wait_1] I don’t know how much time I have, but it’s surely not infinite."
    $ current_thought = "eddie_thought_142"
    lloyd neutral "Would you rather risk an innocent man’s life?"
    $ swap_sprites("eddie_unimpressed")
    eddie "Of course not.[wait_1] But you still haven’t convinced me that this guy’s life is actually in danger, Chen."
    eddie "If it’s really that important to you, go hire a private investigator, or tell the police.[wait_1] It’s their job to do shit like this."
    lloyd_thinking thinking "Eddie isn’t invested in finding the man in the loud suit.[wait_1] How can I convince him that it’s worth doing regardless?"
    menu:
        "Your work isn't important" (locked=not check_boolean("eddie_work_unimportant"), message="You have not read the related thought"):
            $ current_thought = "eddie_thought_143"
            lloyd neutral "The work you’re currently doing here isn’t that important, Eddie."
            eddie "Are you kidding, Chen?[wait_1] I’m working on some stuff for the front page at the moment."
            eddie "My work is going to be the first thing thousands of people see when they pick up the paper tomorrow.[wait_1] But you think that isn’t important?"
            lloyd neutral "Don’t lie to me, Eddie."
            lloyd neutral "You’re a busybody for other people.[wait_1] Your work isn’t anything that can’t be delayed."
            eddie "They wouldn’t have asked me to do it if they didn’t think that I was the best!"
            eddie "And anyway, at least I actually get paid to work here.[wait_1] That’s more than I can say about you, Chen."
            $ current_thought = "eddie_thought_144"
            lloyd neutral "I can give you something much more important than money." 
            lloyd neutral "A story that will get the attention of your colleagues.[wait_1] Something to show them that you can handle something big."
            lloyd neutral "Have you considered that by digging your heels in, you’re showing them that you’re unable to?"
            eddie "If I dig my heels in, it’s because I don’t want to do small story shit."
            eddie "Because I know that I’m better than that, and I’m not going to let them keep me down."
            $ current_thought = "eddie_thought_145"
            lloyd neutral "So prove it.[wait_1] Investigate this story for me."
            lloyd neutral "Or do you think that a murderer isn’t a compelling enough story?"
            eddie "...Fine.[wait_1] I’ll see if I can find who this guy is."
            eddie "Come back here later tonight and I’ll give you an update."
            lloyd neutral "Very well.[wait_1] I’ll see you then."
            hide eddie_unimpressed with quick_dissolve
            hide screen psychic_powers
            scene black_bg with slow_dissolve
            lloyd_narrating neutral "Eddie may not be happy with me, but I have convinced him to help me."
            lloyd_narrating neutral "I leave the building and begin thinking about where to go next."
            $ add_boolean("eddie_investigates_sergei")
        "He’ll die if you don’t help":
            $ current_thought = "eddie_thought_146"
            lloyd neutral "I understand that you’re uncertain about whether the man in the loud suit is in danger or not, Eddie."
            lloyd neutral "But ask yourself:[wait_05] if he does die, how will you feel, knowing that you could have saved him?"
            eddie "You think I can’t live with it?[wait_1] My job is taking photos, not saving people."
            eddie "I’m not responsible for other peoples’ lives.[wait_1] And quite frankly, if he is getting targeted by a killer, he’s probably done something to attract their attention."
            eddie "Does that mean he deserves death?[wait_1] Probably not, but I’m not going to make judgement calls when I don’t have the full picture."
            eddie "That’s what working in the media is all about –[wait_05] seeing the bigger, objective picture and understanding both sides."
            lloyd_thinking thinking "I’ve lost him."
            $ current_thought = "eddie_thought_147"
            lloyd neutral "If you change your mind, your assistance would be appreciated."
            hide eddie_unimpressed with quick_dissolve
            hide screen psychic_powers
            scene black_bg with slow_dissolve
            lloyd_narrating neutral "Eddie’s too stubborn and set in his ways." 
            lloyd_narrating neutral "I leave the building and begin thinking about where to go next."

    $ visit_person("eddie", "c", 0)
    $ update_timeline_booleans("c", 2, len(days["c"][0]), ["eddie_work_unimportant", "eddie_investigates_sergei"])
    jump move_location

label eddie_c_3:
    $ scene_setup(0, "Thursday", True, len(days["c"][1]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Sergei Maskelyne is dead." 
    lloyd_narrating neutral "Despite my knowledge of his death, of what would happen to him, I couldn’t warn him in time."
    lloyd_narrating neutral "Whoever the killer is, they were able to murder him without any difficulties."
    lloyd_narrating neutral "I won’t fail again.[wait_1] The killer will surely have another target lined up in their crosshairs, a bullet with their name on it."
    lloyd_narrating neutral "But that attempt will be different.[wait_1] I’ll discover why the killer targeted Sergei, and their overall motive from there."
    lloyd_narrating neutral "I’ll warn the next target in advance and save them from the killer.[wait_1] I have to.[wait_1] I must."
    lloyd_narrating neutral "All that I know about Sergei at present is that he performed a stage show as a magician of some kind."
    lloyd_narrating neutral "I have no idea what his history is, who he was as a person, or any groups or organisations that he was associated with."
    lloyd_narrating neutral "If I travel to the newspaper I believe I may be able to discover some of the information that I’m looking for."
    lloyd_narrating neutral "I make my way eastwards through the city.[wait_1] It’s a warm day today, the type of weather that my jacket isn’t suited for."
    lloyd_narrating neutral "The temperature would be perfect for a picnic, or for spending the day surrounded by nature."
    lloyd_narrating neutral "All that I have around me at present is dull concrete and brick; the only splashes of colour coming from advertisements."
    if (person_visited("eddie", "c", 0)):
        lloyd_narrating neutral "I enter the building that the newspaper’s offices are located in, and the receptionist directs me to the same room I’ve been in previously."
        lloyd_narrating neutral "I’m a little surprised that Eddie hasn’t told anybody to reject me on sight, given his hostile attitude."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "While I wait for Eddie, I stare at some of the awards and framed newspapers on the wall of the room."
        lloyd_narrating neutral "They’re fairly impressive and I feel a stab of jealousy at Eddie for getting to work here. "
        lloyd_thinking thinking "Soon, though..."
    elif (person_visited("eddie", "a", 0)):
        lloyd_narrating neutral "I go to the skyscraper which hosts the newspaper’s offices, and am directed to the same room that I’ve previously been in once I speak to the receptionist."
        lloyd_narrating neutral "It’s located on the first floor, which I have access to despite being a guest."
        lloyd_narrating neutral "The skyscraper has a total of fifteen floors, and I briefly wonder about what the going-ons must be as you get higher up."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "The air-conditioned room feels like ice in comparison to the warmth outside."
        lloyd_narrating neutral "The building may be a gigantic stone monolith, far less impressive than anything that nature can create, but it does have its advantages."

    $ rewind_point = "eddie_c_3_rewind"

label eddie_c_3_rewind:
    if (person_visited("eddie", "c", 0)):
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_152"
        show screen psychic_powers
        eddie "Alright, Chen.[wait_1] What do you want this time?"
        eddie "Something more to do with the guy from yesterday?"
        lloyd neutral "Correct, Eddie.[wait_1] Let me tell you about my evening."
    elif (person_visited("eddie", "a", 0)):
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_91"
        show screen psychic_powers
        eddie "So, Chen."
        lloyd neutral "Hello, Eddie.[wait_1] How do you feel about helping me out with something?"
        eddie "Can’t say I’m that keen on it."
        lloyd_thinking thinking "That wasn’t an outright no.[wait_1] And he did arrive here to talk to me."
        lloyd neutral "Firstly, let me tell you about my evening yesterday."
    $ current_thought = "eddie_thought_153"
    lloyd neutral "I was looking for a certain person.[wait_1] I knew him only as the man in the loud suit, but that was just a nickname I’d coined for him."
    if (person_visited("eddie", "c", 0)):
        eddie "I know that, Chen.[wait_1] You told me all about him and his pencil moustache."
        lloyd_narrating neutral "Eddie’s fingers are drumming the table rapidly."
        lloyd_narrating neutral "I can’t see his foot, but from the vibrations of his body it’s likely that it’s tapping the carpet simultaneously."
        lloyd neutral "I’m just setting the scene.[wait_1] Let me continue."
    $ current_thought = "eddie_thought_154"
    if (timeline["day_c_0"][3] == "eddie"):
        eddie "Or you could just skip to the part where you went to the venue after I did all that investigating for you.[wait_1] What happened there?"
    else:
        lloyd neutral "I discovered that his name was Sergei Maskelyne, and that he worked –[wait_05] likely part-time –[wait_05] as a stage magician."
        lloyd neutral "Furthermore, I discovered that he was performing a show last night at a venue more commonly used for hosting music gigs."
        lloyd neutral "I travelled to that venue in the hopes of meeting him."
    if (not person_visited("eddie", "c", 0)):
        $ current_thought = "eddie_thought_155"
        eddie "What did you want from him?"
        lloyd neutral "I’d discovered that there was a high chance of him being killed.[wait_1] I wanted to warn him, and ideally save his life."
        eddie "This is related to the killer that you told me about?"
        lloyd neutral "Correct."
    elif (timeline["day_c_0"][3] != "eddie"):
        $ current_thought = "eddie_thought_156"
        eddie "Given that you’re talking about him in the past tense, you prolly weren’t successful, right?"
        lloyd neutral "I wasn’t."
    $ current_thought = "eddie_thought_157"
    lloyd neutral "By the time I made it to the venue, I was too late.[wait_1] I hadn’t been fast enough in finding out about his show and travelling there."
    lloyd neutral "The venue had been evacuated due to the incident, the killer long gone."
    eddie "Anybody see the killer?[wait_1] Anybody have any idea what they look like?"
    lloyd_thinking thinking "If only I knew.[wait_1] But I can’t interrogate a host of people as the police can."
    lloyd_thinking thinking "I’m relying entirely on what Cat told me."
    lloyd neutral "I don’t believe so."
    $ current_thought = "eddie_thought_158"
    lloyd_narrating neutral "A strange noise comes from Eddie, confusing me for a moment." 
    lloyd_narrating neutral "After a moment I recognise it as the sound of teeth grinding in frustration."
    eddie "So let me get this right:[wait_05] you’re looking for this guy, so you can warn him that he’s going to be killed."
    eddie "You manage to find out where he’s doing a gig as a –[wait_05] he’s working as a fucking magician, and you find out where he’s doing that."
    eddie "But then you’re too late.[wait_1] He’s already dead by the time you get there, and the killer’s gotten away."
    lloyd neutral "Correct.[wait_1] Did you have a question?"
    eddie "Yeah –[wait_05] where the hell do I come into this?[wait_1] What do you want from me?"
    eddie "You know that I can’t send you back in time, yeah?"
    eddie "I can’t raise the dead, and you can sure as shit bet that I’m not going to listen to all your whinging about how you weren’t able to save him, if that’s what you were planning on."
    $ current_thought = "eddie_thought_159"
    eddie "Save it for a therapist, Chen, if you’re the type of crybaby that thinks they actually make a difference."
    $ current_thought = "eddie_thought_160"
    lloyd neutral "I was getting to the point.[wait_1] I’d like you to try and find out about who Sergei Maskelyne was."
    lloyd_narrating neutral "Eddie shrugs, a casual dismissal spoken through simple muscle movements."
    $ current_thought = "eddie_thought_161"
    eddie "He was a magician, and probably a pretty shitty one from the sounds of where he was playing."
    eddie "They probably only agreed to hire him because a band cancelled or something like that."
    lloyd_thinking thinking "That’s an unfair judgement.[wait_1] Sergei was likely fairly skilled at his craft."
    $ current_thought = "eddie_thought_162"
    eddie "What else do you need to know about him?[wait_1] Why does it matter?"
    lloyd neutral "If Sergei was just a stage magician, then why would the killer target him?"
    lloyd neutral "They must have had some motive for killing him."
    lloyd neutral "If we can identify that motive then we may be able to discover their next target.[wait_1] At the very least we can narrow down the list of potential victims."
    $ current_thought = "eddie_thought_163"
    eddie "Why are you asking me to do this?[wait_1] You said that you found out that Sergei was getting targeted by a killer –[wait_05] why don’t you ask whoever told you that?"
    eddie "Who is that person, anyway?[wait_1] It sounds like they know more than they’re sharing with you."
    lloyd_thinking thinking "If only it was that simple."
    lloyd neutral "My source isn’t responding to me at present.[wait_1] I can’t contact them."
    eddie "So give me their details.[wait_1] I bet they’ll respond to me if I talk to them."
    eddie "If nothing else, they’ll be a lot more impressed by somebody who {i}actually{/i} works at a newspaper, rather than somebody who just pretends to."
    $ current_thought = "eddie_thought_164"
    lloyd neutral "The source isn’t important.[wait_1] What I want to know is: will you look into Sergei’s background for me?"
    lloyd neutral "You must have sources of your own here –[wait_05] reporters and news archives.[wait_1] Even your press pass opens up doorways for you."
    lloyd_thinking thinking "What I would give to have mine again."
    lloyd_narrating neutral "Given the way the conversation has gone so far, I’m fully expecting Eddie to refuse to help me."
    lloyd_narrating neutral "So I’m surprised when he nods slowly."
    $ swap_sprites("eddie_unimpressed")
    eddie "Fine, I’ll see what I can do.[wait_1] I’ll need a bit of time, though –[wait_05] don’t expect me to come up with something right away."
    lloyd_thinking thinking "He was able to find out about Docherty within a day...[wait_05]why would Sergei take him longer?"
    lloyd_narrating neutral "I’m tempted to ask Eddie about the discrepancy but decide not to."
    lloyd_narrating neutral "He’s agreed to help me; I don’t want him to change his mind."
    $ current_thought = "eddie_thought_165"
    lloyd neutral "That’s fine.[wait_1] I appreciate it, Eddie."
    lloyd_narrating neutral "He grunts."
    eddie "You should be."
    hide eddie_unimpressed with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Eddie leaves the room and I follow suit."
    lloyd_narrating neutral "As I walk out of the building, I start thinking about where I want to go next."

    $ visit_person("eddie", "c", 1)
    jump move_location

label eddie_c_4:
    $ scene_setup(0, "Friday", True, len(days["c"][2]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Things are coming to an end.[wait_1] Sergei’s notes have given me more information about how my psychic powers work than I’d ever have thought possible."
    lloyd_narrating neutral "I’ve learned about the existence of others with extrasensory abilities and that the killer eliminated them in an attempt to gain powers for themself."
    lloyd_narrating neutral "The only thing that I’m lacking is the remainder of Sergei’s notes, which should teach me how to control my precognitive visions and allow me to find the killer."
    lloyd_narrating neutral "Until I can meet with Cat tonight and retrieve the rest of Sergei’s research, I’d like to investigate the killer’s previous victims."
    lloyd_narrating neutral "Discovering who exactly they were and how the killer found them may prove to be useful.[wait_1] Knowing more about them will be important to me in the future."
    lloyd_narrating neutral "I’m going to investigate them at the newspaper, where there may be some information about them."
    lloyd_narrating neutral "I travel eastwards from my current location, walking along the busy streets."
    lloyd_narrating neutral "I feel unusually impatient as I walk and have to refrain from snapping at slow pedestrians and others blocking the path."
    lloyd_narrating neutral "I know that I’m not truly impatient because of them, however.[wait_1] It’s the thought of how long I have to wait before seeing Cat that’s affected my temper."
    lloyd_narrating neutral "After I see her things will come to a close, but until then all that I can truly do is wait."
    if (person_visited("eddie", "c", 1)):
        lloyd_narrating neutral "I enter the newspaper and as I did yesterday ask to see Eddie."
        lloyd_narrating neutral "The receptionist places a phone call, asking me to be patient while she organises it.[wait_1] Once she’s finished I’m directed through to the same room that I was in previously."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "While I’m waiting for Eddie to arrive I look through my photos from the last few days."
        lloyd_narrating neutral "Most of them are of still imagery and architecture, unrelated to my investigation into the killer, but a few could be said to be related."
        lloyd_thinking thinking "Which ones would I want to use...?"
    elif (person_visited("eddie", "c", 0)):
        lloyd_narrating neutral "I enter the building that the newspaper’s offices are situated in."
        lloyd_narrating neutral "The receptionist I’ve previously dealt with is engaged in a phone call, and I decide to wait for her to be free rather than risk ejection from another of the receptionists."
        lloyd_narrating neutral "Once she’s finally free, I’m easily directed to the same room that I was previously in."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "Eddie isn’t in the room yet, which isn’t surprising."
        lloyd_narrating neutral "I take out my camera and scroll through the gallery of the last few days’ worth of shots." 
        lloyd_narrating neutral "Very few could be said to be related to my investigation into the killer, but there are enough present for me to work with. "
        lloyd_thinking thinking "Which ones look the best...?"
    else:
        lloyd_narrating neutral "I haven’t been to the building that houses the newspaper’s offices since Tuesday."
        lloyd_narrating neutral "In spite of that the receptionist I speak to recognises me, and gladly arranges for another meeting with Eddie."
        lloyd_narrating neutral "I’m slightly surprised that he’s free once again to see me, but appreciate the good fortune regardless.[wait_1] Less explaining will be necessary."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "The room is completely empty, which suits me fine."
        lloyd_narrating neutral "I scroll through the gallery on my camera to see what shots I have from the past few days while I have the opportunity. "
        lloyd_narrating neutral "Only a few of them are even vaguely related to the investigation into the killer."
        lloyd_thinking thinking "I don’t have any hard evidence...[wait_1]but they could complement something quite well..."
    
    $ rewind_point = "eddie_c_4_rewind"

label eddie_c_4_rewind:
    if (person_visited("eddie", "c", 1)):
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_166"
        show screen psychic_powers
        eddie "Chen.[wait_1] I told you not to come by right away."
        eddie "I haven’t found anything on Sergei yet."
        lloyd neutral "Hello, Eddie.[wait_1] I’m here regarding something else."
        $ current_thought = "eddie_thought_167"
        eddie "More grunt work?[wait_1] Lucky me."
        lloyd_narrating neutral "Despite his words Eddie sits down in a seat.[wait_1] I notice that today he’s brought a notepad and pen with him."
        lloyd neutral "Let me tell you what I’ve found out."
    elif (person_visited("eddie", "c", 0)):
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_168"
        show screen psychic_powers
        eddie "Chen.[wait_1] What do you need me for?"
        eddie "If you’re still trying to find the guy with the funny moustache, you’re out of luck.[wait_1] Go somewhere else."
        $ current_thought = "eddie_thought_169"
        lloyd neutral "I’m not here regarding him, Eddie.[wait_1] Things have moved along quite a bit since I last saw you."
        eddie "You mind telling me what exactly the go is?"
        lloyd neutral "Certainly.[wait_1] Let me tell you what I’ve discovered."
    else:
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_170"
        show screen psychic_powers
        eddie "So, you finally remembered me, Chen."
        eddie "Didn’t think that I was any use to you any more, did you?[wait_1] Did you think that I was lying about Docherty being dead?"
        $ current_thought = "eddie_thought_171"
        lloyd neutral "It’s nothing like that, Eddie.[wait_1] I’ve had some more pressing matters to attend to."
        eddie "Right, right.[wait_1] Mind letting me in on the big secret?"
        lloyd neutral "Of course.[wait_1] Let me tell you what I’ve discovered."
    $ current_thought = "eddie_thought_172"
    lloyd neutral "As of last night I’ve found out some vital information from a source.[wait_1] I’d rather not go into what the information is or who the source is, but I believe that I’m close to stopping the killer."
    eddie "So what do you need from me, if you’re that good?[wait_1] You just looking for someone to brag to?"
    $ current_thought = "eddie_thought_173"
    lloyd neutral "Not in the slightest.[wait_1] I’ve found out some information about prior victims of the killer from before I initially became aware of them."
    lloyd neutral "I’d like to find out more about them and who exactly they were.[wait_1] It could be important."
    lloyd_thinking thinking "It won’t be important just yet.[wait_1] But when it is..."
    $ swap_sprites("eddie_unimpressed")
    if (not person_visited("eddie", "c", 1)):
        $ current_thought = "eddie_thought_174"
    else:
        $ current_thought = "eddie_thought_175"
    eddie "Hmm.[wait_1] What do you know about them so far?"
    $ current_thought = "eddie_thought_176"
    lloyd neutral "The most relevant information is their names.[wait_1] Charles Eisenhardt and Morty Telemachus."
    lloyd neutral "Would you be able to look into them?"
    eddie "I can do it right now if you want.[wait_1] If their deaths were reported by us at any point we might have whatever information was released to the press by the cops."
    lloyd neutral "Really?[wait_1] That would be helpful."
    eddie "Yeah, give me a few."
    hide eddie_unimpressed with quick_dissolve
    hide screen psychic_powers
    scene black_bg with quick_dissolve
    lloyd_narrating neutral "I wait for Eddie for around ten minutes.[wait_1] In that time I go through the rest of my camera’s gallery, marking several shots that I’m unhappy with on a second viewing."
    scene office_interview_room with slow_dissolve
    $ swap_sprites("eddie_unimpressed")
    $ current_thought = "eddie_thought_177"
    show screen psychic_powers
    eddie "Alright, Chen.[wait_1] I hope you’re not squeamish, because I did find out some stuff on how the two of them died."
    eddie "Is that relevant to you?"
    lloyd neutral "It can’t hurt to know it."
    $ current_thought = "eddie_thought_178"
    eddie "Right, so first victim:[wait_05] Charles Eisenhardt."
    eddie "According to the coroner’s report, he was shot with a bullet that went straight through his spine, probably from the back."
    eddie "If he’d survived it he probably wouldn’t have been able to walk; he’d have needed to use a wheelchair or something similar to get around."
    eddie "Lucky for him since it did kill him, he didn’t have to deal with that nightmare."
    lloyd_thinking thinking "Eddie considers dying to be preferable to being disabled?"
    $ current_thought = "eddie_thought_179"
    eddie "There’s evidence that he tried dragging himself somewhere for help, increasing the likelihood that he was immediately paralysed."
    $ current_thought = "eddie_thought_180"
    lloyd neutral "Was he found by anybody before he died?"
    eddie "No, but somebody did find him shortly afterwards."
    eddie "The weird thing is that she said that she heard him calling for help –[wait_05] but his body was easily several blocks away from where was.[wait_1] She couldn’t have heard him over that distance, not with all the ambient noise."
    lloyd_thinking thinking "Was Eisenhardt able to reach out with his mind to contact this person?[wait_1] And if so, could that have meant that she inherited his powers?"
    $ current_thought = "eddie_thought_181"
    eddie "Next victim:[wait_05] Mortimer Telemachus.[wait_1] Or Morty, if you prefer."
    eddie "Police reported that he was shot in the lung, from the front."
    eddie "The injury caused intense internal bleeding which filled up said lung; while he wasn’t going to survive the blood loss, he effectively drowned in his own blood before that did him in."
    lloyd_thinking thinking "The man with the white streak was shot from the front as well."
    lloyd_thinking thinking "Did the killer change his tactic depending upon the target’s abilities?[wait_1] Or were they simply being opportunistic?"
    lloyd neutral "Interesting that this time the bullet came from the front."
    $ current_thought = "eddie_thought_182"
    eddie "That’s not even the most interesting part.[wait_1] Apparently it was a magic bullet that killed him."
    lloyd neutral "What do you mean?"
    eddie "The bullet exited his body, but the angle it came out at doesn’t match the angle it entered."
    $ current_thought = "eddie_thought_183"
    lloyd neutral "Could it have ricocheted off some bone?"
    eddie "You think the doc didn’t fucking consider that?[wait_1] Even factoring that in, the angle’s impossible."
    lloyd_thinking thinking "Could Morty have had telekinetic powers?[wait_1] Perhaps he tried to make the bullet veer away and miss him, but it was travelling too fast for him to do anything beyond adjusting its trajectory."
    $ current_thought = "eddie_thought_184"
    eddie "Anyway, that’s everything I got from the initial police report.[wait_1] Good enough for you, Chen?"
    lloyd neutral "That’s plenty, Eddie.[wait_1] Thank you."
    eddie "Yeah, yeah.[wait_1] Don’t come back in a hurry, Chen –[wait_05] this place is a lot nicer without you in it."
    hide eddie_unimpressed with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "With no more information to be gained from Eddie I leave the building."
    lloyd_narrating neutral "It’s time to think about where I want to go next."

    $ visit_person("eddie", "c", 2)
    jump move_location

label eddie_d_3:
    $ scene_setup(0, "Thursday", True, len(days["d"][0]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    sergei "{size=-8}Jack...[wait_05]he’s trying to kill all of us...[wait_05] Y-you need...[wait_05]to...{/size}"
    lloyd_narrating neutral "Those were the last words that Sergei Maskelyne ever spoke."
    lloyd_narrating neutral "They’ve been branded into my mind as though by an iron; I don’t think that I could forget them if I tried."
    lloyd_narrating neutral "So many questions are raised by them.[wait_1] Who is the “all of us” that Sergei is speaking of?"
    lloyd_narrating neutral "What needs to be done?[wait_1] And most importantly, who is Jack, and what is their relationship to Sergei?"
    lloyd_narrating neutral "I need to find the answers to the questions.[wait_1] If I can’t then Sergei’s death will have been in vain and I can’t live with that situation."
    lloyd_narrating neutral "I can’t have Docherty get away with another murder, the same way that he got away with killing the man with the white streak.[wait_1] I need to find out who Jack is."
    lloyd_narrating neutral "To do that I’m going to head to the newspaper and see what information I can find there about Sergei, any associates of his, and whether any of them are named Jack."
    lloyd_narrating neutral "To get to the offices of the newspaper I have to head eastwards.[wait_1] The sun is shining brightly as I walk, its glare heavy and oppressive."
    lloyd_narrating neutral "It’s hard to ignore the heat of it on my face, and I wonder how badly I could be getting sunburnt.[wait_1] I might need to invest in sunscreen if the weather is similarly warm tomorrow, or at the very least a hat."
    if (person_visited("eddie", "c", 0)):
        lloyd_narrating neutral "I enter the skyscraper that hosts the newspaper and approach the receptionist.[wait_1] Just like yesterday, I’m let through to talk to Eddie."
        lloyd_narrating neutral "I wonder what sort of relationship he has with the rest of the office that he’s consistently assigned to interviews."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "I don’t have to wait for long before Eddie comes charging into the room."
    else:
        lloyd_narrating neutral "I enter the skyscraper that hosts the newspaper’s offices on the ground floor and make my way over to the receptionist."
        lloyd_narrating neutral "I haven’t called ahead this time so I’m a little wary that Eddie may not be free, but the receptionist remembers me and tells me that they’ll send him over."
        scene office_interview_room with slow_dissolve
        lloyd_narrating neutral "I can practically hear the pictures on the wall shaking as Eddie stomps his way over to the room."
    
    $ rewind_point = "eddie_d_3_rewind"

label eddie_d_3_rewind:
    if (person_visited("eddie", "c", 0)):
        $ swap_sprites("eddie_angry")
        $ current_thought = "eddie_thought_185"
        show screen psychic_powers
        eddie "Alright, Chen.[wait_1] Let’s get this over with."
        eddie "I’ve got a lot of important stuff to do, and a tight deadline to finish it by.[wait_1] The faster that you can give me your dumb request, the faster I can tell you to piss off."
        lloyd neutral "Hello, Eddie.[wait_1] I’d rather you not do that."
        if (check_boolean("eddie_investigates_sergei")):
            $ current_thought = "eddie_thought_186"
            eddie "Why should I help you?"
            eddie "I looked into that guy in the suit for you, and then you didn’t even bother coming by.[wait_1] Was it important or wasn’t it?"
            lloyd neutral "I take it that you found out about him?"
            $ current_thought = "eddie_thought_187"
            eddie "Yeah.[wait_1] Sergei Maskelyne.[wait_1] Does some shitty little magic act."
            lloyd_thinking thinking "He’s not incorrect."
            $ current_thought = "eddie_thought_188"
            lloyd neutral "I know.[wait_1] I was able to see some of his act last night.[wait_1] Prior to his death."
        else:
            $ current_thought = "eddie_thought_189"
            eddie "Why should I help you?[wait_1] If you had your way, I’d never get any work done; I’d just be a damn bleeding heart throwing himself at other peoples’ problems."
            $ current_thought = "eddie_thought_190"
            lloyd neutral "I don’t need you to solve everything for me, Eddie.[wait_1] As a matter of fact, I was able to find the man in the loud suit."
            eddie "Brilliant.[wait_1] What do you need me for, then?"
            $ current_thought = "eddie_thought_191"
            lloyd neutral "You might be interested in hearing what happened last night.[wait_1] He died."
        eddie "Wait, really?[wait_1] He really died, like you said he would?"
        lloyd neutral "I did tell you that I thought he was in danger."
    else:
        $ swap_sprites("eddie_angry")
        $ curent_thought = "eddie_thought_185"
        show screen psychic_powers
        eddie "Chen.[wait_1] I don’t know why I’m so surprised; I should have known that my day could have always gotten worse."
        eddie "What do you want from me?"
        lloyd neutral "Hello, Eddie.[wait_1] I’d like to talk to you further about the story I discussed with you the other day. "
        lloyd neutral "I’m seeking a new lead."
        eddie "And is this one also going to amount to nothing?[wait_1] Is it going to be an actual lead, or is it going to be a waste of my time?"
        eddie "The answer is none of the above, because whatever it is, I don’t care."
        $ current_thought = "eddie_thought_192"
        lloyd neutral "I think you’ll care once I tell you about last night.[wait_1] I was following up a lead and encountered Allan Docherty."
        eddie "Wait, what?"
    $ current_thought = "eddie_thought_193"
    eddie "Give me the whole story, Chen.[wait_1] And don’t leave any details out –[wait_05] I wouldn’t expect you to know this, but even the small bits can matter when you’re looking at the big picture."
    if (not person_visited("eddie", "c", 0)):
        lloyd neutral "I’d found evidence that a man named Sergei Maskelyne was going to be targeted by Docherty."
        lloyd neutral "I didn’t want that to happen so I asked around for where I could find him.[wait_1] He was at a small music venue, performing that night."
        eddie "So he was in a band?"
        $ current_thought = "eddie_thought_194"
        lloyd neutral "No.[wait_1] He was a stage magician."
        eddie "Uh-huh."
    else:
        $ current_thought = "eddie_thought_195"
        lloyd neutral "I’d discovered where Sergei Maskelyne, the man in the loud suit, was going to be last night.[wait_1] His magic act was to be performed in a small music venue."
    $ current_thought = "eddie_thought_196"
    lloyd neutral "I bought a ticket for the venue and entered.[wait_1] I was hoping to talk to him before the show started and warn him about what I’d seen coming."
    eddie "What do you mean, what you’d seen coming?"
    $ current_thought = "eddie_thought_197"
    lloyd neutral "I mean metaphorically.[wait_1] As I’d found evidence that he was a target of Docherty’s, it was likely that – "
    eddie "I know what you mean, Chen![wait_1] Just keep going with the damn story."
    $ current_thought = "eddie_thought_198"
    lloyd neutral "I wasn’t able to speak with him before the show.[wait_1] All that I could do was wait for it to begin."
    eddie "No shit, Chen.[wait_1] Get to the interesting parts."
    lloyd neutral "He performed the first half of his act and then took a break for intermission.[wait_1] I was impatient for it to finish; I wanted to talk to him as soon as possible."
    $ current_thought = "eddie_thought_199"
    lloyd neutral "Then there was a loud noise.[wait_1] It sounded like a gunshot."
    lloyd_narrating neutral "Eddie grunts slightly, but otherwise makes no indication that he cares that much about the climax of my story."
    lloyd neutral "I ran onto the stage and made my way backstage.[wait_1] I wanted to reach Sergei and check what state he was in, but instead –"
    $ current_thought = "eddie_thought_200"
    $ pause_for_mind_read()
    eddie "Here’s where you ran into Docherty?[wait_1] Backstage?"
    lloyd neutral "Correct.[wait_1] He had a gun, and he hit me with the butt of it."
    eddie "You’re not lying to me, are you?[wait_1] If he wanted to get you out of the way, why wouldn’t he shoot you?"
    lloyd neutral "I couldn’t tell you."
    lloyd neutral "Maybe he was worried that more noise would bring more people running, making it harder for him to escape."
    lloyd neutral "Maybe he was out of bullets."
    lloyd neutral "Maybe he didn’t want to risk getting bloodstains on his clothes."
    lloyd_thinking thinking "Whatever the reason was, I’m lucky.[wait_1] My psychic powers wouldn’t have stopped a bullet."
    $ current_thought = "eddie_thought_201"
    eddie "Hmm.[wait_1] Guess that makes sense." 
    eddie "Then what happened?"
    lloyd neutral "I picked myself up and made my way further backstage, to Sergei.[wait_1] I found him, but –"
    $ swap_sprites("eddie_unimpressed")
    $ current_thought = "eddie_thought_202"
    eddie "Hang on a sec.[wait_1] You didn’t go after Docherty?"
    lloyd neutral "No, Eddie.[wait_1] As I said, he’d hit me, and –"
    eddie "So?[wait_1] He didn’t shoot you, Chen.[wait_1] You picked yourself up." 
    eddie "Why didn’t you run after him?"
    lloyd neutral "I was more concerned with Sergei’s health.[wait_1] Not to mention that Docherty had a gun."
    eddie "Sounds to me more like you were just too scared.[wait_1] Too much of a coward."
    $ current_thought = "eddie_thought_203"
    lloyd neutral "...As I was saying, I found Sergei, but he was too far gone.[wait_1] Docherty had fatally wounded him."
    eddie "So it {i}was{/i} a waste of time to go to him instead of pursuing Docherty."
    $ current_thought = "eddie_thought_204"
    lloyd neutral "Not entirely.[wait_1] I heard his last few words."
    eddie "So what?[wait_1] We already know who the killer is."
    lloyd neutral "But we don’t know who his next target is.[wait_1] This is why I’ve come here today –[wait_05] Sergei mentioned someone named Jack, and I think we should try to find him."
    lloyd_narrating neutral "Eddie screws up his face in distaste."
    $ current_thought = "eddie_thought_205"
    eddie "“Jack”?[wait_1] That’s all that you have?[wait_1] No surname?"
    lloyd neutral "He wasn’t exactly in a state of health to give me all of the pertinent details."
    eddie "Yeah, which means that it’s not worth finding this guy.[wait_1] It’s going to be a lot of time and effort, and it’ll probably take too long."
    lloyd_thinking thinking "How can I convince Eddie to help me?"
    menu:
        "Suggest he look into Docherty" (locked=not check_boolean("eddie_interested_docherty"), message="You have not read the related thought"):
            $ current_thought = "eddie_thought_206"
            lloyd neutral "If you won’t look into Jack, would you be willing to look into Docherty?"
            $ current_thought = "eddie_thought_207"
            eddie "I was thinking that it’s kinda weird that you ran into him when he’s supposed to be dead.[wait_1] I even saw his death certificate myself."
            $ current_thought = "eddie_thought_208"
            lloyd neutral "I can’t tell you what’s going on."
            lloyd neutral "But the man I saw was definitely Allan Docherty, alive and well.[wait_1] Finding out how he’s alive would be useful."
            eddie "Yeah...[wait_05]you make a good point, Chen.[wait_1] Alright, I’ll help you out, just this once."
            $ current_thought = "eddie_thought_209"
            lloyd neutral "Be careful, Eddie."
            $ swap_sprites("eddie_arrogant")
            eddie "What, you think that I’ll be in danger?"
            lloyd neutral "You could be."
            $ current_thought = "eddie_thought_210"
            eddie "Please.[wait_1] I keep a gun in my desk drawer." 
            eddie "Any sort of trouble, I’ll blow ‘em to bits."
            lloyd_thinking thinking "I can’t tell how serious he is."
            lloyd neutral "Whatever you can find out should be useful.[wait_1] Thank you, Eddie."
            $ current_thought = "eddie_thought_211"
            eddie "Come by tonight if you can.[wait_1] I don’t want to waste any more time on this than necessary."
            lloyd neutral "If I’m able to, I will."
            hide eddie_arrogant with quick_dissolve
            hide screen psychic_powers
            lloyd_narrating neutral "Eddie scoffs before standing up from the table and leaving the room."
            lloyd_narrating neutral "Apparently that’s all the time he deigns to spend on me."
            $ add_boolean("eddie_investigates_docherty2")
        "Remind him that Jack could die":
            $ current_thought = "eddie_thought_212"
            lloyd neutral "Sergei said that Docherty was after “all of us”, Eddie, when referring to Jack." 
            lloyd neutral "Jack could die if we don’t find them."
            eddie "Yeah, and he could also die if he gets in a car crash, or has a shitty immune system."
            eddie "It’s not my job to save people, Chen.[wait_1] I don’t know why you think it’s yours."
            $ current_thought = "eddie_thought_213"
            lloyd neutral "It’s the right thing to do."
            eddie "It is?[wait_1] Where was this attitude when we worked together, Chen?"
            eddie "Why didn’t you care so much for other people then?"
            lloyd neutral "I..."
            lloyd_thinking thinking "I don’t remember how I treated him then.[wait_1] I don’t know what will assuage him."
            $ current_thought = "eddie_thought_214"
            eddie "Yeah, exactly.[wait_1] Now piss off, and let me do my job."
            eddie "If you want to try and find this Jack guy, do it on your own time."
            hide eddie_unimpressed with quick_dissolve
            hide screen psychic_powers
            lloyd_narrating neutral "Eddie leaves the room.[wait_1] I’ve missed my opportunity to convince him."
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I leave the building and start thinking about my next destination."

    $ visit_person("eddie", "d", 0)
    $ update_timeline_booleans("d", 3, len(days["d"][0]), ["eddie_interested_docherty", "eddie_investigates_docherty2"])
    jump move_location

label eddie_e_4:
    $ scene_setup(0, "Friday", True, len(days["e"][0]) + 1, 4, True, True)
    scene office_interview_room with slow_dissolve
    jack_possessing_thinking smug "Alright, they let me into this nice swanky room without any problems.[wait_1] Probably safe to say that they wouldn’t have done that if they weren’t already interested in what I’ve got." 
    jack_possessing_thinking smug "How much can you sell a single photo for, anyway?[wait_1] I’ll start the bidding at about $500 and can prolly get them up to a grand each with a bit of haggling."
    $ rewind_point = "eddie_e_4_rewind"
    
label eddie_e_4_rewind:
    $ swap_sprites("eddie_unimpressed")
    $ current_thought = "eddie_thought_237"
    show screen psychic_powers
    reporter "Chen.[wait_1] I thought you weren’t coming by until this evening."
    jack_possessing_thinking smug "So Lloyd’s already started some discussions?[wait_1] Nice, that should make this go a bit faster."
    $ current_thought = "eddie_thought_238"
    jack_possessing smug "Well, yeah, that was the original plan.[wait_1] But then I thought about it and was like, “Why shouldn’t we get the ball rolling early on? There’s good money to be made here.”"
    reporter "You mean in the story we’ll put together?[wait_1] About Docherty?"
    $ current_thought = "eddie_thought_239"
    jack_possessing worried "The story?"
    $ swap_sprites("eddie_angry")
    reporter "C’mon, Chen, don’t joke around.[wait_1] The story you’ve been talking to me about whenever you visit?"
    reporter "The one that came to a pretty damn unforgettable climax last night, when Docherty tried killing us both?"
    jack_possessing_thinking worried "Shit.[wait_1] This is about something completely different."
    jack_possessing_thinking worried "I’ll just have to roll with it for now and try to shift the topic to selling photos later on."
    $ current_thought = "eddie_thought_240"
    jack_possessing smug "Well, yeah, obviously we’ll talk about that."
    reporter "So why couldn’t you wait until tonight to come by?[wait_1] It’s a miracle that the police let me go, and I’ve barely put together any sort of plan for us."
    $ current_thought = "eddie_thought_241"
    $ pause_for_mind_read()
    jack_possessing smug "So I was going to wait until tonight, just like we discussed, obviously.[wait_1] But then I was thinking about it and I was like, “Is, um, my mate going to be okay after last night?[wait_1] When we were nearly killed?”"
    jack_possessing smug "So I thought I should come by and talk to you about it now.[wait_1] But if it’s still too raw, we can talk about some photos I’ve got."
    jack_possessing_thinking smug "Think I managed to pull that off."
    reporter "..."
    $ swap_sprites("eddie_smiling")
    reporter "You know, Chen, you’re not as bad as I remember."
    $ swap_sprites("eddie_angry")
    $ current_thought = "eddie_thought_242"
    reporter "I mean, it’s not like you’re that great.[wait_1] You’re fine, I guess."
    reporter "But you probably don’t deserve what happened to you at {i}The Brief{/i}."
    jack_possessing_thinking angry "The fuck is {i}The Brief{/i}?"
    $ current_thought = "eddie_thought_243"
    jack_possessing worried "Uh, yeah, well, you know how it is –[wait_05] greedy bastards are always taking the best stuff for themselves;[wait_05] they never want to share anything."
    reporter "Are we talking about the same thing, Chen?[wait_1] I heard you were fired ‘cos you objected to how they were using your photos."
    $ current_thought = "eddie_thought_244"
    jack_possessing smug "Yeah, obviously we’re talking about the same thing![wait_1] They took my photos and made a whole lot of profit for themselves; they didn’t want to share any of it with me."
    jack_possessing smug "All that even though they were some of the best photos of my career;[wait_05] I should’ve spread them around to all sorts of places."
    reporter "That’s what you wanted to do with them?"
    jack_possessing smug "Well, yeah, obviously.[wait_1] What did you think I had planned?"
    reporter "Way I heard it, you didn’t like those photos."
    reporter "You’d taken a whole lotta photos framing the homeless in a sympathetic light, since you thought the article was going to be raising awareness about the problem."
    reporter "I heard that you only took the more critical shots because they told you to, “for balance,” and then those were the only ones they used."
    reporter "Supposedly they’d lied to you about the article, and that it was actually criticising the homeless, and for that you got into an argument which led to them firing you."
    jack_possessing_thinking angry "If that’s true, then Lloyd’s an idiot."
    jack_possessing_thinking angry "Why would you stick your neck out for other people that much?[wait_1] He should’ve just kept his head down and done what they told him to."
    $ current_thought = "eddie_thought_245"
    jack_possessing smug "That’s one side of the story."
    reporter "Is it the truth, or isn’t it?"
    jack_possessing_thinking worried "He’s asking way too many questions about Lloyd’s past, and I don’t know the answers."
    $ current_thought = "eddie_thought_246"
    jack_possessing smug "The real question isn’t whether it’s the truth or not.[wait_1] The real question is:[wait_05] how’s your own work going?"
    $ swap_sprites("eddie_unimpressed")
    reporter "Pretty bullshit.[wait_1] I’m always getting asked to help people with their work, or do a task for somebody that they reckon they don’t have time for."
    reporter "I wish they’d cut it out –[wait_05] I seem to be the only person who realises we’re supposed to be competitors, not friends."
    jack_possessing worried "Whaddya mean by competitors?"
    reporter "Think about it, Chen.[wait_1] There’s only so many people that can stand out and get promoted, right?"
    reporter "They’re not gonna choose it randomly –[wait_05] they’re going to go for the people who do the best work.[wait_1] That means we all need to focus on our own tasks if we want to move ahead."
    reporter "At least, that’s what I want to do, but all my colleagues seem to think that I’m their dedicated help desk.[wait_1] It’s ridiculous."
    $ current_thought = "eddie_thought_247"
    jack_possessing worried "It’s not worth it, though.[wait_1] Sure, getting promoted means more money –[wait_05] but it also means more work and responsibilities."
    jack_possessing smug "There’s way easier ways to make money quickly."
    reporter "Who said that it’s about the money?[wait_1] I don’t care about that half as much as I care about the position."
    reporter "I want to be an editor at the very least.[wait_1] I want to be able to choose what stories we’re putting about and what we’re saying about them."
    $ current_thought = "eddie_thought_248"
    reporter "I want to control the narrative of the story and only let people hear what they should be hearing.[wait_1] That’s what’s important to me."
    $ current_thought = "eddie_thought_249"
    reporter "Speaking about stories –[wait_05] we were going to talk about last night, weren’t we?"
    jack_possessing_thinking worried "I want to sell him these photos...[wait_05]this had better be quick."
    jack_possessing smug "Yeah, of course."
    jack_possessing smug "What were you thinking about it?[wait_1] Happy to follow your lead."
    $ swap_sprites("eddie_unimpressed")
    reporter "Firstly, tell me what you think of this:[wait_05] you know how Docherty said that name last night?[wait_1] Killian Morgensen."
    jack_possessing_thinking angry "Killian![wait_1] Bastard!"
    jack_possessing angry "Yeah.[wait_1] How could I forget?"
    $ current_thought = "eddie_thought_250"
    reporter "Well, get this –[wait_05] a bit after I came in today, I got a call from reception."
    reporter "I thought it was you coming in at first, but then they told me the name.[wait_1] Guess who?"
    jack_possessing angry "...Killian."
    reporter "Yeah, exactly.[wait_1] If I hadn’t heard his name from Docherty I prolly would have agreed to meet with him and see what he wanted, but it felt kinda creepy for him to just show up like that."
    reporter "So I told ‘em to not let him in.[wait_1] What do you think, though?"
    reporter "Should I have met with him?[wait_1] We’re going to need to do some research into what his relation to Docherty is, and talking to him might have given us a bit of a starting point."
    jack_possessing_thinking angry "No idea why Killian came here, but I can’t let this guy find out about him.[wait_1] At least not until after I’ve dealt with him."
    $ current_thought = "eddie_thought_251"
    jack_possessing smug "Y’know what, my guy?[wait_1] I think it’s probably better to just leave it."
    jack_possessing smug "Definitely just a dead end, I’d say."
    reporter "But Docherty said –"
    jack_possessing smug "He was probably lying.[wait_1] Trying to get us looking in the wrong direction."
    jack_possessing smug "It’s what I’d do, wouldn’t you?"
    $ swap_sprites("eddie_angry")
    reporter "C’mon, Chen.[wait_1] You’re pretty dumb, but you’re not {i}that{/i} dumb."
    reporter "Or are you afraid?" 
    $ current_thought = "eddie_thought_252"
    jack_possessing angry "You’re the idiot.[wait_1] You’re not going to find shit if you look into whoever this guy is."
    reporter "Chen, you idiot![wait_1] I don’t know what’s gotten into you –"
    $ current_thought = "eddie_thought_253"
    jack_possessing angry "You’re right, I am afraid.[wait_1] Afraid that if I work with you the story’ll go nowhere because you don’t know what you’re doing, you idiot."
    reporter "Fuck you, Chen.[wait_1] If you’re going to be that way then I don’t see a need to talk to you."
    hide eddie_angry with quick_dissolve
    jack_possessing_thinking smug "Heh heh.[wait_1] There we go, that got rid of him, and should delay him finding out about Killian."
    jack_possessing_thinking angry "Only –[wait_05] shit, I didn’t sell any photos!"
    scene black_bg with slow_dissolve
    jack_possessing_thinking smug "Well, whatever.[wait_1] I can come back another day and do that then."
    jack_possessing_thinking smug "I’ve got other places to be, anyway."

    $ visit_person("eddie", "e", 0)
    $ update_timeline_booleans("e", 4, len(days["e"][0]), ["eddie_sympathetic"])
    jump move_location