import os
import re
import pandas as pd
import matplotlib.pyplot as plt

def main():
    author = os.environ.get("ISSUE_AUTHOR", "Anonymous")
    body = os.environ.get("ISSUE_BODY", "")
    
    # 1. 用极简正则提取路人填的答案
    # 匹配下拉框的答案
    q1_match = re.search(r"### 1\. 你最喜欢的编程语言是什么？\s+([^\n]+)", body)
    language = q1_match.group(1).strip() if q1_match else "Unknown"
    
    # 2. 追加到 CSV 数据库
    csv_file = "data.csv"
    if not os.path.exists(csv_file):
        df = pd.DataFrame(columns=["User", "Language"])
        df.to_csv(csv_file, index=False)
        
    new_data = pd.DataFrame([{"User": author, "Language": language}])
    new_data.to_csv(csv_file, mode='a', header=False, index=False)
    
    # 3. 统计并画图
    df = pd.read_csv(csv_file)
    counts = df["Language"].value_counts()
    
    plt.figure(figsize=(6, 6))
    plt.pie(counts, labels=counts.index, autopct='%1.1f%%', startangle=140, colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'])
    plt.title("Favorite Programming Languages")
    plt.savefig("survey_chart.png", bbox_inches='tight')
    
    # 4. 判断是否需要联合署名
    if "- [X] 我同意将我的 GitHub ID 加入贡献者墙" in body or "- [x] 我同意" in body:
        with open("co_author.txt", "w") as f:
            f.write(author)

if __name__ == "__main__":
    main()
