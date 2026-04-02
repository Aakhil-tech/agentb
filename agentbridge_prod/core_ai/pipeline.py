from core_ai.dao import DAO
from core_ai.parser import parse_to_dao
from core_ai.anomaly import check_anomalies
from core_ai.compliance import map_compliance
from core_ai.ai_analyser import analyze   # New import
from typing import Any, Dict
import os


def process(raw_log: Dict[str, Any]) -> DAO:
    # Step 1: Parse
    dao = parse_to_dao(raw_log)

    # Step 2: Anomaly check
    dao = check_anomalies(dao)

    # Step 3: Compliance mapping
    dao = map_compliance(dao)

    # Step 4: Advanced AI Analysis (Groq first → Anthropic fallback)
    groq_key = os.environ.get("GROQ_API_KEY")
    if groq_key:
        dao = analyze(dao, groq_key)

    return dao