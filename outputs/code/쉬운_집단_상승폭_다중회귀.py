import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor

df = pd.read_csv("data/프로그램_사전사후_쉬운버전.csv")
pre = [f"사전_Q{i}" for i in range(1, 6)]
post = [f"사후_Q{i}" for i in range(1, 6)]
print("무응답 9를 결측으로 바꾼 개수", int((df[pre + post] == 9).sum().sum()))
df[pre + post] = df[pre + post].replace(9, np.nan)
df["사전"] = df[pre].mean(axis=1)
df["사후"] = df[post].mean(axis=1)
df["오른점수"] = df["사후"] - df["사전"]

빠진 = df[df[post].isna().all(axis=1)]
print("전체", len(df), "명 / 사후 설문이 없어 뺀 사람", len(빠진), "명:", 빠진["ID"].tolist())
d = df.drop(빠진.index)
print("분석 인원", len(d), "명", d["집단"].value_counts().to_dict())
print(d.groupby("집단")[["연령", "사전", "사후", "오른점수"]].mean().round(3))
print("여성 비율", (d.groupby("집단")["성별"].apply(lambda s: (s == "여").mean()) * 100).round(1).to_dict())

f = "오른점수 ~ C(집단, Treatment('대기')) + 연령 + C(성별, Treatment('남')) + 사전"
m = smf.ols(f, data=d).fit()
ci = m.conf_int()
이름 = {"Intercept": "절편",
      "C(집단, Treatment('대기'))[T.참여]": "참여 (기준: 대기)",
      "C(성별, Treatment('남'))[T.여]": "여성 (기준: 남성)",
      "연령": "연령 (1세당)", "사전": "사전점수 (1점당)"}
print(f"표본 수 {int(m.nobs)}")
for v in m.params.index:
    print(f"{이름[v]}: 계수 {m.params[v]:.4f} 95% 신뢰구간 [{ci.loc[v, 0]:.4f}, {ci.loc[v, 1]:.4f}] p {m.pvalues[v]:.4g}")
print(f"R제곱 {m.rsquared:.4f}")
X = m.model.exog
for i, v in enumerate(m.params.index):
    if v != "Intercept":
        print(f"VIF {이름[v]}: {variance_inflation_factor(X, i):.2f}")

v = [x for x in m.params.index if x != "Intercept"]
fig, ax = plt.subplots(figsize=(7, 4))
y = np.arange(len(v))[::-1]
ax.errorbar(m.params[v], y, xerr=[m.params[v] - ci.loc[v, 0], ci.loc[v, 1] - m.params[v]],
            fmt="o", capsize=4, color="tab:blue")
for yi, x in zip(y, v):
    ax.annotate(f"{m.params[x]:+.3f}", (m.params[x], yi), textcoords="offset points", xytext=(0, 8), ha="center")
ax.axvline(0, color="gray", lw=0.8, ls="--")
ax.set_yticks(y)
ax.set_ylim(-0.5, len(v) - 0.3)
ax.set_yticklabels([이름[x] for x in v])
n = d["집단"].value_counts()
ax.set_title(f"점수 상승폭 다중회귀 계수와 95% 신뢰구간\n(참여 {n['참여']}명, 대기 {n['대기']}명, R² = {m.rsquared:.2f})")
ax.set_xlabel("상승폭 차이 (점)")
fig.tight_layout()
fig.savefig("outputs/results/쉬운_집단_상승폭_다중회귀.png", dpi=150)
print("그래프 저장 outputs/results/쉬운_집단_상승폭_다중회귀.png")
