#!/usr/bin/env python3
import os
import subprocess
import time

# 16 種 MBTI 類型及其中文標題
mbti_types = [
    ("INTJ", "策略規劃者"),
    ("INTP", "好奇觀察者"),
    ("ENTJ", "家族活動組織者"),
    ("ENTP", "辯論發起者"),
    ("INFJ", "安靜諮詢師"),
    ("INFP", "夢幻故事家"),
    ("ENFJ", "和諧主人"),
    ("ENFP", "社交蝴蝶"),
    ("ISTJ", "傳統守護者"),
    ("ISFJ", "貼心照顧者"),
    ("ESTJ", "高效協調者"),
    ("ESFJ", "關懷連結者"),
    ("ISTP", "問題解決者"),
    ("ISFP", "藝術裝飾師"),
    ("ESTP", "遊戲主持人"),
    ("ESFP", "表演者"),
]

output_dir = os.path.expanduser("~/otta.workspace/mbti-cny-quiz/images")
os.makedirs(output_dir, exist_ok=True)

for mbti_code, chinese_title in mbti_types:
    print(f"\n生成 {mbti_code} - {chinese_title}...")
    
    # 構建 prompt，只包含 MBTI 類型和中文標題
    prompt = f"""Cute anime-style character illustration for Chinese New Year celebration. 
The character represents the {mbti_code} personality type.
Display prominently on the image: "{mbti_code}" and "{chinese_title}" (Chinese text only).
Horizontal 16:9 format, 1920x1080.
Features: Adorable kawaii anime character with big expressive eyes, festive Chinese New Year decorations (red lanterns, firecrackers, gold coins, plum blossoms, lucky red envelopes), warm festive colors (red, gold, pink), cheerful and welcoming atmosphere.
Style: Clean digital anime art, soft lighting, professional illustration quality.
Important: NO English subtitle beyond the MBTI code. Display "{mbti_code}" and "{chinese_title}" text clearly on the image."""
    
    filename = f"{mbti_code.lower()}-share.png"
    output_path = os.path.join(output_dir, filename)
    
    # 使用 OpenClaw 的 llm 命令生成圖片
    cmd = [
        "openclaw", "llm",
        "--model", "nano-banana-pro",
        "--image-size", "1920x1080",
        "--output", output_path,
        prompt
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.returncode == 0:
            print(f"✓ {mbti_code} 生成成功")
        else:
            print(f"✗ {mbti_code} 生成失敗: {result.stderr}")
    except subprocess.TimeoutExpired:
        print(f"✗ {mbti_code} 生成超時")
    except Exception as e:
        print(f"✗ {mbti_code} 生成錯誤: {e}")
    
    # 避免 API 限流
    time.sleep(2)

print("\n所有圖片生成完成！")
