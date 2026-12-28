"""Part A (and D): every line of 安守仁 in Episode 3, in story order, with acting tags. usage: episode.py [voice]  (default Liam; other voice -> alt_ prefix)"""
import sys, os, json, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# (scene, row, language for speech-to-text, spoken text, tags+text sent, mood note from the script's picture column)
LINES = [
 (1, 3, 'zh-CN', "不卖。四声。", "[proud] [confident] 不卖。四声。", "proud, on the phone before it starts"),
 (1, 7, 'zh-CN', "不卖。", "[calm, firm] 不卖。", "clean, first try"),
 (1, 8, 'en-US', "And here's your free hat back.", "[cocky] [smug] And here's your free hat back.", "cocky, holding the cap out"),
 (1, 17, 'zh-CN', "……谢谢。", "[confused] [hesitant] ……谢谢。", "thrown: a goon is politely holding his glasses"),
 (2, 10, 'zh-CN', "上面……面？又是面？！", "[confused] 上面……面？[annoyed, incredulous] 又是面？！", "confused, then fed up; hears noodles"),
 (2, 12, 'en-US', "Above. 上 is up. I KNEW that one.", "[in pain, through gritted teeth] Above. 上 is up. [frustrated] I KNEW that one.", "inner voice, just hit by the pipe"),
 (2, 15, 'en-US', "Iowa Harvest. Parking edition.", "[out of breath] [cocky] Iowa Harvest. [exhales] Parking edition.", "standing, breathing hard, pleased with himself"),
 (3, 4, 'en-US', "He SLAPPED me. Who SLAPS?", "[stunned, indignant] He SLAPPED me. [incredulous] Who SLAPS?", "bloody nose, outraged"),
 (3, 8, 'zh-CN', "右……右是哪边？！", "[panicked] 右……右是哪边？！", "panic, checking his thumbs"),
 (3, 12, 'zh-CN', "下面？现在不是吃面的时候！", "[angry] [shouting] 下面？现在不是吃面的时候！", "on the floor, shouting at the phone"),
 (3, 16, 'en-US', "…Of course you did.", "[winded, flat, deadpan] …Of course you did.", "flat on his back"),
 (4, 1, 'en-US', "No lamp. No Siyu. No glasses. …Okay. Just wrestling, then.", "[quiet, grim] No lamp. No Siyu. No glasses. [exhales] …Okay. [calm, resolved] Just wrestling, then.", "inner voice, alone, wiping blood, then settling"),
 (4, 8, 'zh-CN', "认输？这次我听懂了。", "[calm, low voice, strained] 认输？[quiet satisfaction] 这次我听懂了。", "bloody and calm, mid-choke"),
 (5, 3, 'zh-CN', "谢谢。我的眼睛……Ummm……眼镜。", "[exhausted] 谢谢。我的眼睛……Ummm……[correcting himself] 眼镜。", "spent, catches his own mistake"),
 (5, 8, 'en-US', "Your guy crushed it. With two fingers. Also, he's asleep.", "[flat, tired, deadpan] Your guy crushed it. With two fingers. Also, he's asleep.", "flat, on speakerphone to Rex"),
 (5, 13, 'zh-CN', "丝雨……灯……死了。", "[quiet, defeated] 丝雨……[sad] 灯……死了。", "beaten, the flat puck in his palm"),
 (5, 15, 'zh-CN', "灯坏了。我们……完蛋了。", "[quiet, beaten] 灯坏了。[sighs] 我们……完蛋了。", "quiet, corrected, hopeless"),
 (5, 19, 'zh-CN', "……下面？", "[tired] [mischievously] ……下面？", "a small tired joke through a split lip"),
]
name = lambda s, r, pre='': f'{pre}s{s}r{r:02d}'
REUSE = {'s4r08': 'con_calm_base_3', 's3r12': 'con_shout_base_3', 's5r15': 'con_quiet_base_2'}   # median-pitch take of the three from part C
if __name__ == '__main__':
    from el3 import gen, balance, ledger, _load, _save, RQ, TS, TAKES
    voice = sys.argv[1] if len(sys.argv) > 1 else 'Liam'; pre = '' if voice == 'Liam' else 'alt_'
    print('balance before', balance(), 'ledger', ledger())
    if not pre:
        R = _load(RQ); T = _load(TS)
        for a, b in REUSE.items():
            if a not in R:
                shutil.copy(f'{TAKES}/{b}.mp3', f'{TAKES}/{a}.mp3'); R[a] = dict(R[b], credits='0', copied_from=b); T[a] = T[b]
        _save(RQ, R); _save(TS, T)
    for s, r, lang, spoken, text, mood in LINES: gen(name(s, r, pre), text, voice=voice, stability=0.5)
    print('balance after', balance(), 'ledger', ledger())
