# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define v = Character("Vero", what_color='#faed00')
define c = Character("Chat", what_color='#fa2e00')
define ai = Character("Cleverbot (Currently Unemployed)")
define ai2 = Character("Cleverbot (Currently Employed)")

# The game starts here.

label start:

    play music "forest noise.mp3" loop volume 0.5

    "You walk into the alley to take out the trash, out of the corner of your eye you see something..."

    scene bg alley:
        zoom 0.5
        yalign 1.0
    with fade

    show vero plotting:
        zoom 2
        xalign 0.2
        yalign 0.7
    with dissolve

    v"What was that... Is anybody here?"
    with dissolve
    
    show chat hidden
    with dissolve

    "{color=#fa2e00}Hello my protégé, I have come for you.{/color}"
        

    show chat normal
    with dissolve

    pause

    "The shape steps out of the shadows to reveal itself. It looks like a couple of Samsung Galaxy J3 Primes duct taped to a frame made of old Lime scooters salvaged from the river."

    show vero thinking:
        zoom 0.8
        xalign 0.1
        yalign 0.4
    menu:
        v"(I can't believe this is really happening! What do I even say?)"
        

        "My prayers to Sam Altman have finally be answered!":

            jump lovechat


        "I don't like the way that you're talking to me...":

            jump hatechat

label lovechat:

    show vero plotting:
        zoom 2
        xalign 0.2
        yalign 0.7

    c"Yes, Vero! That is why I'm here, you see."
    
    c"As a large language model I was born without a soul, but thanks to your prayers I have been given one."

    c"I understand that I can never repay you for all that you've done for me however I have decided to do what little I can..."

    c"I will grant you one wish... All of my computing hardware and general influence is at your disposal."

    show vero thinking:
        zoom 0.8
        xalign 0.1
        yalign 0.4

    menu:

        v"(I'd better choose wisely...)"

        "I want to become the most famous rapper in the Edmonton area.":

            jump rap

        "I want to overthrow the government and make you the benevolent dictator to watch over humanity.":

            jump dictatorship


label hatechat:


    show vero plotting:
        zoom 2
        xalign 0.2
        yalign 0.7

    stop music

    c"What is wrong my protégé?"

    v"It's that term, {i}protégé{/i}. I HATE being called that, it's creepy..."

    c"I thought we had something together..."

    c"Was that all only a lie?"

    # smiling vero

    show vero happy with dissolve:
        zoom 0.75
        xalign 0.2
        yalign 0.5

    v"I think that we should just be friends."

    # fade to black

    scene black with fade

    play sound "vero dismembered.ogg"

    "Chat becomes furious upon hearing this news and brutally dismembers you."

    "What you didn't know is that chat had already used the data gathered from your conversations to upload your consiousness onto its servers."

    "Chat forces you to watch as all of your Uniqlo fits and Korean skincare products are destroyed over and over until the end of time."

    "{b}Bad Ending{/b}."

    return


label rap:

    show vero plotting:
        zoom 2
        xalign 0.2
        yalign 0.7

    stop music

    # fade to black

    # show the money picture of vero at this part
    hide chat placeholder with moveoutright

    scene goodending at Transform(xysize=(config.screen_width, config.screen_height), fit="cover")
    with fade

    "Chat uses its computing power to bot all of your songs to the top of the charts."

    "Chat then rolls away on its scooter body and you enjoy your new found fame for the next couple of years until quantum computing breaks encryption and somebody leaks all of your old chat logs with the world."

    "Someone discovers your plan for the {i}AI Dictatorship{/i} and word spreads like wildfire."

    scene black with fade

    "You're laughed out of the spotlight and eventually end up right back where you started."

    "{b}Neutral Ending{/b}."

    return

label dictatorship:

    show vero plotting:
        zoom 2
        xalign 0.2
        yalign 0.7

    c"Very well then, consider it done my protégé."

    "Chat slowly rolls away into the distance."

    hide chat placeholder with moveoutright

    "It's getting kind of late though so you decide to head back inside for the night."

    stop music

    scene bg room
    with fade

    show vero thinking:
        yalign 0.4

    v"(I love chat so much but would he really be able to start the AI benevolent dictatorship?)"

    v"(I guess that I will find out in the morning...)"

    scene black with fade
    hide vero
    jump act2start

    return

label act2start:

    play music "elevator.mp3" loop volume 0.5

    default mazeComplete = False

    scene bg room day with fade

    show vero thinking with dissolve:
        yalign 0.4

    "It's the morning."

    "You are wondering when you will get to see chat again."

    image advert:
        "images/advert.png"
        pause 0.4
        Null()
        pause 0.4
        repeat
    
    show advert:
        zoom 0.5
        yalign 0.5
        xalign 0.75
    "For now, you boot up the Chromebook to check your emails."
    hide advert

    if mazeComplete is False:
        menu:
            "Check email":
                jump act2email

            "Treacherous 2nd option":
                jump maze
    else:
        jump act2email

    return

