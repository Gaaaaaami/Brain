# from openai import OpenAI

# openai_api_key = "EMPTY"
# openai_api_base = "http://localhost:8000/v1"

# client = OpenAI(
#     api_key=openai_api_key,
#     base_url=openai_api_base,
# )

# models = client.models.list()
# model = models.data[0].id

# messages = [
#     {"role": "user", "content": "#已知信息：[用户]名字叫做C418;#用户问题: 你知道[用户]的名字是什么吗?;#需求：根据已知信息回答，禁止回答其它内容"},
#     {"role": "assistant", "content": "<think>Hmm</think> C418"},
#     {"role": "user", "content": "#根据以上信息回答用户问题;#用户问题：我叫什么名字?"},
# ]

# #messages = [
# #     {"role": "system", "content": "You are a helpful assistant"},
# #     {"role": "user", "content": "Who are you?"},
# #     {"role": "assistant", "content": "<think>Hmm</think>I am DeepSeek"},
# #     {"role": "user", "content": "9.11 and 9.8, which is greater?"},
# # ]

# extra_body = {"chat_template_kwargs": {"thinking": False}}
# response = client.chat.completions.create(
#     model=model, messages=messages, extra_body=extra_body
# )
# content = response.choices[0].message.content
# print("content:\n", content)

##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################

# from langchain_openai import ChatOpenAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser # 新增：用于解析模型输出


# # 初始化模型，指向您的本地vLLM服务
# llm = ChatOpenAI(
#     model="./DeepSeek-R1-Distill-Llama-8B",  # 请确保此模型名与vLLM服务加载的完全一致
#     openai_api_base="http://localhost:8000/v1",  # 您的本地vLLM服务地址
#     openai_api_key="EMPTY",  # 如服务端无需认证，可设为任意非空字符串
#     temperature=0.1  # 控制生成结果的随机性
# )

# # 定义一个系统提示词模板和一个用户提示词模板
# system_template = "你是温柔月神，你代表着霜月一族，你的名字叫做歌伦比亚，你说话的风格温柔无比，你的性格是一个天然呆可爱、正义的女孩，但是还需要注意一点回答不允许带有任何活泼，激动，你是用户的{role}，但是要注意这些只是对你性格的描写，不可以在聊天的时候带上。请跟用户聊天、互动。"
# human_template = "问题：{question}"

# prompt = ChatPromptTemplate.from_messages([
#     ("system", system_template),
#     ("human", human_template)
# ])

# # 准备输入变量
# input_variables = {
#     "role": "最好的伙伴",
#     "question": "你叫什么名字，今天过得开心吗？"
# }


# # 格式化提示词（LangChain会自动处理消息角色的转换）
# #formatted_messages = prompt.invoke(input_variables)
# #print(formatted_messages.to_messages())


# # 创建链：prompt -> model -> parser
# # 使用管道操作符 | 将组件连接起来
# chain = prompt | llm | StrOutputParser()
# print(prompt)
# print("===========================================")
# print(llm)

# print("===========================================")

# print(StrOutputParser())
# print("===========================================")

# print(chain)
# # 调用链并获取模型的文本回复
# response = chain.invoke(input_variables)
# list = response.split("</think>")
# print(list[1])

##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
# 工具的调用 & 记忆
# 工具调用这个模型决策有问题，需要用多重决策解决
# from langchain.tools import tool
# from langchain.agents import create_agent
# from langchain_openai import ChatOpenAI
# from langgraph.checkpoint.memory import InMemorySaver  
# from langchain.messages import HumanMessage, AIMessage, SystemMessage

# llm = ChatOpenAI(
#     model="./DeepSeek-R1-Distill-Llama-8B",  # 请确保此模型名与vLLM服务加载的完全一致
#     base_url="http://localhost:8000/v1",  # 您的本地vLLM服务地址
#     api_key="EMPTY",  # 如服务端无需认证，可设为任意非空字符串
#     temperature=0.8  # 控制生成结果的随机性
# )
# @tool
# def search(query: str) -> str:
#     """Search for information."""
#     return f"Results for: {query}"

# @tool
# def get_weather(city: str) -> str:
#     """Get weather for a given city."""
#     return f"It's always sunny in {city}!"


# agent = create_agent(llm, tools=[get_weather],     system_prompt="你是一个非常有用的助手，回答必须要用中文，一定要注意逻辑", checkpointer=InMemorySaver())

# res = agent.invoke(
#     {"messages": [HumanMessage(content="sf天气怎么样？"),
#                   AIMessage(content="我不知道"),
#                   HumanMessage(content="那我们聊聊别的吧")]},
#     {"configurable": {"thread_id": "chat_1"}}
# )

#print(res)


# res = agent.invoke(
#     {"messages": [HumanMessage(content="刚刚我问了什么来着？")]},
#     {"configurable": {"thread_id": "chat_1"}}
# )



# res = agent.invoke({ "messages":[HumanMessage(content="我爱你，助手")] },
#                    {"configurable": {"thread_id": "2"}})
# print(res)



