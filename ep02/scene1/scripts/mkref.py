# Logan Episode 2 outfit reference sheet -> ep02/ref/logan_ep02_outfit.png.   usage: mkref.py  (writes scripts/jobs_ref.json)
import json
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/scene1/'
exec(open(S + 'scripts/mkjobs.py').read().split("\nK['screen']")[0])
OUTFIT2 = ("EPISODE 2 OUTFIT (identical in every image): a plain BLACK pullover HOODIE (hood down, no logo, no print, no zip, black drawstrings), plain "
           "BLACK SWEATPANTS whose cuffs are TUCKED INTO his socks like a wrestler: light-GREY crew SOCKS pulled up over the bottom of the pant legs to "
           "mid-shin, so the black fabric balloons slightly above the tight sock tops; plain WHITE running shoes with NO stripes and NO logos; a plain "
           "mid-GREY baseball CAP worn forward (curved brim, no logo, no writing), his short dark-blond hair showing at the sides. His thin dark "
           "rectangular GLASSES are ON under the cap brim. No bag, no headphones, no jewellery.")
EYE2 = (" FIGHT DAMAGE (must be clearly visible): a BLACK EYE on his LEFT eye (the eye on the VIEWER'S RIGHT when he faces the camera): a dark purple-blue "
        "bruise ring around that eye socket, visible around and under the left lens; a small adhesive bandage strip on his LEFT cheekbone just below the "
        "bruise (viewer's right). His RIGHT eye and RIGHT cheek (viewer's left) are completely normal: no bruise, no bandage.")
if __name__ == '__main__':
    R = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/ref/'
    prompt = (STYLE + "\n" + LOGAN + EYE2 + "\n" + OUTFIT2 + "\n"
        "The FIRST attached image is Logan's existing character sheet (same face, hair, build, glasses, drawing style: keep the character identical; "
        "IGNORE its clothes). The SECOND attached image shows his black eye and cheek bandage as they look now (IGNORE its clothes and background).\n"
        "Image: a CHARACTER REFERENCE SHEET on a plain flat light-grey background with soft contact shadows under the feet: THREE full-body standing "
        "figures of Logan side by side, evenly spaced, head to shoes fully inside the frame, all the same height, relaxed neutral pose with arms at his "
        "sides, calm neutral expression, mouth closed. LEFT figure: FRONT view facing the camera. MIDDLE figure: THREE-QUARTER view turned toward "
        "camera-right. RIGHT figure: SIDE (profile) view facing camera-right, so we see the LEFT side of his face with the bruise and bandage. "
        "Every figure wears exactly the Episode 2 outfit above; the grey socks pulled over the tucked-in black pant cuffs are clearly visible on every "
        "figure. Each figure has exactly two arms and two legs. " + NOTEXT)
    open(R + 'logan_ep02_outfit.prompt.txt', 'w').write(prompt)
    json.dump([{'out': R + 'logan_ep02_outfit.png', 'prompt': '@' + R + 'logan_ep02_outfit.prompt.txt', 'size': '1536x1024', 'quality': 'medium',
                'refs': [G0 + 'sheet_logan2.png', G + 'logan_phone.png'], 'fidelity': 'high'}], open(S + 'scripts/jobs_ref.json', 'w'), indent=1, ensure_ascii=False)
