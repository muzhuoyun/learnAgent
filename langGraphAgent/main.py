from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from nodeBox import understand_query_node, tavily_search_node, generate_answer_node
from globalState import SearchState

from langchain_core.messages import HumanMessage

def create_search_assistant():
    workflow = StateGraph(SearchState)
    
    # 添加节点
    workflow.add_node("understand", understand_query_node)
    workflow.add_node("search", tavily_search_node)
    workflow.add_node("answer", generate_answer_node)
    
    # 设置线性流程
    workflow.add_edge(START, "understand")
    workflow.add_edge("understand", "search")
    workflow.add_edge("search", "answer")
    workflow.add_edge("answer", END)
    
    # 编译图
    memory = InMemorySaver()
    app = workflow.compile(checkpointer=memory)
    return app

if __name__ == "__main__":
    app = create_search_assistant()
    # 模拟用户查询
    user_query = "请帮我查一下2024年最新的AI发展趋势。"
    config = {"configurable": {"thread_id": "user_123"}}
    result = app.invoke({"messages": [HumanMessage(content=user_query)]}, config=config)

    print("最终结果：", result)