import json
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

RAW_JSON = Path("yugioh_raw.json")
db_url = (
    f"postgresql+psycopg2://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}"
    f"@{os.getenv('POSTGRES_HOST')}:{os.getenv('POSTGRES_PORT')}/{os.getenv('POSTGRES_DB')}"
)
engine = create_engine(db_url)

data = json.loads(RAW_JSON.read_text(encoding="utf-8"))["data"]

cards_rows = []
monsters_rows = []
st_rows = []

for c in data:
    ft = c.get("frameType", "")
    name = c.get("name", "")

    # 분석 제외: 스킬, 토큰, 스탯 전체 결측 이상치
    if ft in ("skill", "token") or name == "Ilios the Black Sun Dragon":
        continue

    cid = c.get("id")
    t = c.get("type", "")
    ban = c.get("banlist_info") or {}
    desc = c.get("desc") or ""
    images = c.get("card_images") or []
    image_url = images[0].get("image_url") if images else None

    is_spell = ft == "spell"
    is_trap = ft == "trap"
    is_mon = not (is_spell or is_trap)
    card_group = "Spell" if is_spell else ("Trap" if is_trap else "Monster")

    cards_rows.append({
        "id": cid,
        "name": name,
        "card_group": card_group,
        "frame_type": ft,
        "type": t,
        "archetype": c.get("archetype"),
        "ban_ocg": ban.get("ban_ocg"),
        "ban_tcg": ban.get("ban_tcg"),
        "is_ban_ocg": int(ban.get("ban_ocg") is not None),
        "desc": desc,
        "desc_len": len(desc),
        "image_url": image_url,
    })

    if is_mon:
        is_xyz = "xyz" in ft
        is_link = ft == "link"
        raw_lv = c.get("level")

        monsters_rows.append({
            "id": cid,
            "attribute": c.get("attribute"),
            "monster_race": c.get("race"),
            "level": raw_lv if (not is_xyz and not is_link) else None,
            "rank": raw_lv if is_xyz else None,
            "linkval": c.get("linkval") if is_link else None,
            "scale": c.get("scale"),
            "atk": c.get("atk"),
            "def": c.get("def") if not is_link else None,
            "is_tuner": int("Tuner" in t),
            "is_pendulum": int("Pendulum" in t),
        })
    else:
        st_rows.append({
            "id": cid,
            "spell_trap_type": c.get("race"),
        })

df_cards = pd.DataFrame(cards_rows)
df_monsters = pd.DataFrame(monsters_rows)
df_st = pd.DataFrame(st_rows)

# 재실행해도 중복이 생기지 않도록 기존 테이블 정리 후 적재
with engine.begin() as conn:
    conn.execute(text("DROP TABLE IF EXISTS monsters, spells_traps, cards;"))

df_cards.to_sql("cards", engine, index=False)
df_monsters.to_sql("monsters", engine, index=False)
df_st.to_sql("spells_traps", engine, index=False)

# PK / FK 제약조건 추가 (DataGrip ERD 확인용)
with engine.begin() as conn:
    conn.execute(text("ALTER TABLE cards ADD PRIMARY KEY (id);"))
    conn.execute(text("ALTER TABLE monsters ADD PRIMARY KEY (id), ADD FOREIGN KEY (id) REFERENCES cards(id);"))
    conn.execute(text("ALTER TABLE spells_traps ADD PRIMARY KEY (id), ADD FOREIGN KEY (id) REFERENCES cards(id);"))

print(f"적재 완료! cards={len(df_cards):,}, monsters={len(df_monsters):,}, spells_traps={len(df_st):,}")