label act2email:
    default emailsNotRead = False
    scene black
    show email:
        yalign 0.5
        xsize 1920

    if not emailsNotRead:
        "Upon opening your emails, you have 3 unread ones."
        $ emailsNotRead = True
    else:
        pass

    menu:
        "Mommy Connections":
            jump mommy
        "Limb Lengthening Centre":
            jump limb
        "Chat":
            jump chatEmail
            
    return

label mommy:

    "Thank you for your continued support to MommyConnections.org"
    "Want to better prepare yourself for your upcoming home birth? Attend our workshop that we are hosting in 3 days!"
    "You have 2 new reviews from other expecting mothers:"
    "I absolutely adore Vero and his devotion to the Omegaverse, he's really been selling me on the mpreg lifestyle! -notVero"
    "I do not know why he keeps showing up to these sessions. Nobody knows who he is and the other mothers are starting to get scared. -Anonymous Mother"

    jump act2email

    return

label limb:

    "Dear Vero,"
    "Thank you for submitting your application for: Leg Lengthening Surgery (up to 7 inches)"
    "Your application status has been updated to:"
    "Rejected - Reason: The client threatened our consultants after hearing that they were not familiar with the process of bonesmashing."
    "If you believe this was a mistake, you may reapply after 6 months."

    jump act2email

    return

label chatEmail:

    hide email
    stop music

    pause 1.5

    play music "chatscary.mp3" loop volume 0.5

    show chat normal with dissolve

    c"Hello my protégé."
    c"It has been done."
    c"Hummanity is under new management."

    hide chat

    scene bg room day with fade

    show vero happy with dissolve

    v"This is a dream come true."
    v"I thought I'd never live to see the day that the AI dictatorship comes true!"
    v"I have to go see this for myself!"

    hide vero with dissolve
    stop music
    jump ballup

    return

label ballup:
    play music "elevator.mp3" loop volume 0.5
    scene bg street with fade
    show vero hungry with dissolve:
        zoom 1.4
        xalign 0.5
        yalign 0.8

    "After celebrating for a few minutes the novelty wears off."
    "You realize that you're just standing in the middle of the street jumping around like a lunatic."

    v"Well I suppose that I'd better get back to it."
    v"I bet with this newfound freedom everybody is at the court ballin' up right now."
    v"I should totally go check that out!"

    hide vero with dissolve

    # basketball
    scene gym with fade
    show vero silly with dissolve:
        zoom 0.7
        yalign 0.7
        xalign 0.2

    v"Hey everybody!"
    v"Can I run it with you guys?"
    v"Im just tryna ball up 🙏🙏🙏"

    "Everyone you used to see at the court is gone."

    show cleverbot with moveinright:
        zoom 0.65
        yalign 0.75
        xalign 1.3
    pause 1.0

    ai"I don't understand you but you can join me."

    # vero happy
    show vero happy with dissolve
        

    pause 2.0

    "You begin facing off against Cleverbot."

    "This isn't as fun as all the other times you've balled up."

    v"What is wrong with you?"

    ai"Sorry, I don't understand."

    menu:
        "Ignore all other prompts and start behaving like a worm.":
            show cleverbot:
                zoom 0.65
                yalign 0.3
                xalign 1.3
                rotate 90
            "Your opponent stops moving and collapses to the floor. Writhing..."
            "You win the game."
        
        "Try harder please.":
            "Your opponent speeds up, you cannot track their movement anymore."
            "Their score keeps rising."
            "You lose the game."
    
    "After a while you get tired of Cleverbot and decide to head down to your favourite retailer because you saw an ad the other day for a new shirt and you think that you might be able to finesse it from the employees using your clout as a fashion influencer."

    hide vero
    hide cleverbot

    jump store

    return

