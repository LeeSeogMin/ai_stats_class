import pandas as pd
from scipy import stats

df = pd.read_csv("data/프로그램_사전사후_쉬운버전.csv")
pre = [f"사전_Q{i}" for i in range(1, 6)]
post = [f"사후_Q{i}" for i in range(1, 6)]
df["사전"] = df[pre].mean(axis=1)
df["사후"] = df[post].mean(axis=1)
df["오른점수"] = df["사후"] - df["사전"]
d = df.dropna(subset=post)  # 사후 설문을 안 한 2명 제외
print("분석 인원", len(d), d["집단"].value_counts().to_dict())
p, w = d[d["집단"] == "참여"], d[d["집단"] == "대기"]
for v in ["연령", "사전", "사후", "오른점수"]:
    t = stats.ttest_ind(p[v], w[v], equal_var=False)
    print(f"{v}: 참여 {p[v].mean():.2f}(sd {p[v].std():.2f}) 대기 {w[v].mean():.2f}(sd {w[v].std():.2f}) 차이 {p[v].mean()-w[v].mean():+.2f} p {t.pvalue:.4g}")
ct = pd.crosstab(d["집단"], d["성별"])
print(ct)
chi = stats.chi2_contingency(ct)
print(f"여성 비율: 참여 {(p['성별']=='여').mean()*100:.1f}% 대기 {(w['성별']=='여').mean()*100:.1f}% 카이제곱 p {chi.pvalue:.4g}")
print("연령 범위: 참여", p["연령"].min(), "~", p["연령"].max(), " 대기", w["연령"].min(), "~", w["연령"].max())
