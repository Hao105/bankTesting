import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors

OUTPUT_FILE_V2 = r"c:\Users\User\OneDrive\Desktop\備考\快練題本\AI精選特訓題本_第二卷_附詳解.pdf"
OUTPUT_FILE_V3 = r"c:\Users\User\OneDrive\Desktop\備考\快練題本\AI精選特訓題本_第三卷_附詳解.pdf"

# 註冊中文字型 (標楷體)
pdfmetrics.registerFont(TTFont('kaiu', r'C:\Windows\Fonts\kaiu.ttf'))

# AI 精選題庫 第二卷
QA_DATA_V2 = [
    {
        "q": "由 ANSI/SPARC 所提出的三層式資料庫架構，不包括下列哪一層？",
        "opts": "(A) 外部層 (External Level) (B) 概念層 (Conceptual Level) (C) 內部層 (Internal Level) (D) 網路層 (Network Level)",
        "ans": "(D)",
        "exp": "三層式架構包含：外部層 (View/User)、概念層 (Logical) 以及內部層 (Physical/Storage)。完全不包含網路層。"
    },
    {
        "q": "關於關聯式資料庫的合併 (JOIN) 運算，下列敘述何者錯誤？",
        "opts": "(A) INNER JOIN 只保留兩表皆有對應的資料 (B) LEFT OUTER JOIN 會保留左表所有資料 (C) FULL OUTER JOIN 會保留兩表所有資料 (D) CROSS JOIN 會產生兩表筆數相加的結果",
        "ans": "(D)",
        "exp": "CROSS JOIN (卡氏積) 產生的結果筆數是兩表筆數的「相乘」，而非相加。欄位(屬性)數量才是相加。"
    },
    {
        "q": "關聯模式中之「多對多 (M:N)」關聯關係，在關聯式資料庫中必須經過轉換才能實作，通常會轉換為？",
        "opts": "(A) 一對一關係 (B) 兩個一對多關係與一個聯合表格 (Junction Table) (C) 外部索引鍵 (D) 視圖",
        "ans": "(B)",
        "exp": "關聯式資料庫無法直接實作多對多關係，必須建立一個中介表格 (Junction Table / 中介實體)，並將多對多拆解成兩個「一對多」的關係。"
    },
    {
        "q": "請問 SQL 語法 SELECT CHARINDEX('DEF', 'ABCDEFGHABCDEFGH', 5) 的執行結果為何？",
        "opts": "(A) 4 (B) 5 (C) 12 (D) 0",
        "ans": "(C)",
        "exp": "CHARINDEX 用來尋找字串起始位置。第三個參數 5 代表「從第 5 個字元(E)開始往後找」。第一個 'DEF' 在位置 4 被略過，因此會找到第二個 'DEF'，其位置在 12。"
    },
    {
        "q": "在 UML 的各種圖表中，用來描述系統與外部使用者 (Actor) 之間的互動，並常用來擷取系統需求的是？",
        "opts": "(A) 類別圖 (Class Diagram) (B) 狀態圖 (State Diagram) (C) 使用案例圖 (Use Case Diagram) (D) 循序圖 (Sequence Diagram)",
        "ans": "(C)",
        "exp": "使用案例圖 (Use Case Diagram) 是從使用者的角度出發，描述系統能提供哪些功能，是最常用來確認系統需求的圖表。"
    },
    {
        "q": "下列何者不屬於大數據 (Big Data) 的 3V 特性？",
        "opts": "(A) Volume (大量) (B) Velocity (高速) (C) Variety (多樣) (D) Validity (有效)",
        "ans": "(D)",
        "exp": "大數據傳統的 3V 特性為：Volume (資料量大)、Velocity (產生與處理速度快)、Variety (資料類型多樣化)。Validity 是後來衍生的，並非核心 3V。"
    },
    {
        "q": "為了防止系統中多個交易 (Transaction) 互相等待對方釋放資源而造成系統永久停滯，這種現象稱為？",
        "opts": "(A) 飢餓 (Starvation) (B) 死結 (Deadlock) (C) 活結 (Livelock) (D) 並行 (Concurrency)",
        "ans": "(B)",
        "exp": "死結 (Deadlock) 是指兩個或多個交易各自鎖定了部分資源，又互相等待對方釋放資源，導致所有交易皆陷入無限等待的僵局。"
    },
    {
        "q": "若有一個樹狀結構 (Tree)，每個節點最多只有兩個子節點，且左子樹的所有節點值皆小於根節點，右子樹的所有節點值皆大於根節點，此資料結構為？",
        "opts": "(A) 堆疊 (Stack) (B) 佇列 (Queue) (C) 二元搜尋樹 (BST) (D) 雜湊表 (Hash Table)",
        "ans": "(C)",
        "exp": "這是二元搜尋樹 (Binary Search Tree, BST) 的標準定義，利用大於與小於的特性，能夠大幅提升資料搜尋的效率。"
    },
    {
        "q": "下列關於網路協定的敘述，何者錯誤？",
        "opts": "(A) IP 負責網路間的定址與路由 (B) TCP 提供可靠的連線導向傳輸 (C) UDP 提供不可靠的非連線導向傳輸 (D) HTTP 是運作在網路層 (Network Layer) 的協定",
        "ans": "(D)",
        "exp": "HTTP 是運作在 OSI 模型的「應用層 (Application Layer)」的協定，而非網路層 (負責 IP 路由與定址)。"
    },
    {
        "q": "座位排列邏輯：五位考生 A, B, C, D, E 排成一列。已知 A 不在最左邊，C 在 B 的右邊，E 與 D 不相鄰。下列哪一個排列符合條件？",
        "opts": "(A) A B C D E (B) B C A E D (C) D A B C E (D) E C B A D",
        "ans": "(C)",
        "exp": "(A)違反條件1 (A在最左)。(B)違反條件3 (E與D相鄰)。(D)違反條件2 (C在B的左邊)。只有 (C) 完全符合所有條件。"
    },
    {
        "q": "下列哪一種 SQL 函數可以用來計算資料表中的紀錄筆數？",
        "opts": "(A) SUM() (B) COUNT() (C) MAX() (D) AVG()",
        "ans": "(B)",
        "exp": "COUNT() 用於計算筆數（資料列數）；SUM() 用於計算數值欄位的總和；AVG() 則是計算數值平均值。"
    },
    {
        "q": "資料庫正規化中，為了消除「部分相依 (Partial Dependency)」，必須將資料表拆分至符合第幾正規化 (NF)？",
        "opts": "(A) 1NF (B) 2NF (C) 3NF (D) BCNF",
        "ans": "(B)",
        "exp": "1NF 消除重複群組；2NF 消除部分相依（確保非鍵屬性完全相依於整個主鍵）；3NF 消除遞移相依。"
    },
    {
        "q": "關於 Java 或 C# 等物件導向語言中的「繼承 (Inheritance)」，下列敘述何者錯誤？",
        "opts": "(A) 子類別可直接使用父類別的 public 方法 (B) 子類別可以覆寫 (Override) 父類別的方法 (C) Java 支援多重繼承 (一個類別可同時繼承多個父類別) (D) 繼承的主要目的是程式碼重用",
        "ans": "(C)",
        "exp": "Java 與 C# 的類別「不支援」多重繼承，只能繼承單一父類別，以避免鑽石繼承問題。但可以實作多個介面 (Interface)。"
    },
    {
        "q": "某資料表紀錄了員工薪水，若要查出薪水最高的前 5 名員工，在 SQL Server 中應使用下列哪一個語法？",
        "opts": "(A) LIMIT 5 (B) ROWNUM <= 5 (C) TOP 5 (D) FETCH FIRST 5",
        "ans": "(C)",
        "exp": "「TOP n」是 SQL Server (T-SQL) 的專屬語法；LIMIT 通常用於 MySQL/PostgreSQL；ROWNUM 用於 Oracle。"
    },
    {
        "q": "下列何種惡意攻擊主要是透過向目標伺服器發送大量偽造請求，耗盡其網路頻寬或系統資源，導致正常使用者無法連線？",
        "opts": "(A) 釣魚攻擊 (Phishing) (B) 阻斷服務攻擊 (DDoS) (C) 跨站請求偽造 (CSRF) (D) 字典攻擊",
        "ans": "(B)",
        "exp": "DDoS (Distributed Denial of Service，分散式阻斷服務攻擊) 的核心手法就是用海量垃圾流量癱瘓目標伺服器。"
    }
]

