import base64
import os
from pathlib import Path

import streamlit as st
from openai import OpenAI


APP_DIR = Path(__file__).parent
BACKGROUND_IMAGE = APP_DIR / "assets" / "hero-background.png"


def image_to_data_url(image_path):
    encoded_image = base64.b64encode(image_path.read_bytes()).decode("utf-8")
    return f"data:image/png;base64,{encoded_image}"


def get_secret_value(name):
    value = os.environ.get(name)
    if value:
        return value

    try:
        return st.secrets.get(name)
    except FileNotFoundError:
        return None


def generate_diagnosis(skills, experience, interests, money_goal):
    api_key = get_secret_value("DEEPSEEK_API_KEY")

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com",
    )

    prompt = f"""
请根据用户输入，生成一份个性化的个人能力变现建议。

用户信息：
- 能力：{skills}
- 经历：{experience}
- 兴趣：{interests}
- 想赚钱的方向：{money_goal}

请像一位务实的个人商业化顾问一样回答，不要机械套用固定五段模板。

输出要求：
- 先用 2-3 句话给出整体判断。
- 根据用户情况自由组织内容，可以包含方向判断、适合服务的人群、服务包装、定价思路、验证动作等。
- 如果用户输入很具体，就给出更具体的商业化路径；如果输入比较模糊，就先指出需要进一步澄清的地方。
- 可以使用小标题和列表，但不要每次都固定成同一套标题。
- 建议要可执行，避免空话、鸡汤和“保证赚钱”。
- 结尾给一个最小下一步，让用户今天就能做。
"""

    response = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=[
            {"role": "system", "content": "你是一位擅长个人商业化、AI 产品和副业验证的顾问。"},
            {"role": "user", "content": prompt},
        ],
        max_tokens=1400,
        stream=False,
        extra_body={"thinking": {"type": "disabled"}},
    )

    return response.choices[0].message.content

st.set_page_config(page_title="AI 个人能力变现诊断器", layout="wide")

background_image_url = image_to_data_url(BACKGROUND_IMAGE)

