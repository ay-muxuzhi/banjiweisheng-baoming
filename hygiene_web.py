import streamlit as st
import pandas as pd
from datetime import datetime
import os

st.set_page_config(page_title="班级卫生组报名", layout="wide")

st.title("🧹 班级卫生组报名表")
st.markdown("**前5行 = 教室卫生组**　|　**后5行 = 清洁区卫生组**")

excel_file = "卫生组报名.xlsx"

# 初始化或加载已有数据
if os.path.exists(excel_file):
    df_existing = pd.read_excel(excel_file)
else:
    df_existing = pd.DataFrame(columns=["组别", "类型", "位置", "姓名", "保存时间"])

# 创建 6 列 × 10 行的输入表格
columns = 6
rows = 10

data = []
for row in range(rows):
    cols = st.columns(columns)
    for col in range(columns):
        group_name = f"第{col+1}组"
        group_type = "教室卫生组" if row < 5 else "清洁区卫生组"
        position = f"第{row % 5 + 1}人"
        
        # 不同组显示不同颜色提示
        label = f"{group_name} - {position}"
        color = "🟢" if row < 5 else "🟠"
        
        name = cols[col].text_input(
            label=f"{color} {label}",
            value="",
            key=f"input_{row}_{col}",
            placeholder="输入姓名"
        )
        
        if name.strip():
            data.append({
                "组别": group_name,
                "类型": group_type,
                "位置": position,
                "姓名": name.strip(),
                "保存时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

# 保存按钮
if st.button("💾 保存所有填写的内容", type="primary", use_container_width=True):
    if data:
        new_df = pd.DataFrame(data)
        # 合并已有数据和新数据（避免重复保存相同内容，这里简单追加）
        final_df = pd.concat([df_existing, new_df], ignore_index=True)
        final_df.to_excel(excel_file, index=False)
        
        st.success(f"✅ 保存成功！本次保存 {len(data)} 条记录\n总记录数：{len(final_df)} 条")
        st.balloons()
    else:
        st.warning("当前没有填写任何姓名")

# 显示当前已保存的数据
st.subheader("📋 当前已保存的报名名单")
if os.path.exists(excel_file):
    df_show = pd.read_excel(excel_file)
    st.dataframe(df_show, use_container_width=True, height=400)
    
    # 下载按钮
    csv = df_show.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 下载 Excel 文件",
        data=csv,
        file_name="卫生组报名_最新.xlsx",
        mime="text/csv"
    )
else:
    st.info("还没有人报名，数据为空")

st.caption("提示：多人同时填写时，建议大家填完后点一次“保存”按钮，避免冲突。")