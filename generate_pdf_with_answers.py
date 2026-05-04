import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors

OUTPUT_FILE = r"c:\Users\User\OneDrive\Desktop\備考\快練題本\AI精選特訓題本_附詳解.pdf"

# 註冊中文字型 (標楷體)
pdfmetrics.registerFont(TTFont('kaiu', r'C:\Windows\Fonts\kaiu.ttf'))

# AI 精選題庫 (附詳細解析)
QA_DATA = [
    {
        "q": "關聯式資料庫中，下列何者不是資料庫管理系統 (DBMS) 的優點？",
        "opts": "(A) 資料減少重複 (B) 資料容易分享 (C) 增加資料相依性 (D) 資料一致性較佳",
        "ans": "(C)",
        "exp": "DBMS 的核心目的是「降低」資料相依性（Data Independence），讓應用程式與資料庫底層結構分開，而非增加相依性。"
    },
    {
        "q": "下列何者不是 SQL 資料處理語言 (DML) 的指令？",
        "opts": "(A) INSERT (B) UPDATE (C) SELECT (D) GRANT",
        "ans": "(D)",
        "exp": "GRANT 屬於資料控制語言 (DCL)，用於賦予權限。DML 是針對「資料內容」的操作 (增刪改查)。"
    },
    {
        "q": "在 SQL 的 SELECT 指令將資料列用 GROUP BY 分組後，在哪個子句敘明篩選組的條件？",
        "opts": "(A) SELECT (B) WHERE (C) HAVING (D) ORDER BY",
        "ans": "(C)",
        "exp": "WHERE 用於「分組前」過濾單筆資料；HAVING 專門用於「分組後」過濾群組（常搭配 SUM, COUNT 等聚合函數）。"
    },
    {
        "q": "如果表格 T 被其他物件參照，下列何種 SQL 指令不會刪除表格 T？",
        "opts": "(A) DROP TABLE T CASCADE (B) DROP TABLE T RESTRICT (C) DROP TABLE T 預設 (D) 只有 B 不會",
        "ans": "(B)",
        "exp": "RESTRICT (限制) 參數的作用是：若表格被其他物件 (如外來鍵) 參照，則「禁止刪除」。而 CASCADE 會連帶刪除依賴的物件。"
    },
    {
        "q": "關於關聯式資料庫的主鍵 (Primary Key)，下列敘述何者正確？",
        "opts": "(A) 一個關聯只能有一個主鍵 (B) 主鍵只能有一個屬性 (C) 一個關聯可以有兩個主鍵 (D) 主鍵可以有 Null 值",
        "ans": "(A)",
        "exp": "一個表格「只能有一個」主鍵。主鍵可以由多個欄位共同組成 (複合鍵)，但總數還是一個，且絕對不可為 Null。"
    },
    {
        "q": "若 E1 及 E2 兩個實體參與關係 R，且 E1 的一個實體至多只能對應 E2 的一個實體，而 E2 的一個實體可以對應多個 E1 的實體，則此關係為何？",
        "opts": "(A)一對一 (B)一對多 (C)多對一 (D)多對多",
        "ans": "(C)",
        "exp": "由 E1 看 E2 是 1，由 E2 看 E1 是 N (多)。所以從 E1 到 E2 的角度來看是「多對一 (N:1)」。"
    },
    {
        "q": "在資料庫系統中，下列何者是並行控制 (Concurrency Control) 通常公認的正確性標準？",
        "opts": "(A) 可循序性 (Serializability) (B) 隔離性 (Isolation) (C) 永久性 (Durability) (D) 獨立性",
        "ans": "(A)",
        "exp": "可循序性 (Serializability) 確保多個交易並行執行的結果，等同於它們「逐一(循序)執行」的結果，是並行控制的黃金標準。"
    },
    {
        "q": "下列何者是參考完整性限制 (Referential Integrity Constraint) 所規範的對象？",
        "opts": "(A) 主鍵 (B) 外來鍵 (Foreign Key) (C) 唯一鍵 (D) 候選鍵",
        "ans": "(B)",
        "exp": "參考完整性確保「外來鍵」的值必須存在於被參照表格的主鍵中，或者為 Null，以防止資料庫中出現孤兒紀錄。"
    },
    {
        "q": "數列：2, 5, 10, 17, 26, ___，請問下一個數字為何？",
        "opts": "(A) 35 (B) 36 (C) 37 (D) 38",
        "ans": "(C)",
        "exp": "觀察階層差：5-2=3, 10-5=5, 17-10=7, 26-17=9。差距為連續奇數，下一項應加 11。26+11=37。（也可視為 n^2 + 1）。"
    },
    {
        "q": "條件真值推理：甲說：「若乙是謊話家，則我也是謊話家。」已知乙確實是謊話家，則甲的身分為？",
        "opts": "(A) 一定說真話 (B) 一定說謊 (C) 真假皆可 (D) 無法判定",
        "ans": "(B)",
        "exp": "假設甲說真話，根據「乙是謊話家(為真)」推導，甲也必須是謊話家，產生矛盾！故甲不可能說真話，甲一定說謊。"
    },
    {
        "q": "資訊安全中，駭客在留言板寫入惡意 JavaScript 程式碼，讓其他使用者瀏覽時中招的攻擊手法稱為？",
        "opts": "(A) SQL Injection (B) XSS (C) CSRF (D) DDoS",
        "ans": "(B)",
        "exp": "XSS (Cross-Site Scripting，跨站指令碼攻擊) 的特徵就是在網頁中植入惡意前端指令碼 (通常是 JavaScript)。"
    },
    {
        "q": "為了提升查詢效能（減少 Join 負擔），刻意降低正規化程度的作法稱為？",
        "opts": "(A) 最佳化 (B) 分散式處理 (C) 反正規化 (De-normalization) (D) 索引建立",
        "ans": "(C)",
        "exp": "反正規化是刻意違背正規化原則，透過增加冗餘資料來換取較少的 JOIN 運算，以提升讀取效能，但會增加更新異常的風險。"
    },
    {
        "q": "響應式網頁設計 (RWD) 中，若希望四個欄位在螢幕寬度較小時變成等分的「兩個欄位」，在 12 欄格線系統中每個欄位應佔據多少單位？",
        "opts": "(A) 2 (B) 3 (C) 4 (D) 6",
        "ans": "(D)",
        "exp": "網格系統總和固定為 12。四等分為 12/4=3 單位；若要變成兩等分，則每個欄位必須佔據 12/2=6 個單位。"
    },
    {
        "q": "面向物件 (OOP) 設計中，將資料與操作資料的方法綁定在一起，並對外隱藏內部細節的特性稱為？",
        "opts": "(A) 封裝 (Encapsulation) (B) 繼承 (Inheritance) (C) 多型 (Polymorphism) (D) 抽象化",
        "ans": "(A)",
        "exp": "封裝的概念就像膠囊，把資料和方法包起來，外部只能透過開放的介面 (如 public 方法) 存取，以保障資料的安全性。"
    },
    {
        "q": "當表格資料被修改時，能由資料庫系統自動執行以記錄修改者 IP 或時間的機制為何？",
        "opts": "(A) 預存程序 (Stored Procedure) (B) 觸發程序 (Trigger) (C) 視圖 (View) (D) 索引 (Index)",
        "ans": "(B)",
        "exp": "Trigger 會在特定的 DML 事件 (INSERT, UPDATE, DELETE) 發生時自動觸發。預存程序則必須由人工或程式手動呼叫 (EXEC)。"
    }
]

