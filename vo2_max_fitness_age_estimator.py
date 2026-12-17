"""VO2 max estimator (educational, not medical)."""
NORMS={20:(48,42),30:(45,39),40:(42,36),50:(39,33),60:(36,30)} # age:(male,female) good level
def from_resting_hr(age,resting_hr): return 15.3*(220-age)/resting_hr
def from_cooper(distance_m): return (distance_m-504.9)/44.73
def from_15_mile(minutes): return 483/minutes+3.5
def nearest_norm(age,sex):
    key=min(NORMS,key=lambda a:abs(a-age)); return NORMS[key][0 if sex=="m" else 1]
def fitness_age(vo2,sex):
    # find age whose norm is closest to vo2
    idx=0 if sex=="m" else 1
    return min(NORMS,key=lambda a:abs(NORMS[a][idx]-vo2))
def main():
    age,sex=28,"m"
    estimates={"Resting HR (58 bpm)":from_resting_hr(age,58),
               "Cooper 12-min (2850 m)":from_cooper(2850),
               "1.5 mile (10.5 min)":from_15_mile(10.5)}
    for k,v in estimates.items(): print(f"{k:<26} VO2max ~ {v:.1f} ml/kg/min")
    avg=sum(estimates.values())/len(estimates)
    print(f"\nAverage {avg:.1f}; good level for age {age}: {nearest_norm(age,sex)}")
    print(f"Fitness age approx: {fitness_age(avg,sex)} years")
    print("Improve with 1 weekly interval session + easy Zone-2 volume.")
if __name__=="__main__": main()
