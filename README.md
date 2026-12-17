# 과일가게 봇

디스코드 커뮤니티 운영을 자동화하는 봇입니다. **Python / [discord.py](https://github.com/Rapptz/discord.py)** 로 작성했고, `cogs` 기반 모듈 구조로 채팅·보이스 활동량 집계, 출퇴근 기록, 부서별 실적 보고, 포인트·역할·경고·초대·이벤트 관리를 처리합니다.

- 진입점: `main.py`
- 모듈: `cogs/` 21개 (활성) + `cogs/disabled/` 15개 (운영 중 일시 비활성화)
- 데이터: 모듈별 JSON 로그를 `Log_Dir` 아래에 날짜 단위로 적재

---

## 주요 기능

| 구분 | 내용 |
| --- | --- |
| 활동량 집계 | `tasks.loop` 로 채팅·보이스 활동을 주기적으로 수집해 멤버별 점수로 누적 |
| 부서별 실적 보고 | 매일 정해진 시각에 부서(역할)별 집계 결과를 해당 부서의 실적 채널로 전송 |
| 출퇴근 관리 | 출근/퇴근 기록과 누적 근무 시간 계산, 출근 확인·삭제, 이벤트 전용 타이머 |
| 포인트 | 지급/사용 내역 관리와 기록 채널 로그 |
| 역할 관리 | 역할 지급/회수, 역할 선택권, 개인 역할 등록·정리, 리액션 역할 |
| 경고 | 경고 부여/차감과 누적 관리 |
| 초대·멘션 | 초대 로그·역할 멘션 기록을 집계해 주간 실적 보고 |
| 이벤트 | 이벤트 참가자 역할 일괄 지급/회수, 이벤트 진행 타이머 |
| 운영 | 멤버 수 카운터 갱신, 입장/퇴장 안내, 신규 멤버 인증(안내) 처리 |

### 모듈

| 모듈 | 설명 |
| --- | --- |
| `Chat` | 1분 주기로 채팅 참여자에게 경험치 부여, 매일 부서별 채팅 실적 보고 |
| `Voice` | 5분 주기로 음성 채널 체류 인원 집계, 매일 부서별 보이스 실적 보고 |
| `Commute` | 출근/퇴근 기록, 누적 근무 시간 계산, 출근 확인·삭제, 실적 보고 |
| `EventCommute` | 이벤트 전용 타이머(시작/종료/초기화)와 참가자 시간·순위 확인 |
| `TaskCheck` | 부서별 실적 조회 |
| `Point` | 포인트 지급/사용, 기록 채널 로그 |
| `RoleConfig` | 역할 지급/회수, 역할 선택권 지급/제거, 블랙리스트 역할 관리 |
| `PersonalRoleConfig` | 개인 역할 등록·정리·조회 및 이름 수정 |
| `ReactionRoles` | 이모지 리액션으로 역할 지급/회수 |
| `Warning` | 경고 부여/차감과 누적 관리 |
| `Invites` | 초대 로그 채널을 읽어 초대자별 집계, 주간 초대 실적 보고 |
| `MentionLog` | 역할 멘션 기록 수집·알림 및 부서별 실적 보고 |
| `Event` | 이벤트 참가자 역할 일괄 지급/회수 |
| `Information` | 신규 멤버 안내(인증) 처리 — 닉네임 규칙 검사, 역할 지급, 처리 기록 |
| `MemberInOut` | 입장/퇴장 안내 메시지, 미인증 역할 처리 |
| `ChangeNickname` | 닉네임 규칙 검사와 역할별 변경 쿨타임 |
| `ChangeTitle` | 칭호 변경 채널에서 입력을 받아 닉네임의 칭호 부분 교체 |
| `Counter` | 10분 주기로 전체/유저/봇/보이스 인원 수를 채널 이름으로 갱신 |
| `AutoMention` | 정해진 시각(08시·20시)에 공지 채널로 멘션 안내 전송 |
| `SponsorshipRecord` | 후원 입금/출금 기록과 후원 순위 확인 |
| `Sample` | 새 모듈 작성을 위한 템플릿 |

---

## 프로젝트 구조

```
.
├── main.py                  # 진입점: cogs 자동 로드, 관리자용 load/unload/reload
├── config.example.py        # 설정 예시 (config.py 로 복사해서 사용)
├── requirements.txt
└── cogs/
    ├── Chat.py  Voice.py  Commute.py  ...   # 활성 모듈 21개
    └── disabled/                            # 일시 비활성화해 둔 모듈 15개
```

`main.py` 는 `cogs/` 바로 아래의 `*.py` 만 자동으로 로드합니다. `cogs/disabled/` 는 하위 폴더라 자동 로드 대상이 아니며, 운영 중 필요에 따라 비활성화해 둔 모듈을 모아 두는 자리입니다. 관리자는 봇에서 아래 명령으로 모듈을 실행 중에 올리고 내릴 수 있습니다.

```
?&load   <모듈이름>
?&unload <모듈이름>
?&reload <모듈이름>
```

여러 모듈을 공백으로 구분해 한 번에 지정할 수 있습니다.

---

## 실행 방법

```bash
# 1) 의존성 설치
python -m pip install -r requirements.txt

# 2) 설정 파일 준비
cp config.example.py config.py

# 3) config.py 를 열어 값 채우기
#    Test_TOKEN        : 디스코드 봇 토큰
#    Guild_ID          : 운영할 서버 ID
#    Admin_ID          : 관리자 역할 ID (load/unload/reload 권한)
#    Log_Dir           : 로그 저장 경로
#    task_check_table  : { 부서 역할 ID : 실적 보고 채널 ID }

# 4) 실행
python main.py
```

Python 3.9 이상을 기준으로 작성했습니다. 봇 토큰은 [Discord Developer Portal](https://discord.com/developers/applications) 에서 발급하고, 서버에 초대할 때 멤버·메시지·역할 관련 인텐트와 권한이 필요합니다.

---

## 데이터 저장

집계 결과는 데이터베이스 없이 JSON 파일로 저장합니다. `Log_Dir` 아래에 모듈별 폴더가 생기고, 날짜별 파일(`YYYY_MM_DD.json`)에 `{ 멤버 ID: 값 }` 형태로 누적됩니다.

```
Logs/
├── Chat/        2026_12_17.json
├── Voice/       2026_12_17.json
├── Commute/     ...
├── Invites/
├── Mention/
├── Information/
├── Point/
└── Role/
```

매일 정해진 시각에 하루치(전일 기준) 집계를 읽어 부서별 실적 채널로 보고합니다. `Logs/` 와 `Data/` 는 저장소에 포함되지 않습니다.

---

## 설정과 보안

- 실제 봇 토큰과 서버·역할·채널 ID 는 `config.py` 에만 두고, 저장소에는 `config.example.py` 만 올립니다. `config.py`, `.env`, `Logs/`, `Data/`, `__pycache__/`, `*.pyc` 는 `.gitignore` 로 제외되어 있습니다.
- 각 모듈은 운영 중인 서버의 역할·채널 ID 를 기준으로 동작하므로, 다른 서버에서 그대로 사용하려면 모듈 안의 ID 상수와 `config.py` 를 해당 서버에 맞게 수정해야 합니다.
- 토큰이 한 번이라도 외부에 노출되었다면 Developer Portal 에서 즉시 재발급(reset)하는 것을 권장합니다.
