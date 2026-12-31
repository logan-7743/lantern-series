"""Everything the Bilibili cut of episode 6 changes, in one place.  Text patches must match the scene's own script exactly once or the build stops."""
N = 8                                                       # scenes in the episode
import os
def _block(f, a, b):                                                           # the text of a scene script from a up to b
    s = open(_E + f).read(); i = s.index(a); return s[i:s.index(b, i)]
_E = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
QR = _block('scene1/scripts/render.py', "        d.rounded_rectangle([x0 - 40, y0 - 40, x0 + s + 40", "        y = y0 + s * ((twos(t)").rstrip('\n')
S = {
 1: dict(patch={'render.py': [(QR, """        d.rounded_rectangle([x0 - 40, y0 - 40, x0 + s + 40, y0 + s + 40], 24, fill=(250, 250, 250))      # a price label instead of a QR-code look-alike
        d.text((x0 + s / 2, y0 + 130), '玉米', font=font('heavy', 170), fill=(40, 40, 46), anchor='mm'); d.text((x0 + s / 2, y0 + 360), '￥5', font=font('heavy', 200), fill=(205, 60, 44), anchor='mm')""")]}),
 2: dict(
  voice={'08': ['You little thief!', {'raw': '<prosody rate="-6%">You little </prosody><prosody rate="-15%" pitch="+12%" volume="+20%">thief!</prosody>'}]},      # was: shit
  patch={'subs.py': [("'你这个小混蛋！', 'Nǐ zhège xiǎo húndàn!', 'You little SHIT!'", "'你这个小偷！', 'Nǐ zhège xiǎotōu!', 'You little THIEF!'"), ("小|xiǎo|little ; 混蛋|húndàn|bastard, shit", "小偷|xiǎotōu|thief")]}),
 5: dict(                                                                   # 我有反应了 ("aroused") -> 我过敏了 ("allergic")
  voice={'05': ['你好。|450|我，|450|[en]Ummm[/en]|450|我|80|过敏了。'], '07': ['是高原反应。|200|不是过敏！'],
         '08': ['{高:gao 1}{原:yuan 2}{反:fan 3}{应:ying 4}！|200|{高:gao 1}{原:yuan 2}！|250|我对你，|100|{不:bu 2}{过:guo 4}{敏:min 3}！']},
  patch={
   'shots.py': [("d.text((x + 32, y + 288), '我有反应了'", "d.text((x + 32, y + 288), '过敏'"), ("d.textlength('我有反应了', font=g)", "d.textlength('过敏', font=g)"), ('"I\'m getting turned on (rude)"', '"guòmǐn = allergic"')],
   'subs.py': [("'我有反应了。', 'Wǒ yǒu fǎnyìng le.', \"I'm getting AROUSED.\"", "'我过敏了。', 'Wǒ guòmǐn le.', \"I'm ALLERGIC.\""), ("有反应|yǒu fǎnyìng|to get aroused (slang); to react", "过敏|guòmǐn|be allergic"),
               ("'是“高原反应”！四个字都要说！', 'Shì \"gāoyuán fǎnyìng\"! Sì ge zì dōu yào shuō!', 'It\\'s \"gāoyuán fǎnyìng\"! You have to say all FOUR characters!'",
                "'是“高原反应”！不是“过敏”！', 'Shì \"gāoyuán fǎnyìng\"! Bú shì \"guòmǐn\"!', 'It\\'s \"gāoyuán fǎnyìng\", ALTITUDE sickness! Not \"allergic\"!'"),
               ("四个|sì ge|four ; 字|zì|characters ; 都|dōu|all ; 要|yào|must ; 说|shuō|to say ; ！", "不是|bú shì|not ; “ ; 过敏|guòmǐn|allergic ; ” ; ！"),
               ("'我对你没有反应！', 'Wǒ duì nǐ méiyǒu fǎnyìng!', 'I have NO reaction to you!'", "'我对你不过敏！', 'Wǒ duì nǐ bú guòmǐn!', \"I'm NOT allergic to you!\""),
               ("没有|méiyǒu|do not have ; 反应|fǎnyìng|reaction", "不|bú|not ; 过敏|guòmǐn|allergic")]}),
 6: dict(
  voice={'15': ['他还活着？|500|小兔崽子。']},                              # was: 龟儿子
  patch={
   'times.py': [("wt('15', '龟')", "wt('15', '小')")],
   'shots.py': [("'龟儿子', 'guī érzi', '\"son of a bitch\"', hz=124, en2='(Sichuan, rude)'", "'小兔崽子', 'xiǎo tùzǎizi', 'little brat', hz=112, en2='(\"little bunny\")'"), ("('卧槽！白师父！！', 'holy shit! Master Bai!!'", "('天哪！白师父！！', 'oh my god! Master Bai!!'")],
   'subs.py': [("L['15'], wa('15', '龟'), False)", "L['15'], wa('15', '小'), False)"), ("'龟儿子。', 'Guī érzi.', 'Little bastards.', toks('龟儿子|guī érzi|son of a bitch (Sichuan, rude) ; 。'), wa('15', '龟')", "'小兔崽子。', 'Xiǎo tùzǎizi.', 'Little brats.', toks('小兔崽子|xiǎo tùzǎizi|little brat ; 。'), wa('15', '小')")]}),
 7: dict(
  voice={'16': ['So... |300| I call you, |120| dad?']},                     # was: daddy
  patch={'subs.py': [("'…So I call you DADDY?'", "'…So I call you DAD?'"), ("爸爸|bàba|daddy", "爸爸|bàba|dad")]}),
}
