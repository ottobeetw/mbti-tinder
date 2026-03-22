#!/usr/bin/env python3
import os
import json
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

# 使用 curl 調用 OpenClaw Gateway API
gateway_url = "http://localhost:19000/api/inference"

for mbti_code, chinese_title in mbti_types:
    print(f"\n生成 {mbti_code} - {chinese_title}...")
    
    # 構建 prompt
    prompt = f"""Create a cute anime-style character illustration for Chinese New Year.
Horizontal 16:9 format, 1920x1080 resolution.

Text to display on image:
- Large clear text: "{mbti_code}"
- Below it: "{chinese_title}"

Character: Adorable kawaii anime style with big expressive eyes, warm smile
Decorations: Red lanterns, firecrackers, gold coins, plum blossoms, red envelopes
Colors: Festive red, gold, pink, warm tones
Style: Professional digital anime art, soft lighting

IMPORTANT: Only show "{mbti_code}" and "{chinese_title}" on the image. No other English text."""
    
    filename = f"{mbti_code.lower()}-share.png"
    output_path = os.path.join(output_dir, filename)
    
    # 構建 API 請求
    payload = {
        "model": "nano-banana-pro",
        "prompt": prompt,
        "size": "1920x1080",
        "response_format": "url"
    }
    
    # 使用 curl 調用 API
    cmd = f"""curl -s -X POST {gateway_url} \
        -H "Content-Type: application/json" \
        -d '{json.dumps(payload)}' \
        > /tmp/image_response_{mbti_code.lower()}.json"""
    
    try:
        # 執行請求
        os.system(cmd)
        
        # 讀取響應
        with open(f"/tmp/image_response_{mbti_code.lower()}.json", "r") as f:
            response = json.load(f)
        
        # 下載圖片
        if "data" in response and len(response["data"]) > 0:
            image_url = response["data"][0]["url"]
            download_cmd = f"curl -s -o {output_path} {image_url}"
            os.system(download_cmd)
            print(f"✓ {mbti_code} 生成成功")
        else:
            print(f"✗ {mbti_code} 生成失敗: {response.get('error', 'Unknown error')}")
    
    except Exception as e:
        print(f"✗ {mbti_code} 生成錯誤: {e}")
    
    # 避免 API 限流
    time.sleep(3)

print("\n所有圖片生成完成！")
print("開始壓縮圖片...")

# 壓縮圖片
for mbti_code, _ in mbti_types:
    filename = f"{mbti_code.lower()}-share.png"
    filepath = os.path.join(output_dir, filename)
    if os.path.exists(filepath):
        os.system(f"pngquant --quality=65-80 --force --output {filepath} {filepath}")

print("圖片壓縮完成！")
