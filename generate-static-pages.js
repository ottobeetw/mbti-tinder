const fs = require('fs');
const path = require('path');

const mbtiTypes = {
    'INTJ': {
        title: '策略規劃者',
        titleEn: 'Strategic Planner',
        description: '你是過年聚會的幕後軍師。雖然不愛喧鬧，但總能理性分析親戚關係網絡，規劃最有效率的拜訪路線。你對傳統禮俗有獨到見解，喜歡思考「為什麼要這樣做」。'
    },
    'INTP': {
        title: '好奇觀察者',
        titleEn: 'Curious Observer',
        description: '你是聚會中的安靜觀察家。對長輩的故事充滿好奇，喜歡分析家族趣事背後的邏輯。雖然不太主動社交，但一旦聊到感興趣的話題，就能滔滔不絕。'
    },
    'ENTJ': {
        title: '家族活動組織者',
        titleEn: 'Family Organizer',
        description: '你是天生的聚會領導者。擅長協調大家的時間、安排活動流程，確保每個環節順利進行。你的果斷和效率讓長輩們都很放心。'
    },
    'ENTP': {
        title: '辯論發起者',
        titleEn: 'Debate Starter',
        description: '你是聚會的話題製造機。喜歡拋出新觀點挑戰傳統想法，把飯桌變成辯論場。雖然有時讓長輩傻眼，但總能帶來新鮮的思考角度。'
    },
    'INFJ': {
        title: '安靜諮詢師',
        titleEn: 'Quiet Counselor',
        description: '你是家族的心靈導師。善於傾聽每個人的心事，給予溫暖的建議。雖然不愛喧鬧，但總能深刻理解每個人的感受，是大家的情緒避風港。'
    },
    'INFP': {
        title: '夢幻故事家',
        titleEn: 'Dreamy Storyteller',
        description: '你是聚會的浪漫靈魂。對家族故事充滿想像，喜歡從平凡互動中看見深層意義。你可能躲在角落寫詩或畫畫，用獨特視角記錄過年回憶。'
    },
    'ENFJ': {
        title: '和諧主人',
        titleEn: 'Harmonious Host',
        description: '你是聚會的氛圍製造者。擅長照顧每個人的感受，讓所有人都感到被重視。你的熱情和同理心是家族和諧的關鍵。'
    },
    'ENFP': {
        title: '社交蝴蝶',
        titleEn: 'Social Butterfly',
        description: '你是過年的快樂泉源！充滿活力和創意，總能讓聚會變得有趣。從小孩到長輩都喜歡你，因為你能讓每個人都開心起來。'
    },
    'ISTJ': {
        title: '傳統守護者',
        titleEn: 'Traditional Guardian',
        description: '你是家族傳統的守護者。重視禮節、準時、規矩，確保過年習俗一個不漏。你的可靠和認真讓長輩們都很安心。'
    },
    'ISFJ': {
        title: '貼心照顧者',
        titleEn: 'Caring Host',
        description: '你是最貼心的家族成員。默默記得每個人的喜好，準備貼心的禮物和食物。雖然低調，但你的細心讓每個人都感到溫暖。'
    },
    'ESTJ': {
        title: '高效協調者',
        titleEn: 'Efficient Coordinator',
        description: '你是聚會的實務執行者。擅長分配工作、掌控時間，確保一切按計畫進行。你的效率和責任感是家族活動的支柱。'
    },
    'ESFJ': {
        title: '關懷連結者',
        titleEn: 'Caring Connector',
        description: '你是家族的情感中心。熱心照顧每個人，維繫親戚間的關係。你的熱情和關懷讓每個人都感到被愛。'
    },
    'ISTP': {
        title: '問題解決者',
        titleEn: 'Problem Solver',
        description: '你是聚會的實用幫手。當電器壞了、東西組裝不起來，你總能冷靜搞定。雖然不多話，但關鍵時刻最可靠。'
    },
    'ISFP': {
        title: '藝術裝飾師',
        titleEn: 'Artistic Decorator',
        description: '你是聚會的美感創造者。喜歡用鮮花、擺飾讓環境更美，或用美食和音樂營造氛圍。你的藝術天份讓過年更有質感。'
    },
    'ESTP': {
        title: '遊戲主持人',
        titleEn: 'Game Master',
        description: '你是聚會的活力引擎！擅長帶動氣氛，提議各種好玩的活動。你的行動力和幽默感讓過年永遠不無聊。'
    },
    'ESFP': {
        title: '表演者',
        titleEn: 'Entertainer',
        description: '你是聚會的焦點明星！愛表演、愛搞笑，總能逗大家開心。你的熱情和表現力讓過年充滿歡笑和回憶。'
    }
};

