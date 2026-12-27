import pandas as pd
from scipy import stats

df = pd.read_csv("data/프로그램_사전사후_쉬운버전.csv")
pre = [f"사전_Q{i}" for i in range(1, 6)]
post = [f"사후_Q{i}" for i in range(1, 6)]
df["사전"] = df[pre].mean(axis=1)
df["사후"] = df[post].mean(axis=1)
df["오른점수"] = df["사후"] - df["사전"]

# 4.2 대기자 대응표본 t검정
w = df[df["집단"] == "대기"].dropna(subset=post)
print("대기자 전체", (df["집단"] == "대기").sum(), "분석", len(w))
t = stats.ttest_rel(w["사후"], w["사전"])
d = w["오른점수"]
ci = stats.t.interval(0.95, len(d) - 1, loc=d.mean(), scale=stats.sem(d))
print(f"사전 {w['사전'].mean():.2f} 사후 {w['사후'].mean():.2f} 변화 {d.mean():+.2f} CI {ci[0]:+.2f} ~ {ci[1]:+.2f} p {t.pvalue:.4g}")
print("오른", (d > 0).sum(), "그대로", (d == 0).sum(), "내린", (d < 0).sum())

# 4.3 참여자 만족도와 오른 점수
p = df[df["집단"] == "참여"].dropna(subset=post + ["만족도"])
print("참여 분석", len(p))
r = stats.pearsonr(p["만족도"], p["오른점수"])
print(f"전반 만족도 r {r.statistic:.2f} p {r.pvalue:.4g}")
print("만족도 분포", p["만족도"].value_counts().sort_index().to_dict())
