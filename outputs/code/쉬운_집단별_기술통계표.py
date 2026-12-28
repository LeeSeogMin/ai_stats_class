import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/프로그램_사전사후_쉬운버전.csv")
pre = [f"사전_Q{i}" for i in range(1, 6)]
post = [f"사후_Q{i}" for i in range(1, 6)]
print("무응답 9를 결측으로 바꾼 개수", int((df[pre + post] == 9).sum().sum()))
df[pre + post] = df[pre + post].replace(9, np.nan)
df["사전점수"] = df[pre].mean(axis=1)
df["사후점수"] = df[post].mean(axis=1)
df["오른점수"] = df["사후점수"] - df["사전점수"]
print("전체", len(df), "명", df["집단"].value_counts().to_dict())
print("사후 점수가 빈 사람", df.loc[df["사후점수"].isna(), "ID"].tolist())

변수 = ["연령", "사전점수", "사후점수", "오른점수", "출석회차", "만족도"]
for g in ["참여", "대기"]:
    d = df[df["집단"] == g]
    print(f"\n[{g}집단 {len(d)}명]")
    t = pd.DataFrame({v: {"응답 수": d[v].notna().sum(), "평균": d[v].mean(), "중앙값": d[v].median(),
                          "표준편차": d[v].std(), "최솟값": d[v].min(), "최댓값": d[v].max()} for v in 변수 if d[v].notna().any()}).T
    print(t.round(2).to_string())
    print("응답이 하나도 없어 뺀 변수:", [v for v in 변수 if d[v].isna().all()])
    s = d["성별"].value_counts()
    print("성별:", {k: f"{n}명 ({n / len(d) * 100:.1f}%)" for k, n in s.items()})

fig, ax = plt.subplots(figsize=(7, 5))
pos, data, labels = [], [], []
for i, g in enumerate(["참여", "대기"]):
    d = df[df["집단"] == g]
    for j, v in enumerate(["사전점수", "사후점수"]):
        x = d[v].dropna()
        pos.append(i * 3 + j)
        data.append(x)
        labels.append(f"{g} {v[:2]}\n(n={len(x)}명)")
bp = ax.boxplot(data, positions=pos, widths=0.6, patch_artist=True, showmeans=True)
for b, c in zip(bp["boxes"], ["#9ecae1", "#3182bd", "#fdae6b", "#e6550d"]):
    b.set_facecolor(c)
for p, x in zip(pos, data):
    ax.annotate(f"평균 {x.mean():.2f}", (p, 5.05), ha="center", fontsize=9)
    print(f"그래프 평균: 위치 {p} {x.mean():.3f}")
ax.set_xticks(pos)
ax.set_xticklabels(labels)
ax.set_ylim(1, 5.3)
ax.set_yticks([1, 2, 3, 4, 5])
ax.set_ylabel("디지털역량 점수 (다섯 문항 평균, 점)")
ax.set_title("집단별 사전·사후 디지털역량 점수 분포 (삼각형 = 평균)")
fig.tight_layout()
fig.savefig("outputs/results/쉬운_집단별_기술통계표.png", dpi=150)
print("그래프 저장 outputs/results/쉬운_집단별_기술통계표.png")
