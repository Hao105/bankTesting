import os
import random
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

INPUT_FILE = r"c:\Users\User\OneDrive\Desktop\備考\快練題本_總匯.md"
OUTPUT_DIR = r"c:\Users\User\OneDrive\Desktop\備考\快練題本"

# 註冊中文字型 (標楷體)
pdfmetrics.registerFont(TTFont('kaiu', r'C:\Windows\Fonts\kaiu.ttf'))

def extract_questions_from_md(md_path):
    questions = []
    if not os.path.exists(md_path):
        print(f"找不到檔案: {md_path}")
        return []
        
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # 用分隔線切分區塊
    blocks = content.split('---')
    for block in blocks:
        block = block.strip()
        if not block or not block.startswith('### 題目'):
            continue
            
        # 尋找題目來源與內容
        # 結構:
        # ### 題目 1 🔥 (原出處: ...)
        # (題目內容)
        # <br>
        lines = block.split('\n')
        q_text_lines = []
        source_text = ""
        
        for line in lines:
            if line.startswith('### 題目'):
                # 擷取出處
                m = re.search(r'\(原出處:\s*(.*?)\)', line)
                if m:
                    source_text = f"[{m.group(1)}]"
            elif line.startswith('<br>'):
                break
            else:
                line_stripped = line.strip()
                if line_stripped:
                    q_text_lines.append(line_stripped)
                    
        if q_text_lines:
            q_text = " ".join(q_text_lines)
            if source_text:
                q_text = f"{q_text} {source_text}"
            questions.append(q_text)
            
    return questions

def generate_pdf(questions, filename, num_questions=25):
    selected_questions = random.sample(questions, min(num_questions, len(questions)))
    
    doc = SimpleDocTemplate(filename, pagesize=A4, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontName='kaiu',
        fontSize=20,
        spaceAfter=30,
        alignment=1 # 置中
    )
    
    q_style = ParagraphStyle(
        'QuestionStyle',
        parent=styles['Normal'],
        fontName='kaiu',
        fontSize=12,
        spaceAfter=10,
        leading=18 # 行距
    )
    
    story = []
    story.append(Paragraph("總匯精選 - 快練題本", title_style))
    story.append(Spacer(1, 10))
    
    for i, q_text in enumerate(selected_questions, 1):
        # 處理 HTML 特殊字元
        q_text_escaped = q_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        p = Paragraph(f"<b>{i}.</b> {q_text_escaped}", q_style)
        story.append(p)
        # 預留作答空間
        story.append(Spacer(1, 75))
        
    doc.build(story)

def main():
    print(f"正在從 {INPUT_FILE} 提取題目...")
    questions = extract_questions_from_md(INPUT_FILE)
    print(f"共提取出 {len(questions)} 題。")
    
    if len(questions) == 0:
        print("沒有提取到任何題目，請確認 Markdown 格式。")
        return
        
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        
    print("開始生成新的總匯精選快練題本...")
    for i in range(1, 6):
        out_name = os.path.join(OUTPUT_DIR, f"總匯精選快練題本_卷{i:02d}.pdf")
        # 每份題本隨機抽選 25 題
        generate_pdf(questions, out_name, num_questions=25)
        print(f"-> 成功產出: {out_name}")

if __name__ == "__main__":
    main()
