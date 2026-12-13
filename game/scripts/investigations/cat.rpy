label cat_investigation:
    $ play_music("cat")
    $ current_thought_block = "mind_read_cat"
    if (branch == "a" and day == 1):
        jump cat_a_1
    elif (branch == "a" and day == 2):
        jump cat_a_2
    elif (branch == "a" and day == 3):
        jump cat_a_3
    elif (branch == "a" and day == 4):
        jump cat_a_4
    elif (branch == "b"):
        jump cat_b_4
    elif (branch == "c" and day == 2):
        jump cat_c_2
    elif (branch == "c" and day == 3):
        jump cat_c_3
    elif (branch == "c" and day == 4):
        jump cat_c_4
    elif (branch == "d" and day == 3):
        jump cat_d_3
    elif (branch == "d" and day == 4):
        jump cat_d_4
    elif (branch == "e"):
        jump cat_e_4
    
    jump move_location

label cat_a_1:
    $ scene_setup(0, "Tuesday", True, len(days["a"][0]) + 1, 4, True, True)
    scene black_bg with quick_dissolve
    lloyd_narrating neutral "The power to delve into peoples’ minds and see the future."
    lloyd_narrating neutral "Those are the abilities that I’ve somehow been gifted."
    lloyd_narrating neutral "I know too little about them.[wait_1] There are still too many unanswered questions, and I need to discover the answers."
    lloyd_narrating neutral "So where’s the best place to find answers?[wait_1] A library."
    lloyd_narrating neutral "I travel southwards through the city, passing into an area that’s more verdant and green than the rest."
    lloyd_narrating neutral "The library is in the middle of a park, with large trees providing abundant shade throughout it."
    lloyd_narrating neutral "The weather is warm and gentle, making for a relaxing journey through the park."
    lloyd_narrating neutral "The library itself is a modern building of glass and concrete; a sturdy fortress that’s more than sufficient to protect its fragile contents."
    # SFX of a camera shutter
    lloyd_narrating neutral "I take out my camera and snap a few shots of it; it’s too picturesque to pass up the opportunity."
    lloyd_narrating neutral "Then I enter its thick walls, hoping that within is the information that I need."
    scene library_day with slow_dissolve
    lloyd_narrating neutral "It’s been several years since I was last in a library."
    lloyd_narrating neutral "The atmosphere takes me back to studying photography in university – the correlation between the camera’s aperture and depth of field; learning how to use bracketing; about what aperture type works best for which photo orientation."
    lloyd_narrating neutral "The library feels welcoming despite my relapse, and I feel regret that it’s been so long.[wait_1] As long as I’m between jobs there’s little reason not to visit more often."
    lloyd_narrating neutral "I walk over to the shelves where the books I’m seeking should be.[wait_1] The library’s online catalogue was promising – there were books about psychic research the CIA and Soviets were conducting in the 1960s, new age books about opening up your mind, records of unexplained phenomena, and more."
    lloyd_narrating neutral "It may all be fiction and unrelated to my powers, but it’s a place to start."
    lloyd_narrating neutral "That’s the plan.[wait_1] But plans have a way of not working out the way you desire."
    lloyd_narrating neutral "Every single one of the books is missing; gone from the shelf."
    lloyd_narrating neutral "It’s as though someone wanted to keep any knowledge about psychic abilities – no matter the exact topic – away from everybody else."
    lloyd_narrating neutral "This shouldn’t be happening.[wait_1] The catalogue claimed that most of the books were available."
    lloyd_narrating neutral "I make my way to the nearest desk and talk to a librarian."
    $ rewind_point = "cat_a_1_rewind"

label cat_a_1_rewind:
    $ swap_sprites("cat_neutral")
    $ current_thought = "cat_thought_01"
    show screen psychic_powers
    librarian "Can I...[wait_05]help you?"
    lloyd_narrating neutral "Her voice is soft and quiet, matching her demeanour."
    lloyd_narrating neutral "Her hands are lightly placed on the desk, at odds with the tension in her body."
    lloyd_narrating neutral "She seems withdrawn, as though she’s made of glass and is worried that touching something will shatter her into pieces."
    $ current_thought = "cat_thought_02"
    lloyd friendly "Hello.[wait_1] I was hoping to borrow some books here, but they aren’t on the shelf."
    $ current_thought = "cat_thought_03"
    lloyd_narrating neutral "I list the titles of several of the more promising books."
    lloyd_narrating neutral "The librarian takes it all in passively before typing them into her computer.[wait_1] Her keystrokes seem deliberately slow as she enters the terms."
    librarian "These books...[wait_1]they’ve been reserved."
    librarian "We’re holding them for someone...[wait_1]that’s why they’re not on the shelf."
    $ current_thought = "cat_thought_04"
    lloyd neutral "Every single one of them?"
    lloyd_narrating neutral "I run through the remaining books that I’d taken note of.[wait_1] Each one of them comes up as reserved on the librarian’s computer."
    $ current_thought = "cat_thought_05"
    librarian "If you want to borrow them...[wait_1]you’ll need to wait for them to be borrowed and returned."
    lloyd_narrating neutral "I feel a sense of frustration building within me."
    lloyd_narrating neutral "There are several other libraries in the city but I doubt they’ll have as large a range as this one."
    lloyd_narrating neutral "I could try looking at bookshops but the same problem applies."
    lloyd_narrating neutral "A thought then occurs to me."
    $ current_thought = "cat_thought_06"
    lloyd friendly "You said that they’re being held for someone – can I temporarily take them to a table and read through them?"
    lloyd friendly "If the person who reserved them arrives at the library they can still borrow them.[wait_1] I won’t be too long."
    lloyd_narrating neutral "Most of them will be irrelevant to my needs.[wait_1] All that I need to do is skim through them to see whether any mention details that match my newfound abilities."
    librarian "That’s...[wait_1]not how this works."
    librarian "They’ve been reserved...[wait_1]they need to be held for the person who’s borrowing them."
    $ current_thought = "cat_thought_07"
    lloyd neutral "I understand that, but I’m not going to prevent that person from borrowing them.[wait_1] I just want to look at them."
    $ swap_sprites("cat_cold")
    lloyd_narrating neutral "The librarian’s eyes narrow.[wait_1] She looks at me with venomous disgust as she speaks, the hatred naked on her face."
    $ current_thought = "cat_thought_08"
    $ pause_for_mind_read()
    librarian "Get out."
    lloyd neutral "...Pardon?"
    librarian "I’ve explained how this works...[wait_1]that they’re being kept aside for another patron."
    librarian "You’re not listening...[wait_1]or respecting the library.[wait_1] Get out."
    lloyd_narrating neutral "I’m tempted to mention something about the man in black."
    lloyd_narrating neutral "To say that if I read them then I can save lives."
    lloyd_narrating neutral "She wouldn’t believe me if I said so, though.[wait_1] Or she’d ask how it works."
    lloyd_narrating neutral "I do my best to convince her."
    $ current_thought = "cat_thought_09"
    lloyd neutral "You don’t understand.[wait_1] I need those books."
    lloyd neutral "If I read them then...[wait_05]it’s very important that I get access to them."
    lloyd_narrating neutral "But my best isn’t enough.[wait_1] She doesn’t care."
    $ current_thought = "cat_thought_10"
    librarian "I’m going to call security if you don’t leave now.[wait_1] Please don’t make a scene."
    lloyd_thinking thinking "Is there anything that I can say to convince her?"
    
    menu:
        "Give up":
            lloyd_thinking neutral "I’ve tried explaining it as best I can and she hasn’t listened to me at all."
            lloyd_thinking neutral "The longer I stay here the worse things will get."
            $ current_thought = "cat_thought_11"
            lloyd_thinking neutral "Fine.[wait_1] I’m leaving."
            $ current_thought = "cat_thought_12"
            librarian "Good.[wait_1] You’re not wanted."
            lloyd_thinking neutral "Her hostility goes beyond my disagreeing with the library’s rules...[wait_05]why is she so determined to keep me from those books?"
            hide cat_cold with quick_dissolve
            hide screen psychic_powers
            scene black_bg with slow_dissolve
            lloyd_narrating neutral "I exit the library as I said I would."
            lloyd_narrating neutral "I won’t find what I’m looking for today, and the librarian’s wrath is building."
            lloyd_narrating neutral "Once I’m outside I take out my phone and check the library’s catalogue again."
            lloyd_thinking neutral "...None of the books are marked as reserved."
            lloyd_thinking neutral "She was lying to me.[wait_1] But why?"
            lloyd_thinking neutral "I can return here another day and try to decipher the mystery."
            lloyd_thinking neutral "For now I should go elsewhere and see what else I can learn."
        "I know that the books aren’t here" (locked=not check_boolean("cat_books_missing"), message="You have not read the related thought"):
            lloyd_thinking neutral "She thought to herself that the books aren’t here."
            lloyd_thinking neutral "What’s going on?[wait_1] I’ll put pressure on her and see how she reacts."
            $ current_thought = "cat_thought_13"
            lloyd neutral "I know that the books aren’t here.[wait_1] How about you tell me where they actually are?"
            $ current_thought = "cat_thought_14"
            librarian "...[wait_1]I don’t need to answer anything...[wait_1]but security is just a button press away."
            $ current_thought = "cat_thought_15"
            lloyd neutral "Should I ask one of your coworkers if they can help me instead?"
            lloyd_narrating neutral "She freezes.[wait_1] I guessed correctly that her coworkers don’t know about the books being missing."
            lloyd_narrating neutral "I wait to see what her response is, and it finally comes."
            $ current_thought = "cat_thought_16"
            librarian "Of course they would be able to...[wait_1]but I’d rather keep them away from you."
            librarian "I can let you look at some of the books...[wait_1]if the person who reserved them doesn’t borrow them by the end of the day."
            lloyd_narrating neutral "She’s still sticking to her lie, but I don’t push it.[wait_1] I’ve made some progress for now."
            $ current_thought = "cat_thought_17"
            librarian "Can you return here...[wait_1]later tonight?"
            $ current_thought = "cat_thought_18"
            lloyd neutral "Possibly.[wait_1] I might have other engagements."
            $ current_thought = "cat_thought_19"
            librarian "If you do...[wait_1]ask for Cat if you can’t find me.[wait_1] Now...[wait_1]leave me alone."
            $ add_boolean("cat_name_discovered")
            hide cat_cold with quick_dissolve
            hide screen psychic_powers
            scene black_bg with slow_dissolve
            lloyd_narrating neutral "I do as she requests."
            lloyd_narrating neutral "This trip hasn’t been particularly fruitful but I made some progress."
            lloyd_narrating neutral "It could be worth returning here later tonight and taking a look at the books."
            lloyd_narrating neutral "If not then I can return another day."
    
    $ visit_person("cat", "a", 0)
    $ update_timeline_booleans("a", 1, len(days["a"][0]), ["cat_books_missing", "cat_name_discovered"])
    jump move_location

