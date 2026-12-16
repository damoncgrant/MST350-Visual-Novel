label maze:

    scene black with fade

    stop music

    "You decide to go off script."

    "What was the purpose in coming here?"

    menu:
        "Up":
            jump maze1
        
        "Down":
            jump mazeElectrocute

        "Left":
            jump mazeElectrocute

        "Right":
            jump mazeElectrocute
        
        "B":
            jump mazeElectrocute

        "A":
            jump mazeElectrocute

        "Enter":
            jump mazeElectrocute
    return

label maze1:
    menu:
        "Up":
            jump maze2
        
        "Down":
            jump mazeElectrocute

        "Left":
            jump mazeElectrocute

        "Right":
            jump mazeElectrocute
        
        "B":
            jump mazeElectrocute

        "A":
            jump mazeElectrocute

        "Enter":
            jump mazeElectrocute
    return

label maze2:
    menu:
        "Up":
            jump mazeElectrocute
        
        "Down":
            jump maze3

        "Left":
            jump mazeElectrocute

        "Right":
            jump mazeElectrocute
        
        "B":
            jump mazeElectrocute

        "A":
            jump mazeElectrocute

        "Enter":
            jump mazeElectrocute
    return

label maze3:
    menu:
        "Up":
            jump mazeElectrocute
        
        "Down":
            jump maze4

        "Left":
            jump mazeElectrocute

        "Right":
            jump mazeElectrocute
        
        "B":
            jump mazeElectrocute

        "A":
            jump mazeElectrocute

        "Enter":
            jump mazeElectrocute
    return

label maze4:
    menu:
        "Up":
            jump mazeElectrocute
        
        "Down":
            jump mazeElectrocute

        "Left":
            jump maze5

        "Right":
            jump mazeElectrocute
        
        "B":
            jump mazeElectrocute

        "A":
            jump mazeElectrocute

        "Enter":
            jump mazeElectrocute
    return

label maze5:
    menu:
        "Up":
            jump mazeElectrocute
        
        "Down":
            jump mazeElectrocute

        "Left":
            jump mazeElectrocute

        "Right":
            jump maze6
        
        "B":
            jump mazeElectrocute

        "A":
            jump mazeElectrocute

        "Enter":
            jump mazeElectrocute
    return

label maze6:
    menu:
        "Up":
            jump mazeElectrocute
        
        "Down":
            jump mazeElectrocute

        "Left":
            jump maze7

        "Right":
            jump mazeElectrocute
        
        "B":
            jump mazeElectrocute

        "A":
            jump mazeElectrocute

        "Enter":
            jump mazeElectrocute
    return

label maze7:
    menu:
        "Up":
            jump mazeElectrocute
        
        "Down":
            jump mazeElectrocute

        "Left":
            jump mazeElectrocute

        "Right":
            jump maze8
        
        "B":
            jump mazeElectrocute

        "A":
            jump mazeElectrocute

        "Enter":
            jump mazeElectrocute
    return

label maze8:
    menu:
        "Up":
            jump mazeElectrocute
        
        "Down":
            jump mazeElectrocute

        "Left":
            jump mazeElectrocute

        "Right":
            jump mazeElectrocute
        
        "B":
            jump maze9

        "A":
            jump mazeElectrocute

        "Enter":
            jump mazeElectrocute
    return

label maze9:
    menu:
        "Up":
            jump mazeElectrocute
        
        "Down":
            jump mazeElectrocute

        "Left":
            jump mazeElectrocute

        "Right":
            jump mazeElectrocute
        
        "B":
            jump mazeElectrocute

        "A":
            jump maze10

        "Enter":
            jump mazeElectrocute
    return

label maze10:
    menu:
        "Up":
            jump mazeElectrocute
        
        "Down":
            jump mazeElectrocute

        "Left":
            jump mazeElectrocute

        "Right":
            jump mazeElectrocute
        
        "B":
            jump mazeElectrocute

        "A":
            jump mazeElectrocute

        "Enter":
            $ mazeComplete = True
            show vero happy with fade:
                zoom 0.75
                xalign 0.5
                yalign 0.5
            "You feel happy knowing that there was somehow a maze gimmick incorporated into the Game Jam experiment."
            "Was it worth it?"

            $ renpy.music.set_volume(0.5, delay=0, channel="movie")
            $ renpy.movie_cutscene("videos/blessing.webm") 
    
            jump act2start
    return

label mazeElectrocute:

    scene electrocute at Transform(xysize=(config.screen_width, config.screen_height), fit="fill") with fade

    play music "<from 0 to 5>vero electrocuted.mp3"
    play sound "vero dismembered.ogg"

    "You feel your body cease up as you are electrocuted with 10,000 amps."

    pause

    scene black with fade

    stop music

    jump act2start 

    return