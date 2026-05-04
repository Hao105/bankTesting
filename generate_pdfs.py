import os
import random
import re
from pypdf import PdfReader
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

INPUT_DIR = r"c:\Users\User\OneDrive\Desktop\備考\快練題本"
OUTPUT_DIR = r"c:\Users\User\OneDrive\Desktop\備考"

# 註冊中文字型 (標楷體)
pdfmetrics.registerFont(TTFont('kaiu', r'C:\Windows\Fonts\kaiu.ttf'))

# 題型擷取正則表達式
QUESTION_PATTERN = re.compile(r'(?m)^\s*(?:【.*?】|\[.*?\]|\(.*?\))?\s*(\d{1,3})[\.、]\s*(.+?)(?=(?:^\s*(?:【.*?】|\[.*?\]|\(.*?\))?\s*\d{1,3}[\.、]\s*)|$)', re.DOTALL)

def extract_questions():
    questions = []
    if not os.path.exists(INPUT_DIR):
        print(f"找不到目錄: {INPUT_DIR}")
        return []
        
    for filename in os.listdir(INPUT_DIR):
        if not filename.lower().endswith(".pdf"):
            continue
        file_path = os.path.join(INPUT_DIR, filename)
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
                    
            lines = text.split('\n')
            current_q = []
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                # 略過非題目的標題或說明
                if line.startswith('使用說明：') or line.startswith('-') or line.startswith('提醒：') or re.match(r'^[A-Z]\.\s+.*', line) or '公股特考' in line or '歷年題型' in line:
                    continue
                    
                current_q.append(line)
                
                # 若行內包含 (A) 和 (B)，通常為選項行，代表此題結束
                if '(A)' in line and '(B)' in line:
                    q_text = " ".join(current_q)
                    # 清理多餘空白
                    q_text = re.sub(r'\s+', ' ', q_text)
                    if len(q_text) > 10:
                        questions.append(q_text)
                    current_q = []
        except Exception as e:
            print(f"解析 {filename} 失敗: {e}")
            
    # 去除重複題目
    unique_questions = list(set(questions))
    return unique_questions

def generate_pdf(questions, filename, num_questions=20):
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
    story.append(Paragraph("隨機抽測 - 新編快練題本", title_style))
    story.append(Spacer(1, 10))
    
    for i, q_text in enumerate(selected_questions, 1):
        # 處理 HTML 特殊字元，避免 reportlab 解析錯誤
        q_text_escaped = q_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        p = Paragraph(f"<b>{i}.</b> {q_text_escaped}", q_style)
        story.append(p)
        # 預留作答空間
        story.append(Spacer(1, 75))
        
    doc.build(story)

def main():
    print("正在從現有題本中提取題目...")
    questions = extract_questions()
    print(f"共提取出 {len(questions)} 題不重複之考題。")
    
    if len(questions) == 0:
        print("沒有提取到任何題目，請確認 PDF 格式或資料夾路徑。")
        return
        
    print("開始生成新的隨機快練題本...")
    for i in range(1, 6):
        out_name = os.path.join(OUTPUT_DIR, f"新編快練題本_卷{i:02d}.pdf")
        # 每份題本隨機抽選 25 題
        generate_pdf(questions, out_name, num_questions=25)
        print(f"-> 成功產出: {out_name}")

if __name__ == "__main__":
    main()
