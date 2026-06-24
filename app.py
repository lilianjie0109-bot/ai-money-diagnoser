import streamlit as st

st.set_page_config(page_title="AI 个人能力变现诊断器", layout="centered")

st.title("AI 个人能力变现诊断器")

st.write("输入你的能力、经历、兴趣和赚钱方向，获得一份初步的变现建议。")

st.info("适合正在探索副业、个人品牌、咨询服务、知识付费或 AI 工具变现方向的人。")

with st.expander("填写建议"):
    st.write("尽量写具体场景，而不是只写关键词。")
    st.write("例如：不要只写「运营」，可以写「做过 2 年社群运营，负责活动策划和用户增长」。")

st.divider()

st.subheader("第一步：填写你的个人背景")
st.caption("信息越具体，诊断建议越容易落到真实场景。")

skills = st.text_area("你会什么？", placeholder="例如：写作、运营、销售、设计、教学、数据分析...")

experience = st.text_area("你有哪些经历？", placeholder="例如：做过社群运营、带过团队、做过副业、服务过客户...")

interests = st.text_area("你对什么感兴趣？", placeholder="例如：AI 工具、个人成长、职场发展、亲子教育...")

money_goal = st.text_area("你想通过什么方式赚钱？", placeholder="例如：咨询、课程、陪跑、内容、社群、服务...")

st.divider()

if st.button("生成诊断", use_container_width=True):
    if not skills.strip() or not experience.strip() or not interests.strip() or not money_goal.strip():
        st.warning("请先完整填写 4 个问题，这样诊断结果会更准确。")
    else:
        st.subheader("第二步：查看你的初步变现诊断")

        st.success("诊断已生成。下面是一份适合早期验证的方向建议。")

        st.markdown("### 1. 可能的变现方向")
        st.write(f"你可以围绕「{skills}」设计一个轻量服务，先从一对一咨询、小课或陪跑开始。")

        st.markdown("### 2. 目标客户")
        st.write(f"优先寻找和你经历相似、但还没有走到你当前阶段的人。你的经历包括：{experience}")

        st.markdown("### 3. 服务包装")
        st.write(f"可以把你的兴趣「{interests}」和能力结合，包装成一个清晰的小服务。")
        st.markdown("- 服务形式：60 分钟诊断 + 一份行动建议")
        st.markdown("- 交付结果：指出用户当前问题，并给出下一步执行清单")

        st.markdown("### 4. 定价建议")
        st.markdown("- 第一版测试价：99 元到 299 元")
        st.markdown("- 重点不是立刻赚很多钱，而是验证是否有人愿意为这个问题付费")

        st.markdown("### 5. 未来 7 天行动")
        st.markdown(f"- 写一句服务介绍，围绕「{money_goal}」说明你能帮谁解决什么问题")
        st.markdown("- 找 3 个潜在客户免费或低价测试")
        st.markdown("- 记录他们最关心的问题，用来优化下一版服务")
