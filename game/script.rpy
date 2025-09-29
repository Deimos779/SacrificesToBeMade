
default bonus_correct_first_try = False

init python:
    # track sprite states
    mydei_state = "talking"
    phainon_state = "talking"

    def mydei_callback(dialogue, interact=True, **kwargs):
        # Hide Phainon first
        renpy.hide("phainon talking")
        renpy.hide("phainon fighting")
        renpy.hide("phainon concerned")

        # Hide Mydei’s old sprites
        renpy.hide("mydei talking")
        renpy.hide("mydei fighting")
        renpy.hide("mydei angry")
        renpy.hide("mydei forlorn")

        # Show Mydei
        if mydei_state == "talking":
            renpy.show("mydei talking", at_list=[left_character])
        elif mydei_state == "fighting":
            renpy.show("mydei fighting", at_list=[left_character])
        elif mydei_state == "angry":
            renpy.show("mydei angry", at_list=[left_character])
        elif mydei_state == "forlorn":
            renpy.show("mydei forlorn", at_list=[left_character])
        return None

    phainon_state = "hidden"
    def phainon_callback(dialogue, interact=True, **kwargs):
        # Hide Mydei first
        renpy.hide("mydei talking")
        renpy.hide("mydei fighting")
        renpy.hide("mydei angry")
        renpy.hide("mydei forlorn")

        # Hide Phainon’s old sprites
        renpy.hide("phainon talking")
        renpy.hide("phainon fighting")
        renpy.hide("phainon concerned")

        # Show Phainon
        if phainon_state == "talking":
            renpy.show("phainon talking", at_list=[right_character])
        elif phainon_state == "fighting":
            renpy.show("phainon fighting", at_list=[right_character])
        elif phainon_state == "concerned":
            renpy.show("phainon concerned", at_list=[right_character])
        elif phainon_state == "forlorn":
            renpy.show("phainon forlorn", at_list=[right_character])
        return None




# characters 
define charMyd = Character("Mydei", callback = mydei_callback)
define charPhai = Character("Phainon", callback = phainon_callback)
define nika = Character("Nikador")
define snake = Character("Snake")

#backgrounds
image bg ending = "ending.png"
image bg title = "temple_outside_scene.png"
image bg battle = "battle_background.png"
image bg temple = "temple_scene.png"
image bg riddle = "riddle_room.png"
image bg hourglass = "hourglass_room.png"
image bg snake = "snake_room.png"
image bg prophecy = "prophecy yay.png"
image bg staircase = "stairs dark yay.png"
# health and scene reset bool
default health = 100 
default sceneRestart = False

# variables for character 
image mydei fighting = "mydei_fighting.png"
image phainon fighting = "phainon_fighting.png"
image mydei talking = "mydei_talking.png"
image phainon talking = "phaichan talking.png"
image mydei forlorn = "forlorn mydei.png"
image phainon concerned = "snowy concerned.png"
image phainon angry = "angry mydei.png"

image mydei dyingStickFigureBlackTide = "mydeiDyingBlackTide.png"

# autoswitch between characters

transform left_character:
    xpos -0.05 ypos 0.25
    xysize (1150, 850)
transform right_character:
    xpos 0.5 ypos 0.32
    xysize (950, 800)

transform bg_fullscreen:
    xysize (1920, 1080)


screen main_menu():
    tag menu

    # Background
    add "temple_outside_scene.png" at bg_fullscreen
        
    # Buttons
    vbox:
        xpos 0.5 ypos 0.6 xanchor 0.5 yanchor 0.5
        spacing 20

        textbutton "Start Game" action Start()
        textbutton "Load Game" action ShowMenu("load")
        textbutton "Preferences" action ShowMenu("preferences")
        textbutton "Quit" action Quit(confirm=True)