# AI 精選題庫 第三卷
QA_DATA_V3 = [
    {
        "q": "SQL 語法中，哪一個指令可以將兩個 SELECT 查詢的結果合併，並且會「自動去除重複」的資料？",
        "opts": "(A) UNION (B) UNION ALL (C) INTERSECT (D) JOIN",
        "ans": "(A)",
        "exp": "UNION 會合併兩個查詢結果並自動去除重複列；若使用 UNION ALL 則會保留所有資料（包含重複），效能通常較好。"
    },
    {
        "q": "當一個資料庫交易 (Transaction) 執行失敗或發生錯誤時，應呼叫下列哪一個指令將資料庫恢復到交易開始前的狀態？",
        "opts": "(A) COMMIT (B) RECOVER (C) ROLLBACK (D) RESTORE",
        "ans": "(C)",
        "exp": "ROLLBACK (撤銷/回復) 會取消尚未 COMMIT 的交易，並將資料狀態還原。COMMIT 則是將交易永久寫入硬碟。"
    },
    {
        "q": "儲存定義語言 (SDL) 及資料定義語言 (DDL) 主要對應到 ANSI/SPARC 結構的哪兩層？",
        "opts": "(A) 外部層與概念層 (B) 內部層與概念層 (C) 外部層與內部層 (D) 網路層與概念層",
        "ans": "(B)",
        "exp": "SDL (Storage) 描述資料實際如何在硬碟儲存，對應「內部層」。DDL 描述整體邏輯與屬性結構，對應「概念層」。"
    },
    {
        "q": "UML 循序圖 (Sequence Diagram) 中，用來表示物件之間隨時間傳遞訊息的符號為何？",
        "opts": "(A) 實線箭頭或虛線箭頭 (B) 菱形 (C) 橢圓形 (D) 雙線條",
        "ans": "(A)",
        "exp": "循序圖主要由參與者(Actor)、生命線(Lifeline)與訊息(Message)組成。訊息傳遞以帶有方向的實線(呼叫)或虛線箭頭(回傳)表示。"
    },
    {
        "q": "下列何者是一種「後進先出 (LIFO, Last-In-First-Out)」的資料結構？",
        "opts": "(A) 佇列 (Queue) (B) 堆疊 (Stack) (C) 樹狀圖 (Tree) (D) 串列 (List)",
        "ans": "(B)",
        "exp": "堆疊 (Stack) 的特性是最後放進去的資料會最先被取出 (LIFO)，就像疊盤子一樣。佇列 (Queue) 則是「先進先出 (FIFO)」。"
    },
    {
        "q": "當 SQL 查詢語句為 `SELECT * FROM Employee WHERE Name LIKE '_a%'` 時，下列哪一個姓名符合此條件？",
        "opts": "(A) Alice (B) Mary (C) David (D) Jane",
        "ans": "(D)",
        "exp": "`_` 代表任意單一字元，`%` 代表任意長度字串。`_a%` 嚴格表示「第二個字母必須是 a」。只有 Jane 符合條件。"
    },
    {
        "q": "關於系統開發生命週期 (SDLC)，下列哪一個階段的主要任務是確認使用者的需求並定義系統的範圍？",
        "opts": "(A) 系統分析 (B) 系統設計 (C) 系統實作 (D) 系統維護",
        "ans": "(A)",
        "exp": "「系統分析 (System Analysis)」著重於釐清 What (系統要做什麼) 並收集需求；「系統設計 (System Design)」著重於 How (系統要怎麼做)。"
    },
    {
        "q": "HTML5 中，若要設計一個讓使用者輸入密碼的欄位，且輸入時會自動將字元隱藏為星號或圓點，應設定 input 標籤的哪一個屬性？",
        "opts": "(A) type=\"hidden\" (B) type=\"secret\" (C) type=\"password\" (D) mask=\"true\"",
        "ans": "(C)",
        "exp": "`<input type=\"password\">` 是標準的密碼輸入框。`type=\"hidden\"` 是將整個輸入框在畫面上隱形，用於傳遞隱藏參數。"
    },
    {
        "q": "從企業規則「每位員工必定隸屬於一個部門，一個部門可以有多位員工」中，員工與部門的 ER 模型關係應標示為？",
        "opts": "(A) 一對一 (B) 多對一 (C) 一對多 (D) 多對多",
        "ans": "(B)",
        "exp": "從「員工」出發看「部門」是 N位員工對應 1個部門（多對一 N:1）。依照題幹主詞順序「員工與部門」，故為多對一。"
    },
    {
        "q": "網路應用程式架構 MVC 中，負責處理商業邏輯以及與資料庫溝通的元件為何？",
        "opts": "(A) Model (B) View (C) Controller (D) Interface",
        "ans": "(A)",
        "exp": "Model 負責處理資料存取與商業邏輯；View 負責畫面呈現；Controller 負責接收使用者請求並協調 Model 與 View。"
    },
    {
        "q": "下列何種資料庫物件是由 SELECT 查詢所建立的虛擬資料表，可簡化複雜的 SQL 語法並限制使用者存取的欄位？",
        "opts": "(A) Table (B) Trigger (C) View (D) Index",
        "ans": "(C)",
        "exp": "視圖 (View) 是一張虛擬的表，其內容即為某個 SQL 查詢的結果集。本身不存放資料實體，能提高安全性與簡化查詢。"
    },
    {
        "q": "邏輯推演：若「有些程式設計師喜歡喝咖啡」為真，下列何者必定為真？",
        "opts": "(A) 所有程式設計師都喜歡喝咖啡 (B) 有些喜歡喝咖啡的人是程式設計師 (C) 不喜歡喝咖啡的都不是程式設計師 (D) 有些程式設計師不喜歡喝咖啡",
        "ans": "(B)",
        "exp": "「有些 A 是 B」在邏輯上可以等價轉換為「有些 B 是 A」。(A)與(C)皆為過度推論，無法從原句保證其成立。"
    },
    {
        "q": "SQL 語法中，若要將欄位值為 NULL 的資料轉換為指定的預設值 (例如 0)，在 SQL Server 中常使用哪個函數？",
        "opts": "(A) ISNULL() (B) NVL() (C) IFNULL() (D) COALESCE()",
        "ans": "(A)",
        "exp": "`ISNULL(欄位, 0)` 是 SQL Server 特有的處理 NULL 函數。Oracle 用 NVL()，MySQL 用 IFNULL()。"
    },
    {
        "q": "當一個非鍵屬性 (Nonkey Attribute) 功能相依於主鍵的一部份時 (通常發生在複合主鍵)，這違反了第幾正規化？",
        "opts": "(A) 1NF (B) 2NF (C) 3NF (D) BCNF",
        "ans": "(B)",
        "exp": "違反 2NF 的核心特徵就是存在「部分相依」。必須將其拆分出來，確保所有非鍵屬性都完全依賴「整個」主鍵。"
    },
    {
        "q": "一個演算法在執行時，其所需的時間會隨著輸入資料量 N 的增加呈指數型暴增 (如密碼暴力破解)，其時間複雜度 (Time Complexity) 通常標示為？",
        "opts": "(A) O(1) (B) O(log N) (C) O(N) (D) O(2^N)",
        "ans": "(D)",
        "exp": "O(2^N) 代表指數時間複雜度，資料量稍大就會耗費極長的時間；O(1) 是常數時間，與資料量無關，執行最快。"
    }
]