label cat_a_2:
    $ scene_setup(0, "Wednesday", True, len(days["a"][1]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I lost a large portion of my memories from last night."
    lloyd_narrating neutral "I have no idea why I went to that bar, why I drank so much, or what happened while I was there."
    lloyd_narrating neutral "It’s obvious that my psychic powers are to blame for the memory loss."
    lloyd_narrating neutral "I’ve been using them fairly liberally since I acquired them, without considering the side effects of them."
    lloyd_narrating neutral "There’s still too much that I don’t know about them or how they work."
    lloyd_narrating neutral "I need to research them, and the best place to do that is a library."
    lloyd_narrating neutral "If I can learn more about them I may be able to restore my missing memories."
    if (person_visited("cat", "a", 0)):
        lloyd_narrating neutral "Firstly I’ll need to convince that librarian to relinquish the books she does have."
        lloyd_narrating neutral "I’m confident that I can find an argument to persuade her today."
    lloyd_narrating neutral "I travel southwards through the city, to the large park where the library is located."
    lloyd_narrating neutral "It’s the largest in the city and so I believe I should focus my efforts on research here."
    lloyd_narrating neutral "There’s little sense in going after minnows while there are still sharks in the water."
    lloyd_narrating neutral "The open area of the park offers no cover from the chilly breeze that blows as I walk along a path, dragging a scattering of leaves in its wake."
    scene library_day with slow_dissolve
    lloyd_narrating neutral "A pair of sliding glass doors open up automatically and grant me access to the library."
    lloyd_narrating neutral "It’s as quiet as the stereotype goes, the sounds of mouses clicking, pages turning, and people walking being the closest to loud noises."
    lloyd_narrating neutral "As today is a weekday it’s not overly busy; most of the visitors appear to be the elderly, who simply want a quiet space to read in."
    if (person_visited("cat", "a", 0)):
        lloyd_narrating neutral "I don’t hold out any hope that the books I’m interested in have miraculously returned to the shelves."
        lloyd_narrating neutral "I make my way directly to the reception.[wait_1] The same librarian from yesterday is there today."
    else:
        lloyd_narrating neutral "The library’s online catalogue showed what looked like some promising books, but I don’t make my way to the shelves."
        lloyd_narrating neutral "Instead I walk over to the library’s reception desk."
        lloyd_narrating neutral "I’m hoping that somebody here can provide me with some recommendations."
    $ rewind_point = "cat_a_2_rewind"

label cat_a_2_rewind:
    $ remove_boolean("cat_investigates_murders")
    if (person_visited("cat", "a", 0)):
        $ swap_sprites("cat_neutral")
        $ current_thought = "cat_thought_29"
        show screen psychic_powers
        lloyd_narrating neutral "Three piles of books are before her."
    else:
        $ swap_sprites("cat_neutral")
        $ current_thought = "cat_thought_01"
        show screen psychic_powers
        lloyd_narrating neutral "The closest librarian has three piles of books before her."
    lloyd_narrating neutral "She’s making her way through one of them, opening the cover of each book and examining it for a moment, then placing it in one of the other two piles."
    lloyd_narrating neutral "I’m unsure what exactly she’s doing.[wait_1] Frankly, I don’t care."

    if (person_visited("cat", "a", 0)):
        lloyd_narrating neutral "I place my hands on the desk with enough force to make her look up.[wait_1] From her expression it’s clear that she recognises me."
        $ current_thought = "cat_thought_30"
        lloyd neutral "Looks like this library isn’t missing all of its books.[wait_1] Just the ones that would be helpful for its patrons to borrow."
        if (check_boolean("cat_name_discovered")):
            cat "Was that...[wait_1]supposed to be a quip?[wait_1] I don’t understand it."
            lloyd neutral "The point, Cat, is that I want to have a look at those books I was asking about yesterday."
            lloyd neutral "I won’t take no for an answer."
        else:
            librarian "Was that...[wait_1]supposed to be a quip?[wait_1] I don’t understand it."
            lloyd neutral "The point is that I want to have a look at those books I was asking about yesterday."
            lloyd neutral "I won’t take no for an answer...[wait_05]you."
            $ current_thought = "cat_thought_31"
            librarian "I go by Cat."
            $ add_boolean("cat_name_discovered")
            lloyd neutral "Okay, Cat.[wait_1] I won’t take no for an answer –[wait_05] I want those books."
    else:
        lloyd_narrating neutral "I clear my throat so that the librarian notices me.[wait_1] As she looks into my eyes, I wonder how much time she spends on her makeup each day."
        lloyd neutral "Hi.[wait_1] I’m Lloyd."
        librarian "Cat."
        lloyd_narrating neutral "I turn around, confused."
        lloyd neutral "In here?"
        $ current_thought = "cat_thought_31"
        librarian "No...[wait_1]I go by Cat."
        $ add_boolean("cat_name_discovered")
        lloyd neutral "Oh.[wait_1] Well, Cat, I’d like your assistance."
        $ current_thought = "cat_thought_32"
        lloyd_narrating neutral "I tell Cat what I’m looking for, asking about books on extrasensory research and unknown phenomena exhibited by people."
        lloyd_narrating neutral " I emphasise the need for concrete cases with evidence to back it up, not simple records of urban legends and tall tales."
        lloyd_narrating neutral "Her expression is completely blank throughout my description, and I’m unsure of what she’s thinking."
        lloyd_narrating neutral "Then, she speaks."
    
    $ current_thought = "cat_thought_33"
    cat "Those books aren’t available for you...[wait_1]to borrow.[wait_1] I can’t let you have them."
    lloyd neutral "I hear you, but I need to read them.[wait_1] They have information in them which could be very important to me."
    cat "They’re unavailable.[wait_1] I can’t give you books...[wait_1]that aren’t here in the library."
    if (person_visited("cat", "a", 0)):
        lloyd_thinking thinking "Exactly the same as yesterday.[wait_1] I shouldn’t have expected anything different from her."
        lloyd_thinking thinking "What could I say to get her to understand the importance?"
    else:
        lloyd_thinking thinking "When I browsed the library’s online catalogue earlier it showed that several of the books I’m interested in were available."
        lloyd_thinking thinking "I was hoping that she would simply give me some recommendations, but she’s insisting that they’re unavailable."
        lloyd_thinking thinking "That has to be a lie.[wait_1] What could I say to her to have her understand the importance?"
    
    menu:
        "There's been a death":
            $ add_boolean("cat_investigates_murders")
            $ current_thought = "cat_thought_34"
            lloyd_thinking "This might scare her off, and I don’t know how to tell her that it’s related to psychic research."
            lloyd_thinking "But if I tell her that somebody’s died, and that these books could help stop somebody else from dying, she might loosen up a bit."
            $ current_thought = "cat_thought_35"
            lloyd neutral "What if I told you that these books –[wait_05] the information in them –[wait_05] could save lives?"
            cat "Some books about...[wait_1]psychic phenomena?"
            $ current_thought = "cat_thought_36"
            lloyd neutral "It’s hard to explain.[wait_1] But I’m trying to stop a murder."
            lloyd_narrating neutral "I’m not expecting her to believe me.[wait_1] At best I’m expecting her to ask me how the information is related to stopping a murderer."
            lloyd_narrating neutral "But her reaction takes me by surprise."
            $ swap_sprites("cat_neutral")
            cat "That sounds serious.[wait_1] Tell me what’s happened."
            $ current_thought = "cat_thought_37"
            lloyd neutral "I –[wait_05] several nights ago I encountered a man who was bleeding out.[wait_1] I think that he had been shot."
            lloyd neutral "He spoke to me briefly before he –[wait_05] he didn’t make it."
            lloyd_narrating neutral "I’m keeping my voice low, not wanting to unsettle any patrons of the library or have them think that I’m disturbed."
            lloyd_narrating neutral "I’m surprised to see that Cat isn’t more unsettled herself."
            lloyd neutral "I think that he was killed by someone who –[wait_05] I think that he was killed by someone."
            lloyd neutral "That it was an intentional killing.[wait_1] And I think that the killer will strike again."
            $ current_thought = "cat_thought_38"
            cat "What makes you so certain that it’s a killer?[wait_1] Not a gangland killing...[wait_1]or a domestic dispute."
            lloyd_narrating neutral "I hesitate.[wait_1] It would be a valid question if I hadn’t seen a vision of the killer acting again."
            $ current_thought = "cat_thought_39"
            lloyd neutral "Call it a hunch."
            $ current_thought = "cat_thought_40"
            cat "I see.[wait_1] Has the killer ended the life of anybody other than this person that you found?"
            lloyd neutral "I don’t know.[wait_1] I’ve been more focused on the future than the past."
            $ current_thought = "cat_thought_41"
            cat "You’ve made a mistake.[wait_1] Finding connections between past victims will provide you with more information than one of those books will."
            cat "If he’s killed before and his victims have commonalities...[wait_1]you can narrow down his future victims."
            lloyd_narrating neutral "She makes a good point.[wait_1] The problem is that I don’t know whether the killer has acted before or not."
            $ current_thought = "cat_thought_42"
            lloyd neutral "How would I find whether he’s killed before?"
            lloyd neutral "I can’t exactly walk into a police station and ask them how many murder victims they’ve found recently."
            cat "Maybe not.[wait_1] But if there are victims then there will be reports."
            cat "I can find them for you."
            $ current_thought = "cat_thought_43"
            lloyd neutral "You will?[wait_1] Why would you help me?"
            cat "I’m a librarian.[wait_1] It’s what we do."
            lloyd neutral "Well...[wait_05]thank you, Cat."
            $ current_thought = "cat_thought_44"
            cat "Give me your phone number...[wait_1]I’ll send you any information that I find." 
            cat "But firstly...[wait_1]I’ll need to know everything about the victim that you found."
            lloyd_narrating neutral "I give her my phone number as requested then describe the man with the white streak."
            lloyd_narrating neutral "At her prompting I tell her when and where I found him, as well as what happened afterwards."
            $ current_thought = "cat_thought_45"
            cat "If I find any reports with similar information then I’ll share them with you."
            lloyd neutral "Thank you."
            cat "Is there anything else that I can help you with today?"
            lloyd_thinking neutral "She still hasn’t given me access to any of the books that I’m interested in."
            lloyd_thinking neutral "I still don’t know how I lost my memories or whether there’s any way to get them back."
            lloyd_thinking neutral "But she’s helping me out with the bigger picture.[wait_1] It’s probably best to stay on her good side."
            lloyd neutral "Nothing else, Cat."
            cat "Very well.[wait_1] Have a good day."
            hide cat_neutral with quick_dissolve
            hide screen psychic_powers
            lloyd_narrating neutral "She returns to her pile of books and I take the hint."
            lloyd_narrating neutral "I leave the library, wondering where I could find the way to recover my missing memories."
        "Tell her about my missing memories":
            $ current_thought = "cat_thought_34"
            lloyd_thinking thinking "I won’t tell her about my psychic powers and how they were responsible for removing some of my memories."
            lloyd_thinking thinking "It’s too dangerous to tell ordinary people about my abilities; I don’t know how she’d react."
            lloyd_thinking thinking "But I can tell her that I have a block of memories missing and that I believe the books will help me recover them."
            lloyd_thinking thinking "That should be safe enough."
            $ current_thought = "cat_thought_46"
            lloyd neutral "It’s important that I read those books.[wait_1] I’m missing a period of memories."
            lloyd_narrating neutral "Cat has been idly continuing her library work as I’ve been talking to her."
            lloyd_narrating neutral "But when I speak she pauses in her work and stares at me.[wait_1] After examining me for several seconds she speaks."
            $ current_thought = "cat_thought_47"
            cat "You have...[wait_1]amnesia?"
            lloyd neutral "Yes, that’s what missing memories means."
            $ current_thought = "cat_thought_48"
            lloyd neutral "Correct.[wait_1] Last night I remember going to bed at home, the same as any other night."
            lloyd neutral "I planned to get as much sleep as I could.[wait_1] For it to be an ordinary, if mundane, evening."
            lloyd neutral "But at some point I...[wait_05]woke up.[wait_1] I wasn’t in my apartment any more."
            lloyd_narrating neutral "The noises of the bar.[wait_1] The taste of alcohol in my mouth.[wait_1] A sticky sensation on my fingers."
            lloyd_narrating neutral "The experience is still vivid in my mind."
            cat "Interesting.[wait_1] You have no memory of waking up?[wait_1] Of leaving your apartment and travelling elsewhere?"
            lloyd neutral "None at all.[wait_1] It was as though I’d been thrown forwards in time."
            lloyd neutral "One moment I was drifting off, the next I was elsewhere."
            $ current_thought = "cat_thought_49"
            cat "Excuse me if this comes across as insensitive...[wait_1]do you have dissociative identity disorder?"
            lloyd neutral "Not to my knowledge."
            $ current_thought = "cat_thought_50"
            cat "Do you have any traumatic experiences in your past?"
            lloyd_thinking thinking "I saw a man die in front of me.[wait_1] I saw a vision of another man killing someone.[wait_1] Do they count?"
            lloyd neutral "Nothing more traumatic than the average person." 
            lloyd neutral "I take it that you think these could be explanations for my missing memories?"
            $ current_thought = "cat_thought_51"
            cat "I think that looking into mental illnesses will be more productive for you than looking into books on extrasensory research."
            lloyd_thinking thinking "She’s still pushing back against me.[wait_1] What’s in those books that she doesn’t want me to see?"
            lloyd neutral "Maybe it will be."
            lloyd neutral "But as a patron of the library I’m allowed to borrow what books I’d like.[wait_1] I’m permitted to read what I’d like, and if I am making a mistake, it’s on my head for making it."
            lloyd neutral "How do you think you’d feel if you were missing some of your memories?[wait_1] If you had an entire evening gone?"
            lloyd neutral "If I can’t get my memories back then I at least want answers."
            $ swap_sprites("cat_cold")
            $ current_thought = "cat_thought_52"
            cat "And why do you think that books about psychic phenomena and research will give you answers?"
            lloyd_thinking thinking "Do I tell her about my powers?[wait_1] That they’re responsible for wiping my memories?"
            lloyd_thinking thinking "...No."
            lloyd_thinking thinking "I don’t know how she’ll react, or why she’s so determined to keep me from the information."
            $ current_thought = "cat_thought_53"
            lloyd neutral "Call it a hunch."
            cat "Even if your hunch was right...[wait_1]that still wouldn’t make the books available."
            cat "I can’t check out books for you that aren’t here."
            lloyd_narrating neutral "I can see that I’m not winning this argument today."
            lloyd_narrating neutral "It’s a bitter pill to swallow, but she’s hostile enough to me already."
            lloyd_narrating neutral "I’m better off cutting my losses and leaving the library."
            $ current_thought = "cat_thought_54"
            lloyd neutral "Well...[wait_05]I hope that they’re available soon, then."
            cat "I hope for your sake...[wait_1]that they are as well."
            lloyd_thinking thinking "Keeping up the facade to the end."
            hide cat_cold with quick_dissolve
            hide screen psychic_powers
            lloyd_narrating neutral "Cat returns to her pile of books as though I’ve already left her."
            lloyd_narrating neutral "I take the hint and walk away.[wait_1] I won’t be gaining anything from the library today."

    scene black_bg with quick_dissolve
    $ visit_person("cat", "a", 1)
    $ update_timeline_booleans("a", 2, len(days["a"][1]), ["cat_named_discovered", "cat_investigates_murders"])
    jump move_location

label cat_a_3:
    $ scene_setup(0, "Thursday", True, len(days["a"][2]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I wouldn’t be progressing on the path I am now if it weren’t for Cat."
    lloyd_narrating neutral "She discovered who the first two victims of the man in black were."
    lloyd_narrating neutral "She suggested that I look into commonalities they have so that I could discover who the man in black will target next."
    lloyd_narrating neutral "If I visit her today she may be able to help me uncover who the man with the white streak is and what the three victims have in common."
    lloyd_narrating neutral "I head towards the south end of the city and step into the park."
    lloyd_narrating neutral "The sun is bright today, and few trees cast shade onto the main path of the park."
    lloyd_narrating neutral "I find myself wincing frequently as I walk towards the library."
    lloyd_narrating neutral "At the same time my mind is performing some calculations, trying to work out what ISO settings I’d be using on my camera if I wanted to take photos here."
    lloyd_narrating neutral "By the time I’m approaching the double glass doors of the library I’m feeling fairly sweaty."
    scene library_day with slow_dissolve
    lloyd_narrating neutral "The cool air conditioning of the library is a welcome relief from the heat outside."
    lloyd_narrating neutral "I decide that I’ll stay here for at least thirty minutes, regardless of what Cat says to me."
    lloyd_narrating neutral "The library is quieter today compared to yesterday.[wait_1] I realise soon enough that there are less people here today."
    lloyd_narrating neutral "No immediate reason for this leaps out to me."
    lloyd_narrating neutral "I walk to the library’s reception desk immediately, assuming that Cat will be there as she was yesterday."
    lloyd_narrating neutral "I'm wrong.[wait_1] From there I quietly walk around the library, trying to find where Cat might be."
    lloyd_narrating neutral "Eventually I give up and ask another librarian, who retrieves Cat from a small staff kitchen."
    $ rewind_point = "cat_a_3_rewind"

label cat_a_3_rewind:
    $ swap_sprites("cat_neutral")
    $ current_thought = "cat_thought_55"
    show screen psychic_powers
    lloyd_narrating neutral "Something about Cat looks different today.[wait_1] I can’t put my finger on it, but something about her has changed."
    $ current_thought = "cat_thought_56"
    lloyd neutral "Hello, Cat.[wait_1] I’m surprised that you weren’t working at the reception desk again."
    lloyd_narrating neutral "Cat is silent.[wait_1] I wonder whether I’ve spoken too quietly in the library, afraid to disturb the other patrons, and she hasn’t heard me."
    $ current_thought = "cat_thought_57"
    lloyd neutral "Hello, Cat.[wait_1] Did I disturb your break?"
    lloyd_narrating neutral "This time she reacts." 
    lloyd_narrating neutral "A heavy breath fills her chest for what feels like forever before releasing as a sigh."
    cat "No.[wait_1] What do you want?"
    lloyd_thinking thinking "She’s even more brusque than usual."
    lloyd_thinking thinking "Is it me?[wait_1] Or did something happen in her personal life?"
    $ current_thought = "cat_thought_58"
    lloyd neutral "Are you alright?"
    cat "I’m fine.[wait_1] What is it?"
    lloyd_thinking thinking "I tried."
    lloyd neutral "I’ve been thinking about the information you sent me last night about the former victims of our killer."
    lloyd neutral "Neither of them had anything in common, or if they did it wasn’t mentioned in either news report."
    lloyd_narrating neutral "I pause to allow Cat the space to comment."
    lloyd_narrating neutral "She doesn’t take the opportunity offered, staying silent."
    lloyd_narrating neutral "For a brief moment I wonder once again whether I’m speaking too quietly." 
    lloyd_narrating neutral "Eventually I have to continue."
    lloyd neutral "They must have some connection, however, or else the killer wouldn’t have targeted them."
    lloyd neutral "It got me thinking:[wait_05] what if their connection is the third victim?[wait_1] The one that I encountered?"
    lloyd neutral "Or what if the commonality is made more apparent through him?"
    $ current_thought = "cat_thought_59"
    cat "..."
    lloyd_narrating neutral "I continue on."
    lloyd neutral "The problem is that I don’t have enough information about the third man."
    lloyd neutral "At the moment all that I know is what he looked like and where he died.[wait_1] Can you help me find out who he was?"
    lloyd neutral "You did a stellar job finding that the killer had already claimed other victims."
    $ current_thought = "cat_thought_60"
    cat "...[wait_05]No."
    lloyd_narrating neutral "I shouldn’t be surprised by the reaction.[wait_1] Her silence has been sufficiently hostile by itself."
    lloyd_narrating neutral "But I’m still taken aback."
    lloyd neutral "Are you certain?[wait_1] I could really use your help."
    cat "Learn to use search engines yourself.[wait_1] The information is publicly available."
    lloyd_narrating neutral "I want to respect her wishes.[wait_1] I want to give her the space she needs to recover from whatever’s put her in her current state."
    lloyd_narrating neutral "Despite her claims it’s clear that she isn’t fine.[wait_1] But I haven’t come here to fold immediately at the first sign of resistance."
    $ current_thought = "cat_thought_61"
    lloyd neutral "I’d rather get your assistance.[wait_1] You were immensely helpful to me yesterday."
    lloyd neutral "If you won’t help me research the killer’s third victim, will you at least tell me what you know about him?"
    cat "I don’t know anything about him.[wait_1] I can’t help you."
    lloyd neutral "How can you be sure?[wait_1] I haven’t described him to you yet."
    lloyd neutral "You might have encountered him at some point before and learned something about him."
    $ current_thought = "cat_thought_62"
    cat "...Fine.[wait_1] Let’s get this over with."
    lloyd_narrating neutral "I describe the man with the white streak to Cat as best as I remember him."
    lloyd_narrating neutral "I include a description of his clothes, his body, and even what I think his voice sounded like."
    lloyd_narrating neutral "Cat displays the same stony countenance throughout the entire thing.[wait_1] It’s not a surprise when I finish describing the man and hear her response."
    $ current_thought = "cat_thought_63"
    cat "I’ve never seen this man before...[wait_1]in my entire life.[wait_1] He isn’t somebody that I know."
    lloyd neutral "Do you know how I could find out who he is?[wait_1] Where I can input the information I have about him, and get a response?"
    lloyd_narrating neutral "Once again, Cat sighs deeply."
    $ current_thought = "cat_thought_64"
    cat "There isn’t a way, Lloyd."
    cat "Finding people takes time. It takes research."
    cat "It means connecting dozens of tiny individual details to build up an image of a person and then hoping that it overlaps with information in a publicly available report or article."
    cat "If you can’t take the time to do the research properly yourself?[wait_1] Hire a detective."
    cat "It’s their job to find out information about people."
    lloyd_narrating neutral "I finally realise what’s different about Cat."
    lloyd_narrating neutral "She isn’t wearing any makeup today."
    lloyd_narrating neutral "I have no idea what the significance of it means, but it’s clear that she’s not invested in assisting me any further."
    $ current_thought = "cat_thought_65"
    lloyd neutral "I can take a hint.[wait_1] But tell me:[wait_05] if you don’t want to help me out, can you at least tell me why?"
    cat "What’s the point?[wait_1] The killer will strike again."
    cat "If he’s caught it will be the police who catch him, not an amateur like you."
    cat "Trying to fool yourself that you can do good...[wait_1]you’ll just end up regretting it."
    $ current_thought = "cat_thought_66"
    lloyd neutral "I disagree.[wait_1] Maybe I won’t be the one to catch the killer, but I can still do good."
    lloyd neutral "It’s worth trying for that reason alone."
    cat "Sometimes help just makes things worse, Lloyd."
    hide cat_neutral with quick_dissolve
    hide screen psychic_powers
    lloyd_thinking thinking "Damn.[wait_1] That didn’t go the way that I expected it to."
    lloyd_narrating neutral "I sit down in a nearby armchair."
    lloyd_narrating neutral "I’ve cooled down by now but the sun outside is still off-putting."
    lloyd_narrating neutral "I briefly try doing what I can to find out who the man with the white streak is using the internet, as Cat suggested."
    lloyd_narrating neutral "But it’s no use; I simply don’t know what resources I should be using."
    lloyd_narrating neutral "Eventually I sit up, leave the library, and make my way to my next destination."
    scene black_bg with slow_dissolve

    $ visit_person("cat", "a", 2)
    jump move_location

label cat_a_4:
    $ scene_setup(0, "Friday", True, len(days["a"][3]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Through Graves I was able to learn the name of the man in black’s third victim.[wait_1] Jack Usbourne."
    lloyd_narrating neutral "It’s more information, but it still isn’t enough.[wait_1] I still don’t know why the man in black killed him, or any of his other victims."
    lloyd_narrating neutral "All that I can hope is that I can find out more information on Jack, and therefore a reason why he might have been targeted, now that I have his name.[wait_1] To do that I’ll need to visit the library again."
    if (person_visited("cat", "a", 2)):
        lloyd_narrating neutral "I have no idea of what sort of state Cat is currently in."
        lloyd_narrating neutral "Given how she was yesterday I plan to research on my own to discover what I can about Jack."
    else:
        lloyd_narrating neutral "I’m trusting that Cat will be able to help me find out information about Jack."
        lloyd_narrating neutral "She was able to find reports on the man in black’s first two victims quickly enough."
    lloyd_narrating neutral "I travel southwards through the city and towards the park that the library is located in."
    lloyd_narrating neutral "A section of the park contains a skate park, and for the first time it’s occupied as I pass it."
    lloyd_narrating neutral "One skater performs several particularly impressive tricks, and I wonder how off-putting it might be if I asked to take photos."
    lloyd_narrating neutral "I decide not to ask and continue walking towards the library."
    scene library_day with slow_dissolve
    lloyd_narrating neutral "The library is busier today than the last time I visited."
    lloyd_narrating neutral "Over in the children’s section a librarian is reading stories to a group of infants, each accompanied by a parent."
    lloyd_narrating neutral "Several people are grouped around a photocopier and although they’re trying to stay quiet, the excitement in their voices betrays them."
    lloyd_narrating neutral "A pair of teenagers are hunched over a laptop at a low table, acting secretive for unfathomable reasons."
    lloyd_narrating neutral "None of it concerns me."
    if (person_visited("cat", "a", 2)):
        lloyd_narrating neutral "Thankfully, despite the greater number of patrons present I’m able to access one of the library’s computers."
        lloyd_narrating neutral "It has a search engine for the entire catalogue of the library, including newspapers and local records."
        lloyd_thinking thinking "Graves didn’t mention whether Jack has always lived in the area."
        lloyd_thinking thinking "If he’s like me and has only recently moved here then I likely won’t find anything. But I have to start somewhere."
        lloyd_narrating neutral "I type in Jack’s full name and press the Enter key.[wait_1] The catalogue informs me that it’s found multiple results –[wait_05] over 200 of them."
        lloyd_narrating neutral "I’m excited until I see what the results actually contain."
        lloyd_narrating neutral "Multiple books by authors with a given name of Jack are displayed.[wait_1] It’s safe to say that any with a surname of Usbourne are also displayed here."
        lloyd_narrating neutral "I apply filters to narrow down the results to only include newspapers and other publications then read through those results."
        lloyd_narrating neutral "Five minutes later, it’s clear that none of the results include the man with the white streak."
        lloyd_narrating neutral "I try different searches.[wait_1] I search for Jack Usborn, Jack Usbourn, Jack Osborn, and several other variations of his name."
        lloyd_narrating neutral "I try searching John Usbourne and all related variations in case Jack is a nickname.[wait_1] There are still no meaningful results."
        lloyd_narrating neutral "It’s then that I see something which explains everything."
        lloyd_thinking neutral "“...search powered by LibrAIry, the AI designed by and for libraries.”[wait_1] Well.[wait_1] That explains it."
        lloyd_narrating neutral "I’m not going to find anything useful any time soon.[wait_1] Not unless I get help."
    else:
        lloyd_narrating neutral "I walk to the library’s reception desk, where Cat is."
    $ rewind_point = "cat_a_4_rewind"

label cat_a_4_rewind:
    if (person_visited("cat", "a", 2)):
        $ swap_sprites("cat_neutral")
        $ current_thought = "cat_thought_67"
        show screen psychic_powers
        lloyd_narrating neutral "Cat is at the library reception desk again today."
        lloyd_narrating neutral "She’s wearing makeup again, but doesn’t look any happier than yesterday."
        lloyd_thinking thinking "...Does she ever look happy?"
        $ current_thought = "cat_thought_68"
        lloyd neutral "Hello, Cat.[wait_1] I’m not going to disturb you for very long, but can I get some advice from you on searching for someone?"
        lloyd neutral "I’m trying to find information about one of the victims."
    else:
        $ swap_sprites("cat_neutral")
        $ current_thought = "cat_thought_55"
        show screen psychic_powers
        lloyd_narrating neutral "If it were possible for her to look more emotionless than usual, she would be."
        lloyd_narrating neutral "Her eyes flicker up towards me with a hint of recognition.[wait_1] She doesn’t say anything."
        lloyd neutral "Hello, Cat."
        cat "..."
        lloyd neutral "I’ve been doing some research since we last spoke."
        lloyd neutral "I’ve been looking into the victims of the killer to try and identify the traits which led to them being targeted."
        lloyd neutral "I’ve managed to find out some information about the third victim, but need help in discovering more."
        $ current_thought = "cat_thought_56"
        cat "..."
        lloyd_narrating neutral "I’ve been keeping my voice low as I speak."
        lloyd_narrating neutral "Being overheard talking about killers and their victims in a public space like this won’t do me any good."
        lloyd_narrating neutral "It occurs to me that Cat may be staying silent until she’s certain that I’ve finished speaking, to reduce the amount of noise."
        lloyd neutral "So...[wait_05]can you assist me?"
        $ current_thought = "cat_thought_57"
        cat "What do you want to know?"
        lloyd_narrating neutral "Cat finally responds, her voice equally as quiet as mine."
        lloyd_narrating neutral "There’s some other emotion in there that I can’t quite identify from so few words."
        lloyd neutral "The third man –[wait_05] the third victim –[wait_05] is called Jack Usbourne."
        lloyd neutral "Firstly, is the name familiar to you?"
        $ current_thought = "cat_thought_69"
        cat "No."
        lloyd_thinking thinking "Worth a shot.[wait_1] If she had known him then that would have saved some effort."
        $ current_thought = "cat_thought_70"
        lloyd neutral "In that case, can you help me find out information about him?[wait_1] I know little beyond his name at present."
        lloyd neutral "By learning more we –[wait_05] I –[wait_05] can identify who the killer is after and can identify his next victim."
        lloyd_narrating neutral "It won’t be as simple as that, of course."
        lloyd_narrating neutral "Knowing a motive for the man in black won’t pinpoint his next victim."
        lloyd_narrating neutral "But it will narrow the list of targets down and allow us to hone in.[wait_1] It’s all that we can do with the information that we have."
    $ current_thought = "cat_thought_70"
    cat "I don’t think that I can help you, Lloyd.[wait_1] I’m just a librarian."
    lloyd neutral "You helped me the other day when I knew nothing about the killer’s past victims."
    cat "That was then...[wait_1]this is now."
    cat "Finding some news articles is one thing...[wait_1]researching deceased people is another."
    if (person_visited("cat", "a", 2)):
        lloyd_narrating neutral "Her attitude is different to yesterday."
        lloyd_narrating neutral "Then, she was cold and blunt.[wait_1] Today, there’s something different."
    else:
        lloyd_narrating neutral "Cat’s attitude feels unnatural."
        lloyd_narrating neutral "Two days ago she was happy to help me.[wait_1] Now she’s refusing to assist me at all."
    lloyd_narrating neutral "I take a moment to study her body language and realise what it is."
    $ current_thought = "cat_thought_71"
    lloyd neutral "I recognise that you’re scared, Cat.[wait_1] I understand why."
    lloyd neutral "But we need to work together to stop the killer, or he’ll strike again."
    $ swap_sprites("cat_sad")
    $ current_thought = "cat_thought_72"
    cat "It’s already too late...[wait_1]I can’t risk it."
    lloyd neutral "Researching his victims won’t –"
    $ current_thought = "cat_thought_73"
    cat "He’s already done it, Lloyd!"
    lloyd neutral "Done...[wait_05]what?"
    lloyd_narrating neutral "I have a sinking feeling that I know what she’s about to say, and it isn’t good."
    lloyd_narrating neutral "I’m proven correct a moment later."
    $ current_thought = "cat_thought_74"
    cat "The killer has acted again."
    cat "He’s killed somebody else...[wait_1]my partner."
    lloyd scared "Slow down.[wait_1] Your partner was murdered?"
    lloyd_narrating neutral "She nods slowly.[wait_1] I can hear a quiver in her voice when she speaks."
    $ current_thought = "cat_thought_75"
    cat "He was shot...[wait_1]exactly the same as the other victims."
    cat "He –[wait_05] the killer knows that I helped you, and he punished me for it."
    lloyd neutral "That doesn’t make sense."
    lloyd neutral "How could the killer have known that you were helping me?[wait_1] Or that I’m researching him?"
    $ current_thought = "cat_thought_76"
    cat "I don’t know...[wait_1]but that doesn’t change that it happened."
    lloyd neutral "He may be dead, but how can you be certain that it was because of the research you did?"
    lloyd neutral "It may be nothing more than a coincidence.[wait_1] Your partner’s killer might be somebody completely unrelated to our killer."
    cat "Even if that’s true, there’s no way to be certain.[wait_1] And I don’t want to risk it happening again."
    cat "Next time he might kill one of my parents.[wait_1] Or one of my coworkers."
    cat "Or he might skip the –[wait_05] he might skip the warnings and simply kill me, or you.[wait_1] I –[wait_05] I don’t want to die, Lloyd."
    lloyd_narrating neutral "There’s so much that I want to ask her."
    lloyd_narrating neutral "I want to ask her whether she told anybody else that she researched the man in black’s previous victims.[wait_1] I want to ask her about her deceased partner."
    lloyd_narrating neutral "What he did for a living, whether he knew any of the other victims, whether they lived near the other murder scenes."
    lloyd_narrating neutral "But as much as I want her help, I need to respect her wishes.[wait_1] I can’t bully or cajole her into doing what I want."
    $ current_thought = "cat_thought_77"
    lloyd neutral "I understand.[wait_1] I’ll continue with the investigation on my own, Cat."
    lloyd neutral "I hope that you are –[wait_05] that you’re safe."
    lloyd_narrating neutral "She doesn’t audibly respond.[wait_1] She simply nods once, and then returns to her work."
    lloyd_narrating neutral "I leave her be."
    hide cat_sad with quick_dissolve
    hide screen psychic_powers
    lloyd_thinking thinking "None of my other contacts have said anything so far about people close to them dying."
    lloyd_thinking thinking "Is this a sign that Cat is connected to the killer in some way?[wait_1] Or is there no particular reason why he chose to strike at her?"
    lloyd_narrating neutral "It’s only now that I realise I’ve never described what the man in black looks like to Cat."
    lloyd_narrating neutral "I’m tempted to turn back and quickly ask her."
    lloyd_narrating neutral "But in the end I decide not to."
    lloyd_narrating neutral "She’s suffered enough from helping me.[wait_1] I don’t want to risk making things any worse for her."
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I leave the library and begin thinking about how to get to my next destination."

    $ visit_person("cat", "a", 3)
    jump move_location

label cat_b_4:
    $ scene_setup(0, "Friday", True, len(days["b"][0]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I have no idea how to find other psychics in the city."
    lloyd_narrating neutral "If I’m going to find any of them then researching my own abilities is probably my best bet."
    lloyd_narrating neutral "There may be a way to detect other psychics once I hone my own abilities, or a way to communicate with them using my powers."
    lloyd_narrating neutral "The best place to do research will be the library."
    if (person_visited("cat", "a", 2)):
        lloyd_narrating neutral "This will mean having to talk to Cat to acquire the books that I need."
        lloyd_narrating neutral "If she’s in the same mood that she was yesterday then it won’t be easy to convince her."
        lloyd_narrating neutral "But I’m not taking no for an answer today."
    else:
        lloyd_narrating neutral "I’ll have to talk to Cat to acquire the books that I need."
        lloyd_narrating neutral "She wasn’t particularly helpful when I asked about them the other day, and she might not be very helpful today."
        lloyd_narrating neutral "But I won’t take no for an answer."
    lloyd_narrating neutral "I head southwards through the city, towards the park that the library is situated in."
    lloyd_narrating neutral "There are multiple people present in it today: sitting, reading, walking, skating."
    lloyd_narrating neutral "Are any of them fellow psychics?[wait_1] Is anybody in this park the man in black’s next target?"
    lloyd_narrating neutral "I hope that the library has the information that I’m looking for."
    scene library_day with slow_dissolve
    lloyd_narrating neutral "There are far more people in the library today compared to the last time I visited."
    lloyd_narrating neutral "Nobody is being particularly loud but the noise a bulk of people creates combines regardless, creating a persistent background sound."
    lloyd_narrating neutral "It’s not loud enough to be off-putting, but it is a distraction regardless.[wait_1] I try to ignore it as I look for Cat."
    $ rewind_point = "cat_b_4_rewind"
    
label cat_b_4_rewind:
    $ swap_sprites("cat_neutral")
    $ current_thought = "cat_thought_78"
    show screen psychic_powers
    lloyd_narrating neutral "I eventually find her at the reception desk."
    lloyd_narrating neutral "As always it’s impossible to read her expression and identify her current mood."
    lloyd_narrating neutral "I’m not expecting this to go smoothly, but it would be nice to know how much friction I’ll be encountering."
    lloyd neutral "Hi, Cat.[wait_1] Do you have a minute?"
    $ current_thought = "cat_thought_79"
    lloyd_narrating neutral "Cat’s eyes flicker over to me.[wait_1] Her expression doesn’t change."
    $ current_thought = "cat_thought_80"
    lloyd neutral "The other day I said that I wanted to borrow several books.[wait_1] About extrasensory research, strange phenomena exhibited by people."
    lloyd neutral "I’d still like to borrow them.[wait_1] Is that possible?"
    cat "No."
    lloyd_narrating neutral "She hasn’t done a cursory search of the library’s catalogue, or had any sort of interaction with her computer."
    lloyd_narrating neutral "She doesn’t want me to see these books."
    if (person_visited("cat", "a", 2)):
        lloyd_thinking thinking "I’d like to give her some space and respect her wishes."
        lloyd_thinking thinking "Something was clearly going on with her yesterday, and it might still be happening today."
        lloyd_thinking thinking "But I need to find other psychics.[wait_1] I can’t walk out of this library with nothing to show for it."
    lloyd neutral "Why not?"
    $ current_thought = "cat_thought_81"
    cat "They’re unavailable."
    lloyd neutral "How are they unavailable?[wait_1] The library’s online catalogue claims that they’re here."
    cat "The online catalogue is mistaken...[wait_1]it must be a bug."
    lloyd_thinking thinking "She’s saying the same lies as before.[wait_1] But I know her weakness."
    $ current_thought = "cat_thought_82"
    lloyd neutral "There’s a reason that I need these books, Cat."
    lloyd_narrating neutral "I lower my voice as I continue.[wait_1] Others don’t need to know about the case."
    lloyd neutral "I told you that I’ve been looking into a serial killer.[wait_1] That I’ve been trying to stop a murder."
    lloyd neutral "If I can read some of those books I’ll be able to make further progress."
    $ current_thought = "cat_thought_83"
    cat "I doubt these books will get you what you want...[wait_1]why not call a psychic hotline?"
    cat "They can help you out."
    lloyd_narrating neutral "It is something that I’ve considered."
    lloyd_narrating neutral "It’s possible that someone running a psychic hotline, or similar service, could have genuine powers."
    lloyd_narrating neutral "But it’s just as likely –[wait_05] if not more so –[wait_05] that they don’t."
    lloyd_narrating neutral "That the majority of them are what they’ve always been:[wait_05] scams designed to prey on vulnerable people."
    lloyd_narrating neutral "It’s a lead that I don’t want to follow through unless I have nowhere else to go.[wait_1] There’s no easy way to find out who has true ability."
    $ current_thought = "cat_thought_84"
    lloyd neutral "I’d rather borrow the books.[wait_1] They’ll be far more reliable and trustworthy."
    cat "They’re not available...[wait_1]I can’t help you."
    $ current_thought = "cat_thought_85"
    lloyd neutral "Why not, Cat?[wait_1] What’s the difference?"
    lloyd neutral "You already found out information about the killer’s past victims and sent it to me.[wait_1] Why won’t you let me see these books?"
    lloyd_narrating neutral "It looks as though Cat’s fight-or-flight response is kicking in.[wait_1] She seems ready to get out of her seat and leave."
    lloyd_narrating neutral "But eventually she opens her mouth and speaks."
    $ current_thought = "cat_thought_86"
    cat "The psychics can’t help you, Lloyd.[wait_1] They’re just as vulnerable to a bullet as anybody else." 
    cat "If you try and find them...[wait_1]more people will end up dead."
    lloyd_thinking thinking "“The psychics can’t help you”..."
    lloyd_thinking thinking "Does she know other psychics?[wait_1] Does she know how to contact them?"
    lloyd neutral "What do you know about them, Cat?"
    cat "I know that nothing good will happen if you find them."
    $ current_thought = "cat_thought_87"
    lloyd neutral "How can you know that?"
    cat "Because it’s already happened."
    lloyd_narrating neutral "There’s so much that I want to ask Cat."
    lloyd_narrating neutral "I want to ask her how she knows other psychics."
    lloyd_narrating neutral "I want to ask her how I can contact them."
    lloyd_narrating neutral "I want to ask her whether she’s the same as me."
    lloyd_narrating neutral "Does she have precognitive powers of her own?[wait_1] Has she seen something bad happening if she puts me in contact with other psychics?"
    lloyd_narrating neutral "But I can’t ask her any of it.[wait_1] I’m recognising now that Cat is scared."
    lloyd_narrating neutral "Something has convinced her that helping me find the psychics will lead to a bad outcome."
    lloyd_narrating neutral "As much as I want to push harder, or to cajole her, she’s too fearful."
    lloyd_narrating neutral "I can’t force her to help me.[wait_1] She has to do it of her own free will."
    $ current_thought = "cat_thought_88"
    lloyd neutral "Cat...[wait_1]is there anything that you can do for me?[wait_1] What are you willing to do?"
    cat "Nothing, Lloyd...[wait_1]it’s already too dangerous."
    cat "All that I want to do is keep my head down."
    lloyd_narrating neutral "It’s not the answer that I was hoping for.[wait_1] But it’s one that I have to accept."
    $ current_thought = "cat_thought_89"
    lloyd neutral "Thank you for your past help, Cat.[wait_1] Stay safe."
    lloyd_narrating neutral "Cat doesn’t say anything to me.[wait_1] She just nods."
    hide cat_neutral with slow_dissolve
    hide screen psychic_powers
    lloyd_thinking thinking "So much for me not taking no for an answer."
    lloyd_narrating neutral "If only I’d found out that the man in black is targeting psychics earlier in the week."
    lloyd_narrating neutral "If I’d known that and spoken to Cat before she became scared then I could have discovered what information she knew, or found other psychics."
    lloyd_narrating neutral "I could have warned them and spread the word.[wait_1] As things are I’ll have to hope that I can find them through another method."
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I leave the library and begin thinking about my next destination."

    $ visit_person("cat", "b", 0)
    jump move_location

label cat_c_2:
    $ scene_setup(0, "Wednesday", True, len(days["c"][0]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Last night I had a vision of the future.[wait_1] My second one."
    lloyd_narrating neutral "In it, I saw a man I now know to be dead killing somebody else."
    lloyd_narrating neutral "Was the vision symbolic?[wait_1] Was I actually sighting the past and mistaking it for the future?"
    lloyd_narrating neutral "Or is there some other aspect to the vision that I don’t understand?"
    lloyd_narrating neutral "My powers were enough of an unknown to me before I had my second vision.[wait_1] I still don’t understand where they came from or how they work."
    lloyd_narrating neutral "But seeing the second vision in all of its impossibilities led to a decision."
    lloyd_narrating neutral "I’m going to visit the library and do what research I can to understand how my powers work and what I saw."
    if (person_visited("cat", "a", 0)):
        if (check_boolean("cat_name_discovered")):
            lloyd_narrating neutral "No matter what Cat says today, I won’t take no for an answer.[wait_1] I will gain access to the books that I need."
        else:
            lloyd_narrating neutral "No matter what the librarian says today, I won’t take no for an answer.[wait_1] I will gain access to the books that I need."
    else:
        lloyd_narrating neutral "I’ve already checked online to see the library’s catalogue.[wait_1] It’s promising."
        lloyd_narrating neutral "They have books on extrasensory research by the CIA in the 1960s, unknown phenomena exhibited by people, new age books about unlocking the potential of your mind, and more."
        lloyd_narrating neutral "Between all of the information there should be some kernels of truth."
    lloyd_narrating neutral "I travel southwards through the city and to the large park that the library is situated in."
    lloyd_narrating neutral "The sky is overcast today and I shiver as I walk through the park.[wait_1] There’s little tree cover along my walk which leaves me feeling completely exposed to the weather."
    lloyd_narrating neutral "I keep an eye on the clouds and hasten my pace, wary of any potential rain."
    scene library_day with slow_dissolve
    lloyd_narrating neutral "The library is well-heated and the change in temperature is a blessing as I step through its automatic doors."
    lloyd_narrating neutral "Given enough time I might start sweating beneath my jacket but for the time being it’s a comfort."
    if (person_visited("cat", "a", 0)):
        lloyd_narrating neutral "I immediately make my way to the reception desk. I already know that I won’t find what I need on the shelves."
    else:
        lloyd_narrating neutral "After giving it some thought I’ve decided that my best bet is to talk to a librarian."
        lloyd_narrating neutral "They should be able to recommend which books I should use for research and can potentially show me others that I’ve overlooked."
    $ rewind_point = "cat_c_2_rewind"

label cat_c_2_rewind:
    if (person_visited("cat", "a", 0)):
        $ swap_sprites("cat_neutral")
        show screen psychic_powers
        if (not check_boolean("cat_name_discovered")):
            $ current_thought = "cat_thought_90"
            lloyd_narrating neutral "The librarian from yesterday is there, splitting a single pile of books into two smaller piles."
            lloyd neutral "Hello...[wait_05] ...[wait_05] ...you."
            lloyd_narrating neutral "Her eyes flicker towards me with the barest hint of recognition."
            $ current_thought = "cat_thought_31"
            librarian "You can call me...[wait_1]Cat."
        else:
            lloyd_narrating neutral "Cat is there, splitting a single pile of books into two smaller piles."
        $ current_thought = "cat_thought_91"
        lloyd neutral "Alright, Cat.[wait_1] You know what I’m here for, and I know that you don’t want me to have them."
        cat "Are you talking about...[wait_1]the books on psychic research?"
        lloyd neutral "I am.[wait_1] I’ll ask you outright:[wait_05] will you let me see them today?[wait_1] Even a single one?"
        cat "Yes..."
        lloyd neutral "Excellent.[wait_1] Where can I –"
        $ current_thought = "cat_thought_92"
        cat "...is what I’d say if they were available...[wait_1]but they’re not."
        lloyd_thinking thinking "She definitely paused long enough to give me false hope on purpose."
        $ current_thought = "cat_thought_93"
        lloyd neutral "Is there anything that I can do to convince you to tell the truth?[wait_1] To let me access the books?"        
        lloyd_narrating neutral "She falls silent for long enough that I wonder whether she’s simply decided to ignore me."
        lloyd_narrating neutral "But after what feels like an eternity she finally speaks."
        cat "I can’t give you access...[wait_1]if they’re not available.[wait_1] I keep telling you."
    else:
        $ swap_sprites("cat_neutral")
        show screen psychic_powers
        $ current_thought = "cat_thought_94"
        lloyd_narrating neutral "A librarian wearing a purple dress is the only one that’s currently free."
        lloyd_narrating neutral "She has a stack of books before her, which she’s converting into two smaller stacks."
        $ current_thought = "cat_thought_01"
        lloyd neutral "Hello.[wait_1] Are you busy?"
        lloyd_narrating neutral "Her eyes flicker towards me and then return to the stack of books."
        librarian "What can I help you with?"
        lloyd neutral "I’m currently doing some research.[wait_1] Are there any books in this list that you can recommend?"
        $ current_thought = "cat_thought_95"
        lloyd_narrating neutral "I have a saved search on my phone which I pass over to her.[wait_1] After a few seconds she shakes her head slowly."
        librarian "Sorry...[wait_1]none of these books are currently available."
        lloyd neutral "Sorry?"
        $ current_thought = "cat_thought_30"
        librarian "They’ve been checked out."
        lloyd neutral "The search says that they’re all available."
        librarian "...It must be a bug."
        lloyd_thinking thinking "Is that really the case?[wait_1] Or is she hiding something?"
        lloyd neutral "Look, miss...[wait_1]um..."
        $ current_thought = "cat_thought_31"
        librarian "You can call me Cat."
        $ current_thought = "cat_thought_96"
        lloyd neutral "Right.[wait_1] My name’s Lloyd, for the record."
        cat "..."
        $ current_thought = "cat_thought_93"
        lloyd neutral "Look, Cat, it’s really critical that I get access to these books for my research."
        lloyd neutral "Is there any way that I can access them?"
        cat "Not if they’re unavailable."
        $ add_boolean("cat_name_discovered")
    lloyd_thinking thinking "This won’t get me anywhere.[wait_1] I need to try something new."
    $ current_thought = "cat_thought_97"
    lloyd neutral "There’s a reason that I’m asking for these books, Cat.[wait_1] I’m looking for somebody important."
    lloyd neutral "It’s vital that I find them."
    $ current_thought = "cat_thought_98"
    cat "How will reading books...[wait_1]like these...[wait_1]help you find someone?" 
    cat "Wouldn’t you be better off hiring an investigator?"
    lloyd neutral "The person that I’m looking for works in a field involving extrasensory research."
    lloyd neutral "I’m anticipating finding out more about them through some of these books."
    lloyd_thinking thinking "There’s no value to be gained in telling her the real reason I want the books, or about my vision.[wait_1] She wouldn’t believe me."
    cat "Then why do you need so many books?[wait_1] And with such diverse topics..."
    lloyd neutral "As I said, I want to find out more about this person through these books.[wait_1] Casting a wide net will help me find more relevant details about them."
    $ current_thought = "cat_thought_99"
    cat "Well...[wait_1]if you’re looking for this person...[wait_1]I can help you without you needing those books."
    cat "What’s this person’s name?[wait_1] I can see if they have any papers published..."
    lloyd_thinking thinking "I didn’t anticipate this going this way.[wait_1] But in for a penny, in for a pound."
    $ current_thought = "cat_thought_100"
    lloyd neutral "It’s...[wait_1]Jīngshén Tángláng?"
    lloyd_narrating neutral "Cat presses a few keys on the nearest computer.[wait_1] She doesn’t ask me how to spell the name."
    cat "No...[wait_1]I’m not seeing any references to this person...[wait_1]how strange."
    $ swap_sprites("cat_cold")
    $ current_thought = "cat_thought_101"
    cat "Unless...[wait_1]this person doesn’t exist?[wait_1] And you’re trying to trick me into giving you the books?"
    cat "Which aren’t here, anyway..."
    lloyd_narrating neutral "I sigh internally.[wait_1] I shouldn’t have let myself get carried along with the lie."
    lloyd_narrating neutral "I’ll tell her the truth...[wait_1]or at least, the parts of it that are safe to share."
    $ current_thought = "cat_thought_102"
    lloyd neutral "You’re right that the name I gave you doesn’t exist." 
    lloyd neutral "But I really am looking for someone, and it really is a matter of life and death."
    $ swap_sprites("cat_neutral")
    cat "And...[wait_1]what’s this person’s name?"
    $ current_thought = "cat_thought_103"
    lloyd neutral "Allan Docherty.[wait_1] I think he’s somewhere here, in the city."
    cat "Describe him to me."
    lloyd_thinking thinking "Does she anticipate recognising him?"
    lloyd neutral "He’s completely bald, and slightly overweight.[wait_1] Maybe a little taller than me."
    lloyd neutral "I’ve only known him to wear black."
    $ current_thought = "cat_thought_104"
    cat "This person...[wait_1]Allan Docherty..."
    lloyd neutral "Yes?"
    cat "...you could be describing anyone." 
    cat "I don’t think you’ll be able to find this person with such a simple description."
    lloyd_thinking thinking "I doubt she could have helped me anyway.[wait_1] Docherty is dead." 
    lloyd_thinking thinking "Although..."
    $ current_thought = "cat_thought_105"
    lloyd neutral "Can I describe somebody else to you?[wait_1] There’s a second person that I’m also looking for."
    cat "Yes."
    $ current_thought = "cat_thought_106"
    $ pause_for_mind_read()
    lloyd neutral "I don’t know the name of this person, but he’s wearing a very loud suit, with black and white stripes.[wait_1] His hair is jet black, and slicked back."
    lloyd neutral "Additionally, he has a small black moustache."
    lloyd_narrating neutral "I’m not anticipating a positive response.[wait_1] Cat didn’t know who Docherty was, and it’s unlikely that she’ll know who his target is."
    lloyd_narrating neutral "But I’m completely mistaken."
    $ swap_sprites("cat_cold")
    cat "How do you know that person?[wait_1] Have you been –[wait_05] what are you playing at?"
    $ current_thought = "cat_thought_107"
    lloyd neutral "Do you recognise him, Cat?"
    cat "No![wait_1] Of course not."
    cat "Your description is –[wait_05] I have no idea who he is!"
    lloyd_thinking thinking "She definitely knows who he is."
    menu:
        "Who is Sergei?" (locked=not check_boolean("sergei_name_mentioned"), message="You have not read the related thought"):
            $ current_thought = "cat_thought_108"
            lloyd neutral "You clearly know who he is, Cat.[wait_1] Please tell me:[wait_05] who is this Sergei person?"
            cat "He’s –[wait_05] I don’t know![wait_1] And it’s none of your business![wait_1] You should just drop it!"
            $ current_thought = "cat_thought_109"
            lloyd neutral "It’s very important that I get an answer, Cat.[wait_1] I’m worried that he’s –"
            cat "Just leave.[wait_1] Get out of here and leave, Lloyd.[wait_1] And don’t come back."
            lloyd_narrating neutral "Mentioning the name Sergei has changed Cat’s attitude completely.[wait_1] She’s changed from cold and resistant to actively hostile."
            lloyd_narrating neutral "As much as I’d like to stay and find out the answer, I can see that she’s not listening to me."
            lloyd_narrating neutral "It’s the same as when I asked about the books on psychics, only worse."
            $ current_thought = "cat_thought_110"
            lloyd neutral "Please consider giving me the information another time, Cat."
            lloyd_narrating neutral "By way of answer, Cat simply glares at me, the same as her namesake would."
            $ add_boolean("cat_sergei_mentioned")
        "Leave it for now":
            lloyd_thinking thinking "She clearly knows who this person is, but doesn’t want to tell me."
            lloyd_thinking thinking "I can’t force her to tell me.[wait_1] I’ll just have to hope that she’s more forthcoming the next time I see her."
            $ current_thought = "cat_thought_111"
            lloyd neutral "Thank you for your assistance regardless, Cat.[wait_1] I may be back in the future, and if you do encounter this person, I’d appreciate you telling me."
            cat "Of course."
            lloyd_narrating neutral "Her voice is completely flat.[wait_1] She clearly has no intention of helping me."
    hide cat_cold with quick_dissolve
    hide screen psychic_powers
    lloyd_thinking thinking "I’ve done all that I can here.[wait_1] If Cat won’t help me then all I can do is hope that she defrosts a little."
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I leave the library and start thinking about my next destination."

    $ visit_person("cat", "c", 0)
    $ update_timeline_booleans("c", 2, len(days["c"][0]), ["cat_named_discovered", "sergei_name_mentioned", "cat_sergei_mentioned"])
    jump move_location

label cat_c_3:
    $ scene_setup(0, "Thursday", True, len(days["c"][1]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I was too late.[wait_1] I didn’t discover where Sergei was in time, and I couldn’t warn him about the killer."
    lloyd_narrating neutral "I can’t fix the past, but I can learn from it."
    lloyd_narrating neutral "If I can learn more about who Sergei was then I might be able to identify the killer’s motivation, and from that either their identity or next target."
    if (person_visited("cat", "c", 0)):
        lloyd_narrating neutral "Cat definitely recognised Sergei when I tried describing him yesterday.[wait_1] She must know something about him."
        lloyd_narrating neutral "I’m going to find out what that is."
    else:
        lloyd_narrating neutral "The library should have records of newspapers and other local history.[wait_1] I’ll ask for assistance in searching through them to see what I can find."
    lloyd_narrating neutral "My destination is in the south end of the city, within a large park.[wait_1] It’s a bright day today, providing excellent lighting for some photos."
    lloyd_narrating neutral "I pause in the middle of my commute to take some quick shots."
    # SFX camera shutter
    lloyd_narrating neutral "When I examine the results on the camera’s screen I’m disappointed."
    lloyd_narrating neutral "I underestimated how bright the light would look with this lens and didn’t adjust the ISO sufficiently."
    lloyd_narrating neutral "I’m tempted to try again but decide not to."
    lloyd_narrating neutral "If I’d been faster the previous night I could have saved Sergei.[wait_1] Time might be of the essence at the library as well."
    scene library_day with slow_dissolve
    lloyd_narrating neutral "I step into the library, its air-conditioning a welcome relief from the heat outside."
    lloyd_narrating neutral "There are hardly any patrons in today, making me feel slightly uncomfortable."
    lloyd_narrating neutral "My every step feels noisier than usual, as though I’m disturbing people simply by moving around the library.[wait_1] I know that it’s all in my head, but it still feels wrong."
    if (person_visited("cat", "c", 0) or person_visited("cat", "a", 0)):
        lloyd_narrating neutral "I wander around the library until I eventually find Cat."
    else:
        lloyd_narrating neutral "I wander around the library until I find a librarian who isn’t busy, spotting this one just as she leaves a break room."
    $ rewind_point = "cat_c_3_rewind"

label cat_c_3_rewind:
    if (person_visited("cat", "c", 0) or person_visited("cat", "a", 0)):
        $ swap_sprites("cat_neutral")
        $ current_thought = "cat_thought_122"
        show screen psychic_powers
        if (person_visited("cat", "c", 0)):
            lloyd_narrating neutral "If there was any doubt that she knew who Sergei was, it was eliminated when I encountered her outside the venue last night."
            lloyd_narrating neutral "I’m determined to find out what she knows about him."
        elif (person_visited("cat", "a", 0)):
            lloyd_narrating neutral "She was hostile on Monday when I wanted to see the books about psychic research, and was present at the venue last night."
            lloyd_narrating neutral "Her behaviour has been suspicious, and I’d like to find out whether she knows anything about Sergei."
    else:
        $ swap_sprites("cat_neutral")
        $ current_thought = "cat_thought_123"
        show screen psychic_powers
        lloyd_narrating neutral "To my surprise, it’s the woman I saw outside the venue last night –[wait_05] Cat."
        lloyd_narrating neutral "Given where I encountered her there’s a chance that she knew Sergei."
    lloyd neutral "Hello, Cat.[wait_1] Do you have time for a few questions?"
    lloyd_narrating neutral "She stares at me for several seconds without speaking."
    lloyd_narrating neutral "I’ve intentionally kept my voice low so that I won’t disturb anyone, and I wonder whether I’ve spoken the words clearly enough to be understood."
    $ current_thought = "cat_thought_124"
    lloyd_narrating neutral "Eventually, however, she speaks."
    cat "I suppose."
    lloyd neutral "You recall when we spoke outside the venue last night?[wait_1] What brought you there?"
    lloyd_thinking thinking "Was it Sergei?[wait_1] Or another act from later in the evening?"
    $ current_thought = "cat_thought_125"
    $ pause_for_mind_read()
    cat "...It was a whim."
    lloyd neutral "Was there a particular act that interested you?[wait_1] Or do you usually go to that venue?"
    cat "No.[wait_1] I –[wait_05] I mean, yes, I –[wait_05] it’s a venue that I’ve been to many times."
    $ current_thought = "cat_thought_126"
    lloyd neutral "So you’re fairly familiar with the entertainers that perform there?"
    cat "Not particularly.[wait_1] I’m rarely paying attention to them."
    lloyd neutral "What’s the appeal of the venue, then?"
    cat "I usually go with friends.[wait_1] The entertainment is more interesting to them than to me."
    if (person_visited("cat", "c", 0) or check_boolean("cat_knows_sergei")):
        lloyd_thinking thinking "She hasn’t admitted yet that she knows Sergei.[wait_1] She clearly wants to keep it under wraps."
    else:
        lloyd_thinking thinking "She was clearly on her own in the crowd last night.[wait_1] There’s something that she’s not telling me."
    lloyd_thinking thinking "Let’s try a less subtle approach."
    $ current_thought = "cat_thought_127"
    lloyd neutral "You told me last night that not everybody was outside.[wait_1] You noticed the absence of the entertainer, didn’t you?"
    lloyd neutral "That man, Sergei Maskelyne, was murdered."
    $ current_thought = "cat_thought_128"
    $ pause_for_mind_read()
    lloyd neutral "What can you tell me about him?[wait_1] It’s important that I find out as much about Sergei as possible."
    $ current_thought = "cat_thought_129"
    cat "I can’t tell you anything, and I’d like you to leave.[wait_1] These questions are becoming intrusive."
    lloyd_thinking thinking "I don’t want her to make a scene, which means that I’d better wrap things up quickly."
    lloyd_thinking thinking "Or is there something that I could say to earn her trust?"
    menu:
        "Claim to be a colleague of Sergei’s" (locked=not check_boolean("cat_references_community"), message="You have not read the related thought"):
            lloyd_thinking thinking "She thought to herself that she could only trust Sergei’s allies.[wait_1] I’m going to take a risk and assume that she hasn’t met all of them, whoever they are."
            $ current_thought = "cat_thought_130"
            lloyd neutral "Sorry about that.[wait_1] It’s just that –[wait_05] I’m not sure whether you’ve realised who I am?"
            cat "And who would that be?"
            $ current_thought = "cat_thought_131"
            lloyd neutral "I’m one of Sergei’s allies."
            lloyd neutral "I’m –[wait_05] I was hoping that I could get some of his possessions, and that –[wait_05] well, it would be good to know a little bit more about him."
            lloyd neutral "I never really knew him that well, is all."
            $ current_thought = "cat_thought_132"
            cat "Oh, you are?[wait_1] Sorry...[wait_1]I didn’t realise."
            lloyd_narrating neutral "It feels bad to have her swallow the lie so easily."
            lloyd_narrating neutral "I’d much rather be honest with her, and tell her why I’m really interested in Sergei."
            lloyd_narrating neutral "I’d like to explain that I saw a vision of him being killed, and wanted to save him.[wait_1] To explain that I’m trying to save whoever the next victim of the unknown killer is."
            lloyd_narrating neutral "But she’d never believe me."
            lloyd neutral "I guess I did come on a bit strong."
            cat "No, I understand."
            cat "Sergei has –[wait_05] Sergei had told me...[wait_1]sometimes it’s hard for you to know what to respond to.[wait_1] I can understand if I was confusing you a little."
            lloyd_thinking thinking "What is she talking about?[wait_1] I don’t think that she’s talking about people that Sergei worked with."
            lloyd neutral "Thank you for understanding.[wait_1] Now, about that information regarding Sergei...?"
            cat "You must want his latest research notes, yes?"
            lloyd_thinking thinking "Research notes?[wait_1] Wasn’t Sergei a stage magician?"
            lloyd neutral "Yes, exactly."
            cat "I can bring them here for you tonight.[wait_1] Does that work for you?"
            lloyd_narrating neutral "I look into Cat’s eyes and try to understand her."
            lloyd_narrating neutral "Is it really that easy?[wait_1] Simply saying that I’m an ally of Sergei’s?"
            lloyd_narrating neutral "Or has she seen through me?[wait_1] Is she laying a trap?"
            lloyd_thinking thinking "Even if it is a trap, I can’t afford to be too cautious."
            lloyd_thinking thinking "I need to find out as much as I can about Sergei, and these research notes sound like they’re important."
            lloyd neutral "I should be able to make it."
            lloyd_thinking thinking "One thing is clear:[wait_05] Sergei was involved with something big."
            cat "Sorry for my resistance before."
            cat "I –[wait_05] since he died, I...[wait_1]I’ve been a bit of an emotional wreck."
            cat "I –[wait_05] I always thought that he and I would – "
            lloyd_narrating neutral "Before I realise what she’s doing, Cat has reached out to hug me."
            lloyd_narrating neutral "I reluctantly hug her back.[wait_1] Is this what one of Sergei’s allies would be doing?"
            lloyd neutral "There there.[wait_1] He’s...[wait_05]many of us have plans that go awry."
            lloyd_thinking thinking "All that I wanted to do was stop the killer.[wait_1] I never saw myself doing...[wait_05]whatever this is."
            lloyd_narrating neutral "Cat hugs me silently for perhaps ten seconds before releasing me."
            cat "Sorry, I –"
            lloyd neutral "It’s fine.[wait_1] Look after yourself."
            cat "Thanks, Lloyd."
            hide cat_neutral with quick_dissolve
            hide screen psychic_powers
            lloyd_narrating neutral "I’ve found some information about Sergei.[wait_1] I can use it to identify the killer’s motive."
            lloyd_narrating neutral "All that I’ve had to do is lie and be fraudulent to somebody close to him."
            lloyd_thinking thinking "What the hell have I gotten myself into?"
            scene black_bg with slow_dissolve
            lloyd_narrating neutral "I’ll return to the library later tonight."
            lloyd_narrating neutral "As I walk through the park I start thinking about my next destination."
            $ add_boolean("cat_retrieves_notes")
        "Claim to work for the venue":
            lloyd_thinking thinking "If I claim to work for the venue that might earn her trust."
            lloyd_thinking thinking "I can tell her that there’s some paperwork involving Sergei and that I need to get more information so that it can all be filled out."
            $ current_thought = "cat_thought_133"
            lloyd neutral "Apologies if they’re intrusive.[wait_1] You see, I work for the venue that Sergei was performing at, and as you can imagine, there’s a bit of paperwork that we have to fill out ever since last night’s...[wait_05]incident."
            lloyd neutral "We don’t want to enter anything incorrectly, so I’m trying to find a good source to learn about him."
            lloyd neutral "It goes without saying that putting in the wrong details will cause issues with the insurance."
            cat "..."
            lloyd_narrating neutral "Cat appears to think it over.[wait_1] My argument is fairly convincing."
            $ swap_sprites("cat_cold")
            $ current_thought = "cat_thought_134"
            cat "Do you really think that I’ll fall for a lie like that?"
            lloyd_thinking thinking "My argument was not convincing."
            if (person_visited("cat", "c", 0)):
                cat "You were asking me questions incessantly yesterday.[wait_1] I know that you’re not someone from the venue."
            else:
                cat "Why would somebody from the venue come to my work and ask me so many irrelevant questions?"
            cat "Get out.[wait_1] Now."
            lloyd_thinking thinking "I’m not going to convince her.[wait_1] I’d better go."
            lloyd neutral "If you do want to share anything with me –"
            cat "Just go."
            hide cat_cold with quick_dissolve
            hide screen psychic_powers
            scene black_bg with slow_dissolve
            lloyd_narrating neutral "I do as she says and leave the library."
            lloyd_narrating neutral "Whatever Cat knew, I hope that it wasn’t anything important."

    $ visit_person("cat", "c", 1)
    $ update_timeline_booleans("c", 3, len(days["c"][1]), ["cat_knows_sergei", "cat_references_community", "cat_retrieves_notes"])
    jump move_location

label cat_c_4:
    $ scene_setup(0, "Friday", True, 4, 4, True, True)
    scene restaurant_night with slow_dissolve
    lloyd_narrating neutral "It’s the end of the day."
    lloyd_narrating neutral "I haven’t managed to discover anything new or make any progress in stopping the killer."
    lloyd_narrating neutral "The research I conducted into Eisenhardt and Telemachus should be useful in the future, but I haven’t learned anything immediately relevant."
    lloyd_narrating neutral "All that I can do is hope that the rest of the files Cat provides unlock further insight into my powers, and that I can control my visions of the future more precisely."
    lloyd_thinking thinking "But first, I need to have some dinner."
    lloyd_narrating neutral "I return to my favourite restaurant and order some crossing-the-bridge noodles.[wait_1] I have to wait for the dish to be cooked, and it’s hardly the cheapest option on the menu."
    lloyd_narrating neutral "But it’s Friday evening, and I don’t want to even consider anything else."
    lloyd_narrating neutral "If I had any regrets in ordering the meal, they disappear once it’s served.[wait_1] I’ve ordered a pre-mixed bowl, and while it isn’t particularly fancy, it is very well made."
    lloyd_narrating neutral "There’s plenty of ginger added to the dish, and the slippery texture of the noodles is exactly what I’m looking for."
    lloyd_narrating neutral "Eating at a restaurant this many days in a row probably isn’t very good for my body.[wait_1] It definitely isn’t good for my wallet."
    lloyd_narrating neutral "But the food is so delicious, and the ease of ordering it so simple, that it’s easy to justify."
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "After I’ve finished the soup I make my way back to the library."
    lloyd_narrating neutral "The park is freezing at night, and it’s difficult to see anything.[wait_1] Although there are several lamps along the main path they barely illuminate anything, especially in comparison to the moonlight."
    lloyd_narrating neutral "I wouldn’t want to be here at night during a new moon."
    scene library_night with slow_dissolve
    lloyd_narrating neutral "The library’s doors open for me, despite it being far past opening hours.[wait_1] I assume that Cat has set this up for me."
    lloyd_thinking thinking "Why wouldn’t she simply meet me outside the library?[wait_1] It shouldn’t take that long to give me the rest of the file."
    lloyd_narrating neutral "I feel uneasy.[wait_1] Cat’s been acting strange since yesterday."
    lloyd_narrating neutral "But I can’t afford to miss the opportunity to discover more.[wait_1] Sergei’s existing notes have already been the most important information that I’ve found so far."
    lloyd_narrating neutral "I look around to see whether Cat is in the same place that she was yesterday.[wait_1] She isn’t."
    lloyd neutral "Hello?[wait_1] Cat?"
    lloyd_narrating neutral "There’s no reply.[wait_1] I step forward further into the library and –"
    # SFX - Thud
    # Screen shake effect
    scene black_bg with slow_dissolve
    scene library_night with slow_dissolve
    $ rewind_point = "cat_c_4_rewind"

label cat_c_4_rewind:
    $ swap_sprites("cat_cold")
    $ current_thought = "cat_thought_141"
    show screen psychic_powers
    cat "Hello, Lloyd."
    scene cg8_0 with slow_dissolve
    $ unlock_cg(7, 0)
    lloyd_narrating neutral "I don’t know how long I’ve been knocked out for.[wait_1] I try to move but the ropes are too tight."
    lloyd_narrating neutral "All that I can do for now is talk."
    scene library_night with slow_dissolve
    $ swap_sprites("cat_cold")
    lloyd neutral "What’s going on, Cat?"
    cat "You failed the test, Lloyd."
    lloyd neutral "What test?"
    cat "The notes that I gave you...[wait_05]they were old.[wait_1] They were out of date."
    cat "If you were really one of Sergei’s allies, you should already have them.[wait_1] You wouldn’t need the other half."
    lloyd_thinking thinking "Does that mean that the information I read in the file was incorrect?[wait_1] Or is it simply incomplete?"
    lloyd neutral "You’re –[wait_05] you’re mistaken, Cat.[wait_1] I realised that, and so I came here to ask you why you’d given me information that was out of date."
    lloyd neutral "Obviously I wanted the updated notes."
    lloyd_narrating neutral "She thinks about it for several seconds." 
    lloyd_narrating neutral "Then she shrugs, possibly the strongest display of emotion that I’ve seen from her yet."
    cat "You’re still untrustworthy."
    lloyd neutral "What makes you say that?"
    cat "You’re working with Sergei’s killer.[wait_1] You led them to him."
    lloyd_narrating neutral "Cat reaches into a bag." 
    lloyd_narrating neutral "I don’t know what I’m expecting to see, but it isn’t what she pulls out next."
    scene cg8_1 with slow_dissolve
    $ unlock_cg(7, 1)
    cat "I can’t undo what you did to him.[wait_1] But I can avenge him."
    lloyd scared "W-wait, Cat![wait_1] I’m –[wait_05] I’m not working with Sergei’s killer!"
    cat "You were asking all sorts of questions about Sergei...[wait_1]trying to find out about him."
    cat "You were at the venue...[wait_1]having helped the killer get in."
    cat "You came here tonight...[wait_1]you can’t fool me, Lloyd."
    lloyd scared "I can explain all of that![wait_1] I was trying to save Sergei!"
    lloyd scared "I was asking questions because I was trying to find out where he was so that I could warn him![wait_1] I –[wait_05] the reason that I was at the venue is that I was too late."
    lloyd scared "And then afterwards, I –[wait_05] I wanted to identify what it was about him that had drawn the killer’s attention.[wait_1] I wanted to find the next target and –[wait_05] I wanted to warn them, since I couldn’t for Sergei."
    scene library_night with slow_dissolve
    $ swap_sprites("cat_cold")
    cat "Why would you do all of that?"
    lloyd scared "Because I –[wait_05] I want to help people.[wait_1] Obviously."
    lloyd_narrating neutral "Cat starts to lower the knife.[wait_1] She realises that she’s misinterpreted my actions and has made a mistake."
    lloyd_narrating neutral "That’s what I wish I could say." 
    lloyd_narrating neutral "But her hands are just as steady as ever."
    cat "I don’t believe you...[wait_1]you’re not that altruistic."
    cat "Going after a killer...[wait_1]putting so much effort in...[wait_1]why wouldn’t you leave it to the authorities?"
    cat "Why would you invest in it so much?"
    lloyd_narrating neutral "I could tell her about my precognitive visions, and that I felt responsible for stopping the killer as I’d seen what would happen."
    lloyd_narrating neutral "I could tell her about how I found the man with the white streak bleeding to death, and that I felt guilty for not having saved him."
    lloyd_narrating neutral "All of this is true.[wait_1] But it’s not the whole truth."
    lloyd scared "I...[wait_1]I had a precognitive vision."
    lloyd scared "If you’ve worked with Sergei –[wait_05] if you’ve read his notes –[wait_05] then you must know that psychic powers exist."
    lloyd scared "I saw the killer about to murder somebody.[wait_1] And I realised that...[wait_05]it was an opportunity for me."
    lloyd scared "If I could stop the killer and discover their goals, then I could sell this as a story."
    cat "What do you mean?"
    lloyd scared "I used to be a photographer for a newspaper.[wait_1] It wasn’t my dream job, but it paid well and was enjoyable enough."
    lloyd scared "Due to...[wait_05]certain circumstances, I was fired, and I’ve been looking for more work since."
    cat "You thought that if you stopped the killer you could sell it to a newspaper."
    lloyd scared "I didn’t even need to stop the killer myself.[wait_1] Just to gather up enough evidence for somebody else to believe me."
    lloyd scared "I’ve been carrying my camera everywhere I go ever since I had the vision, in case I needed to record something on a moment’s notice."
    lloyd scared "I even spent the day looking into the killer’s previous victims so that they could be included in the story."
    $ current_thought = "cat_thought_142"
    lloyd_narrating neutral "Cat sighs deeply.[wait_1] The hand holding the knife drops."
    cat "This story...[wait_1]I believe.[wait_1] You’re quite selfish, Lloyd."
    lloyd neutral "I am.[wait_1] But I did want to save Sergei, Cat.[wait_1] I do want to stop the killer."
    cat "I believe you."
    $ current_thought = "cat_thought_143"
    lloyd_narrating neutral "Cat places the knife on the ground and moves behind me.[wait_1] I feel tension in the ropes and realise that she’s undoing my bonds."
    lloyd neutral "You’re letting me go, then?"
    cat "For one thing...[wait_1]I’m not going to get revenge on somebody so...[wait_1]uninvolved with Sergei’s death."
    cat "For another...[wait_1]I suppose I’ve been pretty selfish too."
    cat "I’ve told myself that I was executing justice...[wait_1]but it was really just an excuse to do what I wanted."
    $ current_thought = "cat_thought_144"
    lloyd_narrating neutral "The ropes drop to the ground.[wait_1] I stand up and stretch."
    lloyd_narrating neutral "I can’t have been bound for more than ten minutes at most but it feels like I’ve been there for hours."
    cat "I’ve also been fairly shaken since Sergei’s death...[wait_1]I thought that you were responsible and I regretted not doing something outside the venue."
    cat "I should have recognised that you weren’t guilty...[wait_1]but I’ve never been good at relating to other people...[wait_1]or empathising."
    cat "It’s cost me a lot of friends...[wait_1]and a lot of opportunities."
    lloyd_narrating neutral "I nod."
    $ current_thought = "cat_thought_145"
    lloyd neutral "Sometimes I find it hard to see people as more than tools...[wait_1]opportunities to be coerced into assisting me."
    lloyd neutral "I realise it’s callous, but I’ve been distant from people for most of my life."
    cat "How so?"
    lloyd neutral "You can probably guess that English wasn’t my first language growing up.[wait_1] I found it hard to communicate with others my age, and so I kept to myself."
    lloyd neutral "That was how I first got into photography –[wait_1] I found a hobby which didn’t require other people, but which let me...[wait_05]admire them from afar." 
    lloyd neutral "Through it, I could communicate to people without words."
    $ current_thought = "cat_thought_146"
    cat "It’s easier that way sometimes, isn’t it?[wait_1] To keep people at a distance...[wait_1]Sergei was the only exception for me."
    lloyd neutral "What are you going to do now, then?"
    cat "I’m not entirely sure...[wait_1]but I will do this."
    $ current_thought = "cat_thought_147"
    lloyd_narrating neutral "Cat reaches into her bag and passes me a USB."
    cat "Just in case...[wait_1]I brought the rest of Sergei’s notes.[wait_1] You can have them now."
    $ current_thought = "cat_thought_148"
    lloyd neutral "Thank you, Cat.[wait_1] I hope that over time you feel better."
    lloyd neutral "If you do want to talk about things, I’ll be willing to listen."
    cat "Is this you being selfish again?[wait_1] Offering to help in case you need something in future?"
    $ current_thought = "cat_thought_149"
    lloyd neutral "No.[wait_1] I just want to know that you’re doing alright."
    $ swap_sprites("cat_smiling")
    cat "Thank you, Lloyd."
    hide cat_smiling with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve

    #$ visit_person("cat", "c", 2)
    $ add_boolean("c_4_4_complete")
    $ update_timeline_booleans("c", 3, 4, ["cat_preparing_trap"])
    jump branch_c_4_4

label cat_d_3:
    $ scene_setup(0, "Thursday", True, len(days["d"][0]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Last night didn’t go the way that I wanted it to."
    lloyd_narrating neutral "Once I knew where I could find Sergei I wanted to warn him about the upcoming attempt on his life.[wait_1] I wanted to protect him from Docherty and save a life."
    lloyd_narrating neutral "It wouldn’t have made up for my failure to save the man with the white streak, but it would have been nice to have used my abilities to help people."
    lloyd_narrating neutral "But plans are like sandcastles; they crumble easily without a solid base."
    lloyd_narrating neutral "Docherty cut through my plan without any difficulty.[wait_1] In spite of his supposed death, he was able to kill Sergei, leaving me with very little to go on."
    lloyd_narrating neutral "I haven’t had another precognitive vision, and I don’t know who his next target is."
    lloyd_narrating neutral "All that I can work with is Sergei’s last words.[wait_1] I need to find this Jack person, and ask them what they know about Docherty."
    if (person_visited("cat", "c", 0)):
        lloyd_narrating neutral "It was clear during my visit to the library yesterday that Cat knew Sergei."
        lloyd_narrating neutral "I’m going to return there today and insist that she tell me who Jack is and how to contact him."
    else:
        lloyd_narrating neutral "There’s an issue, however.[wait_1] The name Jack is too generic for me to work with."
        lloyd_narrating neutral "If I can research my psychic powers and learn more about them –[wait_05] learn how to trigger my precognitive visions in a way that doesn’t rip my head apart, for instance –[wait_05] then I may be able to use them to find this Jack person."
    lloyd_narrating neutral "I head to the south end of the city and find myself walking through the large park which hosts the library."
    lloyd_narrating neutral "It’s a warm day today, the sunlight bright enough to make me squint."
    lloyd_narrating neutral "Days like this always remind me of university, and the class where we learned how to develop film manually.[wait_1] Exposure to even a sliver of light in the darkroom would have ruined all of the photos we took, and so naturally the weather during that week was consistently sunny."
    lloyd_narrating neutral "I developed all of my film without difficulty, but another student lost all of their work when somebody opened some blinds too early."
    scene library_day with slow_dissolve
    if (person_visited("cat", "c", 0)):
        lloyd_narrating neutral "I make my way to the reception desk, where I find Cat once more."
    elif (person_visited("cat", "a", 0)):
        lloyd_narrating neutral "Once I’m inside the library I walk over to the reception desk."
        lloyd_narrating neutral "I wasn’t able to borrow the books on psychic research the other day, but I’m going to have to insist on it today."
    else:
        lloyd_narrating neutral "Once I’m inside the library I walk over to the reception desk.[wait_1] I’m unsure whether any books here will actually be of use to me, but I need to start somewhere."
        lloyd_narrating neutral "A librarian should be able to help me find what topics they have on genuine psychic research and knowledge, avoiding scams and false information perpetuated by new age con artists."
    
    $ rewind_point = "cat_d_3_rewind"

label cat_d_3_rewind:
    if (person_visited("cat", "c", 0)):
        $ swap_sprites("cat_neutral")
        $ current_thought = "cat_thought_150"
        show screen psychic_powers
        lloyd neutral "Cat, I’d like to talk to you about yesterday.[wait_1] I was asking you about somebody and I think that you did know who he was, contrary to your denials."
        lloyd neutral "I was going to respect your decision to keep what you knew about him private.[wait_1] But things have changed."
        lloyd neutral "There’s some information that I think you have, and I need to know it."
        lloyd_narrating neutral "To my surprise, Cat nods."
        cat "I understand.[wait_1] There’s a lot that I need to say to you."
        lloyd neutral "There is?"
        lloyd_narrating neutral "Cat nods again."
    elif (person_visited("cat", "a", 0)):
        $ swap_sprites("cat_neutral")
        $ current_thought = "cat_thought_150"
        show screen psychic_powers
        if (check_boolean("cat_name_discovered")):
            lloyd_narrating neutral "Cat is sitting at the reception desk once again.[wait_1] Her eyes flicker to me as I approach."
            lloyd_narrating neutral "Hello, Cat.[wait_1] The other day I was asking you about some books which you insisted I couldn’t borrow."
            lloyd_narrating neutral "I’d like to talk to you about them now."
        else:
            lloyd_narrating neutral "The same librarian from the other day is sitting at the reception desk once again.[wait_1] Her eyes flicker to me as I approach."
            lloyd neutral "Hello...[wait_05]you."
            librarian "Cat."
            lloyd neutral "Where?"
            librarian "...It’s what I go by."
            lloyd neutral "Oh."
            lloyd neutral "Cat, I was asking you the other day about some books." 
            lloyd neutral "You insisted that I couldn’t borrow them.[wait_1] I’d like to discuss that idea."
        lloyd_narrating neutral "To my surprise, Cat nods."
        cat "There’s something else we need to talk about first."
        lloyd neutral "There is?"
        lloyd_narrating neutral "Cat nods again."
    else:
        $ swap_sprites("cat_neutral")
        $ current_thought = "cat_thought_150"
        show screen psychic_powers
        lloyd_narrating neutral "As I approach the librarian at the desk, her eyes flicker up towards me.[wait_1] There’s a glimmer of recognition present in them."
        librarian "You...[wait_1]you were the one."
        lloyd neutral "Sorry.[wait_1] I don’t believe we’ve met before."
        lloyd neutral "The name’s Lloyd."
        librarian "You were there last night."
        lloyd_narrating neutral "A shiver runs down my spine."
        lloyd neutral "Who are you?"
        librarian "Cat.[wait_1] There’s much we have to talk about."
    $ current_thought = "cat_thought_151"
    lloyd neutral "What is it?[wait_1] What do you want to tell me, Cat?"
    $ current_thought = "cat_thought_152"
    cat "You didn’t see me...[wait_1]but I was at the venue last night."
    $ current_thought = "cat_thought_153"
    if (person_visited("cat", "c", 0)):
        lloyd neutral "You were there to support Sergei, I assume?"
        cat "Correct.[wait_1] Whenever a venue hosted him, I always bought a ticket...[wait_1]it made a difference."
        cat "It also showed the venue that there was interest."
        lloyd_thinking thinking "Given the quality of his act, he likely needed all the support he could get."
    else:
        lloyd neutral "What brought you there?[wait_1] Are you a fan of stage magic?"
        cat "To an extent...[wait_1]but I’m more so a fan of Sergei.[wait_1] I always bought a ticket...[wait_1]it made a difference."
        cat "It also showed the venue that there was interest."
        lloyd_thinking thinking "What’s her relation to him?"
    $ current_thought = "cat_thought_154"
    cat "While I was there, I saw you on the stage...[wait_1]engaging with Sergei."
    $ swap_sprites("cat_smiling")
    cat "A strange smile appears on her face."
    cat "You did very well."
    lloyd neutral "Thanks."
    $ swap_sprites("cat_neutral")
    $ current_thought = "cat_thought_155"
    cat "I heard the same noise that you did at intermission."
    cat "I didn’t know what it was...[wait_1]or what I should do.[wait_1] I didn’t think to move backstage as you did."
    lloyd_narrating neutral "I nod.[wait_1] I’m not certain where she’s going with this."
    cat "Initially I was unsure what you were doing.[wait_1] Your reaction was perplexing."
    cat "But then the man in black sprinted away.[wait_1] We were asked to stay in our seats...[wait_1]the police arrived...[wait_1]I found out about Sergei."
    lloyd_narrating neutral "I stay silent.[wait_1] Cat has paused in her speech as she processes her emotions." 
    lloyd_narrating neutral "Eventually she continues."
    $ current_thought = "cat_thought_156"
    cat "I realised then what you had done...[wait_1]that you had tried to save Sergei.[wait_1] That you wanted to help."
    lloyd_thinking thinking "If I hadn’t had my precognitive vision, and had been at the venue for another reason, would I have thought to check on Sergei?[wait_1] It’s unlikely."
    lloyd_narrating neutral "Cat isn’t finished yet, though."
    $ swap_sprites("cat_cold")
    cat "You failed.[wait_1] You weren’t able to help him." 
    cat "He died...[wait_1]and you didn’t save him."
    lloyd_narrating neutral "Cat’s demeanour has turned ice-cold.[wait_1] I don’t think that this will end well."
    lloyd neutral "Are you angry with me?"
    lloyd_narrating neutral "Cat glares at me.[wait_1] The answer to the question is obvious." 
    lloyd_narrating neutral "Then she closes her eyes and sighs."
    $ swap_sprites("cat_neutral")
    $ current_thought = "cat_thought_157"
    cat "I...[wait_1]am."
    cat "But I don’t want to be...[wait_1]it’s an irrational feeling."
    cat "You did what you could...[wait_1]you tried to help somebody you barely knew."
    cat "You acted selflessly...[wait_1]even though you failed, I think that should be admired rather than admonished.[wait_1] It’s not as though you knew what was coming."
    lloyd_thinking thinking "If only you knew."
    $ current_thought = "cat_thought_158"
    lloyd neutral "I’m sorry that I couldn’t save Sergei, Cat."
    cat "It’s fine.[wait_1] You didn’t do the deed...[wait_1]it’s the killer who is to blame."
    cat "I don’t know how, but I’m going to find him."
    $ current_thought = "cat_thought_159"
    lloyd neutral "And then what?"
    $ swap_sprites("cat_smiling")
    cat "I have certain plans."
    if (person_visited("cat", "c", 0)):
        $ current_thought = "cat_thought_160"
        $ swap_sprites("cat_neutral")
        cat "Do you know who the killer is?"
        lloyd neutral "Why would I?"
        cat "You were at the venue...[wait_1]you asked me yesterday about someone who matched his description..."
        lloyd_thinking thinking "I could tell her the truth...[wait_1]but it sounds like she’s on my side for now.[wait_1] I’d rather not risk losing her as an ally."
        $ current_thought = "cat_thought_161"
        lloyd neutral "Just a coincidence, I assure you."
        cat "Understood.[wait_1] But why were you asking about Sergei yesterday?"
        $ current_thought = "cat_thought_162"
        lloyd neutral "I wanted to find where I could see his act.[wait_1] I’d seen a clip online and wanted to see it live, but I’d missed the description of the video."
        lloyd neutral "Why did you react the way that you did?"
        cat "I...[wait_1]overthought things.[wait_1] Sorry."
        lloyd neutral "Apology accepted."
    else:
        $ swap_sprites("cat_neutral")
    $ current_thought = "cat_thought_163"
    lloyd neutral "You were at the venue to support Sergei.[wait_1] How did you know him?"
    lloyd_narrating neutral "Rather than answering my question Cat closes her eyes.[wait_1] She takes a deep breath at the same time that I realise it’s a difficult question for her to answer."
    lloyd_narrating neutral "I remain silent and allow her the space to process her emotions.[wait_1] Eventually she opens her eyes and speaks."
    $ current_thought = "cat_thought_164"
    cat "We were...[wait_1]partners, but that feels too inadequate a term for our union."
    cat "Our souls were linked.[wait_1] We were destined to be together."
    cat "There was never anybody else that could have made either of us feel the way we did about each other."
    cat "We shared the deepest of secrets, the deepest of thoughts with one another."
    cat "Had we taboo ideas to share, we would have listened to one another without judgement.[wait_1] We were together but five years, yet it felt as though we had been together a lifetime."
    $ current_thought = "cat_thought_165"
    lloyd neutral "It’s never easy to lose a loved one.[wait_1] I’m sorry, Cat."
    cat "You have nothing to apologise for, Lloyd...[wait_1]You tried to save him."
    cat "I wish that you had...[wait_1]but I also wish that I could thank you in some way."
    $ current_thought = "cat_thought_166"
    lloyd neutral "I do have something that I’d like your assistance with, Cat."
    cat "Name it."
    $ current_thought = "cat_thought_167"
    lloyd neutral "When I approached Sergei, I...[wait_1]I heard his last words."
    lloyd neutral "He asked me to –[wait_05] he wanted me to find an associate of his."
    lloyd_narrating neutral "It may be my imagination, but it seems that Cat becomes more alert at the word associate."
    lloyd neutral "Do you know any of them?"
    $ current_thought = "cat_thought_168"
    cat "...Somewhat.[wait_1] What is this associate’s name?"
    lloyd_thinking thinking "Not a positive response.[wait_1] How will she react to the name?"
    lloyd neutral "Jack."
    cat "I don’t recognise it...[wait_1]but I’ll see what I can find out."
    cat "I have some notes of Sergei’s from a...[wait_1]hobby of his.[wait_1] There may be something there."
    $ current_thought = "cat_thought_169"
    lloyd neutral "Thank you, Cat.[wait_1] I don’t know why he wanted me to find Jack, but I’d like to do so."
    lloyd neutral "It was his dying wish."
    cat "Of course...[wait_1]return tomorrow, if you can."
    cat "If I do find information on this Jack, I’d like to look into them a little myself."
    lloyd_thinking thinking "What does she think she’ll find?"
    lloyd neutral "Of course.[wait_1] Thank you once again."
    hide cat_neutral with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "I leave the library and walk back into the bright sunlight of the park."
    lloyd_narrating neutral "It’s time to move elsewhere."

    $ visit_person("cat", "d", 0)
    jump move_location

label cat_d_4:
    $ scene_setup(0, "Friday", True, len(days["d"][1]) + 1, 4, True, True)
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Allan Docherty is well and truly dead."
    lloyd_narrating neutral "I’ve seen his corpse –[wait_05] my third one in the last several days –[wait_05] and saw the damage that Eddie’s gun did to him."
    lloyd_narrating neutral "Whatever the case behind his supposed death in prison was, this one is genuine.[wait_1] People can’t come back from the dead, and he can’t heal from those injuries."
    lloyd_narrating neutral "There are still questions to be solved, such as why he killed the people that he did, but the answers to them can come later.[wait_1] His threat is dealt with and there’ll be no more deaths at his hands."
    lloyd_narrating neutral "I won’t be able to start digging into the mysteries behind his murders until the evening, when I can visit Eddie."
    if (check_boolean("cat_name_discovered")):
        lloyd_narrating neutral "In the meantime I’m going to visit Cat, thank her for her help, and tell her that she doesn’t need to assist me any further."
    else:
        lloyd_narrating neutral "In the meantime I’m going to visit the librarian, thank her for her help, and tell her that she doesn’t need to assist me any further."
    lloyd_narrating neutral "I walk through the park and towards the library for what could very well be the last time."
    lloyd_narrating neutral "It could be, but it probably won’t be."
    lloyd_narrating neutral "Prior to my investigation I hadn’t been to a library since university.[wait_1] I don’t know why."
    lloyd_narrating neutral "There’s something very warm and welcoming about a library, and even though I haven’t done much reading at this one, that doesn’t mean that I don’t want to get back into the habit of it."
    lloyd_narrating neutral "It would be a nice hobby to resume."
    scene library_day with slow_dissolve
    lloyd_narrating neutral "I immediately make my way to the reception desk."
    $ rewind_point = "cat_d_4_rewind"

label cat_d_4_rewind:
    if (person_visited("cat", "d", 0)):
        $ swap_sprites("cat_neutral")
        $ current_thought = "cat_thought_170"
        show screen psychic_powers
        lloyd_narrating neutral "Cat is sitting there, typing something into a laptop, but she closes it as I approach."
        lloyd neutral "Hello, Cat."
        cat "Hello, Lloyd.[wait_1] I haven’t found out who Jack is...[wait_05]although I did have an idea about them..."
        $ current_thought = "cat_thought_171"
        lloyd_narrating neutral "She trails off.[wait_1] After roughly twenty seconds of silence I realise that she isn’t planning to resume talking in a hurry."
        lloyd neutral "Yes?"
        $ current_thought = "cat_thought_172"
        cat "No...[wait_1]never mind.[wait_1] It doesn’t make sense..."
        cat "Sorry, Lloyd.[wait_1] I don’t have anything for you."
        lloyd neutral "Don’t worry about it.[wait_1] I have good news for you."
    else:
        $ swap_sprites("cat_neutral")
        $ current_thought = "cat_thought_170"
        show screen psychic_powers
        if (check_boolean("cat_name_discovered")):
            lloyd_narrating neutral "Cat is sitting there, typing something into a laptop, but she closes it as I approach."
            lloyd_narrating neutral "It’s hard to read her expression, but I think that she’s slightly surprised to see me."
            lloyd neutral "Hello, Cat."
        else:
            lloyd_narrating neutral "The librarian I’ve previously spoken to is sitting there, typing something into a laptop, but she closes it as I approach."
            lloyd_narrating neutral "It’s hard to read her expression, but I think that she’s slightly surprised to see me."
            lloyd neutral "Hello...[wait_05]you."
            $ current_thought = "cat_thought_31"
            librarian "I go by Cat."
            $ add_boolean("cat_name_discovered")
            lloyd neutral "Well then...[wait_05]hello, Cat.[wait_1] I’m Lloyd."
        $ current_thought = "cat_thought_173"
        cat "I didn’t think that I would see you again...[wait_1]I wanted to thank you."
        lloyd neutral "What for?"
        cat "I don’t think that you saw me...[wait_1]but I was at the venue on Wednesday."
        cat "I saw you interact with Sergei on the stage...[wait_1]and saw you run backstage after the noise."
        lloyd neutral "That’s correct."
        cat "You were trying to help him, weren’t you?"
        lloyd neutral "I was.[wait_1] But...[wait_05]I failed."
        $ current_thought = "cat_thought_174"
        cat "Thank you even so...[wait_1]you tried."
        cat "I was his partner, and I...[wait_1]I’m sure that you tried all that you could have."
        lloyd_thinking thinking "If I’d done all that I could have I’d have saved him from Docherty.[wait_1] He’d still be alive today."
        lloyd neutral "You’re welcome.[wait_1] I’m sorry that I couldn’t do more."
        cat "You have nothing to apologise for...[wait_1]it’s the killer who owes me."
        lloyd neutral "You may not have heard.[wait_1] I have news for you."
    $ current_thought = "cat_thought_175"
    lloyd neutral "Sergei’s killer is dead."
    lloyd_narrating neutral "Cat turns completely silent.[wait_1] Somehow her skin turns even paler."
    lloyd_narrating neutral "She stares at me without a word for what feels like forever before finally speaking again."
    $ current_thought = "cat_thought_176"
    cat "How can you be sure?"
    lloyd neutral "It happened right before my eyes.[wait_1] He couldn’t be any more deceased if he’d had his head cut off."
    $ current_thought = "cat_thought_177"
    cat "It happened in front of you...?[wait_1] Then you’re certain...?"
    lloyd neutral "Yes.[wait_1] We called the authorities and waited by the body."
    lloyd neutral "He’s definitely dead."
    $ swap_sprites("cat_smiling")
    $ current_thought = "cat_thought_178"
    cat "Then it seems...[wait_1]justice has been served.[wait_1] Sergei can rest in peace."
    lloyd_thinking thinking "She really did care about Sergei."
    $ current_thought = "cat_thought_179"
    lloyd neutral "How did you and Sergei meet, if you don’t mind my asking?"
    lloyd_narrating neutral "Cat closes her eyes and falls silent.[wait_1] When she opens them again, she’s smiling; looking happier than I’ve seen her before."
    cat "It was...[wait_1]years ago.[wait_1] I was working in a shop which specialised in alternative culture and fashion."
    cat "Clothing of lace and leather...[wait_1]hair dye...[wait_1]piercings...[wait_1]tarot cards...[wait_1]candles...[wait_1]herbs...[wait_1]all of these and more could be purchased there."
    cat "But it wasn’t any of them which initially brought Sergei there...[wait_1]no...[wait_1]he was there for the books."
    lloyd neutral "What were the subjects of the books?"
    $ current_thought = "cat_thought_180"
    cat "They were books about psychic energies...[wait_1]opening up your third eye and unlocking your chakras...[wait_1]unlocking the true potential of the human brain."
    cat "Sergei was fascinated by them.[wait_1] He wanted to learn all that he could about extrasensory abilities...[wait_1]about their history and how they worked."
    lloyd_narrating neutral "If I’d heard this a week ago I would have scoffed."
    lloyd_narrating neutral "But I know now that psychic powers exist.[wait_1] Sergei had good cause to seek out those books."
    cat "Sergei asked me for a recommendation...[wait_1]and I gave it to him."
    cat "We made some small talk as he bought the book...[wait_1]and then he left the store."
    lloyd neutral "I assume that wasn’t his sole visit."
    $ current_thought = "cat_thought_181"
    cat "It wasn’t.[wait_1] He returned a week later, having finished the book and wishing for another."
    cat "We talked further...[wait_1]he purchased another...[wait_1]the cycle continued."
    cat "Within several visits I was growing more and more interested in him...[wait_1]his research and the work he was doing...[wait_1]not to mention his personality."
    cat "I remember a particular turning point between us...[wait_1]the topic had turned to music."
    $ current_thought = "cat_thought_182"
    cat "Sergei offered to lend an album to me so that I could listen to it."
    cat "I would have said yes regardless...[wait_1]but one of the things that intrigued me was him explaining that it was an album he had fallen in love with as a teenager."
    cat "It was that moment...[wait_1]when he was opening up to me, and sharing a part of his past with me...[wait_1]I realised that very few people were privy to this information."
    cat "He wanted me to see a part of him that few people had seen...[wait_1]he felt it was something that I should know, and that he trusted me with.[wait_1] It was probably then that I realised I was falling in love with him."
    $ current_thought = "cat_thought_183"
    cat "We continued learning about each other, and I felt more and more comfortable with him."
    cat "He was always polite and listened to me...[wait_1]he didn’t talk down to me or expect me to be subservient."
    cat "Is that something that you’ve frequently encountered?"
    $ current_thought = "cat_thought_184"
    $ swap_sprites("cat_neutral")
    cat "I’m aware that my fashion sense is...[wait_1]irregular, Lloyd.[wait_1] Believe it or not...[wait_1]this is me toning it down."
    cat "Because wearing my preferred outfits...[wait_1]it leads to assumptions."
    cat "People think that I worship and summon demons...[wait_1]or that I drink blood."
    cat "I have had parents pull their children away from me on the street...[wait_1]questions by authority figures about what my intentions are...[wait_1]all of this is before getting into the sexual side of things."
    lloyd neutral "Sorry?"
    $ current_thought = "cat_thought_185"
    cat "When I wear clothes that I’m more comfortable with...[wait_1]it leads to catcalling."
    cat "It leads to assumptions that I have daddy issues...[wait_1]that I am a sexual deviant, and that I’m up for anything."
    cat "My subculture has been fetishised into a grotesque parody of itself by outsiders, twisted to create a more palatable view for them.[wait_1] And that palatable view says: “big titty goth girls are submissive whores.”"
    lloyd neutral "I didn’t know any of this.[wait_1] I’m sorry to hear that."
    $ current_thought = "cat_thought_186"
    cat "Thankfully my colleagues understand...[wait_1]and they don’t mind what I wear."
    cat "I still tone things down though...[wait_1]to make things easier."
    cat "With Sergei’s death, though...[wait_1]I’m thinking that I might wear clothes that make me feel more like myself for a bit."
    $ current_thought = "cat_thought_187"
    lloyd neutral "What are you planning to do now that his killer is gone?"
    cat "I don’t entirely know...[wait_1]I’ve started the process of organising Sergei’s funeral, and I’ve been reaching out to as much of his family as possible."
    cat "There’s a legal side of things to manage...[wait_1]lots of small things that I have to deal with."
    $ current_thought = "cat_thought_188"
    lloyd neutral "Should you still be at work while dealing with all of this?"
    cat "The work is fine...[wait_1]it helps me feel as though my life is still the way it was."
    cat "It helps keep me busy, and from thinking too much about my feelings...[wait_1]I suppose that at some time in the future, I should probably take a break."
    cat "But thinking about the future right now...[wait_1]it feels hard."
    $ current_thought = "cat_thought_189"
    lloyd neutral "Well, if in the future you want to talk to somebody about your feelings, you’re welcome to reach out to me.[wait_1] I’ll be a shoulder to lean on if you need it, Cat."
    cat "Thank you, Lloyd.[wait_1] That’s appreciated."
    hide cat_neutral with quick_dissolve
    hide screen psychic_powers
    scene black_bg with slow_dissolve
    lloyd_narrating neutral "Cat seems to be fine on her own for now so I leave the library."
    lloyd_narrating neutral "I hope that she does take up my offer and talk to me; I’m a bit concerned about her."
    lloyd_narrating neutral "For now though, I have other places to visit."

    $ visit_person("cat", "d", 1)
    $ update_timeline_booleans("d", 4, len(days["d"][1]), ["cat_name_discovered"])
    jump move_location

label cat_e_4:
    $ scene_setup(0, "Friday", True, len(days["e"][0]) + 1, 4, True, True)
    scene library_day with slow_dissolve
    jack_possessing_thinking angry "How does a place like this even still exist?[wait_1] Who the hell still reads these days?"
    jack_possessing_thinking angry "We’ve got tvs, youtube, video games –[wait_1] we don’t need books any more."
    jack_possessing_thinking angry "Though I guess some freaks do things like playing video games that are all about reading, so it just goes to show that some people don’t know how to have any fun."
    $ rewind_point = "cat_e_4_rewind"

label cat_e_4_rewind:
    $ swap_sprites("cat_neutral")
    $ current_thought = "cat_thought_190"
    show screen psychic_powers
    jack_possessing_thinking smug "Wow...[wait_05]she’s super hot!"
    jack_possessing_thinking smug "Reckon it’s worth chatting to her for a bit...[wait_05]just to be friendly.[wait_1] Nothing wrong with that, is there?"
    if (person_visited("cat", "d", 0)):
        $ current_thought = "cat_thought_191"
        $ pause_for_mind_read()
        hot_librarian "Lloyd...[wait_1]if you’re hoping for significant progress, I’m afraid I don’t have it."
        jack_possessing smug "Eh?[wait_1] Ah, really?[wait_1] That’s such a pity."
        jack_possessing worried "Remind me what I wanted you to do, again?"
        hot_librarian "I was trying to find Sergei’s colleague Jack...[wait_1]to no avail."
        jack_possessing_thinking worried "Who the fuck is Sergei?[wait_1] He must know some other guy called Jack."
        $ current_thought = "cat_thought_192"
        jack_possessing smug "Ah, yeah, well in that case it’s probably not worth looking into it, right?[wait_1] You tried your best but you’re better off just giving up while you’re ahead."
        hot_librarian "I can keep –"
        $ current_thought = "cat_thought_193"
        jack_possessing smug "Nah, nah –[wait_05] no need to worry about it.[wait_1] I’m actually here cos I’d like your help with some other shit."
        hot_librarian "What is it?"
    else:
        $ swap_sprites("cat_smiling")
        $ current_thought = "cat_thought_194"
        jack_possessing_thinking smug "Holy shit, she’s smiling at me![wait_1] She must think I’m hot, too!"
        hot_librarian "Hello...[wait_1]I know what you did."
        jack_possessing_thinking worried "You...[wait_05]what?"
        $ current_thought = "cat_thought_195"
        $ pause_for_mind_read()
        hot_librarian "I saw you on stage the other night.[wait_1] I saw you rush backstage after the gunshot."
        jack_possessing_thinking worried "I kinda remember Lloyd visiting some crappy club...[wait_05]don’t know why, though."
        $ current_thought = "cat_thought_196"
        jack_possessing smug "Yeah, well, you know.[wait_1] Can you blame me for running from it?"
        jack_possessing angry "I’ll bet you wouldn’t have done any different."
        hot_librarian "I think you misinterpret me...[wait_1]I’m grateful for what you did...[wait_1]what you tried doing for Sergei..."
        $ current_thought = "cat_thought_197"
        jack_possessing smug "Oh, right![wait_1] Yeah, I –[wait_05] what can I say?[wait_1] I guess I’m a bit of a hero, huh?"
        $ swap_sprites("cat_neutral")
        hot_librarian "I wouldn’t necessarily put it that way..."
        jack_possessing smug "Well, even so, surely you can do me a favour, right?[wait_1] For the man of the hour?"
        hot_librarian "What were you thinking of?"
    jack_possessing_thinking smug "She works at a library.[wait_1] So that means that if I talk to her about books and stuff, she oughta get interested in me."
    $ current_thought = "cat_thought_198"
    jack_possessing smug "I’m looking for something good to read.[wait_1] What sorta stuff can you recommend?"
    hot_librarian "What genres...[wait_1]do you like to read?"
    jack_possessing_thinking angry "She’s gotta be doing that dramatic pausing on purpose, yeah?"
    jack_possessing smug "I’m interested in whatever you’re interested in."
    $ current_thought = "cat_thought_199"
    hot_librarian "...What do you mean?"
    jack_possessing smug "Oh, you know –[wait_05] just that since you run the library and stuff, you must know a lot about books, obviously."
    $ current_thought = "cat_thought_200"
    jack_possessing smug "So if you’re –[wait_05] if you want to tell me what things you like, then I can give them a try and see how they go."
    jack_possessing smug "I mean, if what you like isn’t good enough, then what is?"
    hot_librarian "Are you averse...[wait_1]to horror?"
    jack_possessing_thinking worried "What does averse mean?[wait_1] She probably won’t think I really do read much if I say I don’t know what a super fancy word like that means;[wait_05] I’ll just have to bluff it."
    jack_possessing smug "Oh, obviously I’m not scared of horror.[wait_1] It’s my favourite thing to read."
    jack_possessing smug "Sorry, I should have started off by saying that –[wait_05] duh!"
    $ current_thought = "cat_thought_201"
    hot_librarian "Have you read Dracula?"
    jack_possessing_thinking smug "Ha![wait_1] Perfect opportunity!"
    $ current_thought = "cat_thought_202"
    jack_possessing smug "Oh yeah, I love it.[wait_1] The part of it that I really like is when Dracula bites the girl’s neck.[wait_1] I mean, it’s just such a powerful image, isn’t it?"
    jack_possessing smug "Picturing someone just standing directly behind you...[wait_05]reaching around you and opening their mouth...[wait_05]the teeth slowly sinking into your neck, as you feel the pressure rising..."
    $ current_thought = "cat_thought_203"
    hot_librarian "Which girl are you talking about...?"
    jack_possessing worried "What?"
    hot_librarian "You said that you enjoy when Dracula bites the girl’s neck...[wait_1]do you prefer the scenes with Lucy Westenra, or Mina Harker?"
    jack_possessing_thinking angry "Who the hell are these characters?"
    $ current_thought = "cat_thought_204"
    jack_possessing smug "Definitely Mina.[wait_1] It’s just so much more...[wait_05]better, don’t you think?"
    jack_possessing smug "Do you ever think about neck biting?"
    hot_librarian "Since you said you’ve already read Dracula...[wait_1]I won’t recommend it to you."
    jack_possessing_thinking angry "The hell?[wait_1] She completely ignored what I asked her."
    jack_possessing_thinking angry "I don’t know if there’s anyone ruder than her on the planet."
    $ current_thought = "cat_thought_205"
    hot_librarian "How about...[wait_1]Frankenstein?"
    jack_possessing smug "Well, I haven’t read it.[wait_1] But I mean, is it really worth reading?"
    jack_possessing smug "Everyone already knows the story.[wait_1] Mad scientist creates a monster by electrocuting a bunch of corpses, it turns evil, and then the peasants burn down the windmill."
    jack_possessing smug "It’s not like there’s gonna be anything in the book that I haven’t seen before."
    $ swap_sprites("cat_cold")
    $ current_thought = "cat_thought_206"
    hot_librarian "You clearly have no idea...[wait_1]of the true story of Frankenstein."
    jack_possessing worried "Eh?"
    hot_librarian "It’s not about a scientist creating a monster...[wait_1]it’s about how much responsibility we owe to our inheritors."
    hot_librarian "It’s about how a lack of love can create monsters...[wait_1]how rejection and persecution can lead to victims becoming tormentors themselves, who see themselves as guiltless in light of the hand they’ve been dealt."
    hot_librarian "It’s about how we should show love and care to others...[wait_1]because they deserve it, regardless of the circumstances of their birth, or who they are."
    hot_librarian "It’s about the relative nature of evil and the question of how to judge it." 
    hot_librarian "It’s about so many more things...[wait_1]than just a monster."
    jack_possessing_thinking angry "What a load of bullshit.[wait_1] If somebody does something shitty then obviously there’s no need for them in society."
    jack_possessing_thinking angry "Who needs to read a book to know stuff like that?"
    $ current_thought = "cat_thought_207"
    jack_possessing smug "But it does have a monster in it, right?[wait_1] Frankenstein."
    hot_librarian "Yes."
    jack_possessing smug "Exactly.[wait_1] So I don’t need to read it;[wait_05] I already know what it’s about."
    hot_librarian "Frankenstein is the monster...[wait_1]but he is also not the monster."
    jack_possessing angry "What are you on about?[wait_1] That doesn’t make any sense;[wait_05] you can’t be two different things at once."
    jack_possessing angry "I’m starting to think that it’s you who doesn’t know much about books."
    $ current_thought = "cat_thought_208"
    hot_librarian "Tell me, then...[wait_1]what’s a book that you’d recommend?"
    jack_possessing_thinking smug "Alright, I need to convince her that I like the same books as she does, but not talk about some stupid metaphorical stuff.[wait_1] What could I talk about...?"
    $ current_thought = "cat_thought_209"
    jack_possessing smug "So there’s this really good book that’s like, super interesting and stuff.[wait_1] It’s about a girl with these psychic powers, and she uses them to get revenge on the people that are always picking on her."
    jack_possessing smug "You probably wouldn’t have heard of it, though;[wait_05] it’s pretty obscure."
    hot_librarian "It’s Carrie...[wait_1]isn’t it?"
    $ current_thought = "cat_thought_210"
    jack_possessing_thinking worried "How the hell could she know that?[wait_1] Wait...[wait_05]she must have seen the trailer for the movie as well."
    jack_possessing smug "Well yeah, obviously![wait_1] Have you read it?"
    $ current_thought = "cat_thought_211"
    hot_librarian "I have.[wait_1] What did you like most about it?"
    jack_possessing smug "Well for a start, it’s not about metaphors or made up things like symbolism and things."
    jack_possessing smug "Things just happen exactly like they’re told, and you don’t have to have a degree in writing or whatever to understand it."
    jack_possessing angry "It’s just about someone getting back at a world which has persecuted and hated them for no reason, and I think we can all agree that that’s a pretty good way for a story to go."
    $ current_thought = "cat_thought_212"
    hot_librarian "It is a good story...[wait_1]if you like Steven King, then your taste in books isn’t bad."
    jack_possessing_thinking smug "I’m in![wait_1] Thank you, Steven King, whoever you are!"
    $ current_thought = "cat_thought_213"
    jack_possessing smug "Yeah, exactly.[wait_1] So anyway, I was going to ask you if you wanted to maybe read some books I’ve got at some point?"
    jack_possessing smug "Only...[wait_05]the thing is that I’m pretty attached to some of them, so I don’t really like lending them out to people."
    jack_possessing smug "I’d need you to come over to my place if you wanted to read them.[wait_1] Just as friends, of course."
    $ swap_sprites("cat_sad")
    $ current_thought = "cat_thought_214"
    if (person_visited("cat", "d", 0)):
        hot_librarian "Lloyd...[wait_1]I already told you about my...[wait_1]relationship with Sergei."
        hot_librarian "It may be over...[wait_1]but I don’t know if he’ll ever leave my heart."
    else:
        hot_librarian "I’m sorry, but...[wait_1]I recently lost my partner."
        hot_librarian "I’m currently going through a lot...[wait_1]but even if I wasn’t I don’t think I’d want to be with you."
    jack_possessing smug "Hey, it’s cool.[wait_1] That’s why I said you’d just come over as a friend."
    jack_possessing smug "You’ve got friends, right?"
    $ current_thought = "cat_thought_215"
    hot_librarian "I...[wait_1]think it’s best if you leave, now.[wait_1] I have to resume my work."
    hide cat_sad with quick_dissolve
    hide screen psychic_powers
    jack_possessing_thinking angry "Whatever.[wait_1] I didn’t like you that much anyway."
    scene black_bg with slow_dissolve
    jack_possessing_thinking angry "This place is pretty lame.[wait_1] Time to head somewhere else."

    $ visit_person("cat", "e", 0)
    $ update_timeline_booleans("e", 4, len(days["e"][0]), ["cat_sympathetic"])
    jump move_location