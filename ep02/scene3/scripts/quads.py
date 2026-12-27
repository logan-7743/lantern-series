# measured on gen/phone_desk.png (source px; qc: scratch quads.jpg)
PHQ = [(464, 266), (714, 277), (689, 794), (413, 780)]            # phone screen: TL, TR, BR, BL
CHQQ = [(813, 469), (1263, 469), (1284, 719), (813, 719)]          # the blank slip
SEALS['phone_desk'] = (127, 844, 36, 0, 30)
IM['phone_desk'] = _seal(IM['phone_desk'], *SEALS['phone_desk'])