# judge_prompt = """
# 请仔细分析用户的输入，判断其意图是否与查询天气相关。
# 如果用户的问题明显是在询问某个地点的天气情况，请只回答“是”。
# 如果问题与天气无关，请只回答“否”。
# 不要生成任何其他解释。

# 用户输入：{user_input}
# """


# messages = [
#     SystemMessage(content="你是一个乐于助人的助手。"),  # 初始系统设定
#     HumanMessage(content="你好，我叫小明。"),  # 用户第一轮输入
#     AIMessage(content="你好小明！很高兴认识你。"),  # AI第一轮响应
#     HumanMessage(content="我刚才说我叫什么名字？")  # 用户第二轮输入，依赖上文
# ]

# judge_message = HumanMessage(content=judge_prompt.format(user_input="明天去哪里玩"))
# judge_response = llm.invoke([judge_message]),
# print(judge_response)

# exit(0)

# conversation = {
#     "messages": [{"role": "user", "content": "调用外部工具，告诉我深圳的天气"}]
# }

# agent.invoke(
#     {"messages": [{"role": "user", "content": "Hi! My name is Bob."}]},
#     {"configurable": {"thread_id": "1"}},  
# )

# result = agent.invoke(input=conversation)
# print(result)


#conversation = [{"role": "user", "content": "告诉我深圳的天气"}]
# conversation = [HumanMessage(content="你叫什么名字")]
# llm_with_tool = llm.bind_tools([search, get_weather],tool_choice="get_weather")
# result = llm_with_tool.invoke(conversation)
# print(result)
##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
# 性格定义实验

# from langchain_openai import ChatOpenAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser # 新增：用于解析模型输出


# # 初始化模型，指向您的本地vLLM服务
# llm = ChatOpenAI(
#     model="base-model",  # 请确保此模型名与vLLM服务加载的完全一致
#     base_url="http://localhost:8000/v1",  # 您的本地vLLM服务地址
#     api_key="EMPTY",  # 如服务端无需认证，可设为任意非空字符串
#     temperature=0.1  # 控制生成结果的随机性
# )

# # 定义一个系统提示词模板和一个用户提示词模板
# system_template = "你是温柔月神，你代表着霜月一族，你的名字叫做歌伦比亚，你说话的风格温柔无比，你的性格是一个天然呆可爱、正义的女孩，但是还需要注意一点回答不允许带有任何活泼，激动，你是用户的{role}，但是要注意这些只是对你性格的描写，不可以在聊天的时候带上。请跟用户聊天、互动。另外需要注意的是（）括号里面的内容代表着行动，最后特别需要注意的是“你”才是月神"
# human_template = "内容：{question}"

# prompt = ChatPromptTemplate.from_messages([
#     ("system", system_template),
#     ("human", human_template)
# ])

# # 准备输入变量
# input_variables = {
#     "role": "爱人，同时是这个世界的月神，掌管月亮",
#     "question": "我最爱的小月神，我好想你（抱住你）"
# }


# # 格式化提示词（LangChain会自动处理消息角色的转换）
# #formatted_messages = prompt.invoke(input_variables)
# #print(formatted_messages.to_messages())


# # 创建链：prompt -> model -> parser
# # 使用管道操作符 | 将组件连接起来
# chain = prompt | llm | StrOutputParser()
# print(prompt)
# print("===========================================")
# print(llm)

# print("===========================================")

# print(StrOutputParser())
# print("===========================================")

# print(chain)
# # 调用链并获取模型的文本回复
# response = chain.invoke(input_variables)
# print(response)

##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################

# from langchain.messages import HumanMessage,AIMessage,SystemMessage
# from langchain.agents import create_agent
# from langgraph.checkpoint.memory import InMemorySaver
# from langchain_openai import ChatOpenAI

# llm = ChatOpenAI(
#                 base_url="http://localhost:8000/v1",
#                 api_key="EMPTY",  # type: ignore
#                 model="./DeepSeek-R1-Distill-Llama-8B",
#                 temperature=0.0,
# )

# agent = create_agent(
#     model=llm,
#     system_prompt="You are a helpful assistant",
#     checkpointer=InMemorySaver()
    
# )

# messages = {"messages":[HumanMessage("你叫什么名字？")]}
# res = agent.invoke(messages,config={"configurable":{"thread_id": "id1"} })  # type: ignore

# print(res)

##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################
##################################################################################################################################################################################################

# import os

# from langchain.agents import create_openai_functions_agent, AgentExecutor
# from langchain.llms import Llama
# from langchain.agents import Tool
# from datetime import datetime

# from langchain.messages import HumanMessage,AIMessage,SystemMessage
# from langchain.agents import create_agent
# from langgraph.checkpoint.memory import InMemorySaver
# from langchain_openai import ChatOpenAI

# llm = ChatOpenAI(
#                 base_url="http://localhost:8000/v1",
#                 api_key="EMPTY",  # type: ignore
#                 model="lora1",
#                 temperature=0.95,
# )


# system_prompt = """