function generateHTML(type, data) {
    return `<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>我的 MBTI 人格是 ${type} - ${data.title}</title>
    
    <meta property="og:title" content="我的 MBTI 人格是 ${type} - ${data.title}">
    <meta property="og:description" content="${data.description}">
    <meta property="og:image" content="https://mbti-cny-quiz.vercel.app/images/${type.toLowerCase()}-share.png">
    <meta property="og:url" content="https://mbti-cny-quiz.vercel.app/result/${type}.html">
    <meta property="og:type" content="website">
    <meta name="twitter:card" content="summary_large_image">
    
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://font.emtech.cc/css/NotoSansTC">
    <link rel="stylesheet" href="https://font.emtech.cc/css/jfOpenHuninn">
    
    <style>
        body { 
            font-family: 'Noto Sans TC', sans-serif; 
            background-color: #faf8f5; 
            color: #292524; 
        }
        h1, h2, h3 { 
            font-family: 'jf open 粉圓', 'Noto Sans TC', sans-serif; 
        }
        .btn-primary { 
            background-color: #ca8a04; 
            color: #faf8f5; 
        }
        .btn-primary:hover { 
            background-color: #a16207; 
        }
    </style>
</head>
<body class="min-h-screen py-8 px-4">
    <div class="max-w-3xl mx-auto text-center">
        <h1 class="text-3xl font-bold mb-2">你的人格是...</h1>
        <h2 class="text-5xl font-bold mb-6" style="color: #ca8a04;">${type}</h2>
        
        <div class="bg-white rounded-lg p-8 shadow-sm border border-gray-200 mb-6">
            <img src="/images/${type.toLowerCase()}-share.png" alt="${type}" class="mx-auto mb-6 max-w-md w-full rounded-lg">
            <h3 class="text-2xl font-bold mb-6">${data.title}</h3>
            <p class="text-lg leading-relaxed text-left">${data.description}</p>
        </div>

        <div class="flex flex-col gap-4">
            <button onclick="share()" class="bg-green-600 hover:bg-green-700 text-white px-8 py-3 rounded-lg text-lg font-bold">
                📤 分享結果
            </button>
            <a href="/" class="btn-primary px-8 py-3 rounded-lg text-lg font-bold inline-block">
                重新測驗
            </a>
        </div>
        
        <!-- Footer -->
        <footer class="mt-16 pt-8 pb-12 border-t border-gray-300 text-sm text-gray-600">
            <div class="max-w-3xl mx-auto px-4">
                <p class="mb-4 text-base font-bold" style="color: #ca8a04;">⚠️ 免責聲明</p>
                <p class="mb-4">
                    本測驗為<strong>娛樂性質</strong>，結果僅供參考。<br>
                    MBTI 人格測驗需要經過<strong>專業培訓的施測者</strong>及標準化量表才能獲得準確結果。<br>
                    如需專業人格分析，請尋求合格心理諮詢師協助。
                </p>
                <p class="text-xs opacity-75">
                    本工具使用 Alpine.js + TailwindCSS 構建 | 設計風格參考 
                    <a href="https://retrolyze.3mi.tw/" target="_blank" class="underline hover:text-amber-600">Retrolyze</a>
                </p>
                <p class="text-xs opacity-75 mt-2">
                    © 2026 MBTI 過年人格測驗 | 僅供娛樂 | 非官方 MBTI 認證工具
                </p>
            </div>
        </footer>
    </div>

    <script>
        function share() {
            const shareData = {
                title: '我的 MBTI 人格是 ${type} - ${data.title}',
                text: '我的 MBTI 人格是 ${type} - ${data.title}！你也來測測看～',
                url: window.location.href
            };
            if (navigator.share) {
                navigator.share(shareData).catch(err => console.log('分享失敗:', err));
            } else {
                navigator.clipboard.writeText(window.location.href).then(() => alert('連結已複製！'));
            }
        }
    </script>
</body>
</html>`;
}

// 生成所有类型的 HTML 文件
const resultDir = path.join(__dirname, 'result');
if (!fs.existsSync(resultDir)) {
    fs.mkdirSync(resultDir);
}

Object.keys(mbtiTypes).forEach(type => {
    const html = generateHTML(type, mbtiTypes[type]);
    const filePath = path.join(resultDir, `${type}.html`);
    fs.writeFileSync(filePath, html, 'utf8');
    console.log(`✓ 生成 ${type}.html`);
});

console.log('\n✨ 所有 16 個靜態頁面已生成完成！');
