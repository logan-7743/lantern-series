# per-key code fixes, exec'd by render.py after the keys are loaded (colour only, no geometry)
def _dim(img, poly, k=0.05, tone=(0.012, 0.02, 0.028), blur=9):
    m = np.zeros(img.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(poly)], 1.0)
    m = cv2.GaussianBlur(m, (0, 0), blur)[..., None]
    return img * (1 - m) + (img * k + np.array(tone, np.float32)) * m
# cap_lap: the model drew a lit city skyline in the car's rear window; the car is in an underground garage, so the rear window is dark
IM['cap_lap'] = _dim(IM['cap_lap'], [(-20, 70), (596, 70), (600, 200), (575, 268), (300, 272), (150, 262), (-20, 230)])
IM['cap_lap'] = _dim(IM['cap_lap'], [(812, 110), (880, 110), (880, 215), (840, 215), (812, 180)], blur=5)