# The game starts here.
label start:
    play music "dark_horror_ambience.mp3"
    # background battlefield for fight scene
    scene bg battle at bg_fullscreen

    # shows Mydei angry
    
    # dialogue 
    $ phainon_state = "hidden"
    $ mydei_state = "fighting"

    "The Black Tide crashes against Phainon and Mydei with the force of a tidal wave. Endless beasts, eyes gleaming, claws gnashing."

    charPhai "We've been fighting for hours...when will this end?!"

    charMyd "(Dryly) When we do."

    charPhai "Dammit, De, this isn't the time to joke around!"

    charMyd "I'm just telling the truth..."

    "A monster narrowly misses slicing off Phainon's arm."

    charMyd "Crap, what should we do next?!"


    menu:
        "Punch":
            "Mydei's fist connects with a monster's throat - its head snaps back and he decapacitate it with sheer force."
            charMyd "Phainon! There's a temple nearby - run for it!"
            charPhai "What do you think I'm doing?!"
            charMyd "Speedwalking."
            charPhai "I - what?! I'm injured!"
            charMyd "(Looks pointedly at his legs) Looks fine to me."
            charPhai "...I don't like you."
            charMyd "The feeling is mutual."
            jump temple_scene
        "Kick":
            $ health -= 25
            $ phainon_state = "fighting"
            show phainon fighting at right_character
            play sound "damage_sound.mp3"
            "Phainon lashes out with his leg, but a monster bites down - tearing it clean off. Phainon collapses. (-25 health)"
            charMyd "PHAINON! (Runs over at the speed of light, immediately hoisting him into his arms and frantically running off.) "
            if health <= 0:
                "Phainon died on the way. Mydei is having a mental breakdown. I hope you're happy."
                "You died...time to restart this phase."
                jump start # restarts scene
            else:
                jump temple_scene
        # anywhere where they die, 
        "Run":
            "Mydei turns and sprints, but a monster tackles him mid-stride - tearing into his flesh."
            "His vision fades to black..."
            "MYDEI! (Phainon screams at the top of his lungs, collapsing by his partners side, tears pooling in his eyes as he prepares to die with him.)"
            "Good job, you killed him. I guess you have to restart this phase then."
            jump start # restarts scene

label temple_scene:
    $ phainon_state = "concerned"
    $ mydei_state = "talking"
    scene bg temple at bg_fullscreen
    "They slam the temple doors behind them, the thunder of the Black Tide muffled outside."
    charPhai "Thank GOD that's over."
    charMyd "Please don't jinx us."
    charPhai "I'll try my best. (Looks around cautiously for more monsters)"
    "Suddenly...a loud, echoing voice fills the chamber."
    scene bg prophecy at bg_fullscreen
    nika "Solve my trials, or remain here forever. Each puzzle is part of the key. Fail...and eternity will claim you. "
    scene bg staircase at bg_fullscreen
    "The floor trembles, revealing a staircase into the dark basement."
    charPhai "(Jumps several feet into the air)"
    charMyd "Really now. (Looks unimpressed)"
    charPhai "Did you even hear that?! He said we're going to die in here if we don't solve his puzzles! Oh God, why did I leave the house today..."
    charMyd "Do you want to die in here?"
    charPhai "No?"
    charMyd "Then let's get going. (Raises a brow and gestures for Phainon to go first)"
    jump riddle_scene

label riddle_scene:
    scene bg riddle at bg_fullscreen
    "On the wall is carved a riddle:"
    "From the filth of the Earth I rise, \nUnstained by the mire that bore me,\nMy face turns upward,\nToward the dawn of the new soul,\nWhat do I symbolize?"
    "Within the lotus lies a knife - the answer must be written in blood."
    charPhai "Oh, great! A riddle. Of all the things..the Gods enjoy testing us."
    charMyd "You mean they enjoy testing me. This will be a piece of cake for you."
    $ phainon_state = "concerned"
    charPhai "Please don't say that. Riddles vex me. (Sees the knife)"
    charPhai "Lovely...you don't suppose we have to actually use that knife by any-"
    charMyd "Yes."
    charPhai "(Looks dejected) You don't have to sound so sure of yourself..."
    $ attempts = 0
    while attempts < 3:
        $ response = renpy.input("What's your answer? ").strip().lower()
        if response in ["rebirth", "revival", "resurrection"]:
            "The wall glows with light. The way forward opens."
            $ phainon_state = "talking"
            charMyd ""
            "Phainon and Mydei smirk at each other."
            jump hourglass_scene
        else:
            $ attempts += 1
            "The wall remains still. Wrong answer."
            charMyd "Go again, Deliverer. Don't disappoint me."
            if attempts == 2:
                $ health -= 10
                charPhai "You've got to be kidding me..."
                $ myd_state = "angry"
                charMyd ""
                charMyd "Be more careful HKS!"
                "Blood loss weakens you. (-10 health)"
    "On the third attempt, the riddle disappears from the wall. Your vision swims as you suddenly pass out."
    "You're restarting this phase now...fantastic job."
    jump riddle_scene