st.markdown(
    """
<style>
    .block-container {
        max-width: 1080px;
        padding-top: 2.2rem;
        padding-bottom: 4rem;
    }

    [data-testid="stAppViewContainer"] {
        background:
            linear-gradient(90deg, rgba(246, 247, 251, 0.98) 0%, rgba(246, 247, 251, 0.92) 52%, rgba(246, 247, 251, 0.78) 100%),
            url("__BACKGROUND_IMAGE_URL__");
        background-size: cover;
        background-position: center top;
        background-attachment: fixed;
    }

    [data-testid="stHeader"] {
        background: rgba(246, 247, 251, 0);
    }

    [data-testid="stToolbar"] {
        right: 1.5rem;
    }

    .product-hero {
        padding: 10px 0 22px 0;
        border-bottom: 1px solid #e5e7eb;
        margin-bottom: 22px;
    }

    .product-kicker {
        color: #2563eb;
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 0;
        margin-bottom: 8px;
    }

    .product-title {
        color: #111827;
        font-size: 38px;
        font-weight: 760;
        line-height: 1.18;
        margin: 0 0 10px 0;
    }

    .product-subtitle {
        color: #4b5563;
        font-size: 17px;
        line-height: 1.7;
        max-width: 760px;
        margin: 0;
    }

    .section-label {
        color: #111827;
        font-size: 18px;
        font-weight: 700;
        margin: 8px 0 2px 0;
    }

    .small-note {
        color: #6b7280;
        font-size: 14px;
        line-height: 1.6;
        margin-bottom: 14px;
    }

    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.72);
        border: 1px solid rgba(209, 213, 219, 0.75);
        border-radius: 8px;
        padding: 14px 16px;
        box-shadow: 0 10px 26px rgba(15, 23, 42, 0.06);
    }

    div[data-testid="stAlert"] {
        border-radius: 8px;
        border: 1px solid rgba(209, 213, 219, 0.7);
    }

    div[data-testid="stExpander"] {
        background: rgba(255, 255, 255, 0.68);
        border: 1px solid rgba(209, 213, 219, 0.75);
        border-radius: 8px;
    }

    div[data-testid="stTextArea"] textarea {
        border-radius: 8px;
        border-color: #d1d5db;
        background: rgba(255, 255, 255, 0.94);
        box-shadow: 0 8px 22px rgba(15, 23, 42, 0.05);
    }

    div[data-testid="stButton"] button {
        border-radius: 8px;
        border: 0;
        background: #111827;
        color: #ffffff;
        font-weight: 700;
        min-height: 48px;
    }

    div[data-testid="stButton"] button:hover {
        background: #1f2937;
        color: #ffffff;
    }

    @media (max-width: 760px) {
        [data-testid="stAppViewContainer"] {
            background:
                linear-gradient(180deg, rgba(246, 247, 251, 0.97) 0%, rgba(246, 247, 251, 0.94) 100%),
                url("__BACKGROUND_IMAGE_URL__");
            background-size: cover;
            background-position: center top;
            background-attachment: scroll;
        }

        .product-title {
            font-size: 30px;
        }

        .product-subtitle {
            font-size: 15px;
        }
    }
</style>
""".replace("__BACKGROUND_IMAGE_URL__", background_image_url),
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="product-hero">
  <div class="product-kicker">AI PRODUCT DEMO</div>
  <h1 class="product-title">AI 个人能力变现诊断器</h1>
  <p class="product-subtitle">
    输入你的能力、经历、兴趣和赚钱方向，获得一份更像顾问报告的个性化变现建议。
  </p>
</div>
""",
    unsafe_allow_html=True,
)

overview_col, model_col, cost_col = st.columns(3)
with overview_col:
    st.metric("输入信息", "4 项")
with model_col:
    st.metric("生成模型", "DeepSeek")
with cost_col:
    st.metric("输出目标", "可执行建议")

st.info("适合正在探索副业、个人品牌、咨询服务、知识付费或 AI 工具变现方向的人。")

with st.expander("填写建议"):
    st.write("尽量写具体场景，而不是只写关键词。")
    st.write("例如：不要只写「运营」，可以写「做过 2 年社群运营，负责活动策划和用户增长」。")

st.divider()

st.markdown('<div class="section-label">填写你的个人背景</div>', unsafe_allow_html=True)
st.markdown('<div class="small-note">信息越具体，AI 越容易给出不像模板的建议。可以写真实经历、服务过谁、做出过什么结果。</div>', unsafe_allow_html=True)

input_left, input_right = st.columns(2)

with input_left:
    skills = st.text_area("你会什么？", placeholder="例如：写作、运营、销售、设计、教学、数据分析...", height=140)

    interests = st.text_area("你对什么感兴趣？", placeholder="例如：AI 工具、个人成长、职场发展、亲子教育...", height=140)

with input_right:
    experience = st.text_area("你有哪些经历？", placeholder="例如：做过社群运营、带过团队、做过副业、服务过客户...", height=140)

    money_goal = st.text_area("你想通过什么方式赚钱？", placeholder="例如：咨询、课程、陪跑、内容、社群、服务...", height=140)

st.divider()

st.caption("提示：接入 DeepSeek 后，每次点击生成都会调用一次 API，可能产生少量费用。")

if st.button("生成诊断", use_container_width=True):
    if not skills.strip() or not experience.strip() or not interests.strip() or not money_goal.strip():
        st.warning("请先完整填写 4 个问题，这样诊断结果会更准确。")
    elif not get_secret_value("DEEPSEEK_API_KEY"):
        st.error("还没有设置 DEEPSEEK_API_KEY，所以暂时不能调用 DeepSeek。")
        st.code('$env:DEEPSEEK_API_KEY="你的 DeepSeek API Key"', language="powershell")
    else:
        st.markdown('<div class="section-label">你的个性化诊断</div>', unsafe_allow_html=True)

        with st.spinner("DeepSeek 正在生成个性化诊断..."):
            try:
                diagnosis = generate_diagnosis(skills, experience, interests, money_goal)
            except Exception as error:
                st.error("调用 DeepSeek API 失败。")
                st.caption("常见原因：API Key 不正确、账户余额不足、网络连接失败，或模型名称暂时不可用。")
                st.code(str(error))
            else:
                st.success("诊断已生成。下面是 DeepSeek 根据你的输入生成的个性化建议。")
                st.markdown(diagnosis)
