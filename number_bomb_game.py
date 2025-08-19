import streamlit as st
import random

# 设置页面配置
st.set_page_config(
    page_title="数字炸弹游戏",
    page_icon="💣",
    layout="centered"
)

# 页面标题
st.title("💣 数字炸弹游戏")
st.markdown("---")

# 初始化游戏状态
if 'bomb' not in st.session_state:
    st.session_state.bomb = random.randint(0, 100)
    st.session_state.min_range = 0
    st.session_state.max_range = 100
    st.session_state.game_over = False
    st.session_state.guesses = []

# 游戏说明
col1, col2 = st.columns(2)
with col1:
    st.info("🎮 游戏规则：找到隐藏的数字炸弹！")
with col2:
    if st.button("🔄 重新开始"):
        st.session_state.bomb = random.randint(0, 100)
        st.session_state.min_range = 0
        st.session_state.max_range = 100
        st.session_state.game_over = False
        st.session_state.guesses = []
        st.experimental_rerun()

# 显示当前区间
st.success(f"🎯 当前搜索区间：[{st.session_state.min_range}, {st.session_state.max_range}]")

# 显示猜测历史
if st.session_state.guesses:
    st.write("🔍 猜测历史：", st.session_state.guesses)
    st.progress(len(st.session_state.guesses) / 20)  # 假设20次为最大尝试次数
    st.caption(f"📊 已猜测 {len(st.session_state.guesses)} 次")

# 游戏输入区域
if not st.session_state.game_over:
    # 使用表单来避免自动提交
    with st.form("guess_form", clear_on_submit=True):
        guess = st.number_input(
            "🎯 请输入你的猜测数字：",
            min_value=st.session_state.min_range,
            max_value=st.session_state.max_range,
            step=1,
            key="guess_input"
        )
        
        submit_button = st.form_submit_button("💥 爆炸它！")
        
        if submit_button:
            if guess in st.session_state.guesses:
                st.warning("⚠️ 这个数字你已经猜过了！")
            else:
                st.session_state.guesses.append(guess)
                
                if guess == st.session_state.bomb:
                    st.balloons()
                    st.error(f"💥 BOOM！爆炸了！")
                    st.success(f"🎉 恭喜你找到了数字炸弹：{st.session_state.bomb}")
                    st.session_state.game_over = True
                    st.info(f"🏆 总共猜测了 {len(st.session_state.guesses)} 次")
                elif guess < st.session_state.bomb:
                    st.session_state.min_range = guess
                    st.info(f"✅ 安全！{guess} 不是炸弹，炸弹在更大的数字中")
                else:
                    st.session_state.max_range = guess
                    st.info(f"✅ 安全！{guess} 不是炸弹，炸弹在更小的数字中")
                
                # 重新运行页面以更新显示
                st.experimental_rerun()

else:
    st.success("🎊 游戏结束！")
    st.info(f"💥 答案是：{st.session_state.bomb}")
    st.info(f"📊 总共猜测了 {len(st.session_state.guesses)} 次")
    
    if st.button("🎮 再来一局"):
        st.session_state.bomb = random.randint(0, 100)
        st.session_state.min_range = 0
        st.session_state.max_range = 100
        st.session_state.game_over = False
        st.session_state.guesses = []
        st.experimental_rerun()

# 调试模式（删除注释可以查看答案）
# if st.checkbox("👁️ 显示答案（调试）"):
#     st.write(f"炸弹位置：{st.session_state.bomb}")