label hourglass_scene:
    scene bg hourglass at bg_fullscreen
    "They enter a grand chamber. Above, an hourglass drains stardust. Four pedestals stand: parting, descent, entry, ascent"
    "A large clock waits, its hands oriented randomly."
    charMyd "Ah..."
    charPhai "(Snorts) Time-telling? What are we, in grade school?"
    charMyd "We're about to find out if you still remember what you learned, then."
    charPhai "Psh, easy!"
    charMyd "For you (says dryly)"
    charPhai "Ha, sorry, I forgot one of us didn't actually go to sch-"
    charMyd "(Kicks him)"
    $ phainon_state = "concerned"
    charPhai "OW! That was highly unnecessary..."
    charMyd "Hmph HKS."

    $ wrong_turns = 0
    if wrong_turns < 3:
        menu:
            "parting, descent, ascent, entry":
                $ wrong_turns += 1
                "Try again."
            "ascent, parting, entry, descent,":
                $ wrong_turns += 1
                "Really now?"
            "entry, ascent, descent, parting":
                charPhai "Haha, not bad!"
                jump snake_scene
            "entry, descent, parting, ascent":
                $ wrong_turns += 1
                "Maybe you did skip grade school..."
    else:
        charPhai "C'mon, that was simple!"
        jump hourglass_bonus_scene

label hourglass_bonus_scene:
    "A voice echoes in the chamber: Consider this your last chance. What is curtain-fall hour also known as?"
    menu:
        "12 pm":
            jump hourglass_fail
        "12 am":
            "The door unlocks."
            $ bonus_correct_first_try = True
            jump snake_scene 
        "5 am":
            jump hourglass_fail
        "9 am":
            jump hourglass_fail
label hourglass_fail:
    "The hourglass empties completely. The room resets, draining your strength."
    charMyd "(Dryly) Great job, Deliverer."
    $ phainon_state = "talking"
    charPhai ""
    charPhai "I don't want to hear it."
    $ health -= 15
    "You're restarting this phase..."
    jump hourglass_scene

label snake_scene:
    scene bg snake at bg_fullscreen
    "A massive stone serpent face emerges, tongue slithering. The door seals shut behind them."

    snake "I am given away though I once was yours \nI burn what's precious to open doors...\nI empty hands so others may rise\nA bitter trade where valor lies. What am I"
    charPhai "Why."
    charMyd "Why."
    charPhai "WHY IS THERE ANOTHER RIDDLE?!"
    charMyd "(Sighs deeply) I'll handle this one."
    charPhai "Thank you :) "
    
    $ snake_attempts = 0  # tracks wrong answers to limit good ending
    while snake_attempts < 3:
        $ response = renpy.input("Speak your answer! ").strip().lower()
        if response in ["sacrifice", "self-sacrifice"]:
            "The serpent hisses in approval. The room trembles."
            if snake_attempts < 3:
                $ phainon_state = "talking"
                charPhai ""
                charPhai "Ahaha, I love you, Mydei."
                charMyd "I know."
                jump sacrifice_scene
            else:
                "You answered correctly, but too late. The temple's rules deny the good outcome."
                jump sacrifice_scene_bad
        else:
            $ snake_attempts += 1
            "The serpent's eyes glow red...wrong."
            charPhai "C'mon, De! You should be better than this."
            charMyd "(Turns slowly toward him) Would you like to try?"
            charPhai "(Laughs nervously) Hehe, no?"
            charMyd "Then shut up."
            $ phainon_state = "concerned"
            charPhai ""
            charPhai "..."
    
    # If they fail 3 times, they cannot get the good ending
    if snake_attempts >= 3:
        "The serpent roars, sealing the chamber. You collapse as your life fades."
        $ health -= 20
        jump sacrifice_scene_bad

