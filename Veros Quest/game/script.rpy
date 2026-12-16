# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define v = Character("Vero", what_color='#faed00')
define c = Character("Chat", what_color='#fa2e00')

# The game starts here.

label start:

    play music "forest noise.mp3" loop volume 0.5

    "Vero walks into the alley to take out the trash, out of the corner of his eye he sees something..."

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

    c"Yes, vero! That is why I'm here, you see."
    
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

    pause 1.5

    show chat normal with dissolve

    c"Hello my protégé."
    c"It has been done."
    c"Hummanity is under new management."

    hide chat

    scene bg room day with fade

    show vero happy with dissolve

    v"(I can't believe Chat did it!)"
    v"(I have to go see this for myself.)"

    hide vero
    jump epilogue

    return


label epilogue:

    transform run:
        xanchor 1.0 xpos 0.0
        linear 2.0 xanchor 0.0 xpos 1.0
        pause 1.0
        repeat

    scene bg ending with fade

    show vero bot at run:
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




    