import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf

df = pd.read_csv("data/프로그램_사전사후_쉬운버전.csv")
pre = [f"사전_Q{i}" for i in range(1, 6)]
post = [f"사후_Q{i}" for i in range(1, 6)]
print("무응답 9를 결측으로 바꾼 개수", int((df[pre + post] == 9).sum().sum()))
df[pre + post] = df[pre + post].replace(9, np.nan)
df["사전"] = df[pre].mean(axis=1)
df["사후"] = df[post].mean(axis=1)
df["오른점수"] = df["사후"] - df["사전"]

p = df[df["집단"] == "참여"]
빠진 = p[p[post].isna().all(axis=1)]
print("참여자", len(p), "명 / 사후 설문이 없어 뺀 사람", len(빠진), "명:", 빠진["ID"].tolist())
d = p.drop(빠진.index)
print("분석 인원", len(d), "명, 출석 범위", d["출석회차"].min(), "~", d["출석회차"].max(), "회")

m = smf.ols("오른점수 ~ 출석회차", data=d).fit()
ci = m.conf_int()
print(f"표본 수 {int(m.nobs)}")
for v in ["Intercept", "출석회차"]:
    print(f"{v}: 계수 {m.params[v]:.4f} 95% 신뢰구간 [{ci.loc[v, 0]:.4f}, {ci.loc[v, 1]:.4f}] p {m.pvalues[v]:.4g}")
print(f"R제곱 {m.rsquared:.4f}")
for k in range(int(d["출석회차"].min()), int(d["출석회차"].max()) + 1):
    print(f"출석 {k}회 예측 상승폭 {m.params['Intercept'] + m.params['출석회차'] * k:+.3f}점")

rng = np.random.default_rng(0)
x = d["출석회차"] + rng.uniform(-0.12, 0.12, len(d))  # 같은 점이 겹치지 않게 옆으로 조금 흩뿌림
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(x, d["오른점수"], alpha=0.7, label=f"참여자 (n={len(d)}명)")
grid = pd.DataFrame({"출석회차": np.linspace(d["출석회차"].min(), d["출석회차"].max(), 50)})
pr = m.get_prediction(grid).summary_frame()
ax.plot(grid["출석회차"], pr["mean"], color="crimson",
        label=f"회귀선: 상승폭 = {m.params['Intercept']:.2f} + {m.params['출석회차']:.2f} × 출석")
ax.fill_between(grid["출석회차"], pr["mean_ci_lower"], pr["mean_ci_upper"], color="crimson", alpha=0.15, label="95% 신뢰구간")
ax.axhline(0, color="gray", lw=0.8, ls="--")
ax.set_title(f"출석 횟수와 디지털역량 상승폭 (참여자 {len(d)}명, R² = {m.rsquared:.2f})")
ax.set_xlabel("출석 횟수 (회)")
ax.set_ylabel("상승폭: 사후 평균 - 사전 평균 (점)")
ax.legend(loc="upper left")
fig.tight_layout()
fig.savefig("outputs/results/쉬운_출석_상승폭_회귀.png", dpi=150)
print("그래프 저장 outputs/results/쉬운_출석_상승폭_회귀.png")
