# camera table overrides and measured points for ep03 scene 5 (exec'd by render.py after its defaults).  source px of the 1536x1024 drawings.
C.update(
    gh=((768, 800, 1.9), (768, 795, 2.0)),                                  # the folded glasses on his two palms
    um=((660, 300, 1.7), (660, 295, 1.76)),
    rex_cap=(600, 690, 1.3), rex=((800, 430, 1.1), (815, 400, 1.18)),
    see=((720, 440, 1.06), (700, 592, 1.0)),                                # wide enough to keep the lowered phone in her right hand in frame
    puck=((410, 470, 1.95), (410, 465, 2.05)), p17=((410, 465, 2.05), (420, 465, 2.05)), g17=((925, 455, 1.7), (930, 450, 1.85)),
    wd15=((768, 512, 1.0), (800, 490, 1.08)), bz=((800, 490, 1.08), (805, 488, 1.09)),
    st=((768, 470, 1.0), (775, 440, 1.07)), grin=((640, 290, 1.6), (640, 285, 1.68)))
LENS = [(856, 350), (905, 358), (1000, 428), (985, 478), (945, 500), (835, 435), (838, 385)]     # the lens nearer the camera in hands_pov
BUZZ_PT = (985, 770); THUMB_PT = (265, 290); RING_PT = (560, 640); UM_PT = (865, 200); POCK_PT = (770, 520)