label sacrifice_scene:
    if health == 100 or bonus_correct_first_try:
        jump sacrifice_scene_good       
    else:
        jump sacrifice_scene_bad
            
label sacrifice_scene_good:
    charMyd "Yes! Finally, we're done. (Looks around) Where's the exit?"
    charPhai "..."
    nika "So the fools answer, and the lock yields. \nKnow this: the gate prefers a debt paid in bone. \nThe trials were the ledger; the life is the signature. \nOne life, one key."
    charMyd "...What?"
    $ phainon_state = "concerned"
    charPhai ""  # triggers callback to show forlorn sprite
    charPhai "(Looks at Mydei) ...No. This can't be."

    charMyd "I...(looks forlorn) why? Why must this happen to us?!"
    charPhai "If there's truly no other way...then let me be the one who dies!"
    charMyd "No! How could you say such a thing? I could never let you sacrifice yourself for me."
    charMyd "Deliverer...you must do it. Kill me."
    charPhai "No, there has to be another way!"
    charMyd "Do it. Please."
    "But the temple's power demands a sacrifice."
    play sound "damage_sound.mp3"
    "Phainon, trembling, plunges his sword into Mydei's chest."
    "For a moment - there's absolute silence. Then, the soft plinks of blood drip from Mydei's back as he collapses forward."
    charPhai "(Chokes on sobs)"
    "Suddenly..."
    "Mydei's finger twitches. Slowly, his eyes crack open as he groans, getting up slowly with the knife still stuck through him. He's been revived by divine light."
    charPhai "M-Mydei? You lived?"
    charMyd "(Grins weakly) You forgot I'm immortal? Tsk tsk, fake friend."
    charPhai "(Laughs weakly as he punches Mydei in the shoulder) Gods, I hate you."
    "The stone wall gradually slides open, allowing bright light to shine through."
    "The trial is complete."
    return
label sacrifice_scene_bad:
    charMyd "Yes! Finally, we're done. (Looks around) Where's the exit?"
    charPhai "..."
    nika "So the fools answer, and the lock yields. \nKnow this: the gate prefers a debt paid in bone. \nThe trials were the ledger; the life is the signature. \nOne life, one key."
    charMyd "...What?"
    charPhai "(Looks at Mydei) ...No. This can't be."
    $ mydei_state = "forlorn"
    charMyd ""
    charMyd "I...(looks forlorn) why? Why must this happen to us?!"
    charPhai "If there's truly no other way...then let me be the one who dies!"
    charMyd "No! How could you say such a thing? I could never let you sacrifice yourself for me."
    charMyd "Deliverer...you must do it. Kill me."
    charPhai "No, there has to be another way!"
    charMyd "Do it. Please."
    "But the temple's power demands a sacrifice."
    play sound "damage_sound.mp3" 
    scene bg ending at bg_fullscreen
    "Phainon, trembling, plunges his sword into Mydei's chest."
    "For a moment - there's absolute silence. Then, the soft plinks of blood drip from Mydei's back as he collapses forward."
    charPhai "(Chokes on sobs)"
    "Hours later..."
    "Mydei still remains by Phainon's body, despite the fact that the walls have slowly slid open. allowing daylight to pierce through the dark temple."
    "Tear marks stain his cheeks as he holds on tightly to his partner's hand."
    charPhai "(Cracked and broken voice) How did this happen?"
    "....The trial is complete, but at what cost?"
    return






















