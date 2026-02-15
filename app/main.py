"""
MBTI Tinder - FastAPI Backend
"""
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List
import uvicorn
import os

app = FastAPI(title="MBTI Tinder")

# Get the base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
templates_dir = os.path.join(BASE_DIR, "app", "templates")
static_dir = os.path.join(BASE_DIR, "app", "static")

templates = Jinja2Templates(directory=templates_dir)
app.mount("/static", StaticFiles(directory=static_dir), name="static")

# MBTI Questions
QUESTIONS = [
    {
        "id": 1,
        "question": "週末你最想做的事是？",
        "option_a": "和朋友出門聚會",
        "option_b": "在家安靜休息"
    },
    {
        "id": 2,
        "question": "當你第一次認識新朋友時，你通常會？",
        "option_a": "主動開啟對話",
        "option_b": "等對方先開口"
    },
    {
        "id": 3,
        "question": "在團體活動中，你通常扮演什麼角色？",
        "option_a": "帶動氣氛的領導者",
        "option_b": "觀察並支持的角色"
    },
    {
        "id": 4,
        "question": "你更容易被什麼事物吸引？",
        "option_a": "具體的事實和數據",
        "option_b": "創新的可能性"
    },
    {
        "id": 5,
        "question": "做決定時，你更重視？",
        "option_a": "邏輯和分析",
        "option_b": "價值觀和感受"
    },
    {
        "id": 6,
        "question": "你喜歡的生活方式是？",
        "option_a": "有計劃、有結構",
        "option_b": "彈性、隨興"
    },
    {
        "id": 7,
        "question": "面對壓力時，你通常會？",
        "option_a": "分析問題，找解決方案",
        "option_b": "找人傾訴"
    },
    {
        "id": 8,
        "question": "你更喜歡什麼樣的工作環境？",
        "option_a": "團隊合作",
        "option_b": "獨立完成"
    },
    {
        "id": 9,
        "question": "學習新東西時，你偏好的方式是？",
        "option_a": "動手做",
        "option_b": "先看說明書"
    },
    {
        "id": 10,
        "question": "你覺得自己是一個什麼樣的人？",
        "option_a": "務實派",
        "option_b": "理想派"
    }
]

# MBTI Results
MBTI_RESULTS = {
    "INTJ": {"name": "建築師", "desc": "善於分析、獨立思考的策略家。"},
    "INTP": {"name": "邏輯學家", "desc": "愛好真理的創新思想家。"},
    "ENTJ": {"name": "指揮官", "desc": "果斷有魄力的領導者。"},
    "ENTP": {"name": "辯論家", "desc": "聰明好奇的創意者。"},
    "INFJ": {"name": "提倡者", "desc": "理想主義且富有洞察力。"},
    "INFP": {"name": "調解者", "desc": "詩意善良的理想主義者。"},
    "ENFJ": {"name": "主人公", "desc": "富有魅力的領導者。"},
    "ENFP": {"name": "競選者", "desc": "熱情洋溢的創意者。"},
    "ISTJ": {"name": "物流師", "desc": "務實可靠的執行者。"},
    "ISFJ": {"name": "守衛者", "desc": "忠誠體貼的照顧者。"},
    "ESTJ": {"name": "總經理", "desc": "有效率的組織者。"},
    "ESFJ": {"name": "執政官", "desc": "熱情付出的給予者。"},
    "ISTP": {"name": "冒險家", "desc": "冷靜的實用主義者。"},
    "ISFP": {"name": "探險家", "desc": "藝術感的自由創作者。"},
    "ESTP": {"name": "企業家", "desc": "活力四射的行動派。"},
    "ESFP": {"name": "表演者", "desc": "充滿熱情的娛樂者。"}
}

class Answer(BaseModel):
    question_id: int
    choice: str  # "a" or "b"

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request}, media_type="text/html")

@app.get("/api/questions")
async def get_questions():
    return QUESTIONS

@app.post("/api/calculate")
async def calculate_mbti(answers: List[Answer]):
    # Count scores
    scores = {"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0}
    
    # Question to dimension mapping
    # Questions 1-3: E/I, 4-5: S/N, 6-7: T/F, 8-10: J/P
    dim_map = {
        1: "E", 2: "E", 3: "E",  # E/I
        4: "N", 5: "N",           # S/N (actually N)
        6: "P", 7: "T",           # P/T
        8: "I", 9: "S", 10: "N"  # Mix
    }
    
    for answer in answers:
        dim = dim_map.get(answer.question_id, "I")
        if answer.choice == "a":
            scores[dim] = scores.get(dim, 0) + 1
        else:
            opposite = "I" if dim == "E" else ("S" if dim == "N" else ("F" if dim == "T" else "J"))
            scores[opposite] = scores.get(opposite, 0) + 1
    
    # Determine MBTI
    mbti = ""
    mbti += "E" if scores.get("E", 0) > scores.get("I", 0) else "I"
    mbti += "S" if scores.get("S", 0) > scores.get("N", 0) else "N"
    mbti += "T" if scores.get("T", 0) > scores.get("F", 0) else "F"
    mbti += "J" if scores.get("J", 0) > scores.get("P", 0) else "P"
    
    result = MBTI_RESULTS.get(mbti, {"name": "未知", "desc": "測驗結果有誤，請重新測驗。"})
    
    return {
        "mbti": mbti,
        "name": result["name"],
        "description": result["desc"],
        "link": f"https://www.16personalities.com/{mbti.lower()}-personality"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8888)
