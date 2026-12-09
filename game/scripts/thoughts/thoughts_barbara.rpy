label mind_read_barbara:
    # Prologue
    if (current_thought == "barbara_thought_pr_01"):
        $ barbara_partial("irritated_01")
        bartender_thoughts "He sure is taking his time deciding...[wait_1] I’m happy to give him whatever he wants, he just has to order it." 
        $ ignore_thoughts_length()

        if (not check_boolean("mind_read_tutorial")):
            jump prologue_03
    elif (current_thought == "barbara_thought_pr_02"):
        $ barbara_partial("grateful_01")
        bartender_thoughts "He might have come in when I’ve got more things to do than I have time for, but at least he’s ordered something that’s quick to prepare." 
    elif (current_thought == "barbara_thought_pr_03"):
        $ barbara_partial("angry_02")
        bartender_thoughts "What the hell sort of place does this guy think this is?!"
    elif (current_thought == "barbara_thought_pr_04"):
        $ barbara_partial("confused_02")
        bartender_thoughts "Could he have - no, surely he couldn’t have...[wait_05]could he?" 
    elif (current_thought == "barbara_thought_pr_05"):
        $ barbara_partial("confused_01")
        bartender_thoughts "I don’t remember coming out here...[wait_05] Are the alcohol fumes getting to me?" 
    elif (current_thought == "barbara_thought_pr_06"):
        $ barbara_partial("guilty_01")
        bartender_thoughts "Focus, Barbara...[wait_05]check on what the customer is feeling; what his needs are." 
    elif (current_thought == "barbara_thought_pr_07"):
        $ barbara_partial("guilty_01")
        bartender_thoughts "Am I interrupting anything? He seems pretty lost in thought."
    elif (current_thought == "barbara_thought_pr_08"):
        $ barbara_partial("friendly_02")
        bartender_thoughts "If he doesn’t know then I’d happily just talk to him.[wait_05] I can tell him a bit more about the bar!"
        jack thinking "(There! I’ll ask her about the bar –[wait_05] that’ll make her like me more, and make it easier for me to get a freebie.)"
        $ add_boolean("prologue_bar_interested")
        call screen modal_popup("You’ve correctly identified the right thought to read, based on the keyword.")
    elif (current_thought == "barbara_thought_pr_09"):
        $ barbara_partial("proud_01")
        bartender_thoughts "That’ll give me the time to keep setting everything up for tonight."
    elif (current_thought == "barbara_thought_pr_10"):
        $ barbara_partial("proud_01")
        bartender_thoughts "Sooner this is done, the sooner I can get to setting things up."
    elif (current_thought == "barbara_thought_pr_11"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "If he thinks that this is impressive he should have seen it back in the day.[wait_1] The changes this place has gone through over the years..." 
        if (check_boolean("prologue_bar_history") == False):
            $ jack_partial("analytical_01")
            jack thinking "(There we go, that’s something that I could focus on: asking about the history of the bar.)"
            $ add_boolean("prologue_bar_history")
    elif (current_thought == "barbara_thought_pr_12"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "Oh god, he’s one of those guys.[wait_05] I haven’t even served him a drink and he already thinks that he’s got a chance." 
    elif (current_thought == "barbara_thought_pr_13"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "And now he’ll probably be shocked, thinking that a woman shouldn’t - or couldn’t - own a bar." 
        bartender_thoughts "I wonder what he’d say if he knew about the history of the place?" 
        if (check_boolean("prologue_bar_history") == False):
            $ jack_partial("analytical_01")
            jack thinking "(The history of the bar?[wait_05] That might be something to talk about.)"
            $ add_boolean("prologue_bar_history")
    elif (current_thought == "barbara_thought_pr_14"):
        $ barbara_partial("grateful_01")
        bartender_thoughts "That...[wait_05]doesn’t sound like he’s lying? That’s something, at least." 
    elif (current_thought == "barbara_thought_pr_15"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "This idiot clearly knows nothing about interior design.[wait_1] I could definitely teach him a lesson or two." 
        if (check_boolean("prologue_interior_designing") == False):
            $ jack_partial("analytical_01")
            jack thinking "(Maybe I could ask her to tell me about different interior design styles?)"
            $ jack_partial("cocky_02")
            jack thinking "(That might get her to like me more.)"
            $ add_boolean("prologue_interior_designing")
    elif (current_thought == "barbara_thought_pr_16"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "The prices are better than most places in the area, you idiot!" 
    elif (current_thought == "barbara_thought_pr_17"):
        $ barbara_partial("guilty_02")
        bartender_thoughts "I hate to be rude, but I just don’t have time to deal with this guy." 
    elif (current_thought == "barbara_thought_pr_18"):
        $ barbara_partial("excited_01")
        bartender_thoughts "He likes what I’ve done with it![wait_1] I knew that it was worth giving the bar a bit of a facelift!" 
    elif (current_thought == "barbara_thought_pr_19"):
        $ barbara_partial("confused_02")
        bartender_thoughts "What I {i}thought{/i}?[wait_1] Did I hear that right?"
    elif (current_thought == "barbara_thought_pr_20"):
        $ barbara_partial("awkward_01")
        bartender_thoughts "Let’s just move on, and assume that I misheard him." 
    elif (current_thought == "barbara_thought_pr_21"):
        $ barbara_partial("confused_02")
        bartender_thoughts "Huh.[wait_1] You know, I’ve never thought of this place as being that historic, but I guess it has been around for decades now." 
    elif (current_thought == "barbara_thought_pr_22"):
        $ barbara_partial("excited_01")
        bartender_thoughts "I wonder where he heard of it - if there’s a good review or coverage of it somewhere, I should see whether they want to do an interview!" 
    elif (current_thought == "barbara_thought_pr_23"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "If he doesn’t know of its ownership, then what {i}does{/i} he know about it?" 
    elif (current_thought == "barbara_thought_pr_24"):
        $ barbara_partial("guilty_02")
        bartender_thoughts "No need to mention to him anything about what the profitability has been like lately..."
        $ add_boolean("prologue_barbara_history_1") 
    elif (current_thought == "barbara_thought_pr_25"):
        $ barbara_partial("guilty_01")
        bartender_thoughts "I really need to review those drinks policies again, work out what the projected differences would be." 
        $ jack_partial("analytical_01")
        jack thinking "(Drinks policies?[wait_1] If she’s looking to change things, maybe I can convince her that she should lower her prices a bit...)"
        $ add_boolean("prologue_drink_policies")
    elif (current_thought == "barbara_thought_pr_26"):
        $ barbara_partial("awkward_01")
        bartender_thoughts "Crap, I got sidetracked there![wait_1] ABC, Barbara, ABC![wait_1] They drilled it into your head at business school for a reason!" 
        $ add_boolean("prologue_barbara_history_2") 
    elif (current_thought == "barbara_thought_pr_27"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "Then why, exactly, did you come in here?" 
    elif (current_thought == "barbara_thought_pr_28"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "He can’t even think up a good excuse...[wait_05]but what was his original plan?[wait_1] Burst in and demand alcohol for free?" 
    elif (current_thought == "barbara_thought_pr_29"):
        $ barbara_partial("angry_02")
        bartender_thoughts "The sooner this guy gets out of here, the better." 
    elif (current_thought == "barbara_thought_pr_30"):
        $ barbara_partial("confused_01")
        bartender_thoughts "Where's he going with this?[wait_1] Why can't he just order something, like a normal person?" 
    elif (current_thought == "barbara_thought_pr_31"):
        $ barbara_partial("friendly_02")
        bartender_thoughts "I {i}have{/i} been thinking about giving regulars a discount...but no, now's not the time to think about that."
        $ jack_partial("analytical_01")
        jack thinking "(Discounts for regulars?[wait_1] I like the sounds of that...)"
        $ add_boolean("prologue_drink_discounts") 
    elif (current_thought == "barbara_thought_pr_32"):
        $ barbara_partial("guilty_01")
        bartender_thoughts "Sorry, mate - you'll need to pay the same as everybody else." 
    elif (current_thought == "barbara_thought_pr_33"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "Please just hurry up and order..." 
    elif (current_thought == "barbara_thought_pr_34"):
        $ barbara_partial("guilty_02")
        bartender_thoughts "I wish I could afford to lower the price a bit, but business on Mondays is always pretty slow." 
        $ barbara_partial("guilty_02")
        bartender_thoughts "Still, nobody forced him to come here today." 
    elif (current_thought == "barbara_thought_pr_35"):
        $ barbara_partial("angry_01")
        bartender_thoughts "Who the hell does this guy think he is?![wait_1] Does he think he deserves a discount just for talking to me a little bit?" 
    elif (current_thought == "barbara_thought_pr_36"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "I’d rather have a night with no profit than deal with entitled assholes like this." 
    elif (current_thought == "barbara_thought_pr_37"):
        $ barbara_partial("angry_02")
        bartender_thoughts "One of my regulars?[wait_1] This is clearly the first time you’ve been here!" 
    elif (current_thought == "barbara_thought_pr_38"):
        $ barbara_partial("awkward_01")
        bartender_thoughts "Would I define a regular as somebody who comes by at least three nights a week, or - no, this isn’t the time to think about this." 
    elif (current_thought == "barbara_thought_pr_39"):
        $ barbara_partial("angry_01")
        bartender_thoughts "You haven’t paid for anything so far, you idiot." 
    elif (current_thought == "barbara_thought_pr_40"):
        $ barbara_partial("irritated_02")
        bartender_thoughts "Maybe if there was actually some benefit to it, like some publicity.[wait_1] But as much as I’d like to, I can’t afford to just throw money away like that." 
        $ jack_partial("analytical_01")
        jack thinking "(Publicity?[wait_1] Hmm...[wait_05]I think that might give me an idea.)"
        $ add_boolean("prologue_drink_review")
    elif (current_thought == "barbara_thought_pr_41"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "I’m willing to bet he’ll just leave the bar now.[wait_1] I know his type." 
    elif (current_thought == "barbara_thought_pr_42"):
        $ barbara_partial("confused_02")
        bartender_thoughts "Wait a second - did I hear that right?"
        $ barbara_partial("excited_02")  
        bartender_thoughts "This guy writes reviews?" 
    elif (current_thought == "barbara_thought_pr_43"):
        $ barbara_partial("excited_01")
        bartender_thoughts "I shouldn’t get my hopes up too much...[wait_05]but in the off chance that he works for somewhere big, this - this could be a really good opportunity." 
    elif (current_thought == "barbara_thought_pr_44"):
        $ barbara_partial("awkward_01")
        bartender_thoughts "He’s not too mad about how long it’s taken to get to being served, is he?" 
        $ barbara_partial("awkward_01")
        bartender_thoughts "Or - I guess he was dragging things out because he wanted to know a bit more about me, and the bar, for his article." 
    elif (current_thought == "barbara_thought_pr_45"):
        $ barbara_partial("excited_01")
        bartender_thoughts "This is - this could really make a big difference, and turn things around after some of the decisions I’ve made." 
        $ barbara_partial("excited_02")
        bartender_thoughts "I - I can’t believe this, it - it seems too good to be true." 
    elif (current_thought == "barbara_thought_pr_46"):
        $ barbara_partial("proud_01")
        bartender_thoughts "The drink will be fine.[wait_1] I’ve poured them a million times, and the odds are that he just wants something straight from a bottle." 
    elif (current_thought == "barbara_thought_pr_47"):
        $ barbara_partial("proud_01")
        bartender_thoughts "Too easy!"
    elif (current_thought == "barbara_thought_pr_48"):
        $ barbara_partial("proud_01")
        bartender_thoughts "He looks as though he’s really enjoying it...[wait_05]no need to be so nervous, Barbara."
        $ barbara_partial("proud_01")
        bartender_thoughts "It’s not like it’s a difficult drink to make."
    elif (current_thought == "barbara_thought_pr_49"):
        $ barbara_partial("confused_02")
        bartender_thoughts "Almost too quickly, really...[wait_05]he probably has a few places he needs to get to tonight."
    elif (current_thought == "barbara_thought_pr_50"):
        $ barbara_partial("guilty_02")
        bartender_thoughts "I do want a good review, but I need to draw the line somewhere."
        $ barbara_partial("proud_01")
        bartender_thoughts "He should also gauge the prices, after all."
    elif (current_thought == "barbara_thought_pr_51"):
        $ barbara_partial("confused_02")
        bartender_thoughts "Is he annoyed?[wait_1] He’s gone fairly quiet..."
    elif (current_thought == "barbara_thought_pr_52"):
        $ barbara_partial("confused_02")
        bartender_thoughts "He seems a little out of it, but...[wait_05]it could make a really big difference, and turn things around a bit."
        $ barbara_partial("guilty_02")
        bartender_thoughts "I - I have to do what’s best for the bar.[wait_1] And I’m sure he can’t be under the influence that much."
    elif (current_thought == "barbara_thought_pr_53"):
        $ barbara_partial("confused_02")
        bartender_thoughts "He’s slurring quite a bit now...[wait_05]where did that come from?"
        $ barbara_partial("guilty_01")
        bartender_thoughts "But he’s been pretty good up until now, so it’s probably not as bad as it looks...[wait_05]and it would help out a lot..."
    elif (current_thought == "barbara_thought_pr_54"):
        $ barbara_partial("irritated_03")
        bartender_thoughts "Water down the - what sort of horrible owner does he think I am?!"
    elif (current_thought == "barbara_thought_pr_55"):
        $ barbara_partial("angry_02")
        bartender_thoughts "I don’t know how I didn’t notice it earlier, but he’s too far gone."
        $ barbara_partial("irritated_03")
        bartender_thoughts "It would be easy to be a little selfish, and overlook it in exchange for a good review, but I just don’t feel right doing that."
    elif (current_thought == "barbara_thought_pr_56"):
        $ barbara_partial("irritated_01")
        bartender_thoughts "Maybe if any reviews had been run since I took over, I’d like it."
    elif (current_thought == "barbara_thought_pr_57"):
        $ barbara_partial("angry_02")
        bartender_thoughts "He probably isn’t even a reviewer - just an addict looking for a free handout."
    elif (current_thought == "barbara_thought_pr_58"):
        $ barbara_partial("irritated_01")
        bartender_thoughts "He looks like he’s trying to fry my brain with his laser vision."
    elif (current_thought == "barbara_thought_pr_59"):
        $ barbara_partial("angry_02")
        bartender_thoughts "I have no idea what he’s talking about and I don’t care.[wait_1] I’m over this shit."

    # A-1
    elif (current_thought == "barbara_thought_01"):
        bartender_thoughts "Whoa, who sent this hottie here?![wait_1] If he’s looking for a drink, I’d be more than happy to help him!"
    elif (current_thought == "barbara_thought_02"):
        bartender_thoughts "Is he a cop?[wait_1] He’s dressed pretty casually for –[wait_05] oh, wait, I get it."
    elif (current_thought == "barbara_thought_03"):
        bartender_thoughts "Is he here to do a story on the bar?[wait_1] Or – shit, was that drunk guy last night legitimate?[wait_1] Did he really want to write up a review?"
    elif (current_thought == "barbara_thought_04"):
        barbara_thoughts "Does he consider being a reviewer and a reporter different jobs?[wait_1] Or...[wait_05]is he here for some other reason?"
    elif (current_thought == "barbara_thought_05"):
        barbara_thoughts "Did he just dodge the question?[wait_1] What’s he here for?"
    elif (current_thought == "barbara_thought_06"):
        barbara_thoughts "And I’d better wrap this up quickly, so that I can get back to it -[wait_05] that door won’t fix itself!"
        $ add_boolean("barbara_broken_door")
    elif (current_thought == "barbara_thought_07"):
        barbara_thoughts "If people can get in so quietly, though, maybe that’s a sign that I should start locking it."
    elif (current_thought == "barbara_thought_08"):
        barbara_thoughts "Sheesh, talk about nosy!"
    elif (current_thought == "barbara_thought_09"):
        barbara_thoughts "Oh, he probably thought that it was a bar fight, or something like that.[wait_1] He’s jumping to the wrong conclusion, but it’s kind of cute that he’s thinking of my safety!"
    elif (current_thought == "barbara_thought_10"):
        barbara_thoughts "Let’s see if I can get him back on topic...[wait_1]there’s something suspicious about this guy."
    elif (current_thought == "barbara_thought_11"):
        barbara_thoughts "Okay, he’s definitely a cop.[wait_1] Undercover, but not doing a very good job of it."
    elif (current_thought == "barbara_thought_12"):
        barbara_thoughts "He’s a newbie, I’m guessing?[wait_1] It’s probably his first day on the job."
    elif (current_thought == "barbara_thought_13"):
        barbara_thoughts "Of course I know the other shop owners –[wait_05] my family’s been a part of the community for decades!"
        $ add_boolean("barbara_family_community")
    elif (current_thought == "barbara_thought_14"):
        barbara_thoughts "I guess I can try and help him...[wait_05]but I probably won’t actually be able to ask around for a day or two.[wait_1] There’s just too much I have to work on here."
    elif (current_thought == "barbara_thought_15"):
        barbara_thoughts "They probably wouldn’t normally say too much, but to a guy this good-looking?[wait_1] They’d probably make an exception."
    elif (current_thought == "barbara_thought_16"):
        barbara_thoughts "They –[wait_05] I hope that it’s more than that...[wait_05]that they respect me for who I am, and how I’ve been running things.[wait_1] That it’s not just my family name."
    elif (current_thought == "barbara_thought_17"):
        barbara_thoughts "This could be a good test, actually, to see how much the other shop owners respect me."
        barbara_thoughts "Do they appreciate what I’ve been trying to do, or have they just been polite to me so far because of my family?"
    elif (current_thought == "barbara_thought_18"):
        barbara_thoughts "Before I get too far into this, I should try and work out what this guy’s deal is, anyway."
    elif (current_thought == "barbara_thought_19"):
        barbara_thoughts "So...[wait_05]he wants my information, and my connections, but he doesn’t trust me enough to tell me what’s up.[wait_1] Brilliant."
    elif (current_thought == "barbara_thought_20"):
        barbara_thoughts "I guess that I’ll still help him out, though...[wait_1]I would like to get to know him a bit better."
    elif (current_thought == "barbara_thought_21"):
        barbara_thoughts "Running a bar involves a lot more than just pouring drinks, buddy!"
    elif (current_thought == "barbara_thought_22"):
        barbara_thoughts "He seems pretty nice...[wait_05]but I’m a little wary of his interest in this mysterious man.[wait_1] I hope he’s on the up-and-up."

    # A-1-4
    elif (current_thought == "barbara_thought_23"):
        barbara_thoughts "Oh, the hottie is back!"
    elif (current_thought == "barbara_thought_24"):
        barbara_thoughts "Crap, how could I forget his name already?[wait_1] Wait...[wait_05]no, I think that’s it!"
    elif (current_thought == "barbara_thought_25"):
        barbara_thoughts "Phew!"
    elif (current_thought == "barbara_thought_26"):
        barbara_thoughts "I’ve got to get rid of this damn stock![wait_1] He’d like a beer, right?"
    elif (current_thought == "barbara_thought_27"):
        barbara_thoughts "Ah, of course...[wait_05]I should have seen that coming." 
    elif (current_thought == "barbara_thought_28"):
        barbara_thoughts "I’m kind of relieved that none of them knew anything –[wait_05] his interest in this guy is still a little suspicious."
    elif (current_thought == "barbara_thought_29"):
        barbara_thoughts "Hopefully he gets the hint that I’m not his PA."
    elif (current_thought == "barbara_thought_30"):
        barbara_thoughts "He’s still happy to spend a bit of money and chat, right?"
    elif (current_thought == "barbara_thought_31"):
        barbara_thoughts "Damn...[wait_05]I was hoping that we could have a bit more of a casual conversation."
        barbara_thoughts "And maybe I could find out a bit more about what his connection with this guy is..."
    elif (current_thought == "barbara_thought_32"):
        barbara_thoughts "That has to be, what, the fourth in the last hour?" 
        barbara_thoughts "He’s been holding them well enough, but why is he drinking so much?"
    elif (current_thought == "barbara_thought_33"):
        barbara_thoughts "He’s been holding his drinks fine before now.[wait_1] Why is he pretending to be drunk?"
    elif (current_thought == "barbara_thought_34"):
        bartender_thoughts "That has to be, what, the fourth in the last hour?" 
        bartender_thoughts "He’s been holding them well enough, but why is he drinking so much?"
    elif (current_thought == "barbara_thought_35"):
        bartender_thoughts "He’s been holding his drinks fine before now.[wait_1] Why is he pretending to be drunk?"
    elif (current_thought == "barbara_thought_36"):
        barbara_thoughts "Wait...[wait_05]is he actually drunk?[wait_1] Was he just faking his sobriety really well before?"
    elif (current_thought == "barbara_thought_37"):
        barbara_thoughts "He’s changed completely.[wait_1] This is weird."
    elif (current_thought == "barbara_thought_38"):
        bartender_thoughts "Wait...[wait_05]is he actually drunk?[wait_1] Was he just faking his sobriety really well before?"
    elif (current_thought == "barbara_thought_39"):
        bartender_thoughts "He’s changed completely.[wait_1] This is weird."

    # A-2
    elif (current_thought == "barbara_thought_40"):
        if (person_visited("barbara", "a", 0)):
            barbara_thoughts "Is he hung over?[wait_1] I’m still not sure whether he was pretending to be drunk or not last night."
        else:
            bartender_thoughts "Is he hung over?[wait_1] I’m still not sure whether he was pretending to be drunk or not last night."
    elif (current_thought == "barbara_thought_41"):
        barbara_thoughts "I feel like I’m going to regret this."
    elif (current_thought == "barbara_thought_42"):
        bartender_thoughts "I feel like I’m going to regret this."
    elif (current_thought == "barbara_thought_43"):
        barbara_thoughts "Busy enough that I’ll kick you out if this isn’t worth my time."
    elif (current_thought == "barbara_thought_44"):
        barbara_thoughts "So he wasn’t faking his drunkenness?"
    elif (current_thought == "barbara_thought_45"):
        barbara_thoughts "I wouldn’t mind it so much if he was drunk in certain circumstances.[wait_1] Like, say, during a private evening?"
    elif (current_thought == "barbara_thought_46"):
        barbara_thoughts "Not that I can do much beyond banning him from the bar."
    elif (current_thought == "barbara_thought_47"):
        barbara_thoughts "What could I help him with?[wait_1] Does he want my number?"
    elif (current_thought == "barbara_thought_48"):
        barbara_thoughts "That doesn’t sound like he wants my number...[wait_05]damn."
    elif (current_thought == "barbara_thought_49"):
        barbara_thoughts "Weird question to ask.[wait_1] Why wouldn’t you know this?"
    elif (current_thought == "barbara_thought_50"):
        barbara_thoughts "I guess he seemed kind of smug, but I assume that was the alcohol in his system."
    elif (current_thought == "barbara_thought_51"):
        barbara_thoughts "Some of the things he said were –[wait_05] he probably doesn’t want to know how he was acting.[wait_1] I’ll downplay it a bit."
    elif (current_thought == "barbara_thought_52"):
        barbara_thoughts "It sounds like he’s trying to trace his steps for the night.[wait_1] Was he out somewhere before he came here, and was directed here?"
    elif (current_thought == "barbara_thought_53"):
        barbara_thoughts "Why do I have to keep telling people not to do that?!"
    elif (current_thought == "barbara_thought_54"):
        barbara_thoughts "Okay, he’s a keeper."
    elif (current_thought == "barbara_thought_55"):
        barbara_thoughts "He’s just staring off into the distance...[wait_05]I think that he’s forgotten I’m here."
    elif (current_thought == "barbara_thought_56"):
        barbara_thoughts "I have to seize this opportunity while I can![wait_1] It might never come again!"
    
    # A-3
    elif (current_thought == "barbara_thought_57"):
        barbara_thoughts "Is there anything more to it than that? It feels pretty simple."
    elif (current_thought == "barbara_thought_58"):
        barbara_thoughts "If he wasn’t so cute, I wouldn’t let him get away with this.[wait_1] But he is, so I will!"
    elif (current_thought == "barbara_thought_59"):
        barbara_thoughts "Hey, it’s Lloyd![wait_1] I can’t afford to entertain him for too long today; I can’t take a break for too long."
    elif (current_thought == "barbara_thought_60"):
        barbara_thoughts "You’re interrupting that budgeting that I’ve been putting off, right when I’ve finally made time for it.[wait_1] But people who don’t own businesses never really get it."
    elif (current_thought == "barbara_thought_61"):
        barbara_thoughts "What am I, a private investigator?"
    elif (current_thought == "barbara_thought_62"):
        barbara_thoughts "Not much activity on Mondays.[wait_1] This might be my excuse to kick him out and get back to work."
    elif (current_thought == "barbara_thought_63"):
        barbara_thoughts "It’s that asshat who tried to score free drinks. Is Lloyd friends with him?"
    elif (current_thought == "barbara_thought_64"):
        barbara_thoughts "I’ll tell you the truth –[wait_05] but I notice you haven’t told me why you want to find out about him."
    elif (current_thought == "barbara_thought_65"):
        barbara_thoughts "I’m not going to downplay what this guy was doing.[wait_1] He deserves whatever he gets."
    elif (current_thought == "barbara_thought_66"):
        barbara_thoughts "If only he had been legitimate...[wait_05]I really need my profits to be higher."
        $ add_boolean("barbara_offer_bribe")
    elif (current_thought == "barbara_thought_67"):
        barbara_thoughts "Why is he asking me for that?[wait_1] ...[wait_05]This is still about the jerk with the white streak, right?"
    elif (current_thought == "barbara_thought_68"):
        barbara_thoughts "Why is he so desperate to see this footage?[wait_1] It’s kind of suspicious...[wait_05]but I shouldn’t look a gift horse in the mouth."
    elif (current_thought == "barbara_thought_69"):
        barbara_thoughts "Weird that he’s suddenly so noncommittal about the whole thing.[wait_1] How much does this actually matter to him?"
    elif (current_thought == "barbara_thought_70"):
        barbara_thoughts "And just like that, he turned into a dick, like so many other guys when I say no."
    elif (current_thought == "barbara_thought_71"):
        barbara_thoughts "It probably wouldn’t have hurt to show it to him.[wait_1] If he’d asked me in the right way I’d probably let him see it."
    elif (current_thought == "barbara_thought_72"):
        barbara_thoughts "I’d better change the topic, before he makes this weird."
    elif (current_thought == "barbara_thought_73"):
        barbara_thoughts "I still don’t know what Lloyd’s interest in this guy is."
    elif (current_thought == "barbara_thought_74"):
        barbara_thoughts "Thank god.[wait_1] I can finally get back to work."
    
    # A-4
    elif (current_thought == "barbara_thought_75"):
        barbara_thoughts "Alright, Barbara, stay calm.[wait_1] No need to overthink this."
    elif (current_thought == "barbara_thought_76"):
        barbara_thoughts "He seems pretty happy to see me.[wait_1] So far, so good."
    elif (current_thought == "barbara_thought_77"):
        barbara_thoughts "That’s fine.[wait_1] I’ll let him ask his questions, and once we’re done, I’ll ask mine."
    elif (current_thought == "barbara_thought_78"):
        bartender_thoughts "Damn, who’s this hottie?[wait_1] I’m happy to let him in if it means we can chat for a bit."
    elif (current_thought == "barbara_thought_79"):
        barbara_thoughts "Oh.[wait_1] The guy who was pretending to be drunk."
    elif (current_thought == "barbara_thought_80"):
        barbara_thoughts "He’s come into the bar while we’re closed just to apologise?[wait_1] I don’t buy it."
    elif (current_thought == "barbara_thought_81"):
        barbara_thoughts "So he does have a motive for being here beyond the apology.[wait_1] I’ll wait this out for now and see where he’s going with it."
    elif (current_thought == "barbara_thought_82"):
        barbara_thoughts "I’ll ease up on him a bit, make him feel a bit more relaxed, and see how things turn out."
    elif (current_thought == "barbara_thought_83"):
        barbara_thoughts "The guy who visited the bar on Monday.[wait_1] I still don’t know what Lloyd wants with him."
    elif (current_thought == "barbara_thought_84"):
        barbara_thoughts "The footage contains an absolute bombshell.[wait_1] He really should have come by."
    elif (current_thought == "barbara_thought_85"):
        barbara_thoughts "The footage contains an absolute bombshell.[wait_1] I need to tell him what I found in it."
    elif (current_thought == "barbara_thought_86"):
        barbara_thoughts "I look like a private investigator?"
    elif (current_thought == "barbara_thought_87"):
        barbara_thoughts "I asked for a picture.[wait_1] Not a description.[wait_1] Did he even hear what I said?"
    elif (current_thought == "barbara_thought_88"):
        barbara_thoughts "But what does Lloyd want with him?"
    elif (current_thought == "barbara_thought_89"):
        barbara_thoughts "I’ve got an absolute bombshell regarding this Jack guy.[wait_1] I need to tell Lloyd what I found."
    elif (current_thought == "barbara_thought_90"):
        barbara_thoughts "Did Lloyd already know this?[wait_1] Is he trying to get money of his own back from Jack?"
    elif (current_thought == "barbara_thought_91"):
        barbara_thoughts "How often has he pulled this scam here?[wait_1] The evidence has been there for months, and I never realised!"
    elif (current_thought == "barbara_thought_92"):
        barbara_thoughts "What?![wait_1] I...[wait_05]I wasn’t serious.[wait_01] I didn’t really mean it."
    elif (current_thought == "barbara_thought_93"):
        barbara_thoughts "Have there been any other deaths around here that I’m unaware of?[wait_1] Is the rest of the community safe?"
    elif (current_thought == "barbara_thought_94"):
        barbara_thoughts "What else can I say?[wait_1] What are you supposed to say, or do, when someone dies?"
    elif (current_thought == "barbara_thought_95"):
        barbara_thoughts "I...[wait_05]is this the sort of thing I should be asking?"
    elif (current_thought == "barbara_thought_96"):
        barbara_thoughts "What am I saying?[wait_1] I –[wait_05] I can’t stop now though...[wait_05]Lloyd will think I’m a jerk if I back out."
    elif (current_thought == "barbara_thought_97"):
        barbara_thoughts "No...[wait_05]no, I can’t go.[wait_1] I can’t leave the bar.[wait_1] It’s more important to me than some jerk who scammed me out of some money."
    elif (current_thought == "barbara_thought_98"):
        barbara_thoughts "Thank god.[wait_1] He’s not judging me for the decision."
    elif (current_thought == "barbara_thought_99"):
        barbara_thoughts "I don’t have to go.[wait_1] He gets it.[wait_1] He really gets it!"
    elif (current_thought == "barbara_thought_100"):
        barbara_thoughts "If I tell him to go instead of me, maybe he’ll think I’m more interested in going than I am?[wait_1] So I’ll look less selfish?"
    elif (current_thought == "barbara_thought_101"):
        barbara_thoughts "He bought it![wait_1] This is working out pretty well, honestly."
    elif (current_thought == "barbara_thought_102"):
        barbara_thoughts "I was going to ask him...[wait_05]no, now’s not the time.[wait_1] Talking about Jack’s death and the funeral kind of put a dampener on things."
    
    # B-3-4
    elif (current_thought == "barbara_thought_103"):
        barbara_thoughts "Lloyd’s shown up, just as he said he would.[wait_1] What will he make of what I found out?"
    elif (current_thought == "barbara_thought_104"):
        barbara_thoughts "What am I doing wrong?[wait_1] Why aren’t people ordering as much as they used to?"
    elif (current_thought == "barbara_thought_105"):
        barbara_thoughts "It’s not a sign that business is picking up, Lloyd..."
    elif (current_thought == "barbara_thought_106"):
        barbara_thoughts "How long can things sustain themselves like this?[wait_1] And how do I attract a larger crowd?"
    elif (current_thought == "barbara_thought_107"):
        barbara_thoughts "C’mon, Lloyd.[wait_1] Surprise me."
    elif (current_thought == "barbara_thought_108"):
        barbara_thoughts "What’s he going to think about the footage?[wait_1] It’s so weird."
    elif (current_thought == "barbara_thought_109"):
        barbara_thoughts "I did wonder whether maybe –[wait_05] no, that wouldn’t be it."
    elif (current_thought == "barbara_thought_110"):
        barbara_thoughts "I’ll share what I have with him, but why does Lloyd want to know?[wait_1] Is he asking for my benefit, or his own?"
    elif (current_thought == "barbara_thought_111"):
        barbara_thoughts "No shit, Lloyd.[wait_1] I already told you that."
    elif (current_thought == "barbara_thought_112"):
        barbara_thoughts "He goes quiet for so long sometimes, it’s like he’s forgotten that I’m here.[wait_1] But he looks so handsome when he’s brooding."
    elif (current_thought == "barbara_thought_113"):
        barbara_thoughts "That’s enough staring.[wait_1] I should remind him that I’m still here."
    elif (current_thought == "barbara_thought_114"):
        barbara_thoughts "No, he’s...[wait_05]he’s forgotten about me again."
    elif (current_thought == "barbara_thought_115"):
        barbara_thoughts "I haven’t considered it before.[wait_1] But it would explain some things..."
    elif (current_thought == "barbara_thought_116"):
        barbara_thoughts "He knows something about how this happened.[wait_1] Is he going to tell me?"
    elif (current_thought == "barbara_thought_117"):
        barbara_thoughts "Is there anything that he can actually do?[wait_1] Or does he just want an excuse to see my security footage?"
    elif (current_thought == "barbara_thought_118"):
        barbara_thoughts "Whatever this is, I just don’t feel comfortable about it.[wait_1] I want to stay as far away from it as possible."
    elif (current_thought == "barbara_thought_119"):
        barbara_thoughts "He’s going to prosecute the guy with the white streak?[wait_1] Then I –[wait_05] oh, Lloyd, I misjudged you![wait_1] I’m so sorry!"
    elif (current_thought == "barbara_thought_120"):
        barbara_thoughts "This is –[wait_05] everything’s going to be fine![wait_1] The bar is going to recover![wait_1] Everything will work out, and it’s all thanks to Lloyd!"
    elif (current_thought == "barbara_thought_121"):
        barbara_thoughts "How does Lloyd even know about this weird scam?[wait_1] It’s almost too good to be –[wait_05] no, Barbara, stop thinking like that.[wait_1] Don’t look a gift horse in the mouth."
    elif (current_thought == "barbara_thought_122"):
        barbara_thoughts "I have to start moving those pilsners.[wait_1] Nobody who’s tried them likes them."
    elif (current_thought == "barbara_thought_123"):
        barbara_thoughts "Don’t let him see how you’re really feeling, Barbara.[wait_1] Just smile and wave."
    
    # B-4
    elif (current_thought == "barbara_thought_124"):
        barbara_thoughts "He’s not going to be happy when he hears what I have for him.[wait_1] I’ll stay peppy and friendly to lighten the mood."
    elif (current_thought == "barbara_thought_125"):
        barbara_thoughts "Did he even care about the group?[wait_1] Or did he just want my footage?"
    elif (current_thought == "barbara_thought_126"):
        barbara_thoughts "He’ll probably ask why I don’t store more footage.[wait_1] If I could afford the space, buddy, I’d have it!"
    elif (current_thought == "barbara_thought_127"):
        barbara_thoughts "I don’t think he’s disappointed because I’m the one missing out on compensation."
    elif (current_thought == "barbara_thought_128"):
        barbara_thoughts "I might as well just ask him outright and see if my hunch is right."
    elif (current_thought == "barbara_thought_129"):
        barbara_thoughts "Yep.[wait_1] He’s just like all the other guys."
    elif (current_thought == "barbara_thought_130"):
        barbara_thoughts "Should I lie to him?[wait_1] ...[wait_05]Nah, he was honest with me."
    elif (current_thought == "barbara_thought_131"):
        barbara_thoughts "I was wondering whether he’s an associate of the white-streak guy...[wait_05]something about Lloyd does remind me of him."
    elif (current_thought == "barbara_thought_132"):
        barbara_thoughts "Do I ask if he has any experience bartending?[wait_1] No, Barbara![wait_1] You need to cut shifts as it is!"
    elif (current_thought == "barbara_thought_133"):
        barbara_thoughts "Any artist using AI in their workflow is a fucking disgrace to the community."
    elif (current_thought == "barbara_thought_134"):
        barbara_thoughts "I wonder how his photos compare to the guy that took the publicity photos for this place?"
    elif (current_thought == "barbara_thought_135"):
        barbara_thoughts "Do I tell him why my name is Barbara?[wait_1] No, that’s too much information.[wait_1] He doesn’t know enough family in-jokes."
    elif (current_thought == "barbara_thought_136"):
        barbara_thoughts "Got to get to the point![wait_1] He’s looking bored!"
    elif (current_thought == "barbara_thought_137"):
        barbara_thoughts "I guess I just don’t know as much as I think I do.[wait_1] It’s easy to think that you’re exceptional, that you’ll make waves...[wait_05]but I’m really just not as good at this as I thought I was."
    elif (current_thought == "barbara_thought_138"):
        barbara_thoughts "I’ve probably bored him.[wait_1] He doesn’t care."
    elif (current_thought == "barbara_thought_139"):
        barbara_thoughts "Why’d you have to get my hopes up, Lloyd?[wait_1] Why’d you have to make me think that I wasn’t to blame?"
    elif (current_thought == "barbara_thought_140"):
        barbara_thoughts "Is he just saying this to make me feel better?[wait_1] Or...[wait_05]does he really mean it?"
    elif (current_thought == "barbara_thought_141"):
        barbara_thoughts "It’s easy for him to tell me that.[wait_1] But what should I actually do?"
    elif (current_thought == "barbara_thought_142"):
        barbara_thoughts "He’s not that bad a guy.[wait_1] He might have let me down...[wait_05]but I’d still like to get to know him better."
    elif (current_thought == "barbara_thought_143"):
        barbara_thoughts "Please don’t be something weird...[wait_05]please don’t be something weird..."
    elif (current_thought == "barbara_thought_144"):
        barbara_thoughts "Psychic powers?[wait_1] Urgh, creepy![wait_1] I’d hate for someone to be reading my thoughts!"
    elif (current_thought == "barbara_thought_145"):
        barbara_thoughts "If this is just a really shitty lie, I’ll probably find out soon enough."
    elif (current_thought == "barbara_thought_146"):
        barbara_thoughts "I’ve made up my mind.[wait_1] I want to help Lloyd!" 
        barbara_thoughts "{size=-8}Plus it’s a good excuse to spend time with him.{/size}"
    elif (current_thought == "barbara_thought_147"):
        barbara_thoughts "I knew it![wait_1] That other photographer did do a shitty job!"
    
    # C-2
    elif (current_thought == "barbara_thought_148"):
        barbara_thoughts "Does he always wear that jacket?[wait_1] I wonder if black and yellow are his favourite colours."
        barbara_thoughts "Something to think about if I ever want to buy him something new."
    elif (current_thought == "barbara_thought_149"):
        bartender_thoughts "Wow, this guy is super hot!"
    elif (current_thought == "barbara_thought_150"):
        barbara_thoughts "That’s the way, Barbara.[wait_1] Make the idea of sleeping in the attic sound {i}hypothetical{/i}."
    elif (current_thought == "barbara_thought_151"):
        barbara_thoughts "I hope this is quick.[wait_1] I need to get back to work."
    elif (current_thought == "barbara_thought_152"):
        barbara_thoughts "Would have been nice if he’d actually bothered to visit last night..."
    elif (current_thought == "barbara_thought_153"):
        barbara_thoughts "He’s not going to insist that I find out something, is he?"
    elif (current_thought == "barbara_thought_154"):
        barbara_thoughts "I never found out what he wanted with that other guy...[wait_05]is this above board?"
    elif (current_thought == "barbara_thought_155"):
        barbara_thoughts "Nobody ever grows a Fu Manchu any more.[wait_1] Why is that?"
    elif (current_thought == "barbara_thought_156"):
        barbara_thoughts "Ah, probably a Dali.[wait_1] The classic!"
    elif (current_thought == "barbara_thought_157"):
        barbara_thoughts "So I just need to hope that this guy is wearing this suit if I run into him?"
    elif (current_thought == "barbara_thought_158"):
        barbara_thoughts "Wait, that’s it?[wait_1] That’s all that he’s giving me?[wait_1] Sheesh, Lloyd, you could try a little harder than that."
    elif (current_thought == "barbara_thought_159"):
        barbara_thoughts "What am I, your employee?[wait_1] Do your own damn work, Lloyd!"
    elif (current_thought == "barbara_thought_160"):
        barbara_thoughts "Am I too angry?[wait_1] Probably, but I’m not backing down now!"
    elif (current_thought == "barbara_thought_161"):
        barbara_thoughts "Of all the jobs, it’s cleaning that I hate the most.[wait_1] You have to be so thorough and if you miss a spot even one day the next it’s gotten so much worse."
        barbara_thoughts "Once the profits start increasing I’m definitely hiring someone else to deal with it."
        $ add_boolean("barbara_cleaning_offer")
    elif (current_thought == "barbara_thought_162"):
        barbara_thoughts "It’s always such a drain to do the paperwork...[wait_05]why do they have to word everything in such dense language?[wait_1] Why do they need records from so many years ago?"
        $ add_boolean("barbara_paperwork_offer")
    elif (current_thought == "barbara_thought_163"):
        barbara_thoughts "Actually, the restocking’s kind of fun, but I’m on a roll now, and I want him to feel like an idiot."
    elif (current_thought == "barbara_thought_164"):
        barbara_thoughts "Why do we have to be beholden to the damn algorithm, anyway?[wait_1] Why can’t people just talk more about the things they like?"
    elif (current_thought == "barbara_thought_165"):
        barbara_thoughts "Now, hopefully he leaves, so I can continue with the cleaning."
    elif (current_thought == "barbara_thought_166"):
        barbara_thoughts "Am I free?[wait_1] Free from this soapy hell?"
    elif (current_thought == "barbara_thought_167"):
        barbara_thoughts "Wow –[wait_05] I can’t believe how fast he was with it![wait_1] If only I could hire him permanently..."
    elif (current_thought == "barbara_thought_168"):
        barbara_thoughts "I hope that he comes back again later.[wait_1] He’s a pretty great guy."
    elif (current_thought == "barbara_thought_169"):
        barbara_thoughts "What was that offer?[wait_1] Is he trying to do the world’s worst version of corporate espionage?"
    elif (current_thought == "barbara_thought_170"):
        barbara_thoughts "Don’t know if he’s being genuine or not, don’t care.[wait_1] It was a dumb idea."
    elif (current_thought == "barbara_thought_171"):
        barbara_thoughts "At least he accepted it well enough.[wait_1] He’s not too bad a guy."
    elif (current_thought == "barbara_thought_172"):
        barbara_thoughts "Why didn’t he lead with that?![wait_1] This sounds important!"
    elif (current_thought == "barbara_thought_173"):
        barbara_thoughts "He wouldn’t be lying to me, right?[wait_1] There’s a solid explanation for this."
    elif (current_thought == "barbara_thought_174"):
        barbara_thoughts "He is lying![wait_1] Dammit, Lloyd –[wait_05] why don’t you trust me?"
    
    # C-3
    elif (current_thought == "barbara_thought_175"):
        bartender_thoughts "Wow, the guy they sent is a major hottie!"
    elif (current_thought == "barbara_thought_176"):
        bartender_thoughts "Oh, whoops.[wait_1] Well, he’s still hot!"
    elif (current_thought == "barbara_thought_177"):
        bartender_thoughts "He’s got a camera –[wait_05] is he going to do some kind of review?[wait_1] This could be my big break!"
    elif (current_thought == "barbara_thought_178"):
        barbara_thoughts "Why did I spend all that time cleaning?[wait_1] If I’d known that he was coming I could have asked him to do it!"
    elif (current_thought == "barbara_thought_179"):
        barbara_thoughts "He’d better not be trying to sell me some sob story again.[wait_1] I’m not his damn sidekick."
    elif (current_thought == "barbara_thought_180"):
        barbara_thoughts "If I’d known that Lloyd wasn’t coming by I wouldn’t have bothered asking.[wait_1] Why is he so flaky?"
    elif (current_thought == "barbara_thought_181"):
        barbara_thoughts "Whoah, what?[wait_1] That suddenly took a turn for the dramatic."
    elif (current_thought == "barbara_thought_182"):
        barbara_thoughts "I bloody hope that he’s found out about him.[wait_1] I don’t want him to treat me like his sidekick again."
    elif (current_thought == "barbara_thought_183"):
        barbara_thoughts "Should I have kept asking beyond that one day?[wait_1] ...Nah, I’ve got my own shit to deal with."
    elif (current_thought == "barbara_thought_184"):
        barbara_thoughts "So he never really needed me?[wait_1] What a waste of time!"
    elif (current_thought == "barbara_thought_185"):
        barbara_thoughts "He’s not going to ask me why I don’t do things like they do, is he?![wait_1] Everybody’s a critic."
    elif (current_thought == "barbara_thought_186"):
        barbara_thoughts "Does Lloyd want me to get the guy to do an act here?[wait_1] I guess that might draw a bit of a different crowd."
    elif (current_thought == "barbara_thought_187"):
        barbara_thoughts "Here it comes.[wait_1] He’s going to ask me for a favour..."
    elif (current_thought == "barbara_thought_188"):
        barbara_thoughts "Wait, what?[wait_1] What does this have to do with Lloyd?"
    elif (current_thought == "barbara_thought_189"):
        barbara_thoughts "Why does he want to know why the killer targeted him?[wait_1] What does Lloyd do for a job, anyway?"
    elif (current_thought == "barbara_thought_190"):
        barbara_thoughts "Could the same thing happen here?[wait_1] I have to know that my patrons are safe."
    elif (current_thought == "barbara_thought_191"):
        barbara_thoughts "Maybe the turnout at Icarus will increase once people find out that there was a murder over there." 
        barbara_thoughts "...What’s wrong with me?[wait_1] This is a tragedy; I shouldn’t be thinking about myself."
    elif (current_thought == "barbara_thought_192"):
        barbara_thoughts "Am I safe here, at the bar?[wait_1] Could I be killed by someone random, because they don’t like the look of me, or the way I respond to them?"
    elif (current_thought == "barbara_thought_193"):
        barbara_thoughts "Is that all that Tony’s death was?[wait_1] Bad luck?"
    elif (current_thought == "barbara_thought_194"):
        barbara_thoughts "I’ve never heard a single compelling argument for why people need guns.[wait_1] All of the people advocating for them just don’t care about others."
    elif (current_thought == "barbara_thought_195"):
        barbara_thoughts "Do I mention that he gets to know his entertainers so he can sweet-talk them into discounts?[wait_1] ...No, that’d be petty of me to say."
    elif (current_thought == "barbara_thought_196"):
        barbara_thoughts "He’d better not buy any drinks while he’s there![wait_1] If my booze isn’t good enough for him, then theirs had better not be either!"
    elif (current_thought == "barbara_thought_197"):
        barbara_thoughts "I think he’s leaving, thank god.[wait_1] I can get back to that paperwork."
    
    # C-4
    elif (current_thought == "barbara_thought_198"):
        barbara_thoughts "Will he take the hint and actually order something today?"
    elif (current_thought == "barbara_thought_199"):
        barbara_thoughts "Dammit, I’ll never get rid of that pilsner!"
    elif (current_thought == "barbara_thought_200"):
        barbara_thoughts "I still don’t know why he wants that Sergei guy.[wait_1] What’s he up to?"
    elif (current_thought == "barbara_thought_201"):
        barbara_thoughts "Why does he carry that with him all the time, anyway?[wait_1] Does he just take random photos while walking from place to place?"
    elif (current_thought == "barbara_thought_202"):
        barbara_thoughts "I never found out why exactly he was interested in him...[wait_05]is everything on the up-and-up with Lloyd?"
    elif (current_thought == "barbara_thought_203"):
        barbara_thoughts "Please, please, be something I can just answer here and now.[wait_1] I don’t want to be doing Lloyd’s busywork for him."
    elif (current_thought == "barbara_thought_204"):
        barbara_thoughts "If he doesn’t like it, then the wedding’s off."
    elif (current_thought == "barbara_thought_205"):
        barbara_thoughts "Okay, phew.[wait_1] The wedding’s still on!"
    elif (current_thought == "barbara_thought_206"):
        barbara_thoughts "If it was so important, then why didn’t he chase me up about it earlier in the week?"
    elif (current_thought == "barbara_thought_207"):
        barbara_thoughts "So it wasn’t important in the end anyway?[wait_1] That explains why he didn’t come back sooner –[wait_05] but why did he ask me in the first place, then?"
    elif (current_thought == "barbara_thought_208"):
        bartender_thoughts "Damn, this guy’s hot![wait_1] No ring on his finger, but that doesn’t necessarily mean that he’s single."
    elif (current_thought == "barbara_thought_209"):
        barbara_thoughts "He has that camera with him –[wait_05] I guess he’s a reporter of some kind?[wait_1] What if he wants to do a review of the place?!" 
        barbara_thoughts "...Wow, I have really been thinking about that a lot since that con artist showed up."
    elif (current_thought == "barbara_thought_210"):
        barbara_thoughts "Eisenhardt...[wait_1]is that German? Is he asking me because of my surname?"
    elif (current_thought == "barbara_thought_211"):
        barbara_thoughts "Who is this person, and what have they done with Lloyd?"
    elif (current_thought == "barbara_thought_212"):
        barbara_thoughts "Lloyd does want to know about this guy for good reasons...[wait_05]right?"
    elif (current_thought == "barbara_thought_213"):
        barbara_thoughts "Come to think of it, I don’t know what he does for a living."
    elif (current_thought == "barbara_thought_214"):
        barbara_thoughts "Wow.[wait_1] He has been reading way too many hard-boiled detective novels if he thinks you can just walk into a bar and find out the information you want that way."
    elif (current_thought == "barbara_thought_215"):
        barbara_thoughts "He realises that I’m not some shady information broker, right?[wait_1] I’m just trying to run a bar!"
    elif (current_thought == "barbara_thought_216"):
        barbara_thoughts "Wait, did he just mention Morty?[wait_1] I did hear that right, didn’t I?"
    elif (current_thought == "barbara_thought_217"):
        barbara_thoughts "Thank god that’s not my job.[wait_1] I can’t imagine how boring that must get."
    elif (current_thought == "barbara_thought_218"):
        barbara_thoughts "Another person who doesn’t look at the whole menu![wait_1] Why?!"
    elif (current_thought == "barbara_thought_219"):
        barbara_thoughts "Everybody always bloody wants me to expand the range.[wait_1] Like I can afford a trained chef."
    elif (current_thought == "barbara_thought_220"):
        barbara_thoughts "Granted, Mum bought them for me when she handed the bar over to me, but still –[wait_05] it was a good purchase!"
    elif (current_thought == "barbara_thought_221"):
        barbara_thoughts "Come to think of it, it’s been a little while since I heard from him.[wait_1] I wonder why?"
    elif (current_thought == "barbara_thought_222"):
        barbara_thoughts "...Oh god.[wait_1] Is Lloyd –[wait_05] is he thinking...?"
    elif (current_thought == "barbara_thought_223"):
        barbara_thoughts "How can Lloyd say that so casually?![wait_1] What the hell is wrong with him?"
    elif (current_thought == "barbara_thought_224"):
        barbara_thoughts "He says that he’s sorry, but I doubt that he is.[wait_1] It’s just an automatic response; something that he’s saying because he knows that I expect it."
    elif (current_thought == "barbara_thought_225"):
        barbara_thoughts "Yeah, he’s definitely not sorry.[wait_1] What’s wrong with this guy?"
    elif (current_thought == "barbara_thought_226"):
        barbara_thoughts "Poor Morty...[wait_05]I wonder how long ago it was."
    elif (current_thought == "barbara_thought_227"):
        barbara_thoughts "As if you mean that."
    
    # D-2-4
    elif (current_thought == "barbara_thought_228"):
        barbara_thoughts "Well, this night just got interesting![wait_1] I hope I can get him to stick around for a bit..."
    elif (current_thought == "barbara_thought_229"):
        barbara_thoughts "The fruits of my –[wait_05] what?!"
    elif (current_thought == "barbara_thought_230"):
        barbara_thoughts "Oh, right![wait_1] I could pretend that I’m waiting on someone to call me, and keep him here for a bit."
    elif (current_thought == "barbara_thought_231"):
        barbara_thoughts "No, I can’t do that.[wait_1] Finding this guy seems really important to him."
    elif (current_thought == "barbara_thought_232"):
        barbara_thoughts "If not, then he might want to stay here longer...?"
    elif (current_thought == "barbara_thought_233"):
        barbara_thoughts "Well, that’s my good deed for the day.[wait_1] I hope he appreciates it, though..."
    elif (current_thought == "barbara_thought_234"):
        barbara_thoughts "I don’t normally like this sort of thing; shoving advertisements in peoples’ faces is pretty obnoxious.[wait_1] I’d rather Icarus attract patrons by word of mouth and organic searching.[wait_1] But maybe I do need to be more pushy?"
    elif (current_thought == "barbara_thought_235"):
        barbara_thoughts "I’m glad to have helped him out, but I hope he repays the favour."
    elif (current_thought == "barbara_thought_236"):
        barbara_thoughts "Good opportunity to sell the pilsner...[wait_05]get rid of it before it goes on discount..."
    elif (current_thought == "barbara_thought_237"):
        barbara_thoughts "Of course he does...[wait_05]and he’ll probably buy a drink there.[wait_1] Don’t let your disappointment show on your face, Barbara...[wait_05]be professional about this."
    elif (current_thought == "barbara_thought_238"):
        barbara_thoughts "Now that I’ve mentioned it, he’ll come by, right?[wait_1] We’ve got a bit of a rapport...[wait_05]I think."
    elif (current_thought == "barbara_thought_239"):
        barbara_thoughts "“I can’t make any promises.”[wait_1] Of course.[wait_1] Everybody’s happy to ask for my help, but never wants to help me."
    
    # D-3
    elif (current_thought == "barbara_thought_240"):
        barbara_thoughts "Shit...[wait_05]I should have anticipated him coming by and brought some to share with him![wait_1] Why didn’t I think of that?"
    elif (current_thought == "barbara_thought_241"):
        barbara_thoughts "He doesn’t know Bruno’s?[wait_1] But then that would mean..."
    elif (current_thought == "barbara_thought_242"):
        barbara_thoughts "Aaaand there’s my foot in my mouth.[wait_1] Great one, Barbara."
    elif (current_thought == "barbara_thought_243"):
        barbara_thoughts "If he’s not a local then that’s going to make it harder to see him in the evenings.[wait_1] How far away does he live?"
    elif (current_thought == "barbara_thought_244"):
        barbara_thoughts "That’s super far...[wait_05]but if he’s travelling that distance he must like me, right?"
    elif (current_thought == "barbara_thought_245"):
        barbara_thoughts "It’s not like you’ve actually ever bought anything here..."
    elif (current_thought == "barbara_thought_246"):
        barbara_thoughts "Maybe I can convince him to buy something today..."
    elif (current_thought == "barbara_thought_247"):
        barbara_thoughts "He never told me why he wanted to find Sergei...[wait_05]what doesn’t he want me to know?"
    elif (current_thought == "barbara_thought_248"):
        barbara_thoughts "What?![wait_1] Did I hear that right?"
    elif (current_thought == "barbara_thought_249"):
        barbara_thoughts "If I’d known this would happen, would I have told Lloyd where to go?"
    elif (current_thought == "barbara_thought_250"):
        barbara_thoughts "Come to think of it...[wait_05]is it a coincidence that the person Lloyd was looking for was killed last night?"
    elif (current_thought == "barbara_thought_251"):
        barbara_thoughts "What were you doing near Sergei, Lloyd?[wait_1] You said that he was backstage."
    elif (current_thought == "barbara_thought_252"):
        barbara_thoughts "Who the hell is Lloyd, really?[wait_1] Better question:[wait_05] what have I gotten myself into?"
    elif (current_thought == "barbara_thought_253"):
        barbara_thoughts "I hope that he’s a good guy.[wait_1] I really want him to be."
    elif (current_thought == "barbara_thought_254"):
        barbara_thoughts "Has Lloyd gone to the authorities with this?[wait_1] And if not, why not?"
    elif (current_thought == "barbara_thought_255"):
        barbara_thoughts "Oh no...[wait_05]the sexy bastard is drawing me into this..."
    elif (current_thought == "barbara_thought_256"):
        barbara_thoughts "Wouldn’t it be funny if Lloyd was looking for Sergei because –[wait_05] no, that’s stupid."
    elif (current_thought == "barbara_thought_257"):
        barbara_thoughts "What do I even ask people about?[wait_1] I doubt I’ll find anything."
    elif (current_thought == "barbara_thought_258"):
        barbara_thoughts "{i}Quid pro quo{/i}, Lloyd."
    elif (current_thought == "barbara_thought_259"):
        barbara_thoughts "Not even two minutes since he asked me whether I knew anything and he’s already leaving.[wait_1] He’s hot, but he doesn’t really think about others."
    
    # D-4
    elif (current_thought == "barbara_thought_260"):
        barbara_thoughts "Phew, he did come by.[wait_1] I would have felt like a bit of an idiot if he hadn’t!"
    elif (current_thought == "barbara_thought_261"):
        barbara_thoughts "What has he been looking into all this time, anyway?[wait_1] I barely understand it."
    elif (current_thought == "barbara_thought_262"):
        barbara_thoughts "Which means that it’s a good thing I didn’t put that much effort into looking into Jack.[wait_1] Phew!"
    elif (current_thought == "barbara_thought_263"):
        barbara_thoughts "Shit...[wait_05]should I have been paying more attention when he visited in the past?[wait_1] Do I need to congratulate him on something specific?"
    elif (current_thought == "barbara_thought_264"):
        barbara_thoughts "Wait, he’s not coming back again?[wait_1] But then...[wait_05]that means..."
    elif (current_thought == "barbara_thought_265"):
        barbara_thoughts "Well, I’ve sort of been happy to help.[wait_1] His timing sure could have been a bit better." 
    elif (current_thought == "barbara_thought_266"):
        barbara_thoughts "Bit of a non-answer, there.[wait_1] I never really found out why he was looking into the stuff that he was –[wait_05] is he intentionally hiding his next plans from me?"
    elif (current_thought == "barbara_thought_267"):
        barbara_thoughts "Will this be enough to convince him to return?"
    elif (current_thought == "barbara_thought_268"):
        barbara_thoughts "Right now?[wait_1] I wanted to finish filling out that form, but screw it –[wait_05] gotta take advantage of opportunity when it arrives!"
    elif (current_thought == "barbara_thought_269"):
        barbara_thoughts "Maybe he doesn’t normally drink, but he’s making an exception for me! That’s got to mean something, right?"
    elif (current_thought == "barbara_thought_270"):
        barbara_thoughts "Thank god, he does like alcohol.[wait_1] The wedding can go ahead!"
    elif (current_thought == "barbara_thought_271"):
        barbara_thoughts "I feel like he probably doesn’t like sweet drinks –[wait_05] he doesn’t seem like the kind of guy that has much of a sweet tooth."
    elif (current_thought == "barbara_thought_272"):
        barbara_thoughts "There is no way that he’s told me anywhere near the truth about his mysterious investigation that’s just been solved."
    elif (current_thought == "barbara_thought_273"):
        barbara_thoughts "Why would he –[wait_05] oh, wait, he’s probably only bought premixed.[wait_1] I’ll have to show him what proper quality is some time."
    elif (current_thought == "barbara_thought_274"):
        barbara_thoughts "Did I forget to review the security footage last night?[wait_1] I did, come to think of it."
    elif (current_thought == "barbara_thought_275"):
        barbara_thoughts "I did have to replace that whiskey bottle much sooner than I thought I did, though...[wait_05]it’s almost like..."
    elif (current_thought == "barbara_thought_276"):
        barbara_thoughts "Go with the classic?[wait_1] Yeah, I’ll go with the classic."
    elif (current_thought == "barbara_thought_277"):
        barbara_thoughts "C’mon Lloyd...[wait_05]tell me that it’s good..."
    elif (current_thought == "barbara_thought_278"):
        barbara_thoughts "Phew![wait_1] Gambled a little on him liking coffee, but it looks like it paid off!"
    elif (current_thought == "barbara_thought_279"):
        barbara_thoughts "Should I tell Lloyd some of the stories about those parties?[wait_1] ...No, they might put him off a bit.[wait_1] Maybe if we do this again some time."
    elif (current_thought == "barbara_thought_280"):
        barbara_thoughts "God, when was the last time I actually had more than two or three drinks?[wait_1] It’s been too long."
    elif (current_thought == "barbara_thought_281"):
        barbara_thoughts "I should let him pay, but...[wait_05]this sort of conversation, this sort of atmosphere –[wait_05] it’s the exact sort of thing I want to encourage here.[wait_1] I’d feel bad charging when he’s reminded me of why I wanted to take over the bar."
    elif (current_thought == "barbara_thought_282"):
        barbara_thoughts "...I guess if he pays for this, I can pay for the drinks next time."
    elif (current_thought == "barbara_thought_283"):
        barbara_thoughts "It’s now or never, Barbara!"
    elif (current_thought == "barbara_thought_284"):
        barbara_thoughts "He said yes![wait_1] He said yes!"
    
    # E-4
    elif (current_thought == "barbara_thought_285"):
        bartender_thoughts "That white streak in his hair makes him look so...[wait_05]different."
    elif (current_thought == "barbara_thought_286"):
        bartender_thoughts "He sounded kind of unsure of himself.[wait_1] What’s going on?" 
    elif (current_thought == "barbara_thought_287"):
        bartender_thoughts "Lloyd didn’t seem like the sort of person to care that much about aesthetics.[wait_1] And he sounds much more...[wait_05]proud."
    elif (current_thought == "barbara_thought_288"):
        bartender_thoughts "Lloyd’s acting kind of strange.[wait_1] He must be under a lot of pressure...[wait_05]is there anything I can do to help?"
        $ add_boolean("barbara_sympathetic")
        if ((check_boolean("cat_sympathetic") and check_boolean("eddie_sympathetic")) or (check_boolean("cat_sympathetic") and check_boolean("graves_sympathetic")) or (check_boolean("eddie_sympathetic") and check_boolean("graves_sympathetic"))):
            jack_possessing_thinking angry "She’s another person that cares about Lloyd...[wait_05]what does he have that I don’t?!"
        elif (check_boolean("cat_sympathetic") or check_boolean("eddie_sympathetic") or check_boolean("graves_sympathetic")):
            jack_possessing_thinking angry "Why’s she care so much about Lloyd?[wait_1] What’s he done for her lately?"
        else:
            jack_possessing_thinking smug "Yeah, I can think of plenty of ways for you to help me out.[wait_1] Heh heh."
    elif (current_thought == "barbara_thought_289"):
        bartender_thoughts "“Bartender”?[wait_1] Something’s going on here..."
    elif (current_thought == "barbara_thought_290"):
        bartender_thoughts "Wait, is he trying to be extra formal with me?[wait_1] Is he nervous about something?[wait_1] He’s cute!"
    elif (current_thought == "barbara_thought_291"):
        bartender_thoughts "I hope he’s not too upset;[wait_05] it sounded like this was important."
    elif (current_thought == "barbara_thought_292"):
        bartender_thoughts "He’s...[wait_05]really smart?[wait_1] What does Lloyd already know about him?"
    elif (current_thought == "barbara_thought_293"):
        bartender_thoughts "I did hear that there was some sort of incident at the venue...[wait_05]I should talk to Freddy and see how things are going."
    elif (current_thought == "barbara_thought_294"):
        bartender_thoughts "I’m not complaining, but..."
    elif (current_thought == "barbara_thought_295"):
        bartender_thoughts "Is it important, or isn’t it?[wait_1] He’s sort of downplaying it today...[wait_05]is he trying to hide something from me?"
    elif (current_thought == "barbara_thought_296"):
        bartender_thoughts "I wasn’t sure before, but I am now.[wait_1] There’s definitely something different about the way Lloyd’s speaking today."
    elif (current_thought == "barbara_thought_297"):
        bartender_thoughts "If he doesn’t have any preference, I’ll make him an espresso martini.[wait_1] I feel like Lloyd is a coffee drinker."
    elif (current_thought == "barbara_thought_298"):
        bartender_thoughts "When did this bottle get so low?[wait_1] I thought it had more in it than that.[wait_1] Good thing we didn’t have many people order some over the last few nights."
    elif (current_thought == "barbara_thought_299"):
        bartender_thoughts "I was thinking about offering it to him on the house, but I think not.[wait_1] Lloyd’s acting really weird today."
    elif (current_thought == "barbara_thought_300"):
        bartender_thoughts "Is he trying to trick me into getting him drunk?[wait_1] Actually...[wait_05]that reminds me..."
    elif (current_thought == "barbara_thought_301"):
        bartender_thoughts "Am I imagining things, or is Lloyd’s attitude kind of like that guy’s?"
    elif (current_thought == "barbara_thought_302"):
        bartender_thoughts "On the surface he doesn’t sound suspicious.[wait_1] But in comparison to when he’s visited in the past..."
    elif (current_thought == "barbara_thought_303"):
        bartender_thoughts "Lloyd is reacting pretty strongly to such a simple statement.[wait_1] It’s another red flag, but surely it’s not what I’m thinking..."
    elif (current_thought == "barbara_thought_304"):
        bartender_thoughts "How would Lloyd react to the footage?[wait_1] His reaction would be pretty telling."
    elif (current_thought == "barbara_thought_305"):
        bartender_thoughts "It’s so weird to think about.[wait_1] But the more I consider it..."
    elif (current_thought == "barbara_thought_306"):
        bartender_thoughts "He’s running.[wait_1] But he won’t be leaving without paying."
    elif (current_thought == "barbara_thought_307"):
        bartender_thoughts "He doesn’t have a –[wait_05] fuck."

    # E-4-4
    elif (current_thought == "barbara_thought_308"):
        barbara_thoughts "I’d better make sure I take the time to freshen up after close...[wait_05]who knows where things could lead?"
    elif (current_thought == "barbara_thought_309"):
        barbara_thoughts "I hope I can offer him enough to make a difference...[wait_05]it might make things a bit tight for me, but I want to help him."
    elif (current_thought == "barbara_thought_310"):
        barbara_thoughts "He’s acted a bit differently lately, but he’s probably stressed about this money issue.[wait_1] I’m sure he’ll be fine once he’s sorted it out."

    # F-4-4
    elif (current_thought == "barbara_thought_311"):
        lloyd_ws_thinking "I’m not going to read her thoughts.[wait_1] It’s intrusive, and I don’t need to know what she's thinking."

    $ ignore_thoughts_length()
    return