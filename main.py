import os

TEXT = """The shop is The Umbrella Hospital, one narrow room smelling of rain and machine oil, where umbrellas arrive inside-out and leave standing straight.
Its poster says: 'BRING US THE UMBRELLA THAT TURNED ON YOU AT THE BUS STOP. We forgive bent ribs. We do not judge the wind.'
In the window, one huge red umbrella fills the glass from a white hospital bed, its canopy open like a held breath, an IV drip of clear glue feeding the torn seam, and beneath the bed a tin cup catches one slow drip, drip, drip.
Shown two unnamed posters, the shopkeeper hired this one: anyone who has wrestled a snapped spoke in sideways rain knows that bed, that cup, that drip.
Under the bed, a hand-lettered card promises: one bent rib straightened and one torn seam stitched for $7.50 exactly, collected dry by 8 a.m. tomorrow or the repair is free and the coffee beside the till is yours.
750 UMBRELLA-HOSPITAL-7
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
