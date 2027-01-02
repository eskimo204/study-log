import json
from pathlib import Path
import requests
import pandas as pd

API_URL = "https://db.ygoprodeck.com/api/v7/cardinfo.php"
RAW_JSON = Path("yugioh_raw.json")
OUT_CSV = Path("yugioh_cards.csv")

# 1. API에서 원본 JSON 받기 (이미 받아뒀으면 재호출 생략)
if not RAW_JSON.exists():
    print("YGOPRODeck API에서 카드 데이터 다운로드 중...")
    resp = requests.get(API_URL, timeout=30)
    resp.raise_for_status()
    RAW_JSON.write_text(resp.text, encoding="utf-8")
    print(f"원본 저장 완료: {RAW_JSON} ({RAW_JSON.stat().st_size / 1024 / 1024:.1f} MB)")
else:
    print(f"저장된 원본 파일 사용: {RAW_JSON}")

# 2. JSON 파싱 및 전처리 (필요한 컬럼만 깔끔하게 표로 변환)
data = json.loads(RAW_JSON.read_text(encoding="utf-8"))["data"]
rows = []
for card in data:
    ban = card.get("banlist_info") or {}
    rows.append({
        "id": card.get("id"),
        "name": card.get("name"),
        "type": card.get("type"),
        "frameType": card.get("frameType"),
        "race": card.get("race"),
        "attribute": card.get("attribute"),
        "level": card.get("level"),
        "atk": card.get("atk"),
        "def": card.get("def"),
        "archetype": card.get("archetype"),
        "ban_ocg": ban.get("ban_ocg"),
        "ban_tcg": ban.get("ban_tcg"),
        "desc": card.get("desc"),
    })

df = pd.DataFrame(rows)
df.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")
print(f"CSV 변환 완료: {OUT_CSV} (총 {len(df):,}장)\n")

# 3. 기초 EDA (탐색적 데이터 분석)
print("=== [1] 상위 카드 타입 Top 10 ===")
print(df["type"].value_counts().head(10).to_string())

print("\n=== [2] 몬스터 속성 분포 ===")
print(df["attribute"].dropna().value_counts().to_string())

print("\n=== [3] 카드 수 많은 테마(Archetype) Top 10 ===")
print(df["archetype"].dropna().value_counts().head(10).to_string())

print("\n=== [4] OCG 금제 현황 ===")
print(df["ban_ocg"].dropna().value_counts().to_string())

print("\n=== [5] 공격력(ATK) 최상위 카드 Top 5 ===")
top_atk = df.dropna(subset=["atk"]).sort_values("atk", ascending=False).head(5)
print(top_atk[["name", "type", "atk", "def"]].to_string(index=False))
