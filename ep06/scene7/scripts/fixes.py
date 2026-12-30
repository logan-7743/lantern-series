# exec'd by prep_keys.py: measured repairs, scene 7
FIX.update({
 'logan_table': lambda im: (erase(im, (731, 310, 750, 350), 7, 3), erase(im, (731, 350, 743, 372), 7, 3), printmark(im, 737, 341, 36, -55, 0.72, 0.6, [(718, 312), (752, 312), (750, 345), (746, 372), (718, 372)])),
})
def fillprint(im, poly, k=9, amt=0.75, blur=1.6):
    """the drawn print is hatched like scratches: close the gaps between the strokes so that it reads as one flat, soft-edged print."""
    p = np.int32(poly); x0, y0 = p.min(0) - 12; x1, y1 = p.max(0) + 12; sub = im[y0:y1, x0:x1].astype(np.float32) / 255; clip = np.zeros(sub.shape[:2], np.uint8); cv2.fillPoly(clip, [p - np.int32([x0, y0])], 1)
    b, g, r = [sub[..., i] for i in range(3)]; red = (r - g) / (r + 1e-3); hue = red - 0.55 * (r - b) / (r + 1e-3); inside = clip > 0; lo, hi = np.percentile(hue[inside], 25), np.percentile(hue[inside], 93)
    al = np.clip((hue - lo) / (hi - lo + 1e-4), 0, 1) * clip; el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)); cl = cv2.GaussianBlur(cv2.morphologyEx(cv2.morphologyEx(al, cv2.MORPH_CLOSE, el), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), (0, 0), blur) * cv2.GaussianBlur(clip.astype(np.float32), (0, 0), 1.5)
    w = (np.clip(cl - al, 0, 1) * amt)[..., None]; tint = sub * np.array([0.55, 0.60, 0.92], np.float32) + np.array([0.03, 0.03, 0.05], np.float32)
    im[y0:y1, x0:x1] = np.clip((sub * (1 - w) + tint * w) * 255 + 0.5, 0, 255).astype(np.uint8)
FIX.update({
 'logan_worry': lambda im: fillprint(im, [(576, 390), (612, 380), (632, 372), (622, 420), (608, 446), (584, 436), (576, 415)]),
 'last': lambda im: fillprint(im, [(650, 398), (680, 384), (706, 384), (704, 420), (698, 448), (672, 450), (652, 428)], 11),
 'logan_daddy': lambda im: fillprint(im, [(800, 465), (830, 455), (862, 440), (870, 480), (862, 520), (848, 542), (815, 520), (800, 495)], 11),
 'logan_lean': lambda im: fillprint(im, [(800, 322), (822, 318), (832, 312), (832, 335), (828, 360), (812, 360), (800, 345)], 7),
})
FIX['logan_scream'] = lambda im: fillprint(im, [(865, 505), (905, 488), (942, 500), (938, 540), (920, 592), (885, 590), (862, 550)], 19, 0.8, 2.2)
