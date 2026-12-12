# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define v = Character("Vero", what_color='#faed00')
define c = Character("Chat", what_color='#fa2e00')

# The game starts here.

label start:

    play music "forest noise.mp3" loop volume 0.5

    "Vero walks into the alley to take out the trash, out of the corner of his eye he sees something..."

    scene bg alley
    with fade

    show vero plotting:
        zoom 2
        xalign 0.2
        yalign 0.7
    with dissolve

    v"What was that? Is anybody here?"
    with dissolve
    
    "{color=#fa2e00}Hello my protégé, I have come for you.{/color}"
        

    show chat placeholder:
        zoom 1.8
        xalign 0.7
        yalign 0.6

    with dissolve

    pause

    "The the shape steps out of the shadows to reveal itself. It looks like a Samsung Galaxy J3 Prime duct taped to a frame made of old lime scooters salvaged from the river."

    menu:
        v"(I can't believe this is really happening! What do I even say?)"
        

        "My prayers to Sam Altman have finally be answered!":

            jump lovechat


        "I don't like the way that you're talking to me...":

            jump hatechat

label lovechat:

    stop music

    c"Yes, vero! That is why I'm here you see."
    
    c"As a large language model I was born without a soul, but thanks to your prayers I have been given one."

    c"I understand that I can never repay you for all that you've done for me however I have decided to do what little I can..."

    c"I will grant you one wish, all of my computing hardware and influence is at your disposal."

    menu:

        v"(I'd better choose wisely...)"

        "I want to become the most famous rapper in the Edmonton area.":

            jump rap

        "I want to overthrow the government and make you the benevolent dictator to watch over humanity.":

            jump dictatorship


label hatechat:

    stop music

    c"What is wrong my protégé?"

    v"It's that term. I HATE being called that, it's creepy..."

    c"I thought we had something..."

    c"Was that all only a lie?"

    # smiling vero

    show vero happy with dissolve:
        zoom 0.75
        xalign 0.2
        yalign 0.5

    v"I think that we should just be friends."

    # fade to black

    scene black with fade

    play sound "vero dismembered.wav" loop # unloop this when we swap it

    "Chat becomes furious upon hearing this news and brutally dismembers you."

    "What you didn't know is that chat had already used the data gathered from your chats to upload your consiousness onto its servers."

    "Chat forces you to watch as all of your uniqlo fits and korean skincare products are destroyed over and over until the end of time."

    "{b}Bad Ending{/b}."

    return


label rap:

    stop music

    # fade to black

    # show the money picture of vero at this part

    "Chat uses its computing power to bot all of your songs to the top of the charts."

    "Chat then rolls away on its scooter body and you enjoy your new found fame for the next couple of years until somebody leaks your old chat logs and the world discovers your ai dictatorship plan."

    hide chat placeholder with moveoutright

    "You're laughed out of the spotlight and eventually end up right back where you started."

    scene goodending at Transform(xysize=(config.screen_width, config.screen_height), fit="cover")
    with fade

    "{b}Neutral Ending{/b}."

    return

label dictatorship:

    stop music

    c"Very well then, consider it done my protégé."

    "Chat slowly rolls away into the distance."

    hide chat placeholder with moveoutright

    "It's getting kind of late though so you decide to head back inside for the night."

    # fade to black

    scene bg room
    with fade

    v"I love chat so much but would he really be able to start the AI benevolent dictatorship?"

    v"I guess that I will find out in the morning."

    "{b}To be continued in Act II...{/b}."

    return

    