def generate_pdf(qa_data, output_file, title_text):
    doc = SimpleDocTemplate(output_file, pagesize=A4, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontName='kaiu', fontSize=22, spaceAfter=20, alignment=1)
    subtitle_style = ParagraphStyle('SubTitleStyle', parent=styles['Heading2'], fontName='kaiu', fontSize=16, spaceAfter=20, textColor=colors.darkblue)
    q_style = ParagraphStyle('QuestionStyle', parent=styles['Normal'], fontName='kaiu', fontSize=12, spaceAfter=5, leading=18)
    opt_style = ParagraphStyle('OptionStyle', parent=styles['Normal'], fontName='kaiu', fontSize=12, spaceAfter=20, leading=16)
    
    ans_style = ParagraphStyle('AnswerStyle', parent=styles['Normal'], fontName='kaiu', fontSize=12, spaceAfter=5, textColor=colors.red, leading=18)
    exp_style = ParagraphStyle('ExpStyle', parent=styles['Normal'], fontName='kaiu', fontSize=12, spaceAfter=25, textColor=colors.darkgreen, leading=18)
    
    story = []
    
    # ---------------- 第一部分：試卷 ----------------
    story.append(Paragraph(title_text, title_style))
    story.append(Paragraph("【第一部分：測驗卷】", subtitle_style))
    story.append(Paragraph("<i>本卷由 AI 精選 15 道不同領域的觀念題。請於每題下方作答。</i>", ParagraphStyle('i', parent=q_style, textColor=colors.gray)))
    story.append(Spacer(1, 20))
    
    for i, data in enumerate(qa_data, 1):
        q_text_escaped = data['q'].replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        story.append(Paragraph(f"<b>{i}.</b> {q_text_escaped}", q_style))
        story.append(Paragraph(data['opts'], opt_style))
        story.append(Spacer(1, 40)) # 留白作答
        
    # ---------------- 換頁 ----------------
    story.append(PageBreak())
    
    # ---------------- 第二部分：解答與解析 ----------------
    story.append(Paragraph(title_text, title_style))
    story.append(Paragraph("【第二部分：解答與詳解】", subtitle_style))
    story.append(Spacer(1, 10))
    
    for i, data in enumerate(qa_data, 1):
        q_text_escaped = data['q'].replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        story.append(Paragraph(f"<b>{i}.</b> {q_text_escaped}", q_style))
        story.append(Paragraph(f"<b>正確解答：{data['ans']}</b>", ans_style))
        
        exp_escaped = data['exp'].replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        story.append(Paragraph(f"<b>【AI 詳解】</b> {exp_escaped}", exp_style))
        
    doc.build(story)
    print(f"成功產出：{output_file}")

def main():
    if not os.path.exists(os.path.dirname(OUTPUT_FILE_V2)):
        os.makedirs(os.path.dirname(OUTPUT_FILE_V2))
        
    generate_pdf(QA_DATA_V2, OUTPUT_FILE_V2, "AI 精選特訓題本 - 第二卷")
    generate_pdf(QA_DATA_V3, OUTPUT_FILE_V3, "AI 精選特訓題本 - 第三卷")

if __name__ == "__main__":
    main()