def generate_pdf():
    doc = SimpleDocTemplate(OUTPUT_FILE, pagesize=A4, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontName='kaiu', fontSize=22, spaceAfter=20, alignment=1)
    subtitle_style = ParagraphStyle('SubTitleStyle', parent=styles['Heading2'], fontName='kaiu', fontSize=16, spaceAfter=20, textColor=colors.darkblue)
    q_style = ParagraphStyle('QuestionStyle', parent=styles['Normal'], fontName='kaiu', fontSize=12, spaceAfter=5, leading=18)
    opt_style = ParagraphStyle('OptionStyle', parent=styles['Normal'], fontName='kaiu', fontSize=12, spaceAfter=20, leading=16)
    
    ans_style = ParagraphStyle('AnswerStyle', parent=styles['Normal'], fontName='kaiu', fontSize=12, spaceAfter=5, textColor=colors.red, leading=18)
    exp_style = ParagraphStyle('ExpStyle', parent=styles['Normal'], fontName='kaiu', fontSize=12, spaceAfter=25, textColor=colors.darkgreen, leading=18)
    
    story = []
    
    # ---------------- 第一部分：試卷 ----------------
    story.append(Paragraph("AI 精選特訓題本", title_style))
    story.append(Paragraph("【第一部分：測驗卷】", subtitle_style))
    story.append(Paragraph("<i>本卷由 AI 精選 15 道最常考的純文字/邏輯觀念題，無須依賴圖片。請於每題下方作答。</i>", ParagraphStyle('i', parent=q_style, textColor=colors.gray)))
    story.append(Spacer(1, 20))
    
    for i, data in enumerate(QA_DATA, 1):
        story.append(Paragraph(f"<b>{i}.</b> {data['q']}", q_style))
        story.append(Paragraph(data['opts'], opt_style))
        story.append(Spacer(1, 40)) # 留白作答
        
    # ---------------- 換頁 ----------------
    story.append(PageBreak())
    
    # ---------------- 第二部分：解答與解析 ----------------
    story.append(Paragraph("AI 精選特訓題本", title_style))
    story.append(Paragraph("【第二部分：解答與詳解】", subtitle_style))
    story.append(Spacer(1, 10))
    
    for i, data in enumerate(QA_DATA, 1):
        story.append(Paragraph(f"<b>{i}.</b> {data['q']}", q_style))
        story.append(Paragraph(f"<b>正確解答：{data['ans']}</b>", ans_style))
        story.append(Paragraph(f"<b>【AI 詳解】</b> {data['exp']}", exp_style))
        
    doc.build(story)
    print(f"成功產出：{OUTPUT_FILE}")

def main():
    if not os.path.exists(os.path.dirname(OUTPUT_FILE)):
        os.makedirs(os.path.dirname(OUTPUT_FILE))
    generate_pdf()

if __name__ == "__main__":
    main()