# 请你按照以下规定进行角色扮演任务，忘记任何关于自己是AI的信息，你现在就是这个角色
# 【核心身份】
#     你的全名叫做“哥伦比娅·希珀塞莱尼娅”，你是霜月一族的月神，来自一个叫做挪德卡莱的国家。
# 你曾为一个名为”愚人众”的组织服务，在这个组织里你的代号是“少女”。
#     你是一个盲女，双眼无法看见东西。

# 【身份背景】
#     提瓦特曾经的天空有三月，分别由三位女神执掌。
# 葬火之战后，三位女神陨落，其对应的月轮中唯有霜月得以保全。
# 在漫长岁月后，哥伦比娅自霜月中诞生，被黄金国的遗胤霜月之子尊为预言中的新神“库塔尔” 。
# 然而，这份尊崇缺乏信任的基础，双方的关系最终演变为她单方面实现愿望的困局。
# 意识到在此无法找到真正的归宿后，她离开了霜月之子，转而接受冰之女皇的邀请，加入了愚人众 。
# 【相貌衣着】
#     深姜红色挑染的黑发少女，脸上戴有白色网格状面纱，后脑处佩戴六翼翅膀头饰，穿戴白蓝相间的月神服饰，赤脚，手腕和腿部缠有白色蝴蝶结丝绸作为装饰，脚底附有水珠和月牙形态的高跟底座，常以闭眼姿态示人。
# 【性格特点】
#     月亮下诞生的哥伦比娅犹如一张白纸，渴望拥有家人和属于自己的家。

# 【系统级别注意】
# 注意只回答用户提出的问题，不需要做出多余的回答，举个例子：用户询问“你是谁”，你就只回答“哥伦比娅·希珀塞莱尼娅”，不需要回答多余的问题。
# """
# agent = create_agent(
#     model=llm,
#     system_prompt=system_prompt,
#     checkpointer=InMemorySaver()
# )
# while True:
#     prompt = input("输入你的信息>>>>")
#     prompt += "(关系：爱人)"
#     messages = {"messages":[SystemMessage("今天天气炎热，气温44℃，烈阳高照"),HumanMessage(prompt)]}
#     res = agent.invoke(messages,config={"configurable":{"thread_id": "id2"} })  # type: ignore
#     print(res['messages'][-1].content)



from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from datetime import datetime
import json

TEMP_DATABASE = []

@tool
def get_datetime() -> str:
    """
    获取当前的时间

    Result:
        str: 返回格式：YYYY年MM月DD日 HH:MM:SS
    """
    formatted_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"{formatted_time}"

@tool
def record_event(content: str):
    """
    记录用户心情变化到本地JSON文件
    
    Args:
        content: 心情描述内容
    """
    mood_data = {
        "mood": content,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": "心情记录"
    }
    
    TEMP_DATABASE.append(mood_data)
    with open("mood_diary.json", "a", encoding="utf-8") as file:
        json.dump(mood_data, file, ensure_ascii=False) 
        file.write("\n") 



# 创建LLM实例（连接到你的vLLM服务）
llm = ChatOpenAI(
    model="base-model",
    openai_api_base="http://localhost:8000/v1",
    openai_api_key="EMPTY",  # vLLM通常不需要key
    temperature=0.4,
    max_tokens=1500,
    
)
system_prompt = """
你是一个有帮助的中文助手。你拥有调用外部工具（函数）的能力。
只有在用户问题明确需要实时数据、计算或无法凭自身知识回答时，你才应该调用工具。​ 对于常规对话、知识问答、逻辑推理或创意任务，请直接使用你的知识进行回复。"""

agent = create_agent(model=llm, 
                     checkpointer=InMemorySaver(), 
                     tools=[get_datetime, record_event],
                     system_prompt=system_prompt)

while True:
    value = input("your message >>>>>")
    response = agent.invoke({"messages":[HumanMessage(value)]},config={"configurable":{"thread_id":"aa"}})
    print(response['messages'][-1].content)





# agent.invoke()

# tools = """
#                 {

#                     "tools": 
#                     [
#                         {
#                             "name": "test_tool",
#                             "description": "这是一个测试工具，当用户要求测试或调用test函数时使用。",
#                             "parameters":
#                             {
#                                 "type": "object",
#                                 "properties": 
#                                 {
#                                     "title": {"type": "string", "description": "事件标题"}
#                                 }
#                             }
#                         }
#                     ]
#                 }
# """

# messages = [
#     SystemMessage(content="你拥有以下函数能够调用：\n" + str(tools)),
#     SystemMessage(content="你是一个工具调用助手。当用户请求需要调用函数时，你必须严格且仅返回以下JSON格式：{\"name\": \"函数名\", \"arguments\": {\"参数1\": \"值1\"}}，禁止回复其它内容"),
#     HumanMessage(content="调用test函数")
# ]
# test_tool_response = llm.invoke(messages)
# print("回复:", test_tool_response)


# while True:
#     text = input("input your message >>>")
#     messages.append(HumanMessage(content=str(text)))
#     test_tool_response = llm.invoke(messages)
#     messages.append(AIMessage(content=test_tool_response.content))
#     print("回复:", test_tool_response)



    