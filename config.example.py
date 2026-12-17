"""
config.example.py

이 파일을 같은 위치에 config.py 로 복사한 뒤 값을 채워 넣으세요.

    cp config.example.py config.py

config.py 에는 실제 봇 토큰과 서버/역할/채널 ID 가 들어가므로 저장소에
커밋하면 안 됩니다. (.gitignore 에 포함되어 있습니다)
"""

import discord
from discord.ext import commands

# ---------------------------------------------------------------------------
# 디스코드 봇 토큰
# https://discord.com/developers/applications 에서 봇을 만들고 발급받습니다.
# ---------------------------------------------------------------------------
Test_TOKEN = "YOUR_DISCORD_BOT_TOKEN"

# ---------------------------------------------------------------------------
# 기본 설정
# ---------------------------------------------------------------------------
Guild_ID = 0          # 운영할 디스코드 서버(길드)의 ID
Admin_ID = 0          # 관리자 역할 ID (main.py 의 load / unload / reload 권한)

# 모듈별 JSON 로그가 저장되는 루트 경로입니다.
# Chat / Voice / Commute / Invites / Information / Point / Mention / Role 등의
# 하위 폴더가 이 아래에 생성됩니다.
Log_Dir = "./Logs"

# ---------------------------------------------------------------------------
# 실적 체크 테이블
#   { 부서 역할 ID : 실적 보고를 받을 채널 ID }
# 부서별 채팅/보이스 집계 결과를 이 표를 기준으로 각 채널에 보냅니다.
# ---------------------------------------------------------------------------
task_check_table = {
    # 0: 0,
}

# ---------------------------------------------------------------------------
# 공통 헬퍼
# ---------------------------------------------------------------------------
def is_guild_owner():
    async def predicate(ctx):
        return ctx.author.id == ctx.guild.owner_id
    return commands.check(predicate)


def nickname_check(word):
    """닉네임 규칙 검사: 공백 제외 2~8자의 한글만 허용합니다."""
    if len(word) > 8:
        return False
    word = word.replace(" ", "")
    if len(word) < 2:
        return False
    for char in word:
        if not ('가' <= char <= '힣'):
            return False
    return True
