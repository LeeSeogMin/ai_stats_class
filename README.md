# 「AI를 활용한 통계」 특강 실습 자료

이 저장소는 「AI를 활용한 통계」 특강(2026년 12월 22일, 23일) 수강생용 실습 자료입니다. 설치 순서는 메일로 받은 「설치가이드」를 따릅니다.

## 클론 명령

설치가이드 4단계에서 쓰는 명령입니다. 명령 칸 오른쪽 위의 **복사 버튼**(네모 두 개가 겹친 아이콘)을 눌러 복사한 뒤 붙여 넣습니다. 설치가이드 PDF에서 복사하면 띄어쓰기가 다른 문자로 바뀌어 오류가 날 수 있으므로 이 페이지에서 복사합니다.

Windows (PowerShell에 붙여 넣기)

```powershell
git clone https://github.com/LeeSeogMin/ai_stats_class.git C:\ai_stats
```

macOS (터미널에 붙여 넣기)

```bash
git clone https://github.com/LeeSeogMin/ai_stats_class.git ~/ai_stats
```

## 설치 스크립트 실행 명령 (설치가이드 5단계)

Windows는 `C:\ai_stats\setup\install_windows.cmd`를 더블클릭합니다. macOS는 터미널에 아래 명령을 붙여 넣습니다.

```bash
bash ~/ai_stats/setup/setup_mac.sh
```

## 이미 클론한 뒤 자료가 바뀌었을 때

자료가 바뀌었다는 안내를 받으면, 아래 명령으로 바뀐 부분만 받습니다.

Windows (PowerShell)

```powershell
cd C:\ai_stats; git pull
```

macOS (터미널)

```bash
cd ~/ai_stats && git pull
```

`error: Your local changes ... would be overwritten`이 나오면 내가 고친 파일이 새로 바뀐 자료와 겹친 것입니다. 그 화면을 캡처해 수업 때 조교에게 보여 줍니다.

## 폴더 안내

`시작하기.md`를 엽니다.

문의: 담당교수 이석민 (newmind68@hs.ac.kr)
