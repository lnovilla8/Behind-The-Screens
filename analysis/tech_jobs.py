"""Computer jobs and pay by Asian American subgroup, from the 2019-2023 ACS 5-year PUMS.

Usage (from the analysis folder):
    pip install pandas pyarrow numpy
    python tech_jobs.py            # downloads the national person file (about 2.2 GB) if missing

Output: tech_jobs_results.json and tech_jobs_site.json (the values pasted into
SITE_DATA.techJobs in index.html and the Tech Jobs (ACS) tab of the spreadsheet).

Method
- Civilian employed workers ages 16+ (ESR 1 or 2).
- Computer jobs: Census occupation codes (OCCP) 1005-1108.
- Subgroups: single-race Asian detailed codes (RAC2P19 for 2019-2022, RAC2P23 for 2023).
  Combined Asian American = RAC1P 6 (Asian alone).
- Pay: median of WAGP x ADJINC/1e6 (2023 dollars) for computer workers with
  35+ usual hours a week (WKHP) and 50+ weeks worked (WKWN), weighted by PWGTP.
- Standard errors: 80 replicate weights, SE = sqrt(4/80 * sum((rep - est)^2)); MOE = 1.645 x SE.
- Shown on the site only if SE/share <= 0.30 and the group is coded in more than one year;
  pay only if at least 50 full-time computer worker records. SE/estimate > 0.15 (share)
  or > 0.10 (pay) is marked as a less precise estimate.
"""
import json, os, sys, urllib.request, zipfile
import numpy as np, pandas as pd

URL = "https://www2.census.gov/programs-surveys/acs/data/pums/2023/5-Year/csv_pus.zip"
ZIP = "csv_pus_2023_5yr.zip"
REP = [f"PWGTP{i}" for i in range(1, 81)]
COLS = ["SERIALNO", "PWGTP", "ADJINC", "ESR", "OCCP", "WAGP", "WKHP", "WKWN", "RAC1P", "RAC2P19", "RAC2P23"] + REP
M19 = {38:"Indian",39:"Bangladeshi",40:"Bhutanese",41:"Burmese",42:"Cambodian",43:"Chinese",44:"Taiwanese",45:"Filipino",46:"Hmong",47:"Indonesian",48:"Japanese",49:"Korean",50:"Laotian",51:"Malaysian",52:"Mongolian",53:"Nepalese",54:"Pakistani",55:"Sri Lankan",56:"Thai",57:"Vietnamese"}
M23 = {4000:"Chinese",4001:"Hmong",4002:"Japanese",4003:"Korean",4004:"Mongolian",4005:"Taiwanese",4006:"Burmese",4007:"Cambodian",4008:"Filipino",4009:"Indonesian",4010:"Laotian",4011:"Malaysian",4012:"Mien",4013:"Thai",4014:"Vietnamese",4015:"Indian",4016:"Bangladeshi",4017:"Bhutanese",4018:"Nepalese",4019:"Pakistani",4020:"Sikh",4021:"Sri Lankan",4023:"Kazakh",4024:"Uzbek"}

def se(est, reps):
    return float(np.sqrt(4 / 80 * np.sum((np.asarray(reps) - est) ** 2)))

def wmed(v, w):
    o = np.argsort(v); v, w = v[o], w[o]; c = np.cumsum(w)
    return float(v[np.searchsorted(c, c[-1] / 2)])

def med_with_se(df):
    v = (df.WAGP * df.ADJINC / 1e6).values
    est = wmed(v, df.PWGTP.values.astype(float))
    return est, se(est, [wmed(v, df[r].values.astype(float)) for r in REP])

def load():
    if not os.path.exists(ZIP):
        print("Downloading", URL); urllib.request.urlretrieve(URL, ZIP)
    zf = zipfile.ZipFile(ZIP)
    asian, comp, emp_tot = [], [], np.zeros(81)
    for name in sorted(n for n in zf.namelist() if n.endswith(".csv")):
        for ch in pd.read_csv(zf.open(name), usecols=COLS, chunksize=500_000,
                              dtype={"SERIALNO": str, "OCCP": "float64", "RAC2P19": "float64", "RAC2P23": "float64"}):
            ch = ch[ch.ESR.isin([1, 2])]
            emp_tot += ch[["PWGTP"] + REP].sum().values
            is_comp = (ch.OCCP >= 1005) & (ch.OCCP <= 1108)
            ch = ch.assign(comp=is_comp)
            comp.append(ch[is_comp]); asian.append(ch[(ch.RAC1P == 6) & ~is_comp])
        print("read", name, flush=True)
    C = pd.concat(comp); A = pd.concat(asian + [C[C.RAC1P == 6]])
    return A, C, emp_tot

def stats(df):
    emp = df[["PWGTP"] + REP].sum().values.astype(float)
    cp = df[df.comp][["PWGTP"] + REP].sum().values.astype(float)
    sh = cp / emp
    out = dict(employed=int(round(emp[0])), computerWorkers=int(round(cp[0])), nEmployed=int(len(df)),
               computerShare=float(sh[0]), computerShareSE=se(sh[0], sh[1:]))
    ft = df[df.comp & (df.WKHP >= 35) & (df.WKWN >= 50) & (df.WAGP > 0)]
    out["nFTYR"] = int(len(ft))
    if len(ft) >= 30:
        out["medianWage"], out["medianWageSE"] = med_with_se(ft)
    return out

def main():
    A, C, emp_tot = load()
    res = {}
    cp = C[["PWGTP"] + REP].sum().values.astype(float); sh = cp / emp_tot
    ft = C[(C.WKHP >= 35) & (C.WKWN >= 50) & (C.WAGP > 0)]
    m, s = med_with_se(ft)
    res["All U.S."] = dict(employed=int(round(emp_tot[0])), computerWorkers=int(round(cp[0])), computerShare=float(sh[0]),
                           computerShareSE=se(sh[0], sh[1:]), medianWage=m, medianWageSE=s, nFTYR=int(len(ft)))
    res["Asian American, combined"] = stats(A)
    A = A.assign(grp=A.RAC2P19.map(M19).fillna(A.RAC2P23.map(M23)), year=A.SERIALNO.str[:4])
    for g, df in A[A.grp.notna()].groupby("grp"):
        res[g] = stats(df); res[g]["years"] = sorted(df.year.unique().tolist())
    json.dump(res, open("tech_jobs_results.json", "w"), indent=1)

    site = {}
    for k, v in res.items():
        one_year = v.get("years") == ["2023"]
        d = {"employed": v["employed"], "computerWorkers": v["computerWorkers"]}
        cv = v["computerShareSE"] / v["computerShare"]
        if not one_year and cv <= 0.30:
            d.update(share=round(v["computerShare"], 4), shareMoe=round(1.645 * v["computerShareSE"], 4), shareCaution=bool(cv > 0.15))
        if "medianWage" in v and v["nFTYR"] >= 50 and not one_year:
            d.update(pay=int(round(v["medianWage"], -2)), payMoe=int(round(1.645 * v["medianWageSE"], -2)),
                     payCaution=bool(v["medianWageSE"] / v["medianWage"] > 0.10))
        if one_year:
            d["note"] = "Only counted separately starting in 2023, so the five-year sample is too small"
        site[k] = d
    json.dump(site, open("tech_jobs_site.json", "w"), indent=1)
    for k, v in site.items(): print(k, v)

if __name__ == "__main__":
    main()
