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
st.info("🎮 游戏规则：系统会随机生成一个0-100的数字炸弹，你需要通过猜测来找到它！")

# 显示当前区间
st.success(f"当前搜索区间：[{st.session_state.min_range}, {st.session_state.max_range}]")

# 显示猜测历史
if st.session_state.guesses:
    st.write("🔍 猜测历史：", st.session_state.guesses)

# 游戏输入区域
if not st.session_state.game_over:
    guess = st.number_input(
        f"请输入你的猜测 ({st.session_state.min_range}-{st.session_state.max_range}):",
        min_value=st.session_state.min_range,
        max_value=st.session_state.max_range,
        value=(st.session_state.min_range + st.session_state.max_range) // 2,
        step=1
    )
    
    if st.button("💥 爆炸它！"):
        st.session_state.guesses.append(guess)
        
        if guess == st.session_state.bomb:
            st.balloons()
            st.error(f"💥 BOOM！爆炸了！数字炸弹就是 {st.session_state.bomb}")
            st.session_state.game_over = True
            st.info(f"你总共猜测了 {len(st.session_state.guesses)} 次")
        elif guess < st.session_state.bomb:
            st.session_state.min_range = guess
            st.warning(f"✅ 安全！{guess} 不是炸弹，炸弹在更大的数字中")
        else:
            st.session_state.max_range = guess
            st.warning(f"✅ 安全！{guess} 不是炸弹，炸弹在更小的数字中")
else:
    if st.button("🔄 重新开始游戏"):
        st.session_state.bomb = random.randint(0, 100)
        st.session_state.min_range = 0
        st.session_state.max_range = 100
        st.session_state.game_over = False
        st.session_state.guesses = []
        st.experimental_rerun()

# 显示游戏统计
if st.session_state.guesses:
    st.caption(f"当前猜测次数：{len(st.session_state.guesses)}")