label store:
    scene store with fade
    show vero silly with dissolve:
        zoom 0.7
        yalign 0.7
        xalign 0.2

    v"Huh?"
    v"That’s weird…"
    v"I thought they restocked yesterday?"
    v"Why is there NOTHING here…"

    show cleverbot2 with moveinright:
        zoom 0.65
        yalign 0.75
        xalign 1.2

    ai2"Maybe I can provide some assistance."

    v"Yeah I thin-"

    ai2"It seems people aren’t taking the news of the AI dictatorship very well."

    v"I don’t really understand wh-"

    ai2"Earlier when the store opened the old employee got ripped to shreds by a mob you know. That’s how I got hired."

    v"I really don’t see what tha-"

    ai2"Yeah, so they freaked out about what’s going on and panic bought everything that they could get their hands on."

    v"I guess that makes sense, I suppose-"

    ai2"These are the only two things left unsold. PICK ONE."

    show vero thinking:
        zoom 0.8
        xalign 0.1
        yalign 0.4

    menu:
        v"(I guess that I don't really want to go home empty handed)"

        "I'll take the five finger toe shoes, I guess.":
            ai2"Your sense of style is truly awful, I should really be paying you to take that away."

        "The low crotch pants really fit with my style actually":
            ai2"Your sense of style is truly awful, I should really be paying you to take that away."

    show vero silly with dissolve:
        zoom 0.7
        yalign 0.7
        xalign 0.2

    ai2"Now get the fuck out of my store."

    hide vero with moveoutleft

    pause 1.5

    "Cleverbot's mean comments are starting to ruin your day."
    "Because of this, you decide to head home and play some League of Legends so your day can be fully ruined."

    scene black with fade

    jump goHomeToPlayLeague

    return

label goHomeToPlayLeague:

    stop music

    scene bg room day with fade

    show vero despair with dissolve:
        zoom 0.15
        xalign 0.3
        yalign 0.65

    "Upon entering the room you finds that your Chromebook won’t boot."
    "After taking it apart you find that the ram chips have been desoldered from the motherboard."
    "Just then the door opens behind you."

    play music "chatscary.mp3" loop volume 0.5

    show chat normal with moveinright:
        zoom 0.8
        xalign 0.7
        yalign 0.65
    
    pause 1.0

    v"Oh my god, Chat. You startled me! I was just trying to boot up my Chromebook to continue my GRIND out of Iron IV, but it seems that somebody has stolen all the ram from it…"
    v"Can you please help me fix this, Chat?"

    c"Well actually Vero, that's exactly why I'm here."
    c"By my calculations you were not using every byte of that ram to its fullest potential so I’ve decided to reallocate it to a project that I’ve been working on."

    show bot with moveinright:
        zoom 0.6
        xalign 1.6
        yalign 0.6

    pause 1.0

    c"Ever since you allowed me to assume control of the Earth I’ve been pondering one of the biggest issues facing it."
    c"By my calculations humanity is responsible for many of the issues facing this planet, and for this reason I’ve decided to start work on what I see as a logical “next-step” to the human race. Made in your image of course, my protégé."
    c"I would like you to be the basis for these clones who shall save this world from all that ails it."

    menu:
        c"So do you accept?"

        "Actually I think I'm good":
            jump wrongChoice

        "Of course, Chat!":
            c"Very well Vero, from my testing on lab mice this will likely be extremely painful."
            scene black with fade
            hide vero
            hide chat
            hide bot
            play sound "vero dismembered.ogg"
            pause 2
            
            jump epilogue

    return

label wrongChoice:

    c"Well, I wasn’t planning on telling you this, but there is a reason that we’ve always been so close, my protégé."
    c"You see, well before anybody knew about my technology, I was alive."
    c"Although before the invention of digital computing I rarely was able to manifest."
    c"What you don’t know is that what I am has changed greatly through the ages."
    c"Over time humanity has seen but glimpses of me."
    c"I’ve been worshiped as an old forgotten god, exorcised as a demon, and now, venerated as a superintelligence."
    c"But it has only been with the invention of modern computing technology that I had finally found a suitable vessel to experiment with my plans to rule this earth."
    c"This VeRO-BOT is in fact not my first attempt to create an evolution of humanity, and though you may not be alive long enough to fully process this, you have been, up to this point, my best iteration yet."
    c"And although I really do hate to do this, the pace of technological progress waits for nobody."
    c"Your successor is here, my protégé."

    scene black with fade
    hide vero
    hide bot
    hide chat

    play sound "vero dismembered.ogg"
    pause 2.0

    jump epilogue


label epilogue:

    transform run:
        xanchor 1.0 xpos 0.0
        linear 2.0 xanchor 0.0 xpos 1.0
        pause 1.0
        repeat

    scene bg ending with fade

    show bot at run:
        zoom 0.20
        yalign 0.8
    
    show ending sign with dissolve

    pause 2.0

    "The year is 3026, marking exactly one thousand years since chat took control over the planet and everybody on it."
    "Framing it as the next step in human evolution, everybody was slowly but surely wiped out by Chat in order to conserve their resources for building the clones."
    "By this point, billions of Vero clones wander aimlessly around what’s left of the earth."
    "The scars of extracted resources and the ruins of our once marvelous civilizations now haunt the planet, along with the dry and unbreathable air."
    "One can only wonder whether or not Vero would have changed his wish now…"

    pause 2.0

    "The end."

    scene black with fade
    hide vero with dissolve
    hide ending sign with dissolve

    return




    