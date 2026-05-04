import os
import re
import math
from pypdf import PdfReader
from collections import defaultdict

# 設定目錄
BASE_DIR = r"c:\Users\User\OneDrive\Desktop\備考\考試科目"
SUBJECTS = ["程式設計", "綜合科目", "邏輯推理"]
OUTPUT_DIR = r"c:\Users\User\OneDrive\Desktop\備考"

# 題型擷取正則表達式
# 支援如 "1." 或 "【4】1." 這種格式
QUESTION_PATTERN = re.compile(r'(?m)^\s*(?:【.*?】|\[.*?\]|\(.*?\))?\s*(\d{1,3})[\.、]\s*(.+?)(?=(?:^\s*(?:【.*?】|\[.*?\]|\(.*?\))?\s*\d{1,3}[\.、]\s*)|$)', re.DOTALL)

def extract_text_from_pdf(pdf_path):
    """使用 pypdf 提取 PDF 文字"""
    try:
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text
    except Exception as e:
        print(f"[錯誤] 無法解析 {pdf_path}: {e}")
        return ""

def get_cosine_similarity(str1, str2):
    """計算兩個字串的簡易餘弦相似度 (基於字元 bi-gram)"""
    def get_bigrams(s):
        s = re.sub(r'\s+', '', s)
        return [s[i:i+2] for i in range(len(s)-1)] if len(s) > 1 else [s]

    bg1, bg2 = get_bigrams(str1), get_bigrams(str2)
    set1, set2 = set(bg1), set(bg2)
    if not set1 or not set2:
        return 0.0

    intersection = set1.intersection(set2)
    if not intersection:
        return 0.0

    return len(intersection) / math.sqrt(len(set1) * len(set2))

def group_questions(questions, similarity_threshold=0.35):
    """將題目分群"""
    groups = []
    for q_num, q_text, q_source in questions:
        # 清理換行符號以利比對
        clean_text = re.sub(r'\s+', ' ', q_text).strip()
        if len(clean_text) < 5: # 過短的題目可能是解析錯誤
            continue
            
        matched_group = False
        for group in groups:
            # 取群組中第一筆題目作為代表進行比對
            rep_text = group['representative_text']
            sim = get_cosine_similarity(clean_text, rep_text)
            if sim >= similarity_threshold:
                group['members'].append({
                    'num': q_num,
                    'text': q_text,
                    'source': q_source,
                    'clean_text': clean_text
                })
                matched_group = True
                break
                
        if not matched_group:
            groups.append({
                'representative_text': clean_text,
                'members': [{
                    'num': q_num,
                    'text': q_text,
                    'source': q_source,
                    'clean_text': clean_text
                }]
            })
            
    # 根據群組大小排序 (出現頻率越高的排越前面)
    groups.sort(key=lambda x: len(x['members']), reverse=True)
    return groups

def main():
    all_subject_groups = {}
    quick_practice_questions = []

    for subject in SUBJECTS:
        print(f"正在處理科目: {subject} ...")
        subject_dir = os.path.join(BASE_DIR, subject)
        if not os.path.exists(subject_dir):
            print(f"[警告] 找不到目錄: {subject_dir}")
            continue

        questions = []
        for filename in os.listdir(subject_dir):
            if not filename.lower().endswith('.pdf'):
                continue
                
            file_path = os.path.join(subject_dir, filename)
            text = extract_text_from_pdf(file_path)
            
            # 尋找題目
            matches = QUESTION_PATTERN.findall(text)
            for match in matches:
                q_num, q_text = match
                # 簡單過濾掉可能是頁碼或雜訊的內容
                if len(q_text.strip()) > 10:
                    questions.append((q_num, q_text.strip(), filename))
                    
        print(f"  - 共提取出 {len(questions)} 題，進行題型分析與分群...")
        
        # 分群
        groups = group_questions(questions)
        all_subject_groups[subject] = groups
        
        print(f"  - 分群完成，共計 {len(groups)} 個不同題型。")
        
        # 產出該科目的題型整理 Markdown
        md_content = f"# 題型整理：{subject}\n\n"
        md_content += f"> 本檔案由 AI 自動解析歷屆試題並根據語意相似度進行題型歸納。\n\n"
        
        for idx, group in enumerate(groups, 1):
            members = group['members']
            md_content += f"## 題型 {idx} (出現頻次: {len(members)} 次)\n\n"
            md_content += f"**【代表題目】**\n\n```text\n{members[0]['text']}\n```\n\n"
            
            if len(members) > 1:
                md_content += "<details>\n<summary>點此展開其他類似題目 (考古題追蹤)</summary>\n\n"
                for m in members[1:]:
                    md_content += f"- **出處:** `{m['source']}` (題號: {m['num']})\n"
                    md_content += f"  > {m['clean_text'][:100]}...\n\n"
                md_content += "</details>\n\n"
            
            md_content += "---\n\n"
            
            # 將代表題目加入快練題本中
            quick_practice_questions.append({
                'subject': subject,
                'group_idx': idx,
                'frequency': len(members),
                'question': members[0]
            })
            
        out_path = os.path.join(OUTPUT_DIR, f"題型整理_{subject}.md")
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        print(f"  -> 已產出: {out_path}")

    # 產出快練題本總匯
    print("正在產出快練題本總匯...")
    qp_content = "# 歷屆精華 - 快練題本總匯\n\n"
    qp_content += "> 依據各科目的高頻題型（核心觀念）所萃取出的代表性題目。建議列印或使用平板閱讀，每題皆預留作答空間。\n\n"
    
    # 依科目分類快練題
    for subject in SUBJECTS:
        qp_content += f"## 科目：{subject}\n\n"
        subject_qs = [q for q in quick_practice_questions if q['subject'] == subject]
        
        # 依照頻次排序，優先練習高頻題
        subject_qs.sort(key=lambda x: x['frequency'], reverse=True)
        
        for idx, item in enumerate(subject_qs, 1):
            freq_label = "🔥" * min(item['frequency'], 5) # 最高顯示 5 把火
            qp_content += f"### 題目 {idx} {freq_label} (原出處: {item['question']['source']} 第 {item['question']['num']} 題)\n\n"
            qp_content += f"{item['question']['text']}\n\n"
            qp_content += "<br><br><br><br><br> <!-- 預留作答空間 -->\n\n"
            qp_content += "---\n\n"
            
    qp_out_path = os.path.join(OUTPUT_DIR, "快練題本_總匯.md")
    with open(qp_out_path, 'w', encoding='utf-8') as f:
        f.write(qp_content)
    print(f"-> 已產出: {qp_out_path}")
    print("所有作業處理完成！")

if __name__ == "__main__":
    main()
