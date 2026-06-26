"""
Comet, Engineering Failures Decoded #3 - data pipeline.
Compiles cited, verified figures into tidy CSVs for the dashboard and carousel.

Primary sources (verified 2026-06):
- Court of Inquiry into the Comet accidents (Cohen report, 1955) and the Royal Aircraft
  Establishment (RAE) Farnborough investigation, via the RAF Museum and the Cometra inquiry
  archive.
- BOAC Flight 781 (G-ALYP, 10 Jan 1954) and SAA Flight 201 (G-ALYY, 8 Apr 1954) accident
  summaries (FAA Lessons Learned, Wikipedia, This Day in Aviation).
- "Fatigue failure of the de Havilland Comet I" (failure-analysis literature) and Aerossurance
  "Common Comet Misconceptions" for the cold-working flaw in the pre-crash fatigue test.

The story: the world's first jet airliner broke up in 1954 from metal fatigue, not a single
overload. Cabin pressurisation cycles grew fatigue cracks at the corners of the near-square cabin
windows, where stress concentration ran 2 to 3 times higher than the designers calculated. The
deeper failure was a flawed test: de Havilland's own fatigue test "proved" a 16,000-cycle life, but
on a fuselage that had first been proof-loaded to twice operating pressure, which cold-worked the
metal and masked the real life. Production aircraft failed at roughly a tenth of that.
"""

import pandas as pd
import os

os.makedirs("data", exist_ok=True)

# 1) The in-flight break-ups. The 1953 loss was a storm overload (different cause), included as
#    context; the two 1954 losses are the fatigue crashes this story is about.
crashes = pd.DataFrame([
    ["BOAC 783", "G-ALYV", "1953-05-02", "near Calcutta",  10000, 43, "Storm overload (context, different cause)"],
    ["BOAC 781", "G-ALYP", "1954-01-10", "near Elba",      27000, 35, "Metal fatigue, explosive decompression"],
    ["SAA 201",  "G-ALYY", "1954-04-08", "near Naples",    35000, 21, "Metal fatigue, explosive decompression"],
], columns=["flight", "registration", "date", "location", "altitude_ft", "fatalities", "cause"])
crashes.to_csv("data/crashes.csv", index=False)

# 2) Fatigue life: what the pre-crash test claimed versus what aircraft actually achieved.
#    The 16,000-cycle test used a fuselage already proof-loaded to 2P, which cold-worked it.
fatigue_life = pd.DataFrame([
    ["de Havilland test claim", 16000, "Fuselage already proof-loaded to 2P first (cold-worked, invalid)"],
    ["RAE water-tank test (G-ALYU)", 3057, "Fresh-history specimen, failed at a window/hatch corner"],
    ["G-ALYP in service", 1290, "Real in-service fatigue failure (Elba crash)"],
], columns=["case", "cycles", "note"])
fatigue_life.to_csv("data/fatigue_life.csv", index=False)

# 3) Pressure margins: the cabin was statically strong, yet fatigue cracked it at 1P cycling.
#    P = operating cabin differential = 8.25 psi.
P = 8.25
pressure_margin = pd.DataFrame([
    ["Operating (1P)", round(P, 2), "Normal cabin differential at altitude"],
    ["Proof tested (2P)", round(2 * P, 2), "Twice operating, no static failure"],
    ["Design ultimate (2.5P)", round(2.5 * P, 2), "Designed to survive this once"],
], columns=["level", "psi", "note"])
pressure_margin.to_csv("data/pressure_margin.csv", index=False)

# 4) Stress concentration at a cut-out corner versus corner radius (illustrative classic curve).
#    A sharp square corner concentrates stress; rounding the corner relaxes it toward the nominal.
stress_conc = pd.DataFrame([
    [0.02, 2.8, "Sharp square corner (Comet 1)"],
    [0.05, 2.3, ""],
    [0.10, 1.9, ""],
    [0.20, 1.6, ""],
    [0.30, 1.5, "Generous oval (the fix)"],
], columns=["corner_radius_ratio", "stress_concentration_Kt", "note"])
stress_conc.to_csv("data/stress_concentration.csv", index=False)

# 5) Representative aluminium-alloy S-N (fatigue) curve: stress amplitude vs cycles to failure.
#    Illustrative shape, with the Comet's local window-corner stress band marked in the dashboard.
sn_curve = pd.DataFrame([
    [1000,    320],
    [3000,    270],
    [10000,   220],
    [30000,   180],
    [100000,  150],
    [300000,  130],
    [1000000, 115],
], columns=["cycles_to_failure", "stress_amplitude_MPa"])
sn_curve.to_csv("data/sn_curve.csv", index=False)

# 6) Hoop stress: nominal skin stress versus the local peak at the square corner.
#    Nominal hoop ~ p*r/t (approx); local peak ~ nominal * Kt at the sharp corner.
nominal_hoop = 95          # MPa, approximate nominal fuselage hoop stress at 1P
stresses = pd.DataFrame([
    ["Nominal skin (hoop)", nominal_hoop, "Smooth skin away from cut-outs"],
    ["Local at square corner", round(nominal_hoop * 2.8), "Sharp corner, Kt ~ 2.8"],
], columns=["location", "stress_MPa", "note"])
stresses.to_csv("data/stresses.csv", index=False)

# 7) Timeline of the Comet 1 story.
timeline = pd.DataFrame([
    ["1949-07-27", "Prototype Comet first flight"],
    ["1952-05-02", "World's first jet airliner enters service (BOAC)"],
    ["1953-05-02", "G-ALYV lost in a storm near Calcutta (overload)"],
    ["1954-01-10", "G-ALYP breaks up near Elba (fatigue)"],
    ["1954-04-08", "G-ALYY breaks up near Naples (fatigue)"],
    ["1954-04-12", "Comet fleet grounded, certificate withdrawn"],
    ["1955-02-01", "Court of Inquiry: fatigue at a window corner"],
    ["1958-10-04", "Redesigned Comet 4 enters service (oval windows)"],
], columns=["date", "event"])
timeline.to_csv("data/timeline.csv", index=False)

print("Comet datasets written to data/:")
for f in sorted(os.listdir("data")):
    print("  -", f)
print(f"\n1954 fatigue crashes: 35 + 21 = 56 lives lost")
print(f"Cabin differential: {P} psi (twice earlier aircraft)")
print(f"Claimed fatigue life {16000:,} cycles vs G-ALYP real failure {1290:,} cycles")
print(f"Square corner stress concentration ~2.8x; local ~{round(nominal_hoop*2.8)} MPa vs nominal {nominal_hoop} MPa")
